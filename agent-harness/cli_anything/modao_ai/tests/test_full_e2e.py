"""End-to-end tests invoking real Modao AI validators and installed CLI subprocesses."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from cli_anything.modao_ai.core import design_system, project, proto2, workspace_export
from cli_anything.modao_ai.utils import modao_backend


def _resolve_cli(name: str = "cli-anything-modao-ai") -> list[str]:
    force = os.environ.get("CLI_ANYTHING_FORCE_INSTALLED") == "1"
    found = shutil.which(name)
    if found:
        return [found]
    if force:
        raise RuntimeError(f"Required installed CLI '{name}' not found on PATH with CLI_ANYTHING_FORCE_INSTALLED=1")
    return [sys.executable, "-m", "cli_anything.modao_ai"]


def test_real_modao_ai_environment_detected():
    env = modao_backend.detect_environment()
    assert env["modao_installed"] is True
    assert env["capabilities"]["design_system_validation"] is True
    assert env["capabilities"]["proto2_plan_validation"] is True


def test_real_design_system_validation(tmp_path: Path):
    p = project.build_guiyang_lead_template()
    res = design_system.write_and_validate_design_md(p, tmp_path / "DESIGN.md")
    assert res["validation"]["valid"] is True, res["validation"]
    assert res["validation"]["exit_code"] == 0


def test_real_proto2_plan_validation(tmp_path: Path):
    p = project.build_guiyang_lead_template()
    res = proto2.export_and_validate_proto2(p, tmp_path / "modao-proto")
    assert res["validation"]["structuralValid"] is True, res["validation"]["errors"]
    assert res["validation"]["errors"] == []
    assert res["operation_count"] > 30


def test_real_full_workspace_export(tmp_path: Path):
    p = project.build_guiyang_lead_template()
    ws = tmp_path / "guiyang-ws"
    res = workspace_export.export_modao_workspace(p, ws)
    assert res["design_system"]["validation"]["valid"] is True
    assert res["proto2"]["validation"]["structuralValid"] is True
    assert (ws / "package.json").is_file()
    assert (ws / "vite.config.js").is_file()
    assert (ws / "src" / "App.jsx").is_file()
    assert (ws / "screens" / "storyboard-all.html").is_file()
    assert Path(res["sketch"]["path"]).is_file()
    with zipfile.ZipFile(res["html_zip"]["path"], "r") as zf:
        assert "DESIGN.md" in zf.namelist()
        assert "screens/01-home.html" in zf.namelist()


class TestCLISubprocess:
    def test_installed_cli_workflow_and_dry_run(self, tmp_path: Path):
        cmd = _resolve_cli("cli-anything-modao-ai")
        env_out = subprocess.run([*cmd, "--json", "env"], capture_output=True, text=True, encoding="utf-8", check=True)
        env_data = json.loads(env_out.stdout)
        assert env_data["modao_installed"] is True

        proj_path = tmp_path / "sub.modao-cli.json"
        new_out = subprocess.run(
            [*cmd, "--json", "project", "new", "--name", "贵阳获客CLI测试", "--template", "guiyang-lead", "-o", str(proj_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        assert json.loads(new_out.stdout)["screens"] == 5

        # Dry-run mutation must not persist
        dry_out = subprocess.run(
            [*cmd, "--json", "--dry-run", "-p", str(proj_path), "screen", "add", "--id", "temp_dry", "--title", "临时页"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        assert json.loads(dry_out.stdout)["saved"] is False
        assert len(json.loads(proj_path.read_text(encoding="utf-8"))["screens"]) == 5

        # Real export via installed CLI
        ws_dir = tmp_path / "exported"
        exp_out = subprocess.run(
            [*cmd, "--json", "-p", str(proj_path), "export", "workspace", "-o", str(ws_dir)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        exp_data = json.loads(exp_out.stdout)
        assert exp_data["design_system"]["validation"]["valid"] is True
        assert exp_data["proto2"]["validation"]["structuralValid"] is True
