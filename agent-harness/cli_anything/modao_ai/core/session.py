"""Stateful session persistence with cross-platform file locking and undo/redo."""

from __future__ import annotations

import copy
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


MAX_HISTORY = 50


def locked_save_json(path: Path, data: Dict[str, Any]) -> None:
    """Save JSON atomically/safely with an exclusive OS file lock."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False, indent=2) + "\n"

    # Ensure file exists before opening in r+ mode for lock-then-truncate pattern
    if not path.exists():
        path.write_text("{}", encoding="utf-8")

    with open(path, "r+", encoding="utf-8") as fh:
        if os.name == "nt":
            import msvcrt

            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_LOCK, 1)
            try:
                fh.seek(0)
                fh.truncate()
                fh.write(payload)
                fh.flush()
                os.fsync(fh.fileno())
            finally:
                fh.seek(0)
                try:
                    msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
                except OSError:
                    pass
        else:
            import fcntl

            fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
            try:
                fh.seek(0)
                fh.truncate()
                fh.write(payload)
                fh.flush()
                os.fsync(fh.fileno())
            finally:
                fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def load_json(path: Path) -> Dict[str, Any]:
    path = Path(path)
    return json.loads(path.read_text(encoding="utf-8"))


class Session:
    """Manages an active Modao AI prototype project session with undo/redo."""

    def __init__(self, project_path: Optional[Path] = None, data: Optional[Dict[str, Any]] = None):
        self.project_path: Optional[Path] = Path(project_path) if project_path else None
        self.data: Dict[str, Any] = data or {}
        self.undo_stack: List[Dict[str, Any]] = []
        self.redo_stack: List[Dict[str, Any]] = []
        self.dirty: bool = False
        self.dry_run: bool = False

    @classmethod
    def open(cls, project_path: Path, dry_run: bool = False) -> "Session":
        path = Path(project_path)
        if not path.is_file():
            raise FileNotFoundError(f"Project file not found: {path}")
        raw = load_json(path)
        sess = cls(project_path=path, data=raw)
        sess.dry_run = dry_run
        return sess

    def snapshot(self) -> None:
        """Push deep copy onto undo stack prior to a mutation."""
        self.undo_stack.append(copy.deepcopy(self.data))
        if len(self.undo_stack) > MAX_HISTORY:
            self.undo_stack.pop(0)
        self.redo_stack.clear()
        self.dirty = True
        self.data["updatedAt"] = datetime.now(timezone.utc).isoformat()

    def undo(self) -> bool:
        if not self.undo_stack:
            return False
        self.redo_stack.append(copy.deepcopy(self.data))
        self.data = self.undo_stack.pop()
        self.dirty = True
        return True

    def redo(self) -> bool:
        if not self.redo_stack:
            return False
        self.undo_stack.append(copy.deepcopy(self.data))
        self.data = self.redo_stack.pop()
        self.dirty = True
        return True

    def save(self, target_path: Optional[Path] = None) -> Optional[Path]:
        dest = Path(target_path) if target_path else self.project_path
        if dest is None:
            raise ValueError("No project file path specified for save.")
        self.project_path = dest
        if self.dry_run:
            return dest
        locked_save_json(dest, self.data)
        self.dirty = False
        return dest

    def auto_save_if_needed(self) -> bool:
        """Auto-save after one-shot mutations unless --dry-run is active."""
        if self.dirty and self.project_path and not self.dry_run:
            self.save()
            return True
        return False

    def status(self) -> Dict[str, Any]:
        return {
            "project_path": str(self.project_path) if self.project_path else None,
            "name": self.data.get("name"),
            "device": self.data.get("device"),
            "screen_count": len(self.data.get("screens", [])),
            "dirty": self.dirty,
            "dry_run": self.dry_run,
            "undo_depth": len(self.undo_stack),
            "redo_depth": len(self.redo_stack),
        }
