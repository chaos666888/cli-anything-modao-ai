"""Compile project screens & widgets into official Modao Proto2 update plans."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple

from cli_anything.modao_ai.core.project import DEVICE_PRESETS
from cli_anything.modao_ai.utils import modao_backend


def hex_to_rgba_uint(hex_color: str, alpha: int = 255) -> int:
    """Convert '#RRGGBB' into Modao Proto2 unsigned 0xRRGGBBAA integer."""
    h = (hex_color or "#FFFFFF").strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) == 6:
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        a = alpha
    elif len(h) == 8:
        r, g, b, a = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16)
    else:
        r, g, b, a = 255, 255, 255, 255
    return (r << 24) | (g << 16) | (b << 8) | a


def _base_appearance(bg_hex: str = "#FFFFFF", radius: int = 0, border_hex: str = "#E2E8E5", border_visible: bool = False) -> Dict[str, Any]:
    return {
        "fill": {"fillIsVisible": True, "fill": "solid", "solidColor": hex_to_rgba_uint(bg_hex)},
        "shadow": {
            "type": "box_shadow",
            "shadowIsVisible": False,
            "shadowColor": 102,
            "offsetX": 0,
            "offsetY": 2,
            "blurRadius": 6,
            "spreadRadius": 0,
        },
        "borderRadius": radius,
        "borderRadiusIsVisible": True,
        "border": {
            "bdrIsVisible": border_visible,
            "bdrColor": hex_to_rgba_uint(border_hex),
            "bdrWidth": 1,
            "bdrStyle": "solid",
        },
        "borderVisibility": {
            "bdrIsVisibleT": True,
            "bdrIsVisibleL": True,
            "bdrIsVisibleB": True,
            "bdrIsVisibleR": True,
        },
    }


def _animation() -> Dict[str, Any]:
    return {"aniName": "none", "aniDelay": "0s", "aniDuration": "1s", "aniCount": "1"}


def _rich_text_v1(text: str, color_hex: str = "#18201E", font_size: int = 14, align: str = "left", bold: bool = False) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    rich = {
        "fontFamily": "PingFangSC",
        "fontWeight": "semiBold" if bold else "regular",
        "sizeType": 1,
        "fontDirection": "horizontal-tb",
        "letterSpacing": 0,
        "paraSpacing": 5,
        "textColor": color_hex,
        "italic": False,
        "bold": bold,
        "underline": False,
        "strikethrough": False,
        "isClipText": True,
        "fontSize": font_size,
        "lineHeight": int(round(font_size * 1.4)),
        "padding": 0,
        "paddingTuple": {"pT": 0, "pR": 0, "pB": 0, "pL": 0},
        "verticalAlign": "center",
        "horizontalAlign": align,
        "!lhVersion": 3,
        "!wbiVersion": 3,
    }
    text_v1 = {
        "blocks": {
            "block01": {
                "text": text,
                "type": "unstyled",
                "depth": 0,
                "inlineStyleRanges": [],
                "entityRanges": [],
                "data": {},
            }
        },
        "entityMap": {},
    }
    return rich, text_v1


def _text_v0(text: str, color_hex: str = "#FFFFFF", font_size: int = 14, align: str = "center", bold: bool = True) -> Dict[str, Any]:
    return {
        "bold": bold,
        "fontFamily": "PingFangSC",
        "fontSize": font_size,
        "fontWeight": "semiBold" if bold else "regular",
        "horizontalAlign": align,
        "italic": False,
        "letterSpacing": 0,
        "lineHeight": int(round(font_size * 1.4)),
        "padding": 0,
        "paddingTuple": {"pB": 0, "pL": 0, "pR": 0, "pT": 0},
        "text": text,
        "textColor": hex_to_rgba_uint(color_hex),
        "textDecoration": "normal",
        "verticalAlign": "center",
    }


def _link_interaction(inter_key: str, page_key: str, target_canvas_key: str) -> Dict[str, Any]:
    return {
        "key": inter_key,
        "interactionType": 1,
        "interactionTrigger": "tap",
        "transition": "none",
        "transitionDuration": "0.2s",
        "transitionDelay": "0s",
        "transitionEasing": "ease-out",
        "resetTargetCanvasScrollOffset": True,
        "resetTargetSubWidgetsState": True,
        "targetRBPageKey": page_key,
        "targetResCanvasKey": target_canvas_key,
        "order": 0,
        "!validVersion": 1,
        "triggerDisable": False,
        "actionDisable": False,
    }


def build_proto2_artifacts(project: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """Build (baseline_context, ordered_update_plan) compliant with Modao Proto2 schema."""
    screens = project.get("screens", [])
    total_widgets = sum(len(s.get("widgets", [])) for s in screens)
    # Allocate authentic llm keys: 1 page + N canvases + W widgets + up to W interaction keys
    key_count = 1 + len(screens) + total_widgets * 2 + 4
    keys = iter(modao_backend.generate_proto2_keys(key_count))

    page_key = next(keys)
    canvas_keys: Dict[str, str] = {s["id"]: next(keys) for s in screens}
    preset = DEVICE_PRESETS.get(project.get("device", "wechat-miniprogram"), DEVICE_PRESETS["wechat-miniprogram"])
    vp = project["viewport"]
    now_ms = int(time.time() * 1000)

    # Minimal clean Modao baseline context containing B@main + resource roots
    baseline_context = {
        "format": "hot-item-map",
        "snapshotId": f"cli-baseline-{now_ms}",
        "coverage": {
            "rawAttributesComplete": True,
            "unresolvedRefs": [],
            "referenceErrors": [],
        },
        "references": [],
        "tree": {
            "B@main": {
                "key": "B@main",
                "sup": "@@M",
                "sub": [],
                "hotAttr": {"type": "rResBunch", "bunch": "rbMain", "name": "主画布根", "zIndex": 0},
            },
            "B@ext": {
                "key": "B@ext",
                "sup": "@@R",
                "sub": [],
                "hotAttr": {"type": "rResBunch", "bunch": "rbExt", "name": "资源库", "zIndex": 0},
            },
        },
    }

    operations: List[Dict[str, Any]] = []
    default_canvas = canvas_keys[screens[0]["id"]] if screens else ""

    # 1. Create owning non-folder rbPage (画布)
    rb_page_item = {
        "key": page_key,
        "sup": "B@main",
        "sub": [],
        "hotAttr": {
            "type": "rResBunch",
            "bunch": "rbPage",
            "name": project["name"],
            "zIndex": 1,
            "asFolder": False,
            "defaultCanvasKey": "",
            "device": preset["proto2_device"],
            "deviceW": vp["width"],
            "deviceH": vp["height"],
            "deviceOrientation": "portrait",
            "deviceScroll": "vertical",
            "w": vp["width"],
            "h": vp["height"],
            "alignH": [],
            "alignV": [],
            "fill": {"fill": "solid", "fillIsVisible": True, "solidColor": hex_to_rgba_uint("#F5F6F4")},
            "icon": "",
            "isShowDeviceGuide": True,
            "layout": "row",
            "libKey": "",
            "mtime": now_ms,
            "scroll": 1,
            "showScrollBar": 1,
            "deleteInfo": {"deleteTime": 0, "deleteUserName": ""},
            "!version": 2,
        },
    }
    operations.append({"op": "create", "item": rb_page_item})

    # 2. Create non-overlapping tiled sibling rResCanvas screens (页面)
    gap_x = 120
    for idx, screen in enumerate(screens):
        c_key = canvas_keys[screen["id"]]
        sw = int(screen.get("width", vp["width"]))
        sh = int(screen.get("height", vp["height"]))
        # Modao Proto2 uses center coordinates (x, y) for canvas placement
        cx = int(sw / 2 + idx * (sw + gap_x))
        cy = int(sh / 2)
        bg = screen.get("background", project["tokens"]["background"])
        canvas_item = {
            "key": c_key,
            "sup": page_key,
            "sub": [],
            "hotAttr": {
                **_base_appearance(bg_hex=bg, radius=0, border_visible=False),
                "type": "rResCanvas",
                "name": screen["title"],
                "zIndex": idx + 1,
                "x": cx,
                "y": cy,
                "r": 0,
                "w": sw,
                "h": sh,
                "device": preset["proto2_device"],
                "isLock": False,
                "isVisible": True,
                "isLockAspect": False,
                "orientation": "portrait",
                "isClipContent": True,
                "stickyHeaderHeight": 0,
                "stickyFooterHeight": 78,
                "interactions": [],
                "asOverlay": bool(screen.get("asOverlay", False)),
                "layoutGrid": {
                    "isGridLayout": False,
                    "gridSize": 10,
                    "isRowLayout": False,
                    "rowHeight": 20,
                    "rowGutter": 10,
                    "isColLayout": False,
                    "colCount": 4,
                    "colGutter": 12,
                },
                "alignH": [],
                "alignV": [],
                "order": idx + 1,
            },
        }
        operations.append({"op": "create", "item": canvas_item})

    # Set defaultCanvasKey on rbPage now that canvases exist
    if default_canvas:
        operations.append(
            {
                "op": "update",
                "item": {
                    "key": page_key,
                    "hotAttr": {"defaultCanvasKey": default_canvas},
                },
            }
        )

    # 3. Create semantic widgets inside each canvas with local center coordinates
    for screen in screens:
        c_key = canvas_keys[screen["id"]]
        sw = int(screen.get("width", vp["width"]))
        sh = int(screen.get("height", vp["height"]))
        for w_idx, w in enumerate(screen.get("widgets", [])):
            w_key = next(keys)
            style = w.get("style", {})
            bg_hex = style.get("bg", "#FFFFFF")
            color_hex = style.get("color", "#18201E")
            radius = int(style.get("radius", 8))
            font_size = int(style.get("fontSize", 14))

            # Clamp widget inside canvas bounds so validate-plan fitsCanvas passes strictly
            ww = max(16, min(int(w["w"]), sw))
            wh = max(16, min(int(w["h"]), sh))
            wx_left = max(0, min(int(w["x"]), sw - ww))
            wy_top = max(0, min(int(w["y"]), sh - wh))
            # Convert top-left to center coordinates inside rResCanvas
            cx = wx_left + ww / 2
            cy = wy_top + wh / 2

            interactions: List[Dict[str, Any]] = []
            link_target = w.get("linkTo")
            if link_target and link_target in canvas_keys and link_target != screen["id"]:
                interactions.append(_link_interaction(next(keys), page_key, canvas_keys[link_target]))

            base_common = {
                "name": w["label"][:40],
                "zIndex": w_idx + 1,
                "x": cx,
                "y": cy,
                "w": ww,
                "h": wh,
                "r": 0,
                "opacity": 1,
                "isLock": False,
                "isVisible": True,
                "isLockAspect": False,
                "fixPosTo": "bottom" if w["type"] == "tabbar" else "none",
                "stickyOffset": None,
                "interactions": interactions,
            }

            if w["type"] == "button":
                rich, tv1 = _rich_text_v1(w["label"], color_hex=color_hex, font_size=font_size, align="center", bold=True)
                hot_attr = {
                    **base_common,
                    **_base_appearance(bg_hex=bg_hex, radius=radius, border_visible=False),
                    "type": "wButton",
                    "animation": _animation(),
                    "richTextV1": rich,
                    "richTextMetric": {"boundingBoxTop": 0, "boundingBoxHeight": 0, "boundingBoxLeft": 0, "boundingBoxWidth": 0},
                    "textV1": tv1,
                    "textV0": _text_v0(w["label"], color_hex=color_hex, font_size=font_size, align="center", bold=True),
                }
            elif w["type"] == "text":
                rich, tv1 = _rich_text_v1(w["label"], color_hex=color_hex, font_size=font_size, align="left", bold=True)
                hot_attr = {
                    **base_common,
                    "type": "wRichText",
                    "animation": _animation(),
                    "shadow": {
                        "type": "text_shadow",
                        "shadowIsVisible": False,
                        "shadowColor": 102,
                        "offsetX": 0,
                        "offsetY": 2,
                        "blurRadius": 6,
                    },
                    "richTextV1": rich,
                    "richTextMetric": {"boundingBoxTop": 0, "boundingBoxHeight": 0, "boundingBoxLeft": 0, "boundingBoxWidth": 0},
                    "textV1": tv1,
                    "!liVersion": 3,
                    "!psVersion": 3,
                }
            elif w["type"] == "search":
                hot_attr = {
                    **base_common,
                    "type": "wSearchBar",
                    "animation": _animation(),
                    "fill": {"fillIsVisible": True, "fill": "solid", "solidColor": hex_to_rgba_uint(bg_hex)},
                    "border": {"bdrIsVisible": True, "bdrColor": hex_to_rgba_uint("#E2E8E5"), "bdrWidth": 1, "bdrStyle": "solid"},
                    "shadow": {
                        "type": "box_shadow",
                        "shadowIsVisible": False,
                        "shadowColor": 102,
                        "offsetX": 0,
                        "offsetY": 2,
                        "blurRadius": 6,
                        "spreadRadius": 0,
                    },
                    "textV0": _text_v0(w["label"], color_hex="#56635F", font_size=13, align="left", bold=False),
                }
            else:
                # card, banner, input, tabbar, badge -> styled wRect with rich text label
                rich, tv1 = _rich_text_v1(
                    w["label"],
                    color_hex=color_hex,
                    font_size=font_size,
                    align="center" if w["type"] in ("tabbar", "badge") else "left",
                    bold=w["type"] in ("banner", "badge"),
                )
                hot_attr = {
                    **base_common,
                    **_base_appearance(
                        bg_hex=bg_hex,
                        radius=radius,
                        border_hex="#E2E8E5",
                        border_visible=w["type"] in ("card", "input", "tabbar"),
                    ),
                    "type": "wRect",
                    "animation": _animation(),
                    "richTextV1": rich,
                    "richTextMetric": {"boundingBoxTop": 0, "boundingBoxHeight": 0, "boundingBoxLeft": 0, "boundingBoxWidth": 0},
                    "textV1": tv1,
                    "!ffVersion": 1,
                    "styleType": "fill_light",
                }

            operations.append(
                {
                    "op": "create",
                    "item": {
                        "key": w_key,
                        "sup": c_key,
                        "sub": [],
                        "hotAttr": hot_attr,
                    },
                }
            )

    plan = {
        "mode": "update",
        "reason": f"通过 cli-anything-modao-ai 生成「{project['name']}」多页面墨刀 Proto2 原型树（含 {len(screens)} 个平铺画板与交互跳转）",
        "operations": operations,
        "warnings": [],
    }
    return baseline_context, plan


def export_and_validate_proto2(project: Dict[str, Any], out_dir: Path) -> Dict[str, Any]:
    """Export baseline context + timestamped Modao Proto2 plan and validate via validate-plan.mjs."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    ts = int(time.time() * 1000)
    context_path = out / f"modao-proto-context-{ts}.json"
    plan_path = out / f"modao-proto-update-{ts}.json"

    context, plan = build_proto2_artifacts(project)
    context_path.write_text(json.dumps(context, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    plan_path.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    validation = modao_backend.validate_proto2_plan(context_path, plan_path)
    return {
        "context_path": str(context_path.resolve()),
        "plan_path": str(plan_path.resolve()),
        "operation_count": len(plan["operations"]),
        "screen_count": len(project.get("screens", [])),
        "validation": validation,
    }
