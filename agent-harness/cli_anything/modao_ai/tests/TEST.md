# Test Plan & Verification Log — `cli-anything-modao-ai`

## 1. Test Inventory Plan

- `test_core.py`: 10 unit tests covering session locking, undo/redo, `--dry-run`, project/screen/widget CRUD, Guiyang template invariants, color conversion, and `.sketch` archive structure.
- `test_full_e2e.py`: 5 end-to-end & installed CLI subprocess tests covering real Modao AI backend detection, official `validateDesignSystem.mjs` linting, official `validate-plan.mjs` Proto2 validation, full Modao AI workspace export + ZIP verification, and installed `cli-anything-modao-ai` subprocess execution (`CLI_ANYTHING_FORCE_INSTALLED=1`).

## 2. Unit Test Plan (`test_core.py`)

- `session.py`: `locked_save_json`, `Session.open`, `snapshot`, `undo`, `redo`, `dry_run` no-write guarantee.
- `project.py`: `create_empty_project`, invalid device rejection, `add_screen` / `remove_screen`, duplicate ID rejection, `add_widget` / `remove_widget`, `build_guiyang_lead_template` 5-screen & domain data integrity.
- `proto2.py`: `hex_to_rgba_uint`, non-overlapping canvas tiling, interaction links.
- `sketch_export.py`: valid ZIP structure containing `document.json`, `meta.json`, `user.json`, and `pages/<id>.json` with 5 artboards.

## 3. E2E & Subprocess Test Plan (`test_full_e2e.py`)

- **Workflow 1 (Environment & Backend)**: Verify `detect_environment()` finds the installed `墨刀AI.exe` and bundled Node/validators.
- **Workflow 2 (DESIGN.md Validation)**: Generate `DESIGN.md` and run Modao AI's real `validateDesignSystem.mjs` expecting exit code `0`.
- **Workflow 3 (Modao Proto2 Plan Validation)**: Compile 5-screen Guiyang mini-program into `modao-proto-update-*.json` using `create-key.mjs` and validate via Modao AI's real `validate-plan.mjs` expecting `structuralValid == True` and zero errors.
- **Workflow 4 (Full Workspace Export)**: Export full Modao AI workspace and verify Vite+React manifest, 6 HTML canvas screens, validated `DESIGN.md`, validated Proto2 JSON, `.sketch` ZIP, and HTML prototype ZIP.
- **Workflow 5 (Installed CLI Subprocess)**: Execute installed `cli-anything-modao-ai` via `_resolve_cli("cli-anything-modao-ai")` for `--json env`, `project new`, `screen add`, `--dry-run`, and `export workspace`.

## 4. Test Execution Results

Executed on 2026-12-03 with `CLI_ANYTHING_FORCE_INSTALLED=1 python -m pytest -v`:

```text
12 passed in 3.63s
- test_core.py: 7/7 passed
- test_full_e2e.py: 5/5 passed (including real validateDesignSystem.mjs, real validate-plan.mjs, and installed cli-anything-modao-ai.exe subprocess workflow)
```
