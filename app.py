"""Web service: the page, and the HTTP API that other services use (see API.md)."""

import os
import secrets
from pathlib import Path
from typing import Literal

from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, Security, UploadFile
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from fastapi.security import APIKeyHeader, HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

from converter import DEFAULT_COLORS, MAX_COLORS, ConversionError, convert

# Vercel refuses request bodies over 4.5 MB before they reach the app.
MAX_MB = 4 if os.getenv("VERCEL") else 20
MAX_BYTES = MAX_MB * 1024 * 1024
ROOT = Path(__file__).parent
PAGE = ROOT / "static" / "index.html"
# API.md is the written documentation. /docs shows it above the generated reference.
GUIDE = (ROOT / "API.md").read_text(encoding="utf-8").split("\n", 1)[1]

app = FastAPI(
    title="pixel2svg API",
    version="1.2.0",
    summary="Convert PNG, JPEG and WebP images to SVG made of cubic Bézier paths.",
    description=GUIDE,
)
# Lets web pages on other sites call the API. No cookies are used, so this is safe.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "X-API-Key"],
)

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
bearer = HTTPBearer(auto_error=False)


def check_key(
    key: str | None = Security(api_key_header),
    token: HTTPAuthorizationCredentials | None = Security(bearer),
):
    """Require a key only when API_KEYS (comma-separated) is set."""
    keys = [k.strip() for k in os.getenv("API_KEYS", "").split(",") if k.strip()]
    if not keys:
        return
    given = (key or (token.credentials if token else "")).encode()
    if not any(secrets.compare_digest(given, k.encode()) for k in keys):
        raise HTTPException(401, "Missing or wrong API key.", {"WWW-Authenticate": "Bearer"})


class Error(BaseModel):
    detail: str


class Health(BaseModel):
    status: str


class SVGResponse(StreamingResponse):
    media_type = "image/svg+xml"


@app.exception_handler(RequestValidationError)
def invalid_request(request: Request, error: RequestValidationError):
    """Report bad parameters in the same shape as every other error."""
    first = error.errors()[0]
    return JSONResponse({"detail": f"{first['loc'][-1]}: {first['msg']}"}, status_code=422)


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(PAGE)


@app.get("/api/v1/health", operation_id="health", summary="Check that the service is up")
def health() -> Health:
    return Health(status="ok")


# A plain function, so FastAPI runs the CPU-bound work off the event loop.
@app.post(
    "/api/v1/convert",
    operation_id="convert_image",
    summary="Convert an image to SVG",
    response_class=SVGResponse,
    response_description="The SVG document.",
    dependencies=[Depends(check_key)],
    responses={
        401: {"model": Error, "description": "API keys are on and the key is missing or wrong."},
        413: {"model": Error, "description": f"The file is larger than {MAX_MB} MB."},
        422: {
            "model": Error,
            "description": "Unreadable, too large in pixels or fully transparent image, "
            "or a missing or invalid parameter.",
        },
    },
)
def convert_image(
    file: UploadFile = File(
        description=f"PNG, JPEG or WebP, up to {MAX_MB} MB and 4096 × 4096 pixels."
    ),
    colors: int = Query(DEFAULT_COLORS, ge=1, le=MAX_COLORS, description="Most colour layers to produce."),
    cut_background: bool = Query(
        False, description="Remove a plain background that touches the image edges."
    ),
    preset: Literal["flat", "painting", "photo"] = Query(
        "flat",
        description="Kind of picture: flat artwork, a painting or drawing (ignores colors), "
        "or a photo of an object.",
    ),
):
    data = file.file.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise HTTPException(413, f"File is larger than {MAX_MB} MB.")
    try:
        svg = convert(data, colors, cut_background, preset)
    except ConversionError as error:
        raise HTTPException(422, str(error)) from error
    # Sent in pieces: Vercel caps the size of a response that is not streamed.
    return SVGResponse(svg[i : i + 65536] for i in range(0, len(svg), 65536))


# The old address. Pages opened before /api/v1 existed, and early callers, still use it.
app.post("/convert", include_in_schema=False, dependencies=[Depends(check_key)])(convert_image)
