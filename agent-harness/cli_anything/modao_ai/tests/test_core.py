"""Unit tests for cli-anything-modao-ai core modules."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

import pytest

from cli_anything.modao_ai.core import project, proto2, sketch_export
from cli_anything.modao_ai.core.session import Session, locked_save_json


def test_create_empty_project_and_invalid_device():
    p = project.create_empty_project("测试项目", city="贵州省贵阳市", device="wechat-miniprogram")
    assert p["viewport"] == {"width": 390, "height": 844}
    assert p["screens"] == []
    with pytest.raises(ValueError):
        project.create_empty_project("bad", device="unknown-device")


def test_screen_and_widget_crud():
    p = project.create_empty_project("CRM演示")
    project.add_screen(p, "s1", "首页")
    project.add_screen(p, "s2", "留资页")
    assert len(p["screens"]) == 2
    with pytest.raises(ValueError):
        project.add_screen(p, "s1", "重复")

    w = project.add_widget(p, "s1", "btn1", "button", "立即预约", 16, 600, 358, 48, link_to="s2")
    assert w["linkTo"] == "s2"
    project.remove_widget(p, "s1", "btn1")
    assert len(project.get_screen(p, "s1")["widgets"]) == 0
    project.remove_screen(p, "s2")
    assert len(p["screens"]) == 1


def test_session_locked_save_and_undo_redo(tmp_path: Path):
    proj_file = tmp_path / "demo.modao-cli.json"
    p = project.create_empty_project("初始名")
    sess = Session(project_path=proj_file, data=p)
    sess.save()
    assert proj_file.is_file()

    sess.snapshot()
    sess.data["name"] = "修改名"
    assert sess.undo() is True
    assert sess.data["name"] == "初始名"
    assert sess.redo() is True
    assert sess.data["name"] == "修改名"

    sess.save()
    loaded = Session.open(proj_file)
    assert loaded.data["name"] == "修改名"


def test_session_dry_run_does_not_overwrite(tmp_path: Path):
    proj_file = tmp_path / "dry.modao-cli.json"
    locked_save_json(proj_file, project.create_empty_project("原名称"))
    sess = Session.open(proj_file, dry_run=True)
    sess.snapshot()
    sess.data["name"] = "不应落盘"
    assert sess.auto_save_if_needed() is False
    on_disk = json.loads(proj_file.read_text(encoding="utf-8"))
    assert on_disk["name"] == "原名称"


def test_guiyang_lead_template_completeness():
    p = project.build_guiyang_lead_template()
    assert p["city"] == "贵州省贵阳市"
    assert len(p["screens"]) == 5
    screen_ids = [s["id"] for s in p["screens"]]
    assert screen_ids == ["home", "radar", "detail", "fission", "merchant"]
    assert len(p["domainData"]["districts"]) >= 6
    assert len(p["domainData"]["offers"]) >= 5


def test_hex_to_rgba_uint():
    assert proto2.hex_to_rgba_uint("#0F5C4D") == 0x0F5C4DFF
    assert proto2.hex_to_rgba_uint("#FFFFFF") == 0xFFFFFFFF
    assert proto2.hex_to_rgba_uint("#D9462B", 128) == 0xD9462B80


def test_sketch_export_valid_zip_and_artboards(tmp_path: Path):
    p = project.build_guiyang_lead_template()
    out = tmp_path / "guiyang.sketch"
    res = sketch_export.export_sketch(p, out)
    assert res["artboard_count"] == 5
    assert out.is_file() and out.stat().st_size > 1000
    with zipfile.ZipFile(out, "r") as zf:
        names = set(zf.namelist())
        assert "document.json" in names
        assert "meta.json" in names
        assert "user.json" in names
        page_files = [n for n in names if n.startswith("pages/") and n.endswith(".json")]
        assert len(page_files) == 1
        page_data = json.loads(zf.read(page_files[0]))
        assert len(page_data["layers"]) == 5
        assert all(ab["_class"] == "artboard" for ab in page_data["layers"])
