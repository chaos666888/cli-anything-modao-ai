---
name: cli-anything-modao-ai
description: >-
  Agent-native CLI for Modao AI (墨刀AI) desktop prototyping. Creates stateful multi-screen
  prototypes, validates DESIGN.md via Modao AI's official linter, compiles & validates
  Modao Proto2 plans, exports Sketch (.sketch) files for modao.cc, and generates live
  Vite+React & Canvas HTML workspaces ready to preview inside Modao AI.
---

# cli-anything-modao-ai

Use this CLI to drive **墨刀AI (`墨刀AI.exe`)** and its official bundled validators programmatically.

## Core Commands

- `cli-anything-modao-ai --json env`: Inspect installed Modao AI executable, Node runtime, and official validators.
- `cli-anything-modao-ai --json project new --name "<name>" --template guiyang-lead -o <project.json>`: Create a stateful prototype project.
- `cli-anything-modao-ai --json -p <project.json> screen add --id <id> --title "<title>"`: Add a screen canvas (auto-saved unless `--dry-run`).
- `cli-anything-modao-ai --json -p <project.json> widget add --screen <id> --id <wid> --type button --label "<text>" --link-to <target>`: Add a linked widget.
- `cli-anything-modao-ai --json -p <project.json> design-system generate -o DESIGN.md`: Generate & validate `DESIGN.md` with Modao AI's official `validateDesignSystem.mjs`.
- `cli-anything-modao-ai --json -p <project.json> proto2 build -o <dir>`: Compile & validate an authentic Modao Proto2 update plan (`modao-proto-update-<ts>.json`).
- `cli-anything-modao-ai --json -p <project.json> export workspace -o <dir>`: Export full Modao AI workspace (Vite+React preview, Canvas HTML artboards, `DESIGN.md`, Proto2 JSON, `.sketch`, HTML ZIP).
- `cli-anything-modao-ai launch -w <dir>`: Launch installed `墨刀AI.exe`.
