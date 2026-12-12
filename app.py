"""Web service: upload a PNG, JPEG or WebP image, get back a Bezier SVG."""

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query, UploadFile
from fastapi.responses import FileResponse, Response, StreamingResponse

from converter import MAX_COLORS, ConversionError, convert

# Vercel refuses request bodies over 4.5 MB before they reach the app.
MAX_MB = 4 if os.getenv("VERCEL") else 20
MAX_BYTES = MAX_MB * 1024 * 1024
PAGE = Path(__file__).parent / "static" / "index.html"

app = FastAPI(title="pixel2svg")


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(PAGE)


# A plain function, so FastAPI runs the CPU-bound work off the event loop.
@app.post("/convert", response_class=Response)
def convert_png(
    file: UploadFile,
    colors: int = Query(16, ge=1, le=MAX_COLORS),
    cut_background: bool = False,
):
    data = file.file.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise HTTPException(413, f"File is larger than {MAX_MB} MB.")
    try:
        svg = convert(data, colors, cut_background)
    except ConversionError as error:
        raise HTTPException(422, str(error)) from error
    # Sent in pieces: Vercel caps the size of a response that is not streamed.
    pieces = (svg[i : i + 65536] for i in range(0, len(svg), 65536))
    return StreamingResponse(pieces, media_type="image/svg+xml")
