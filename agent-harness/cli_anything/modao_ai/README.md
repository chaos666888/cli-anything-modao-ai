# cli-anything-modao-ai

Agent-native CLI harness for **墨刀AI (Modao AI v1.3.3)** desktop workspaces, `@google/design.md` validation, **Modao Proto2** JSON compilation/validation, and `.sketch` cloud import exports.

## Installation

```bash
cd modao-ai-cli/agent-harness
pip install -e .
```

Verify installation:

```bash
cli-anything-modao-ai --json env
```

## Quick Start

```bash
# 1. Create a Guiyang local customer acquisition mini-program project
cli-anything-modao-ai --json project new \
  --name "筑城优客 · 贵阳本地获客小程序" \
  --template guiyang-lead \
  -o ./guiyang-project.modao-cli.json

# 2. Export full Modao AI workspace (Vite+React preview, Canvas HTML, DESIGN.md, Proto2, Sketch, ZIP)
cli-anything-modao-ai --json -p ./guiyang-project.modao-cli.json \
  export workspace -o ./guiyang-lead-miniprogram

# 3. Launch Modao AI desktop app
cli-anything-modao-ai launch -w ./guiyang-lead-miniprogram
```

## REPL Mode

Run with no subcommand to launch the interactive REPL:

```bash
cli-anything-modao-ai -p ./guiyang-project.modao-cli.json
```
