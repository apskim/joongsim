from __future__ import annotations

import json
import re
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import List

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from PIL import Image, UnidentifiedImageError

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / "app" / "static" / "images" / "uploads"
THUMB_DIR = ROOT / "python_photo_manager" / "static" / "thumbs"
TAG_JSON_PATH = ROOT / "python_photo_manager" / "tags.json"

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
THUMB_SIZE = (320, 320)


@dataclass
class PhotoMeta:
    filename: str
    source_url: str
    thumbnail_url: str
    tags: List[str]
    updated_at: str


def _tokenize_filename(filename: str) -> List[str]:
    stem = Path(filename).stem.lower()
    tokens = re.split(r"[^a-z0-9]+", stem)
    return sorted({token for token in tokens if len(token) > 2})


def generate_thumbnail(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as img:
        img = img.convert("RGB")
        img.thumbnail(THUMB_SIZE)
        img.save(destination, "JPEG", quality=86)


def scan_and_build_metadata() -> List[PhotoMeta]:
    if not IMAGES_DIR.exists():
        return []

    metadata: List[PhotoMeta] = []
    for image_path in sorted(IMAGES_DIR.iterdir()):
        if image_path.suffix.lower() not in ALLOWED_EXTENSIONS:
            continue

        thumb_name = f"{image_path.stem}.jpg"
        thumb_path = THUMB_DIR / thumb_name

        try:
            should_regenerate = not thumb_path.exists() or thumb_path.stat().st_mtime < image_path.stat().st_mtime
            if should_regenerate:
                generate_thumbnail(image_path, thumb_path)
        except (UnidentifiedImageError, OSError):
            continue

        metadata.append(
            PhotoMeta(
                filename=image_path.name,
                source_url=f"/images/uploads/{image_path.name}",
                thumbnail_url=f"/photo-static/thumbs/{thumb_name}",
                tags=_tokenize_filename(image_path.name),
                updated_at=datetime.fromtimestamp(image_path.stat().st_mtime).isoformat(timespec="seconds"),
            )
        )

    TAG_JSON_PATH.write_text(
        json.dumps([asdict(item) for item in metadata], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return metadata


def load_metadata() -> List[PhotoMeta]:
    if not TAG_JSON_PATH.exists():
        return scan_and_build_metadata()

    raw = json.loads(TAG_JSON_PATH.read_text(encoding="utf-8"))
    return [PhotoMeta(**item) for item in raw]


app = FastAPI(title="Simple Photo Manager")
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))

app.mount("/images/uploads", StaticFiles(directory=str(IMAGES_DIR)), name="uploads")
app.mount("/photo-static", StaticFiles(directory=str(Path(__file__).parent / "static")), name="photo_static")


@app.on_event("startup")
def initial_scan() -> None:
    scan_and_build_metadata()


@app.get("/", response_class=HTMLResponse)
def gallery_page(request: Request) -> HTMLResponse:
    photos = load_metadata()
    return templates.TemplateResponse("index.html", {"request": request, "photos": photos})


@app.get("/api/photos", response_class=JSONResponse)
def photos_api() -> JSONResponse:
    photos = [asdict(item) for item in load_metadata()]
    return JSONResponse(photos)


@app.post("/api/scan", response_class=JSONResponse)
def rescan_api() -> JSONResponse:
    photos = [asdict(item) for item in scan_and_build_metadata()]
    return JSONResponse({"count": len(photos), "photos": photos})
