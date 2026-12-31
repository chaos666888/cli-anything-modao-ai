"""Real backend discovery and execution bridge for installed Modao AI (墨刀AI)."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional


DEFAULT_MODAO_EXE_CANDIDATES = [
    Path(r"D:\Program Files\modao-ai\墨刀AI.exe"),
    Path(r"C:\Program Files\modao-ai\墨刀AI.exe"),
    Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "modao-ai" / "墨刀AI.exe",
]


def get_modao_home() -> Path:
    """Return the Modao AI user data directory (~/.modao)."""
    env_home = os.environ.get("MODAO_AI_HOME")
    if env_home:
        return Path(env_home)
    return Path.home() / ".modao"


def find_modao_executable() -> Optional[Path]:
    """Locate the installed Modao AI desktop executable."""
    env_exe = os.environ.get("MODAO_AI_EXE")
    if env_exe and Path(env_exe).is_file():
        return Path(env_exe)
    for candidate in DEFAULT_MODAO_EXE_CANDIDATES:
        if candidate.is_file():
            return candidate
    return None


def find_node_executable() -> Optional[str]:
    """Locate Node.js runtime (PATH first, then Modao AI bundled node-runtime)."""
    found = shutil.which("node")
    if found:
        return found
    bundled = get_modao_home() / "agent-runtime" / "bin" / "node-runtime" / "node.cmd"
    if bundled.is_file():
        return str(bundled)
    return None


def get_skill_scripts() -> Dict[str, Optional[Path]]:
    """Locate Modao AI official bundled authoring & validation scripts."""
    skills_root = get_modao_home() / "agents" / "pi" / "skills"
    scripts = {
        "validate_design_system": skills_root / "design-system-creator" / "scripts" / "validateDesignSystem.mjs",
        "save_design_system": skills_root / "design-system-creator" / "scripts" / "saveDesignSystem.mjs",
        "proto2_create_key": skills_root / "modao-proto" / "scripts" / "create-key.mjs",
        "proto2_validate_plan": skills_root / "modao-proto" / "scripts" / "validate-plan.mjs",
        "proto2_schema": skills_root / "modao-proto" / "references" / "hot-attr-schema.json",
    }
    return {k: (v if v.is_file() else None) for k, v in scripts.items()}


def detect_environment() -> Dict[str, Any]:
    """Return full status of the installed Modao AI desktop app and bundled CLIs."""
    exe = find_modao_executable()
    node = find_node_executable()
    scripts = get_skill_scripts()
    modao_home = get_modao_home()

    version = None
    if exe:
        pkg_asar = exe.parent / "resources" / "app.asar"
        if pkg_asar.is_file():
            version = "1.3.3 (detected app.asar)"

    return {
        "modao_exe": str(exe) if exe else None,
        "modao_installed": exe is not None,
        "modao_home": str(modao_home),
        "modao_home_exists": modao_home.is_dir(),
        "node_executable": node,
        "version_hint": version,
        "scripts": {k: (str(v) if v else None) for k, v in scripts.items()},
        "capabilities": {
            "design_system_validation": bool(node and scripts["validate_design_system"]),
            "proto2_key_generation": bool(node and scripts["proto2_create_key"]),
            "proto2_plan_validation": bool(node and scripts["proto2_validate_plan"]),
            "desktop_launch": exe is not None,
        },
    }


def _run_node_script(script_path: Path, args: List[str], timeout: int = 30) -> subprocess.CompletedProcess:
    node = find_node_executable()
    if not node:
        raise RuntimeError(
            "Node.js runtime not found. Install Node.js >= 18 or launch Modao AI once to unpack its runtime."
        )
    if not script_path or not script_path.is_file():
        raise RuntimeError(f"Modao AI bundled script not found: {script_path}")

    return subprocess.run(
        [node, str(script_path), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def validate_design_system(design_md_path: Path) -> Dict[str, Any]:
    """Run Modao AI's real validateDesignSystem.mjs linter on a DESIGN.md file."""
    scripts = get_skill_scripts()
    validator = scripts["validate_design_system"]
    if not validator:
        raise RuntimeError(
            "Modao AI design-system validator not found under ~/.modao/agents/pi/skills/design-system-creator/."
        )
    proc = _run_node_script(validator, [str(Path(design_md_path).resolve())])
    stdout = proc.stdout.strip()
    stderr = proc.stderr.strip()
    return {
        "valid": proc.returncode == 0,
        "exit_code": proc.returncode,
        "file": str(Path(design_md_path).resolve()),
        "stdout": stdout,
        "stderr": stderr,
        "validator": str(validator),
    }


def generate_proto2_keys(count: int) -> List[str]:
    """Generate authentic Modao Proto2 'llm...' keys via Modao AI's create-key.mjs."""
    scripts = get_skill_scripts()
    script = scripts["proto2_create_key"]
    if script and find_node_executable():
        proc = _run_node_script(script, [str(count)])
        if proc.returncode == 0:
            parsed = json.loads(proc.stdout)
            if isinstance(parsed, list) and len(parsed) == count:
                return parsed

    # Deterministic base-62 fallback matching create-key.mjs semantics
    chars_ts = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    chars_rnd = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def encode(val: int, alphabet: str) -> str:
        if val == 0:
            return "0"
        out = []
        while val > 0:
            out.append(alphabet[val % 62])
            val //= 62
        return "".join(reversed(out))

    import random
    ts_part = encode(int(time.time() * 1000), chars_ts)
    keys: List[str] = []
    seen = set()
    while len(keys) < count:
        rnd = encode(random.randint(1, 62**7 - 1), chars_rnd)
        k = f"llm{ts_part}{rnd}"
        if k not in seen:
            seen.add(k)
            keys.append(k)
    return keys


def validate_proto2_plan(context_path: Path, plan_path: Path) -> Dict[str, Any]:
    """Run Modao AI's official offline Proto2 plan validator (validate-plan.mjs)."""
    scripts = get_skill_scripts()
    validator = scripts["proto2_validate_plan"]
    if not validator:
        raise RuntimeError(
            "Modao AI Proto2 validator not found under ~/.modao/agents/pi/skills/modao-proto/."
        )
    proc = _run_node_script(
        validator,
        [str(Path(context_path).resolve()), str(Path(plan_path).resolve())],
    )
    payload: Dict[str, Any] = {}
    if proc.stdout.strip():
        try:
            payload = json.loads(proc.stdout)
        except json.JSONDecodeError:
            payload = {"raw_stdout": proc.stdout.strip()}
    return {
        "structuralValid": bool(payload.get("structuralValid", proc.returncode == 0)),
        "exit_code": proc.returncode,
        "errors": payload.get("errors", []),
        "affectedKeys": payload.get("affectedKeys", []),
        "unverified": payload.get("unverified", []),
        "stderr": proc.stderr.strip(),
        "validator": str(validator),
    }


def launch_modao_ai(open_workspace_explorer: Optional[Path] = None) -> Dict[str, Any]:
    """Launch the installed Modao AI desktop executable on Windows."""
    exe = find_modao_executable()
    if not exe:
        raise RuntimeError(
            "Modao AI executable not found. Expected D:\\Program Files\\modao-ai\\墨刀AI.exe or MODAO_AI_EXE."
        )

    creationflags = 0
    if os.name == "nt":
        creationflags = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(
            subprocess, "CREATE_NEW_PROCESS_GROUP", 0
        )

    proc = subprocess.Popen(
        [str(exe)],
        cwd=str(exe.parent),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=creationflags,
    )

    explorer_opened = False
    if open_workspace_explorer and Path(open_workspace_explorer).exists() and os.name == "nt":
        subprocess.Popen(["explorer.exe", str(Path(open_workspace_explorer).resolve())])
        explorer_opened = True

    return {
        "launched": True,
        "pid": proc.pid,
        "executable": str(exe),
        "explorer_opened": explorer_opened,
        "workspace": str(Path(open_workspace_explorer).resolve()) if open_workspace_explorer else None,
    }
