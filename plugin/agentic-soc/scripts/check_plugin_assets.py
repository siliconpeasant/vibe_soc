#!/usr/bin/env python3
"""Validate Agentic SoC's icon references and dimensions."""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

MAX_BYTES = 5 * 1024 * 1024
RASTER_FORMATS = {
    ".png": "PNG",
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".webp": "WEBP",
}
REQUIRED_ICONS = ("logo", "composerIcon")
OPTIONAL_ICONS = ("logoDark", "composerIconDark")


def read_manifest(path: Path) -> dict:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return manifest


def resolve_asset(root: Path, reference: object) -> Path:
    if not isinstance(reference, str) or Path(reference).is_absolute():
        raise ValueError("expected a relative path under assets/")
    path = (root / reference).resolve()
    if not path.is_relative_to(root / "assets") or not path.is_file():
        raise ValueError(f"asset file must exist under assets/: {reference}")
    return path


def svg_dimensions(path: Path) -> tuple[float, float]:
    root = ElementTree.parse(path).getroot()
    if root.tag not in {"svg", "{http://www.w3.org/2000/svg}svg"}:
        raise ValueError("expected an SVG root element")

    width = root.get("width", "").strip().removesuffix("px")
    height = root.get("height", "").strip().removesuffix("px")
    try:
        return float(width), float(height)
    except ValueError:
        view_box = re.split(r"[,\s]+", root.get("viewBox", "").strip())
        if len(view_box) != 4:
            raise ValueError("SVG needs numeric dimensions or a viewBox") from None
        x, y, width, height = map(float, view_box)
        if not (math.isfinite(x) and math.isfinite(y)):
            raise ValueError("SVG viewBox coordinates must be finite")
        return width, height


def check_dimensions(width: float, height: float) -> None:
    if width != height or not 48 <= width <= 4096:
        raise ValueError(f"expected a square icon (48–4096 px), got {width:g}×{height:g}")


def check_icon(path: Path) -> str:
    size = path.stat().st_size
    if size >= MAX_BYTES:
        raise ValueError(f"expected a file smaller than 5 MiB, got {size} bytes")

    suffix = path.suffix.lower()
    if suffix == ".svg":
        width, height = svg_dimensions(path)
        check_dimensions(width, height)
    elif suffix in RASTER_FORMATS:
        try:
            from PIL import Image
        except ImportError:
            raise ValueError("install Pillow to check raster icons: python3 -m pip install Pillow") from None
        try:
            with Image.open(path, formats=[RASTER_FORMATS[suffix]]) as image:
                width, height = image.size
                check_dimensions(width, height)
                image.verify()
        except Image.DecompressionBombError as error:
            raise ValueError(str(error)) from error
    else:
        raise ValueError("expected PNG, JPEG, WebP, or SVG")
    return f"{width:g}×{height:g}, {size} bytes"


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    try:
        manifest = read_manifest(root / "plugin.json")
        interface = manifest["extensions"]["com.openai"]["interface"]
        if not isinstance(interface, dict):
            raise ValueError("extensions.com.openai.interface must be an object")
        references = {key: interface[key] for key in REQUIRED_ICONS}
        references.update({key: interface[key] for key in OPTIONAL_ICONS if key in interface})
        cursor_manifest = root / ".cursor-plugin" / "plugin.json"
        if cursor_manifest.is_file():
            references["Cursor logo"] = read_manifest(cursor_manifest)["logo"]
    except (OSError, KeyError, TypeError, ValueError) as error:
        print(f"Manifest error: {error}", file=sys.stderr)
        return 1

    failed = False
    for label, reference in references.items():
        try:
            path = resolve_asset(root, reference)
            details = check_icon(path)
        except (OSError, SyntaxError, ValueError) as error:
            print(f"{label} ({reference}): {error}", file=sys.stderr)
            failed = True
        else:
            print(f"{label}: {path.relative_to(root)} ({details})")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
