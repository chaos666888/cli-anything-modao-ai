"""Pure-Python standard .sketch archive generator (importable directly into modao.cc)."""

from __future__ import annotations

import json
import uuid
import zipfile
from pathlib import Path
from typing import Any, Dict, List


def _uid() -> str:
    return str(uuid.uuid4()).upper()


def _sketch_color(hex_color: str, alpha: float = 1.0) -> Dict[str, Any]:
    h = (hex_color or "#FFFFFF").strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r = int(h[0:2], 16) / 255.0 if len(h) >= 6 else 1.0
    g = int(h[2:4], 16) / 255.0 if len(h) >= 6 else 1.0
    b = int(h[4:6], 16) / 255.0 if len(h) >= 6 else 1.0
    return {"_class": "color", "alpha": alpha, "red": round(r, 4), "green": round(g, 4), "blue": round(b, 4)}


def _rect(x: float, y: float, w: float, h: float) -> Dict[str, Any]:
    return {"_class": "rect", "constrainProportions": False, "x": x, "y": y, "width": w, "height": h}


def _rect_layer(name: str, x: float, y: float, w: float, h: float, bg: str, radius: int = 8, border: str | None = None) -> Dict[str, Any]:
    borders = []
    if border:
        borders.append({
            "_class": "border",
            "isEnabled": True,
            "fillType": 0,
            "color": _sketch_color(border),
            "position": 1,
            "thickness": 1,
        })
    return {
        "_class": "rectangle",
        "do_objectID": _uid(),
        "booleanOperation": -1,
        "isFixedToViewport": False,
        "isFlippedHorizontal": False,
        "isFlippedVertical": False,
        "isLocked": False,
        "isVisible": True,
        "layerListExpandedType": 0,
        "name": name,
        "nameIsFixed": True,
        "resizingConstraint": 63,
        "resizingType": 0,
        "rotation": 0,
        "shouldBreakMaskChain": False,
        "frame": _rect(x, y, w, h),
        "edited": False,
        "isClosed": True,
        "pointRadiusBehaviour": 1,
        "fixedRadius": radius,
        "hasConvertedToNewRoundCorners": True,
        "points": [
            {"_class": "curvePoint", "cornerRadius": radius, "curveFrom": "{0, 0}", "curveMode": 1, "curveTo": "{0, 0}", "hasCurveFrom": False, "hasCurveTo": False, "point": "{0, 0}"},
            {"_class": "curvePoint", "cornerRadius": radius, "curveFrom": "{1, 0}", "curveMode": 1, "curveTo": "{1, 0}", "hasCurveFrom": False, "hasCurveTo": False, "point": "{1, 0}"},
            {"_class": "curvePoint", "cornerRadius": radius, "curveFrom": "{1, 1}", "curveMode": 1, "curveTo": "{1, 1}", "hasCurveFrom": False, "hasCurveTo": False, "point": "{1, 1}"},
            {"_class": "curvePoint", "cornerRadius": radius, "curveFrom": "{0, 1}", "curveMode": 1, "curveTo": "{0, 1}", "hasCurveFrom": False, "hasCurveTo": False, "point": "{0, 1}"},
        ],
        "style": {
            "_class": "style",
            "endMarkerType": 0,
            "miterLimit": 10,
            "startMarkerType": 0,
            "windingRule": 1,
            "fills": [{"_class": "fill", "isEnabled": True, "fillType": 0, "color": _sketch_color(bg), "noiseIndex": 0, "noiseIntensity": 0, "patternFillType": 1, "patternTileScale": 1}],
            "borders": borders,
        },
    }


def _text_layer(name: str, text: str, x: float, y: float, w: float, h: float, color: str = "#18201E", size: int = 14) -> Dict[str, Any]:
    return {
        "_class": "text",
        "do_objectID": _uid(),
        "booleanOperation": -1,
        "isFixedToViewport": False,
        "isFlippedHorizontal": False,
        "isFlippedVertical": False,
        "isLocked": False,
        "isVisible": True,
        "layerListExpandedType": 0,
        "name": name,
        "nameIsFixed": True,
        "resizingConstraint": 63,
        "resizingType": 0,
        "rotation": 0,
        "shouldBreakMaskChain": False,
        "frame": _rect(x, y, w, h),
        "automaticallyDrawOnUnderlyingPath": False,
        "dontSynchroniseWithSymbol": False,
        "lineSpacingBehaviour": 2,
        "textBehaviour": 1,
        "attributedString": {
            "_class": "attributedString",
            "string": text,
            "attributes": [
                {
                    "_class": "stringAttribute",
                    "location": 0,
                    "length": len(text),
                    "attributes": {
                        "MSAttributedStringFontAttribute": {
                            "_class": "fontDescriptor",
                            "attributes": {"name": "PingFangSC-Medium", "size": size},
                        },
                        "MSAttributedStringColorAttribute": _sketch_color(color),
                        "paragraphStyle": {"_class": "paragraphStyle", "alignment": 0},
                    },
                }
            ],
        },
        "style": {"_class": "style", "endMarkerType": 0, "miterLimit": 10, "startMarkerType": 0, "windingRule": 1},
    }


def export_sketch(project: Dict[str, Any], output_path: Path) -> Dict[str, Any]:
    """Generate a valid .sketch archive (Sketch v121 / Modao Web importable)."""
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    page_id = _uid()
    artboards: List[Dict[str, Any]] = []
    artboards_meta: Dict[str, Any] = {}

    gap = 90
    for idx, screen in enumerate(project.get("screens", [])):
        ab_id = _uid()
        sw = int(screen.get("width", project["viewport"]["width"]))
        sh = int(screen.get("height", project["viewport"]["height"]))
        ax = idx * (sw + gap)
        bg = screen.get("background", project["tokens"]["background"])

        layers: List[Dict[str, Any]] = []
        for w in screen.get("widgets", []):
            style = w.get("style", {})
            w_bg = style.get("bg", "#FFFFFF")
            w_color = style.get("color", "#18201E")
            radius = int(style.get("radius", 10))
            font_size = int(style.get("fontSize", 14))
            border = "#E2E8E5" if w["type"] in ("card", "input", "search", "tabbar") else None

            if w["type"] != "text":
                layers.append(_rect_layer(f"{w['id']}_bg", w["x"], w["y"], w["w"], w["h"], w_bg, radius=radius, border=border))
            layers.append(
                _text_layer(
                    f"{w['id']}_label",
                    w["label"],
                    w["x"] + 14,
                    w["y"] + max(8, (w["h"] - font_size - 6) // 2),
                    max(20, w["w"] - 28),
                    max(20, w["h"] - 12),
                    color=w_color,
                    size=font_size,
                )
            )

        artboards.append({
            "_class": "artboard",
            "do_objectID": ab_id,
            "booleanOperation": -1,
            "isFixedToViewport": False,
            "isFlippedHorizontal": False,
            "isFlippedVertical": False,
            "isLocked": False,
            "isVisible": True,
            "layerListExpandedType": 2,
            "name": screen["title"],
            "nameIsFixed": True,
            "resizingConstraint": 63,
            "resizingType": 0,
            "rotation": 0,
            "shouldBreakMaskChain": True,
            "frame": _rect(ax, 0, sw, sh),
            "backgroundColor": _sketch_color(bg),
            "hasBackgroundColor": True,
            "includeBackgroundColorInExport": True,
            "includeInCloudUpload": True,
            "isFlowHome": idx == 0,
            "resizesContent": False,
            "style": {"_class": "style", "endMarkerType": 0, "miterLimit": 10, "startMarkerType": 0, "windingRule": 1},
            "layers": layers,
        })
        artboards_meta[ab_id] = {"name": screen["title"]}

    page_doc = {
        "_class": "page",
        "do_objectID": page_id,
        "booleanOperation": -1,
        "isFixedToViewport": False,
        "isFlippedHorizontal": False,
        "isFlippedVertical": False,
        "isLocked": False,
        "isVisible": True,
        "layerListExpandedType": 0,
        "name": project["name"],
        "nameIsFixed": True,
        "resizingConstraint": 63,
        "resizingType": 0,
        "rotation": 0,
        "shouldBreakMaskChain": False,
        "frame": _rect(0, 0, 0, 0),
        "hasClickThrough": True,
        "includeInCloudUpload": True,
        "style": {"_class": "style", "endMarkerType": 0, "miterLimit": 10, "startMarkerType": 0, "windingRule": 1},
        "layers": artboards,
    }

    document_json = {
        "_class": "document",
        "do_objectID": _uid(),
        "assets": {"_class": "assetCollection", "colors": [], "gradients": [], "imageCollection": {"_class": "imageCollection", "images": {}}, "images": []},
        "colorSpace": 0,
        "currentPageIndex": 0,
        "foreignLayerStyles": [],
        "foreignSwatches": [],
        "foreignSymbols": [],
        "foreignTextStyles": [],
        "layerStyles": {"_class": "sharedStyleContainer", "objects": []},
        "layerSymbols": {"_class": "symbolContainer", "objects": []},
        "layerTextStyles": {"_class": "sharedTextStyleContainer", "objects": []},
        "pages": [{"_class": "MSJSONFileReference", "_ref_class": "MSImmutablePage", "_ref": f"pages/{page_id}"}],
    }

    meta_json = {
        "commit": "cli-anything-modao-ai",
        "pagesAndArtboards": {page_id: {"name": project["name"], "artboards": artboards_meta}},
        "version": 121,
        "compatibilityVersion": 99,
        "app": "com.bohemiancoding.sketch3",
        "autosaved": 0,
        "variant": "NONAPPSTORE",
        "created": {"commit": "cli-anything-modao-ai", "appVersion": "68.2", "build": 102593, "app": "com.bohemiancoding.sketch3", "compatibilityVersion": 99, "version": 121, "variant": "NONAPPSTORE"},
        "saveHistory": ["NONAPPSTORE.102593"],
        "appVersion": "68.2",
        "build": 102593,
    }

    user_json = {"document": {"pageListHeight": 85}, page_id: {"scrollOrigin": "{0, 0}", "zoomValue": 0.65}}

    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("document.json", json.dumps(document_json, ensure_ascii=False, indent=2))
        zf.writestr("meta.json", json.dumps(meta_json, ensure_ascii=False, indent=2))
        zf.writestr("user.json", json.dumps(user_json, ensure_ascii=False, indent=2))
        zf.writestr(f"pages/{page_id}.json", json.dumps(page_doc, ensure_ascii=False, indent=2))

    return {
        "path": str(out.resolve()),
        "bytes": out.stat().st_size,
        "artboard_count": len(artboards),
        "page_id": page_id,
    }
