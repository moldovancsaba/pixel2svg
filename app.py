"""Web service: upload a transparent PNG, get back a Bezier SVG."""

from pathlib import Path

from fastapi import FastAPI, HTTPException, Query, UploadFile
from fastapi.responses import FileResponse, Response

from converter import MAX_COLORS, ConversionError, convert

MAX_BYTES = 20 * 1024 * 1024
PAGE = Path(__file__).parent / "static" / "index.html"

app = FastAPI(title="png2svg")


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
        raise HTTPException(413, "File is larger than 20 MB.")
    try:
        svg = convert(data, colors, cut_background)
    except ConversionError as error:
        raise HTTPException(422, str(error)) from error
    return Response(svg, media_type="image/svg+xml")
