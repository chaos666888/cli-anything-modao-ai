# cli-anything-modao-ai — Agent-Native CLI Harness for Modao AI (墨刀AI)

> **Programmatic prototyping CLI & Agent Skill for Modao AI (墨刀AI Desktop & Proto2)** — generate stateful multi-screen prototypes, lint `DESIGN.md` with Modao AI's official validator, compile & validate authentic **Modao Proto2** JSON plans, and export ready-to-import **`.sketch`**, **Vite + React**, and **Canvas HTML** workspaces.
>
> **面向 AI Agent 与产品工程师的墨刀AI (Modao AI) 命令行驱动引擎** — 通过一条命令即可创建多页面交互原型、调用墨刀AI官方校验器验证 `DESIGN.md` 与 Proto2 协议计划，并一键导出可在墨刀AI/墨刀云端直接打开的完整工作区、`.sketch` 文件与可交互 HTML 原型包。

---

## ✨ Key Capabilities / 核心能力

- **Stateful Prototype Project Model / 状态化原型项目工程**：基于 `.modao-cli.json` 管理多端画布（微信小程序 `390×844`、iOS `375×812`、Web `1440×900`）、组件（`card` / `button` / `text` / `search` / `input` / `tabbar` / `badge`）与页面跳转交互，内置文件锁安全保存、`--dry-run` 预演以及 `undo/redo` 会话历史。
- **Official `DESIGN.md` Validation / 官方设计规范校验**：生成符合 `@google/design.md` 格式的 `DESIGN.md`（包含 Design Tokens 与对比度配置），并直接调用墨刀AI内置的 `validateDesignSystem.mjs` 执行校验。
- **Authentic Modao Proto2 Compilation / 原生 Proto2 协议编译与校验**：调用墨刀AI内置 `create-key.mjs` 与 `validate-plan.mjs`，自动编译并离线验证结构合法的 `modao-proto-update-*.json` 更新计划。
- **One-Command Multi-Format Export / 一键全格式工作区导出**：
  - **Vite + React** 可预览前端工程（`package.json`、`vite.config.js`、`src/App.jsx`）
  - 独立无限画布 **Canvas HTML** 艺术板（`screens/*.html` + `storyboard-all.html`）
  - 标准 **`.sketch`** 归档（可直接导入 `modao.cc` 云端）
  - 便携静态 **HTML 原型 ZIP 包**
- **Agent-First JSON & REPL Modes / AI Agent 友好**：所有子命令均支持 `--json` 结构化输出，亦提供交互式 REPL 模式与开箱即用的 `SKILL.md`（可直接放入 `.agents/skills/`）。

---

## 📦 Installation / 安装

Requires **Python 3.10+** (and optionally installed **墨刀AI Desktop** + **Node.js 18+** for live official validator execution).

```bash
git clone https://github.com/chaos666888/cli-anything-modao-ai.git
cd cli-anything-modao-ai/agent-harness
pip install -e .
```

Verify installation / 验证安装：

```bash
cli-anything-modao-ai --json env
```

> **Environment Variables (Optional) / 可选环境变量**：
> - `MODAO_AI_EXE`：自定义 `墨刀AI.exe` 路径（未设置时自动扫描常见安装目录）
> - `MODAO_AI_HOME`：自定义 `.modao` 数据目录（默认 `%USERPROFILE%\.modao`）

---

## 🚀 Quick Start / 快速上手

```bash
# 1. Create a 5-screen WeChat Mini-Program prototype from built-in template
cli-anything-modao-ai --json project new \
  --name "本地生活获客小程序" \
  --template guiyang-lead \
  -o ./demo-project.modao-cli.json

# 2. Add a custom screen & interactive button (supports --dry-run)
cli-anything-modao-ai --json -p ./demo-project.modao-cli.json \
  screen add --id booking --title "预约表单"

cli-anything-modao-ai --json -p ./demo-project.modao-cli.json \
  widget add --screen booking --id submit_btn --type button --label "提交预约" --link-to home

# 3. Generate & validate DESIGN.md via Modao AI's official validator
cli-anything-modao-ai --json -p ./demo-project.modao-cli.json \
  design-system generate -o ./DESIGN.md

# 4. Compile & validate Modao Proto2 update plan
cli-anything-modao-ai --json -p ./demo-project.modao-cli.json \
  proto2 build -o ./modao-proto

# 5. Export complete Modao AI workspace (Vite+React, Canvas HTML, DESIGN.md, Proto2, .sketch, HTML ZIP)
cli-anything-modao-ai --json -p ./demo-project.modao-cli.json \
  export workspace -o ./exported-workspace

# 6. Interactive REPL mode
cli-anything-modao-ai -p ./demo-project.modao-cli.json
```

---

## 🧪 Running Tests / 运行测试

```bash
cd agent-harness
python -m pytest -v
```

- `test_core.py`：核心单元与无头测试（会话锁、undo/redo、`--dry-run`、页面/组件 CRUD、模板完整性、颜色编码、`.sketch` ZIP 结构），在任何无桌面端环境下均可独立通过。
- `test_full_e2e.py`：完整端到端测试（自动调用本机已安装的墨刀AI官方 `validateDesignSystem.mjs`、`validate-plan.mjs` 与完整工作区导出及 CLI 子进程）。

---

## 📂 Project Structure / 仓库结构

```text
cli-anything-modao-ai/
├── agent-harness/
│   ├── setup.py                       # Python package definition (UTF-8)
│   ├── MODAO_AI.md                    # Architecture & backend bridge SOP
│   └── cli_anything/modao_ai/
│       ├── modao_ai_cli.py            # Click CLI & interactive REPL entrypoint
│       ├── core/                      # project, session, design_system, proto2, sketch_export, workspace_export
│       ├── utils/                     # modao_backend, repl_skin
│       ├── skills/SKILL.md            # Bundled agent skill spec
│       └── tests/                     # test_core.py, test_full_e2e.py, TEST.md
├── skills/cli-anything-modao-ai/
│   └── SKILL.md                       # Standalone Agent Skill definition
├── LICENSE                            # MIT License
└── README.md
```

---

## 💼 Pro Template Pack & 24h Prototyping Service / 行业模板包与 24h 极速原型外包

Need production-ready prototypes for client pitches, SaaS MVPs, or WeChat Mini-Programs?

- **Pro 10 套行业原型模板包（¥79）**：覆盖本地生活/到店获客、B2B SaaS 后台、AI 工具应用、跨境独立站、医疗预约、教育打卡、电商拼团、房产中介、餐饮点单、企业门户 10 大高频行业（含完整 `.modao-cli.json`、设计 Token 与多端导出配置）。
- **24h 极速交互原型外包服务（¥1,500–¥5,000）**：明码固定价，24 小时交付可点击高保真原型（同步交付墨刀 `.sketch` + 可部署 Vite/React 演示页 + 设计规范文档），支持需求快速迭代。

👉 **Get Pro Templates & Book 24h Prototyping / 获取 Pro 模板包与预约外包**：**[https://studio.maijing.top](https://studio.maijing.top)**

---

## 📄 License

MIT License — see [LICENSE](./LICENSE).
