# Modao AI (墨刀AI) CLI-Anything Architecture & SOP

## Target Software Analysis

- **Application**: 墨刀AI (`@agent-client/desktop` v1.3.3, Shenzhen Pixso Technology Co., Ltd.)
- **Installed Location**: `<Modao Install Dir>\墨刀AI.exe` (auto-detected from `MODAO_AI_EXE`, `C:\Program Files\modao-ai\`, `D:\Program Files\modao-ai\`, or `%LOCALAPPDATA%\Programs\modao-ai\`)
- **User Data & Bundled Authoring Tools**: `%USERPROFILE%\.modao\` (overridable via `MODAO_AI_HOME`)

### Real Backend Engines & Official CLI Scripts

1. **Modao AI Design System Linter (`@google/design.md`)**
   - Validator: `%USERPROFILE%\.modao\agents\pi\skills\design-system-creator\scripts\validateDesignSystem.mjs`
   - Saver: `%USERPROFILE%\.modao\agents\pi\skills\design-system-creator\scripts\saveDesignSystem.mjs`
   - Validates YAML front-matter / interleaved token blocks, section ordering, WCAG contrast, and external `@` references.

2. **Modao Proto2 Schema & Plan Engine (`modao-proto`)**
   - Key Generator: `%USERPROFILE%\.modao\agents\pi\skills\modao-proto\scripts\create-key.mjs`
   - Plan Validator: `%USERPROFILE%\.modao\agents\pi\skills\modao-proto\scripts\validate-plan.mjs`
   - Schema Snapshot: `%USERPROFILE%\.modao\agents\pi\skills\modao-proto\references\hot-attr-schema.json`
   - Supports canonical `Proto2HotItem` maps (`rResBunch/rbPage`, `rResCanvas`, `wRect`, `wRichText`, `wButton`, `wSearchBar`, `wMTextInput`, `wIcon`, `wImage`, `interactions`).

3. **Modao AI Local Workspace & Live Preview Engine (`projectPreview`)**
   - Detects Vite + React / Vue projects (`package.json` with `dev` script) and marks `canPreview: true`.
   - Renders standalone HTML prototype screens directly on the infinite Canvas and enables live Visual Editor (`projectVisualEditor`).

4. **Modao Web Cloud Import (`.sketch` & HTML ZIP)**
   - `modao.cc` natively imports `.sketch` design packages and static HTML prototype archives.

## CLI Command Domains

- `env`: Detect installed `墨刀AI.exe`, Node runtime, official validators, and capabilities.
- `project`: Create, open, inspect, configure, and save stateful prototype projects (`.modao-cli.json`) with `--dry-run`, undo/redo, and locked JSON writes.
- `screen`: Add, list, update, reorder, and remove prototype screens (390×844 WeChat Mini-Program, 375×812 iOS, 1440×900 Web).
- `widget`: Add, inspect, and remove typed widgets (`card`, `button`, `text`, `search`, `input`, `tabbar`, `badge`) with page-to-page navigation links.
- `template`: Populate curated vertical templates (including `guiyang-lead` — 贵阳市本地获客小程序 5-screen prototype with LBS districts, lead capture CRM, flash deals, and referral fission).
- `design-system`: Generate `DESIGN.md` and validate it via Modao AI's real `validateDesignSystem.mjs`.
- `proto2`: Compile the project into a real Modao Proto2 update plan (`modao-proto-update-<ts>.json`) using `create-key.mjs` and validate it via `validate-plan.mjs`.
- `export`: Export a complete Modao AI workspace (`Vite + React` live preview project, standalone `screens/*.html` canvas boards, `DESIGN.md`, validated Proto2 JSON, standard `.sketch` archive for `modao.cc`, and portable HTML prototype ZIP).
- `launch`: Open the installed `墨刀AI.exe` or open the generated workspace folder in Explorer.
- `session`: Inspect session history, `undo`, `redo`, and `status`.
