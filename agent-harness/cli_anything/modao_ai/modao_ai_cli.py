"""Main Click CLI and interactive REPL entry point for cli-anything-modao-ai."""

from __future__ import annotations

import json
import shlex
import sys
from pathlib import Path
from typing import Any, Optional

import click

from cli_anything.modao_ai import __version__
from cli_anything.modao_ai.core import design_system, project as proj_mod, proto2, sketch_export, workspace_export
from cli_anything.modao_ai.core.session import Session
from cli_anything.modao_ai.utils import modao_backend
from cli_anything.modao_ai.utils.repl_skin import ReplSkin


def _emit(ctx: click.Context, payload: Any, human_lines: Optional[list[str]] = None) -> None:
    if ctx.obj.get("json_mode"):
        click.echo(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    if human_lines:
        for line in human_lines:
            click.echo(line)
    else:
        click.echo(json.dumps(payload, ensure_ascii=False, indent=2))


def _load_session(ctx: click.Context, project_file: Optional[str]) -> Session:
    if ctx.obj.get("session") is not None and not project_file:
        return ctx.obj["session"]
    target = project_file or ctx.obj.get("project_file")
    if not target:
        raise click.UsageError("Specify --project <path.json> or open a project in REPL mode.")
    sess = Session.open(Path(target), dry_run=ctx.obj.get("dry_run", False))
    ctx.obj["session"] = sess
    return sess


@click.group(invoke_without_command=True)
@click.option("--json", "json_mode", is_flag=True, help="Emit machine-readable JSON output.")
@click.option("--project", "-p", "project_file", type=click.Path(), default=None, help="Path to stateful .modao-cli.json project.")
@click.option("--dry-run", is_flag=True, help="Run mutations without saving to disk.")
@click.version_option(version=__version__, prog_name="cli-anything-modao-ai")
@click.pass_context
def cli(ctx: click.Context, json_mode: bool, project_file: Optional[str], dry_run: bool) -> None:
    """Agent-native CLI harness for Modao AI (墨刀AI) desktop & Proto2 prototyping."""
    ctx.ensure_object(dict)
    ctx.obj["json_mode"] = json_mode
    ctx.obj["project_file"] = project_file
    ctx.obj["dry_run"] = dry_run
    ctx.obj.setdefault("session", None)
    if ctx.invoked_subcommand is None:
        ctx.invoke(repl, project_path=project_file)


@cli.command("env")
@click.pass_context
def cmd_env(ctx: click.Context) -> None:
    """Detect installed Modao AI desktop executable and official validator scripts."""
    info = modao_backend.detect_environment()
    lines = [
        f"Modao AI Desktop : {info['modao_exe'] or 'Not found'}",
        f"Modao Home       : {info['modao_home']} (exists={info['modao_home_exists']})",
        f"Node Runtime     : {info['node_executable'] or 'Not found'}",
        f"DESIGN.md Linter : {info['capabilities']['design_system_validation']}",
        f"Proto2 Validator : {info['capabilities']['proto2_plan_validation']}",
    ]
    _emit(ctx, info, lines)


@cli.group("project")
def project_group() -> None:
    """Create, inspect, and manage stateful Modao AI prototype projects."""


@project_group.command("new")
@click.option("--name", required=True, help="Project name.")
@click.option("--output", "-o", required=True, type=click.Path(), help="Output project JSON path.")
@click.option("--city", default="贵州省贵阳市", help="Target city / locale context.")
@click.option("--device", default="wechat-miniprogram", type=click.Choice(list(proj_mod.DEVICE_PRESETS.keys())))
@click.option("--template", default="empty", type=click.Choice(["empty", "guiyang-lead"]), help="Optional built-in vertical template.")
@click.pass_context
def project_new(ctx: click.Context, name: str, output: str, city: str, device: str, template: str) -> None:
    """Create a new stateful Modao AI project (empty or curated vertical template)."""
    if template == "guiyang-lead":
        data = proj_mod.build_guiyang_lead_template(name=name)
    else:
        data = proj_mod.create_empty_project(name=name, city=city, device=device)
    out_path = Path(output)
    sess = Session(project_path=out_path, data=data)
    sess.dry_run = ctx.obj.get("dry_run", False)
    sess.dirty = True
    sess.save(out_path)
    ctx.obj["session"] = sess
    result = {
        "created": True,
        "path": str(out_path.resolve()),
        "dry_run": sess.dry_run,
        "name": data["name"],
        "template": template,
        "screens": len(data["screens"]),
    }
    _emit(ctx, result, [f"Created project '{data['name']}' ({len(data['screens'])} screens) -> {out_path}"])


@project_group.command("info")
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def project_info(ctx: click.Context, project_file: Optional[str]) -> None:
    """Inspect active project metadata, screens, and widgets."""
    sess = _load_session(ctx, project_file)
    d = sess.data
    summary = {
        "name": d.get("name"),
        "city": d.get("city"),
        "device": d.get("device"),
        "viewport": d.get("viewport"),
        "screens": [
            {"id": s["id"], "title": s["title"], "widgets": len(s.get("widgets", []))}
            for s in d.get("screens", [])
        ],
        "session": sess.status(),
    }
    lines = [f"Project: {d.get('name')} ({d.get('device')} {d.get('viewport')})"]
    for s in summary["screens"]:
        lines.append(f"  - [{s['id']}] {s['title']} ({s['widgets']} widgets)")
    _emit(ctx, summary, lines)


@cli.group("screen")
def screen_group() -> None:
    """Manage prototype screens (Modao Proto2 rResCanvas boards)."""


@screen_group.command("list")
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def screen_list(ctx: click.Context, project_file: Optional[str]) -> None:
    sess = _load_session(ctx, project_file)
    screens = [
        {"id": s["id"], "title": s["title"], "role": s.get("role"), "widgets": len(s.get("widgets", []))}
        for s in sess.data.get("screens", [])
    ]
    _emit(ctx, {"screens": screens}, [f"{s['id']}: {s['title']} ({s['widgets']} widgets)" for s in screens])


@screen_group.command("add")
@click.option("--id", "screen_id", required=True)
@click.option("--title", required=True)
@click.option("--role", default="page")
@click.option("--subtitle", default="")
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def screen_add(ctx: click.Context, screen_id: str, title: str, role: str, subtitle: str, project_file: Optional[str]) -> None:
    sess = _load_session(ctx, project_file)
    sess.snapshot()
    scr = proj_mod.add_screen(sess.data, screen_id=screen_id, title=title, role=role, subtitle=subtitle)
    saved = sess.auto_save_if_needed()
    _emit(ctx, {"added": scr, "saved": saved, "dry_run": sess.dry_run}, [f"Added screen '{screen_id}' ({title})"])


@screen_group.command("remove")
@click.option("--id", "screen_id", required=True)
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def screen_remove(ctx: click.Context, screen_id: str, project_file: Optional[str]) -> None:
    sess = _load_session(ctx, project_file)
    sess.snapshot()
    removed = proj_mod.remove_screen(sess.data, screen_id=screen_id)
    saved = sess.auto_save_if_needed()
    _emit(ctx, {"removed": removed["id"], "saved": saved, "dry_run": sess.dry_run}, [f"Removed screen '{screen_id}'"])


@cli.group("widget")
def widget_group() -> None:
    """Add or remove widgets on a prototype screen."""


@widget_group.command("add")
@click.option("--screen", "screen_id", required=True)
@click.option("--id", "widget_id", required=True)
@click.option("--type", "widget_type", required=True, type=click.Choice(["card", "button", "text", "search", "input", "tabbar", "badge", "banner"]))
@click.option("--label", required=True)
@click.option("--x", type=int, default=16)
@click.option("--y", type=int, default=100)
@click.option("--w", type=int, default=358)
@click.option("--h", type=int, default=48)
@click.option("--bg", default="#FFFFFF")
@click.option("--color", default="#18201E")
@click.option("--link-to", default=None)
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def widget_add(
    ctx: click.Context,
    screen_id: str,
    widget_id: str,
    widget_type: str,
    label: str,
    x: int,
    y: int,
    w: int,
    h: int,
    bg: str,
    color: str,
    link_to: Optional[str],
    project_file: Optional[str],
) -> None:
    sess = _load_session(ctx, project_file)
    sess.snapshot()
    wd = proj_mod.add_widget(
        sess.data,
        screen_id=screen_id,
        widget_id=widget_id,
        widget_type=widget_type,
        label=label,
        x=x,
        y=y,
        w=w,
        h=h,
        style={"bg": bg, "color": color, "radius": 12},
        link_to=link_to,
    )
    saved = sess.auto_save_if_needed()
    _emit(ctx, {"added": wd, "saved": saved, "dry_run": sess.dry_run}, [f"Added {widget_type} '{widget_id}' to '{screen_id}'"])


@cli.group("design-system")
def ds_group() -> None:
    """Generate and lint Modao AI DESIGN.md files."""


@ds_group.command("generate")
@click.option("--output", "-o", required=True, type=click.Path())
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def ds_generate(ctx: click.Context, output: str, project_file: Optional[str]) -> None:
    sess = _load_session(ctx, project_file)
    res = design_system.write_and_validate_design_md(sess.data, Path(output))
    _emit(ctx, res, [f"DESIGN.md -> {res['path']} (valid={res['validation']['valid']})"])


@ds_group.command("validate")
@click.argument("design_md", type=click.Path(exists=True))
@click.pass_context
def ds_validate(ctx: click.Context, design_md: str) -> None:
    res = modao_backend.validate_design_system(Path(design_md))
    _emit(ctx, res, [f"Valid: {res['valid']} (exit={res['exit_code']})", res["stdout"] or res["stderr"]])
    if not res["valid"]:
        sys.exit(1)


@cli.group("proto2")
def proto2_group() -> None:
    """Compile and validate authentic Modao Proto2 prototype update plans."""


@proto2_group.command("build")
@click.option("--out-dir", "-o", required=True, type=click.Path())
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def proto2_build(ctx: click.Context, out_dir: str, project_file: Optional[str]) -> None:
    sess = _load_session(ctx, project_file)
    res = proto2.export_and_validate_proto2(sess.data, Path(out_dir))
    _emit(
        ctx,
        res,
        [
            f"Proto2 Plan : {res['plan_path']}",
            f"Operations  : {res['operation_count']}",
            f"Valid       : {res['validation']['structuralValid']}",
        ],
    )
    if not res["validation"]["structuralValid"]:
        sys.exit(1)


@cli.group("export")
def export_group() -> None:
    """Export Modao AI workspace, Sketch (.sketch), or Proto2 artifacts."""


@export_group.command("workspace")
@click.option("--out-dir", "-o", required=True, type=click.Path())
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def export_workspace(ctx: click.Context, out_dir: str, project_file: Optional[str]) -> None:
    """Export complete Modao AI workspace (Vite+React, Canvas HTML, DESIGN.md, Proto2, Sketch, ZIP)."""
    sess = _load_session(ctx, project_file)
    res = workspace_export.export_modao_workspace(sess.data, Path(out_dir))
    lines = [
        f"Modao AI Workspace : {res['workspace']}",
        f"DESIGN.md Valid    : {res['design_system']['validation']['valid']}",
        f"Proto2 Plan Valid  : {res['proto2']['validation']['structuralValid']} ({res['proto2']['operation_count']} ops)",
        f"Sketch Export      : {res['sketch']['path']} ({res['sketch']['artboard_count']} artboards)",
        f"HTML Proto ZIP     : {res['html_zip']['path']}",
    ]
    _emit(ctx, res, lines)


@export_group.command("sketch")
@click.option("--output", "-o", required=True, type=click.Path())
@click.option("--project", "-p", "project_file", type=click.Path(), default=None)
@click.pass_context
def export_sketch_cmd(ctx: click.Context, output: str, project_file: Optional[str]) -> None:
    sess = _load_session(ctx, project_file)
    res = sketch_export.export_sketch(sess.data, Path(output))
    _emit(ctx, res, [f"Exported Sketch -> {res['path']} ({res['artboard_count']} artboards, {res['bytes']} bytes)"])


@cli.command("launch")
@click.option("--workspace", "-w", type=click.Path(), default=None, help="Optionally open workspace folder in Explorer alongside Modao AI.")
@click.pass_context
def cmd_launch(ctx: click.Context, workspace: Optional[str]) -> None:
    """Launch the installed Modao AI desktop app (D:\\Program Files\\modao-ai\\墨刀AI.exe)."""
    res = modao_backend.launch_modao_ai(Path(workspace) if workspace else None)
    _emit(ctx, res, [f"Launched Modao AI (pid={res['pid']}): {res['executable']}"])


@cli.command("repl", hidden=True)
@click.option("--project", "project_path", default=None)
@click.pass_context
def repl(ctx: click.Context, project_path: Optional[str]) -> None:
    """Interactive stateful REPL using CLI-Anything ReplSkin."""
    skin = ReplSkin("modao-ai", version=__version__)
    skin.print_banner()

    if project_path:
        try:
            ctx.obj["session"] = Session.open(Path(project_path), dry_run=ctx.obj.get("dry_run", False))
            skin.success(f"Loaded project: {project_path}")
        except Exception as exc:
            skin.error(str(exc))

    pt_session = skin.create_prompt_session()
    commands_help = {
        "env": "Inspect installed Modao AI desktop & official validators",
        "project new --name <N> -o <file> --template guiyang-lead": "Create a project",
        "project info": "Inspect loaded project",
        "screen list / add / remove": "Manage prototype screens",
        "widget add": "Add a widget to a screen",
        "design-system generate -o DESIGN.md": "Generate & validate DESIGN.md",
        "proto2 build -o <dir>": "Compile & validate Modao Proto2 JSON plan",
        "export workspace -o <dir>": "Export full Modao AI workspace + Sketch + ZIP",
        "launch [-w <dir>]": "Launch D:\\Program Files\\modao-ai\\墨刀AI.exe",
        "undo / redo / save / status": "Manage session state",
        "quit / exit": "Exit REPL",
    }

    while True:
        sess: Optional[Session] = ctx.obj.get("session")
        pname = sess.data.get("name", "") if sess and sess.data else ""
        modified = bool(sess and sess.dirty)
        try:
            line = skin.get_input(pt_session, project_name=pname, modified=modified)
        except (EOFError, KeyboardInterrupt):
            skin.print_goodbye()
            break

        raw = line.strip()
        if not raw:
            continue
        if raw in ("quit", "exit"):
            skin.print_goodbye()
            break
        if raw == "help":
            skin.help(commands_help)
            continue
        if raw == "undo":
            if sess and sess.undo():
                skin.success("Undo applied.")
            else:
                skin.warning("Nothing to undo.")
            continue
        if raw == "redo":
            if sess and sess.redo():
                skin.success("Redo applied.")
            else:
                skin.warning("Nothing to redo.")
            continue
        if raw == "save":
            if sess and sess.project_path:
                sess.save()
                skin.success(f"Saved -> {sess.project_path}")
            else:
                skin.warning("No active project to save.")
            continue
        if raw == "status":
            skin.status("Session", json.dumps(sess.status() if sess else {}, ensure_ascii=False))
            continue

        try:
            argv = shlex.split(raw)
            cli.main(args=argv, prog_name="cli-anything-modao-ai", standalone_mode=False, obj=ctx.obj)
        except SystemExit:
            pass
        except Exception as exc:
            skin.error(str(exc))


def main() -> None:
    cli(obj={})


if __name__ == "__main__":
    main()
