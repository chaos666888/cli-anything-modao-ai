"""Export a Modao AI native workspace: Vite+React preview, Canvas HTML artboards, DESIGN.md, Proto2, Sketch & ZIP."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path
from typing import Any, Dict, List

from cli_anything.modao_ai.core import design_system, proto2, sketch_export


def _package_json(project: Dict[str, Any]) -> str:
    pkg = {
        "name": project.get("slug", "guiyang-lead-miniprogram"),
        "private": True,
        "version": "1.0.0",
        "type": "module",
        "scripts": {
            "dev": "vite",
            "build": "vite build",
            "preview": "vite preview",
        },
        "dependencies": {
            "react": "^18.3.1",
            "react-dom": "^18.3.1",
        },
        "devDependencies": {
            "@vitejs/plugin-react": "^4.3.4",
            "vite": "^6.0.0",
        },
    }
    return json.dumps(pkg, ensure_ascii=False, indent=2) + "\n"


def _vite_config() -> str:
    return """import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

const configDir = fs.realpathSync(path.dirname(fileURLToPath(import.meta.url)))

export default defineConfig({
  root: configDir,
  plugins: [react()],
  server: {
    host: '127.0.0.1',
    port: 5178,
  },
})
"""


def _index_html(project: Dict[str, Any]) -> str:
    title = project.get("name", "筑城优客 · 贵阳本地获客小程序")
    return f"""<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%230F5C4D'/%3E%3Ctext x='50%25' y='56%25' text-anchor='middle' dominant-baseline='middle' fill='%23FFFFFF' font-size='32' font-family='sans-serif' font-weight='700'%3E筑%3C/text%3E%3C/svg%3E" />
    <title>{title}</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
"""


def _main_jsx() -> str:
    return """import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './styles.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
)
"""


def _styles_css(project: Dict[str, Any]) -> str:
    t = project["tokens"]
    return f""":root {{
  --primary: {t['primary']};
  --primary-dark: {t['primaryDark']};
  --primary-soft: {t['primarySoft']};
  --accent: {t['accent']};
  --accent-soft: {t['accentSoft']};
  --gold: {t['gold']};
  --gold-soft: {t['goldSoft']};
  --bg: {t['background']};
  --surface: {t['surface']};
  --ink: {t['ink']};
  --ink-muted: {t['inkMuted']};
  --border: {t['border']};
}}

* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }}

body {{
  font-family: "PingFang SC", "HarmonyOS Sans SC", "Microsoft YaHei", -apple-system, BlinkMacSystemFont, sans-serif;
  background: #ECEFE9;
  color: var(--ink);
  line-height: 1.45;
  font-variant-numeric: tabular-nums;
}}

.demo-stage {{
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 28px;
  padding: 24px 16px;
}}

.demo-sidebar {{
  width: 340px;
  background: rgba(255, 255, 255, 0.92);
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 22px;
  box-shadow: 0 18px 48px rgba(15, 92, 77, 0.08);
}}

.demo-sidebar .tag {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: 999px;
  background: var(--primary-soft);
  color: var(--primary);
  font-size: 11px;
  font-weight: 600;
}}

.demo-sidebar h1 {{
  font-size: 20px;
  margin: 12px 0 6px;
  color: var(--ink);
}}

.demo-sidebar p {{
  font-size: 13px;
  color: var(--ink-muted);
  margin-bottom: 16px;
}}

.flow-nav {{
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 18px;
}}

.flow-btn {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  padding: 10px 12px;
  border-radius: 12px;
  border: 1px solid var(--border);
  background: #fff;
  color: var(--ink);
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  transition: all 160ms ease;
  text-align: left;
}}

.flow-btn:hover {{ border-color: var(--primary); }}
.flow-btn.active {{
  background: var(--primary);
  border-color: var(--primary);
  color: #fff;
}}

.flow-btn small {{
  opacity: 0.78;
  font-size: 11px;
}}

.kpi-mini-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-bottom: 14px;
}}

.kpi-mini {{
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 10px 12px;
}}

.kpi-mini strong {{
  display: block;
  font-size: 17px;
  color: var(--primary);
}}

.kpi-mini span {{
  font-size: 11px;
  color: var(--ink-muted);
}}

.demo-note {{
  font-size: 11.5px;
  color: var(--ink-muted);
  background: var(--gold-soft);
  border: 1px solid #F0DFC2;
  padding: 10px 12px;
  border-radius: 12px;
  line-height: 1.5;
}}

/* WeChat Mini-Program 390x844 Device Frame */
.phone-shell {{
  width: 390px;
  height: 844px;
  background: var(--bg);
  border-radius: 40px;
  box-shadow: 0 28px 70px rgba(9, 62, 52, 0.2), 0 0 0 8px #1B2421;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  position: relative;
  flex-shrink: 0;
}}

@media (max-width: 820px) {{
  .demo-stage {{ padding: 0; background: var(--bg); }}
  .demo-sidebar {{ display: none; }}
  .phone-shell {{
    width: 100vw;
    height: 100vh;
    border-radius: 0;
    box-shadow: none;
  }}
}}

/* Status + WeChat MiniProgram Capsule Header */
.wx-header {{
  background: var(--primary);
  color: #fff;
  padding: 10px 16px 12px;
  flex-shrink: 0;
}}

.wx-status {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 10px;
  opacity: 0.95;
}}

.wx-nav {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}}

.loc-pill {{
  display: inline-flex;
  align-items: center;
  gap: 5px;
  background: rgba(255, 255, 255, 0.16);
  border: 1px solid rgba(255, 255, 255, 0.25);
  color: #fff;
  padding: 5px 10px;
  border-radius: 999px;
  font-size: 12.5px;
  font-weight: 600;
  cursor: pointer;
}}

.wx-title {{
  font-size: 15px;
  font-weight: 700;
  letter-spacing: 0.02em;
}}

.wx-capsule {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(0, 0, 0, 0.22);
  border: 1px solid rgba(255, 255, 255, 0.28);
  border-radius: 999px;
  padding: 4px 10px;
  font-size: 12px;
  color: #fff;
}}

.wx-capsule-sep {{
  width: 1px;
  height: 12px;
  background: rgba(255, 255, 255, 0.35);
}}

/* Scrollable Page Body */
.page-scroll {{
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  padding: 12px 14px 92px;
  scrollbar-width: none;
}}
.page-scroll::-webkit-scrollbar {{ display: none; }}

.search-bar {{
  display: flex;
  align-items: center;
  gap: 8px;
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 8px 14px;
  margin-bottom: 12px;
}}

.search-bar input {{
  flex: 1;
  border: none;
  outline: none;
  font-size: 13px;
  color: var(--ink);
  background: transparent;
}}

.search-clear {{
  border: none;
  background: var(--bg);
  color: var(--ink-muted);
  border-radius: 999px;
  font-size: 11px;
  padding: 2px 7px;
  cursor: pointer;
}}

/* Hero Banner */
.hero-card {{
  position: relative;
  border-radius: 16px;
  overflow: hidden;
  min-height: 152px;
  background: linear-gradient(135deg, #093E34 0%, #0F5C4D 55%, #1D7563 100%);
  color: #fff;
  padding: 16px;
  margin-bottom: 12px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  cursor: pointer;
}}

.hero-bg-img {{
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  opacity: 0.42;
}}

.hero-overlay {{
  position: absolute;
  inset: 0;
  background: linear-gradient(95deg, rgba(9, 62, 52, 0.92) 0%, rgba(9, 62, 52, 0.52) 65%, rgba(9, 62, 52, 0.25) 100%);
}}

.hero-content {{ position: relative; z-index: 2; }}
.hero-badge {{
  display: inline-block;
  background: rgba(217, 70, 43, 0.95);
  color: #fff;
  font-size: 10.5px;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 6px;
  margin-bottom: 8px;
}}

.hero-content h2 {{ font-size: 18px; line-height: 1.3; margin-bottom: 4px; }}
.hero-content p {{ font-size: 12px; opacity: 0.9; margin-bottom: 10px; }}

.hero-meta {{
  position: relative;
  z-index: 2;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 11px;
  opacity: 0.92;
}}

.hero-cta {{
  background: #fff;
  color: var(--primary);
  font-weight: 700;
  padding: 5px 12px;
  border-radius: 999px;
  font-size: 11.5px;
}}

/* District Chips */
.chip-row {{
  display: flex;
  gap: 6px;
  overflow-x: auto;
  padding-bottom: 8px;
  margin-bottom: 8px;
  scrollbar-width: none;
}}
.chip-row::-webkit-scrollbar {{ display: none; }}

.chip {{
  flex-shrink: 0;
  padding: 6px 12px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: #fff;
  color: var(--ink-muted);
  font-size: 12px;
  font-weight: 500;
  cursor: pointer;
}}

.chip.active {{
  background: var(--primary);
  border-color: var(--primary);
  color: #fff;
  font-weight: 600;
}}

/* Category Grid */
.cat-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  margin-bottom: 12px;
}}

.cat-card {{
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 10px 8px;
  text-align: center;
  cursor: pointer;
  transition: border-color 150ms ease;
}}

.cat-card.active {{
  border-color: var(--primary);
  background: var(--primary-soft);
}}

.cat-card strong {{ display: block; font-size: 12.5px; color: var(--ink); }}
.cat-card span {{ font-size: 10.5px; color: var(--ink-muted); }}

/* Flash Deal Strip */
.flash-box {{
  background: linear-gradient(90deg, #FFF5F2 0%, #FFFFFF 100%);
  border: 1px solid #F7D3CA;
  border-radius: 14px;
  padding: 12px;
  margin-bottom: 12px;
}}

.flash-top {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}}

.flash-title {{
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13.5px;
  font-weight: 700;
  color: var(--accent);
}}

.countdown {{
  font-size: 11px;
  background: var(--accent);
  color: #fff;
  padding: 2px 7px;
  border-radius: 6px;
  font-weight: 700;
}}

/* Offer Cards */
.section-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin: 12px 0 8px;
}}

.section-head h3 {{ font-size: 15px; font-weight: 700; }}
.section-head span {{ font-size: 11.5px; color: var(--ink-muted); }}

.offer-card {{
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 14px;
  overflow: hidden;
  margin-bottom: 10px;
  cursor: pointer;
  transition: transform 150ms ease, border-color 150ms ease;
}}

.offer-card:hover {{ border-color: var(--primary); }}

.offer-row {{
  display: flex;
  gap: 11px;
  padding: 11px;
}}

.offer-thumb {{
  width: 96px;
  height: 96px;
  border-radius: 10px;
  background: linear-gradient(135deg, #0F5C4D, #237A67);
  overflow: hidden;
  flex-shrink: 0;
  position: relative;
}}

.offer-thumb img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}}

.offer-dist-tag {{
  position: absolute;
  bottom: 4px;
  left: 4px;
  background: rgba(24, 32, 30, 0.76);
  color: #fff;
  font-size: 10px;
  padding: 1px 5px;
  border-radius: 4px;
}}

.offer-body {{ flex: 1; min-width: 0; display: flex; flex-direction: column; justify-content: space-between; }}
.offer-title {{
  font-size: 13.5px;
  font-weight: 700;
  color: var(--ink);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  line-height: 1.35;
}}

.offer-meta {{
  font-size: 11px;
  color: var(--ink-muted);
  margin: 4px 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}

.tag-inline {{
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
  margin-bottom: 6px;
}}

.pill-green {{
  font-size: 10px;
  font-weight: 600;
  background: var(--primary-soft);
  color: var(--primary);
  padding: 2px 6px;
  border-radius: 5px;
}}

.pill-gold {{
  font-size: 10px;
  font-weight: 600;
  background: var(--gold-soft);
  color: var(--gold);
  padding: 2px 6px;
  border-radius: 5px;
}}

.offer-foot {{
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
}}

.price-block {{ display: flex; align-items: baseline; gap: 5px; }}
.price-now {{ font-size: 18px; font-weight: 800; color: var(--accent); }}
.price-old {{ font-size: 11px; color: #95A19D; text-decoration: line-through; }}

.btn-claim {{
  background: var(--accent);
  color: #fff;
  border: none;
  border-radius: 999px;
  padding: 6px 12px;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
}}

.progress-track {{
  height: 5px;
  background: #ECEFED;
  border-radius: 999px;
  overflow: hidden;
  margin-top: 6px;
}}

.progress-fill {{
  height: 100%;
  background: linear-gradient(90deg, var(--primary), #1D8A74);
  border-radius: 999px;
}}

/* Radar Map Card */
.radar-map-card {{
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 12px;
  margin-bottom: 12px;
}}

.radar-canvas {{
  position: relative;
  height: 196px;
  border-radius: 12px;
  background: radial-gradient(circle at 50% 45%, #E7F3F0 0%, #D5EAE4 65%, #C6E2DA 100%);
  overflow: hidden;
  border: 1px solid #C8E0D9;
}}

.radar-pin {{
  position: absolute;
  transform: translate(-50%, -50%);
  background: #fff;
  border: 1.5px solid var(--primary);
  color: var(--primary);
  border-radius: 999px;
  padding: 4px 9px;
  font-size: 11px;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(15, 92, 77, 0.14);
  white-space: nowrap;
  transition: transform 150ms ease;
}}

.radar-pin.active {{
  background: var(--accent);
  border-color: var(--accent);
  color: #fff;
  transform: translate(-50%, -50%) scale(1.08);
  z-index: 5;
}}

/* Detail & Form */
.detail-hero {{
  position: relative;
  height: 186px;
  border-radius: 16px;
  overflow: hidden;
  margin-bottom: 12px;
  background: var(--primary-dark);
}}

.detail-hero img {{ width: 100%; height: 100%; object-fit: cover; opacity: 0.78; }}
.detail-hero-cap {{
  position: absolute;
  inset: auto 0 0 0;
  padding: 14px;
  background: linear-gradient(transparent, rgba(9, 28, 24, 0.92));
  color: #fff;
}}

.card-box {{
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 14px;
  margin-bottom: 10px;
}}

.field-group {{ margin-bottom: 10px; }}
.field-group label {{
  display: block;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 4px;
  color: var(--ink);
}}

.field-input, .field-select {{
  width: 100%;
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 9px 11px;
  font-size: 13px;
  outline: none;
  background: #FAFBF9;
}}

.field-input:focus, .field-select:focus {{ border-color: var(--primary); background: #fff; }}

.phone-row {{ display: flex; gap: 8px; }}
.btn-wx-fill {{
  flex-shrink: 0;
  background: var(--primary-soft);
  color: var(--primary);
  border: 1px solid #C4E0D8;
  border-radius: 10px;
  padding: 0 10px;
  font-size: 11.5px;
  font-weight: 700;
  cursor: pointer;
}}

.btn-primary-full {{
  width: 100%;
  background: var(--accent);
  color: #fff;
  border: none;
  border-radius: 999px;
  padding: 12px 16px;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  margin-bottom: 8px;
}}

.btn-secondary-full {{
  width: 100%;
  background: var(--primary-soft);
  color: var(--primary);
  border: 1px solid #C5DFD8;
  border-radius: 999px;
  padding: 10px 16px;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
}}

/* Voucher / Poster Card */
.voucher-box {{
  background: linear-gradient(135deg, #093E34, #0F5C4D);
  color: #fff;
  border-radius: 16px;
  padding: 16px;
  margin-bottom: 12px;
}}

.voucher-code {{
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 20px;
  font-weight: 800;
  letter-spacing: 0.08em;
  background: rgba(255, 255, 255, 0.14);
  padding: 8px 12px;
  border-radius: 10px;
  text-align: center;
  margin: 10px 0;
}}

.poster-card {{
  border-radius: 16px;
  overflow: hidden;
  border: 2px solid var(--primary);
  background: #fff;
  margin-bottom: 12px;
}}

.poster-top {{
  background: linear-gradient(135deg, #093E34, #147461);
  color: #fff;
  padding: 16px;
}}

.poster-bottom {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 14px;
  gap: 10px;
}}

.qr-mock {{
  width: 66px;
  height: 66px;
  border: 1.5px solid var(--ink);
  border-radius: 8px;
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 2px;
  padding: 4px;
  background: #fff;
  flex-shrink: 0;
}}

.qr-dot {{ background: var(--ink); border-radius: 1px; }}
.qr-dot.empty {{ background: transparent; }}

/* Merchant CRM */
.seg-switch {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  background: #E5EBE8;
  border-radius: 12px;
  padding: 3px;
  margin-bottom: 12px;
}}

.seg-btn {{
  border: none;
  background: transparent;
  padding: 8px;
  border-radius: 9px;
  font-size: 12.5px;
  font-weight: 700;
  color: var(--ink-muted);
  cursor: pointer;
}}

.seg-btn.active {{
  background: #fff;
  color: var(--primary);
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06);
}}

.crm-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  margin-bottom: 12px;
}}

.crm-stat {{
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 10px 8px;
  text-align: center;
}}

.crm-stat strong {{ display: block; font-size: 17px; color: var(--primary); }}
.crm-stat span {{ font-size: 10.5px; color: var(--ink-muted); }}

.lead-item {{
  border-bottom: 1px solid var(--border);
  padding: 10px 0;
}}
.lead-item:last-child {{ border-bottom: none; padding-bottom: 0; }}

.lead-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 4px;
}}

.status-pill {{
  font-size: 10.5px;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 999px;
  border: none;
  cursor: pointer;
}}

.status-pill.pending {{ background: var(--accent-soft); color: var(--accent); }}
.status-pill.wecom {{ background: var(--primary-soft); color: var(--primary); }}
.status-pill.done {{ background: var(--gold-soft); color: var(--gold); }}

/* Bottom WeChat TabBar */
.wx-tabbar {{
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 76px;
  background: rgba(255, 255, 255, 0.96);
  backdrop-filter: blur(10px);
  border-top: 1px solid var(--border);
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  padding: 8px 6px 14px;
  z-index: 20;
}}

.tab-btn {{
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 3px;
  border: none;
  background: transparent;
  color: var(--ink-muted);
  font-size: 11px;
  font-weight: 500;
  cursor: pointer;
}}

.tab-btn.active {{ color: var(--primary); font-weight: 700; }}

.toast-bar {{
  position: absolute;
  top: 94px;
  left: 50%;
  transform: translateX(-50%);
  background: rgba(24, 32, 30, 0.92);
  color: #fff;
  font-size: 12px;
  font-weight: 600;
  padding: 8px 14px;
  border-radius: 999px;
  z-index: 50;
  white-space: nowrap;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.22);
}}
"""


def _app_jsx() -> str:
    return r"""import React, { useMemo, useState, useEffect } from 'react'
import { GUIYANG_DATA } from './data/guiyangData.js'

const RADAR_COORDS = {
  guanshanhu: { left: '26%', top: '31%', label: '观山湖·金融城' },
  baiyun: { left: '68%', top: '16%', label: '白云·梵华里' },
  yunyan: { left: '68%', top: '44%', label: '云岩·喷水池' },
  nanming: { left: '46%', top: '63%', label: '南明·花果园/青云' },
  huaxi: { left: '36%', top: '85%', label: '花溪·青岩/大学城' },
}

const QR_PATTERN = [
  1,1,1,0,1,
  1,0,1,1,0,
  1,1,1,0,1,
  0,1,0,1,1,
  1,0,1,1,1,
]

function Icon({ name, active }) {
  const stroke = active ? '#0F5C4D' : '#56635F'
  if (name === 'home') {
    return (
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke={stroke} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <path d="M3 10.5 12 3l9 7.5" /><path d="M5 10v10h14V10" />
      </svg>
    )
  }
  if (name === 'radar') {
    return (
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke={stroke} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <circle cx="12" cy="12" r="9" /><circle cx="12" cy="12" r="4" /><path d="M12 12 18.5 5.5" />
      </svg>
    )
  }
  if (name === 'fission') {
    return (
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke={stroke} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <path d="M20 12v8H4v-8" /><path d="M2 7h20v5H2z" /><path d="M12 22V7" />
      </svg>
    )
  }
  return (
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke={stroke} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <rect x="3" y="3" width="7" height="7" rx="1.5" /><rect x="14" y="3" width="7" height="7" rx="1.5" />
      <rect x="3" y="14" width="7" height="7" rx="1.5" /><rect x="14" y="14" width="7" height="7" rx="1.5" />
    </svg>
  )
}

export default function App() {
  const [page, setPage] = useState('home')
  const [district, setDistrict] = useState('all')
  const [category, setCategory] = useState('all')
  const [search, setSearch] = useState('')
  const [sortBy, setSortBy] = useState('distance')
  const [offers, setOffers] = useState(GUIYANG_DATA.offers)
  const [selectedOfferId, setSelectedOfferId] = useState(GUIYANG_DATA.offers[0].id)
  const [leads, setLeads] = useState(GUIYANG_DATA.initialLeads)
  const [myVouchers, setMyVouchers] = useState([])
  const [merchantMode, setMerchantMode] = useState('crm')
  const [toast, setToast] = useState('')
  const [secondsLeft, setSecondsLeft] = useState(5420)

  // Lead form state
  const [leadName, setLeadName] = useState('')
  const [leadPhone, setLeadPhone] = useState('')
  const [leadDistrict, setLeadDistrict] = useState('观山湖区')
  const [leadNote, setLeadNote] = useState('周末到店体验')
  const [lastVoucher, setLastVoucher] = useState(null)

  // Publish new merchant offer state
  const [showPublish, setShowPublish] = useState(false)
  const [pubTitle, setPubTitle] = useState('')
  const [pubMerchant, setPubMerchant] = useState('')
  const [pubPrice, setPubPrice] = useState('39')
  const [pubDistrict, setPubDistrict] = useState('guanshanhu')

  // Poster offer selector
  const [posterOfferId, setPosterOfferId] = useState(GUIYANG_DATA.offers[0].id)

  useEffect(() => {
    const timer = setInterval(() => setSecondsLeft((s) => (s > 0 ? s - 1 : 5420)), 1000)
    return () => clearInterval(timer)
  }, [])

  const showToast = (msg) => {
    setToast(msg)
    setTimeout(() => setToast(''), 2400)
  }

  const fmtTime = (sec) => {
    const h = String(Math.floor(sec / 3600)).padStart(2, '0')
    const m = String(Math.floor((sec % 3600) / 60)).padStart(2, '0')
    const s = String(sec % 60).padStart(2, '0')
    return `${h}:${m}:${s}`
  }

  const selectedOffer = useMemo(
    () => offers.find((o) => o.id === selectedOfferId) || offers[0],
    [offers, selectedOfferId]
  )

  const posterOffer = useMemo(
    () => offers.find((o) => o.id === posterOfferId) || offers[0],
    [offers, posterOfferId]
  )

  const filteredOffers = useMemo(() => {
    let list = offers.filter((o) => {
      if (district !== 'all' && o.district !== district) return false
      if (category !== 'all' && o.category !== category) return false
      if (search.trim()) {
        const q = search.trim().toLowerCase()
        const hay = `${o.title} ${o.merchant} ${o.districtLabel} ${o.leadType}`.toLowerCase()
        if (!hay.includes(q)) return false
      }
      return true
    })
    if (sortBy === 'commission') list = [...list].sort((a, b) => b.commission - a.commission)
    if (sortBy === 'claimed') list = [...list].sort((a, b) => b.claimed - a.claimed)
    if (sortBy === 'free') list = [...list].sort((a, b) => a.price - b.price)
    return list
  }, [offers, district, category, search, sortBy])

  const openOffer = (offer) => {
    setSelectedOfferId(offer.id)
    setLastVoucher(null)
    setPage('detail')
  }

  const handleLeadSubmit = (e) => {
    e.preventDefault()
    const cleanName = leadName.trim() || '贵阳微信用户'
    const cleanPhone = leadPhone.trim() || '18685109921'
    const code = `GY851-${Math.floor(1000 + Math.random() * 9000)}`
    const voucher = {
      code,
      offerTitle: selectedOffer.title,
      merchant: selectedOffer.merchant,
      districtLabel: selectedOffer.districtLabel,
      price: selectedOffer.price,
      phone: selectedOffer.phone,
      time: '刚刚',
    }
    setLastVoucher(voucher)
    setMyVouchers((prev) => [voucher, ...prev])
    setLeads((prev) => [
      {
        id: `LD-LIVE-${prev.length + 1}`,
        customer: cleanName,
        phone: `${cleanPhone.slice(0, 3)}****${cleanPhone.slice(-4)}`,
        district: leadDistrict,
        offer: selectedOffer.title.slice(0, 18),
        source: '小程序留资直报',
        status: '待回访',
        time: '刚刚',
        value: selectedOffer.price === 0 ? '0元高意向' : `¥${selectedOffer.price}`,
      },
      ...prev,
    ])
    setOffers((prev) =>
      prev.map((o) => (o.id === selectedOffer.id ? { ...o, claimed: Math.min(o.quota, o.claimed + 1) } : o))
    )
    showToast(`锁券成功！核销码 ${code} 已同步至商家线索池`)
  }

  const cycleLeadStatus = (id) => {
    const order = ['待回访', '已加企微', '已到店核销']
    setLeads((prev) =>
      prev.map((ld) => {
        if (ld.id !== id) return ld
        const next = order[(order.indexOf(ld.status) + 1) % order.length]
        return { ...ld, status: next }
      })
    )
    showToast('已更新线索跟进状态')
  }

  const handlePublishOffer = (e) => {
    e.preventDefault()
    if (!pubTitle.trim()) return
    const distMap = {
      guanshanhu: '观山湖区 · 金融城',
      nanming: '南明区 · 花果园',
      yunyan: '云岩区 · 喷水池',
      huaxi: '花溪区 · 青岩古镇',
    }
    const newOffer = {
      id: `offer-custom-${Date.now()}`,
      title: pubTitle.trim(),
      merchant: pubMerchant.trim() || '贵阳新入驻认证门店',
      district: pubDistrict,
      districtLabel: distMap[pubDistrict] || '贵阳市区',
      category: 'food',
      distance: '0.6km',
      price: Number(pubPrice) || 0,
      originalPrice: (Number(pubPrice) || 49) * 3,
      commission: 15,
      claimed: 1,
      quota: 100,
      conversionTag: '新发获客活动',
      leadType: '留资领券 + 企微沉淀',
      image: '/images/guiyang-hero.jpg',
      phone: '0851-8888-6601',
      highlights: ['贵阳本地商家 CLI 实时发布演示活动', '支持扫码领券留资与推荐官分销'],
      reviews: [],
    }
    setOffers((prev) => [newOffer, ...prev])
    setPubTitle('')
    setPubMerchant('')
    setShowPublish(false)
    showToast('新获客活动已发布并上线至贵阳首页！')
  }

  const currentDistrictName = GUIYANG_DATA.districts.find((d) => d.id === district)?.name || '全贵阳'

  return (
    <div className="demo-stage">
      {/* Desktop Presentation Sidebar (auto-hidden on 390px canvas / mobile) */}
      <aside className="demo-sidebar">
        <span className="tag">墨刀AI CLI-Anything 原型演示</span>
        <h1>筑城优客 · 贵阳本地获客小程序</h1>
        <p>
          基于 <strong>cli-anything-modao-ai</strong> 搭建的贵州省贵阳市本地获客小程序可交互 DEMO，覆盖观山湖、南明、云岩、花溪等六大城区商圈获客闭环。
        </p>

        <div className="kpi-mini-grid">
          <div className="kpi-mini">
            <strong>{offers.length} 套</strong>
            <span>贵阳引流爆品</span>
          </div>
          <div className="kpi-mini">
            <strong>{leads.length} 条</strong>
            <span>实时 CRM 线索</span>
          </div>
        </div>

        <div className="flow-nav">
          {[
            ['home', '1. 首页 · 贵阳精选获客', 'LBS选区 / 秒杀'],
            ['radar', '2. 商圈雷达 · 六区热力', '花果园 / 金融城'],
            ['detail', '3. 活动详情 · 留资锁客', '表单 / 核销码'],
            ['fission', '4. 筑城推荐官 · 裂变海报', '分享赚佣金'],
            ['merchant', '5. 商家获客台 · 线索CRM', 'B端/C端切换'],
          ].map(([id, title, sub]) => (
            <button
              key={id}
              className={`flow-btn ${page === id ? 'active' : ''}`}
              onClick={() => setPage(id)}
            >
              <span>{title}</span>
              <small>{sub}</small>
            </button>
          ))}
        </div>

        <div className="demo-note">
          <strong>实操联动演示：</strong>在右侧小程序「活动详情」提交留资表单后，会自动生成 <code>GY851-XXXX</code> 核销码并实时同步到「商家获客台」线索池；在商家台发布的新活动也会立刻上线到首页。
        </div>
      </aside>

      {/* 390x844 Authentic WeChat Mini-Program Frame */}
      <main className="phone-shell" aria-label="贵阳市本地获客小程序">
        {toast && <div className="toast-bar">{toast}</div>}

        <header className="wx-header">
          <div className="wx-status">
            <span>09:41</span>
            <span>5G · 贵阳</span>
          </div>
          <div className="wx-nav">
            {page === 'detail' ? (
              <button className="loc-pill" onClick={() => setPage('home')}>← 返回</button>
            ) : (
              <button
                className="loc-pill"
                onClick={() => {
                  const ids = GUIYANG_DATA.districts.map((d) => d.id)
                  const next = ids[(ids.indexOf(district) + 1) % ids.length]
                  setDistrict(next)
                  showToast(`已切换商圈：${GUIYANG_DATA.districts.find((d) => d.id === next).name}`)
                }}
              >
                📍 {currentDistrictName} ▾
              </button>
            )}
            <span className="wx-title">
              {page === 'home' && '筑城优客'}
              {page === 'radar' && '贵阳商圈雷达'}
              {page === 'detail' && '福利详情 · 留资'}
              {page === 'fission' && '筑城推荐官'}
              {page === 'merchant' && (merchantMode === 'crm' ? '商家获客驾驶舱' : '我的卡券与预约')}
            </span>
            <div className="wx-capsule" aria-hidden="true">
              <span>•••</span>
              <span className="wx-capsule-sep" />
              <span>◎</span>
            </div>
          </div>
        </header>

        <section className="page-scroll">
          {/* SCREEN 1: HOME */}
          {page === 'home' && (
            <>
              <div className="search-bar">
                <span>🔍</span>
                <input
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                  placeholder="搜酸汤鱼 / 青云市集 / 0元量房 / 头疗"
                />
                {search && (
                  <button className="search-clear" onClick={() => setSearch('')}>清空</button>
                )}
              </div>

              <div className="hero-card" onClick={() => openOffer(offers[0])}>
                <img
                  className="hero-bg-img"
                  src="/images/guiyang-hero.jpg"
                  alt="贵阳甲秀楼夜景"
                  onError={(e) => { e.currentTarget.style.display = 'none' }}
                />
                <div className="hero-overlay" />
                <div className="hero-content">
                  <span className="hero-badge">爽爽贵阳 · 同城百店获客季</span>
                  <h2>贵阳六区精选福利 · 领券到店立省</h2>
                  <p>覆盖观山湖金融城 · 南明青云市集 · 花果园 · 云岩喷水池</p>
                </div>
                <div className="hero-meta">
                  <span>🔥 今日已核销 1,248 单</span>
                  <span className="hero-cta">去抢 ¥68 酸汤鱼 →</span>
                </div>
              </div>

              <div className="chip-row">
                {GUIYANG_DATA.districts.map((d) => (
                  <button
                    key={d.id}
                    className={`chip ${district === d.id ? 'active' : ''}`}
                    onClick={() => setDistrict(d.id)}
                  >
                    {d.name}
                  </button>
                ))}
              </div>

              <div className="cat-grid">
                {GUIYANG_DATA.categories.map((c) => (
                  <div
                    key={c.id}
                    className={`cat-card ${category === c.id ? 'active' : ''}`}
                    onClick={() => setCategory(category === c.id ? 'all' : c.id)}
                  >
                    <strong>{c.name}</strong>
                    <span>{c.badge}</span>
                  </div>
                ))}
              </div>

              <div className="flash-box">
                <div className="flash-top">
                  <span className="flash-title">⚡ 贵阳同城限时秒杀</span>
                  <span className="countdown">距结束 {fmtTime(secondsLeft)}</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 10 }}>
                  <div>
                    <div style={{ fontSize: 13, fontWeight: 700 }}>{offers[0].title}</div>
                    <div style={{ fontSize: 11, color: '#56635F', marginTop: 2 }}>
                      {offers[0].districtLabel} · 已抢 {offers[0].claimed}/{offers[0].quota}
                    </div>
                  </div>
                  <button className="btn-claim" onClick={() => openOffer(offers[0])}>¥{offers[0].price} 抢</button>
                </div>
                <div className="progress-track">
                  <div className="progress-fill" style={{ width: `${Math.round((offers[0].claimed / offers[0].quota) * 100)}%` }} />
                </div>
              </div>

              <div className="section-head">
                <h3>高转化本地获客精选</h3>
                <span>共 {filteredOffers.length} 家认证商家</span>
              </div>

              {filteredOffers.map((offer) => (
                <article key={offer.id} className="offer-card" onClick={() => openOffer(offer)}>
                  <div className="offer-row">
                    <div className="offer-thumb">
                      <img
                        src={offer.image}
                        alt={offer.title}
                        onError={(e) => { e.currentTarget.style.display = 'none' }}
                      />
                      <span className="offer-dist-tag">{offer.distance}</span>
                    </div>
                    <div className="offer-body">
                      <div>
                        <div className="offer-title">{offer.title}</div>
                        <div className="offer-meta">{offer.districtLabel} · {offer.merchant}</div>
                        <div className="tag-inline">
                          <span className="pill-green">{offer.conversionTag}</span>
                          <span className="pill-gold">推单赚 ¥{offer.commission}</span>
                        </div>
                      </div>
                      <div className="offer-foot">
                        <div className="price-block">
                          <span className="price-now">{offer.price === 0 ? '0元预约' : `¥${offer.price}`}</span>
                          <span className="price-old">¥{offer.originalPrice}</span>
                        </div>
                        <button className="btn-claim" onClick={(e) => { e.stopPropagation(); openOffer(offer) }}>
                          {offer.price === 0 ? '免费领方案' : '领券留资'}
                        </button>
                      </div>
                    </div>
                  </div>
                </article>
              ))}
            </>
          )}

          {/* SCREEN 2: RADAR */}
          {page === 'radar' && (
            <>
              <div className="radar-map-card">
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                  <strong style={{ fontSize: 14 }}>贵阳六大城区获客热力图</strong>
                  <span className="pill-green">LBS 实时定位</span>
                </div>
                <div className="radar-canvas">
                  <svg viewBox="0 0 340 196" width="100%" height="100%" style={{ position: 'absolute', inset: 0, opacity: 0.4 }}>
                    <path d="M20 130 Q120 95 190 115 T330 85" fill="none" stroke="#0F5C4D" strokeWidth="3" strokeDasharray="5 4" />
                    <circle cx="165" cy="96" r="38" fill="none" stroke="#0F5C4D" strokeWidth="1" />
                    <circle cx="165" cy="96" r="78" fill="none" stroke="#0F5C4D" strokeWidth="1" />
                  </svg>
                  {Object.entries(RADAR_COORDS).map(([id, pos]) => {
                    const info = GUIYANG_DATA.districts.find((d) => d.id === id)
                    return (
                      <button
                        key={id}
                        className={`radar-pin ${district === id ? 'active' : ''}`}
                        style={{ left: pos.left, top: pos.top }}
                        onClick={() => setDistrict(district === id ? 'all' : id)}
                      >
                        {pos.label} · {info?.activeLeads}
                      </button>
                    )
                  })}
                </div>
                <div style={{ fontSize: 11.5, color: '#56635F', marginTop: 8 }}>
                  点击地图商圈标签即可筛选当地商家与实时获客线索（当前：{currentDistrictName}）。
                </div>
              </div>

              <div className="chip-row">
                {[
                  ['distance', '距离最近'],
                  ['claimed', '人气核销最高'],
                  ['commission', '推荐佣金最高'],
                  ['free', '0元/1元低门槛'],
                ].map(([id, label]) => (
                  <button
                    key={id}
                    className={`chip ${sortBy === id ? 'active' : ''}`}
                    onClick={() => setSortBy(id)}
                  >
                    {label}
                  </button>
                ))}
              </div>

              {filteredOffers.map((offer) => (
                <article key={offer.id} className="offer-card" onClick={() => openOffer(offer)}>
                  <div className="offer-row">
                    <div className="offer-body">
                      <div className="offer-title">{offer.title}</div>
                      <div className="offer-meta">{offer.districtLabel} · 距您 {offer.distance} · {offer.leadType}</div>
                      <div className="offer-foot" style={{ marginTop: 6 }}>
                        <div className="tag-inline" style={{ marginBottom: 0 }}>
                          <span className="pill-green">已领 {offer.claimed}</span>
                          <span className="pill-gold">佣金 ¥{offer.commission}</span>
                        </div>
                        <button className="btn-claim">{offer.price === 0 ? '0元预约' : `¥${offer.price} 锁客`}</button>
                      </div>
                    </div>
                  </div>
                </article>
              ))}

              <button className="btn-secondary-full" onClick={() => { setMerchantMode('crm'); setPage('merchant'); setShowPublish(true) }}>
                我是贵阳实体老板 · 立即入驻发布获客活动
              </button>
            </>
          )}

          {/* SCREEN 3: DETAIL & LEAD CAPTURE */}
          {page === 'detail' && (
            <>
              <div className="detail-hero">
                <img
                  src={selectedOffer.image}
                  alt={selectedOffer.title}
                  onError={(e) => { e.currentTarget.style.display = 'none' }}
                />
                <div className="detail-hero-cap">
                  <span className="hero-badge">{selectedOffer.districtLabel} · {selectedOffer.distance}</span>
                  <h2 style={{ fontSize: 16, lineHeight: 1.3 }}>{selectedOffer.title}</h2>
                </div>
              </div>

              <div className="card-box">
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: 8 }}>
                  <div className="price-block">
                    <span className="price-now" style={{ fontSize: 24 }}>
                      {selectedOffer.price === 0 ? '0元免费领' : `¥${selectedOffer.price}`}
                    </span>
                    <span className="price-old">门市价 ¥{selectedOffer.originalPrice}</span>
                  </div>
                  <span className="pill-green">已领 {selectedOffer.claimed}/{selectedOffer.quota}</span>
                </div>
                <div style={{ fontSize: 12.5, fontWeight: 600, marginBottom: 6 }}>{selectedOffer.merchant}</div>
                <ul style={{ paddingLeft: 16, fontSize: 12, color: '#56635F', display: 'grid', gap: 4 }}>
                  {selectedOffer.highlights.map((h, i) => <li key={i}>{h}</li>)}
                </ul>
              </div>

              {lastVoucher ? (
                <div className="voucher-box">
                  <div style={{ fontSize: 12, opacity: 0.9 }}>✅ 留资锁券成功 · 贵阳专属到店核销凭证</div>
                  <div className="voucher-code">{lastVoucher.code}</div>
                  <div style={{ fontSize: 12, opacity: 0.92, marginBottom: 10 }}>
                    门店：{lastVoucher.merchant}<br />
                    顾问电话：{lastVoucher.phone}（已推送至商家获客台）
                  </div>
                  <div style={{ display: 'flex', gap: 8 }}>
                    <button
                      className="btn-primary-full"
                      style={{ marginBottom: 0, background: '#fff', color: '#0F5C4D' }}
                      onClick={() => showToast(`已复制门店企微顾问号：GY_Advisor_${lastVoucher.code.slice(-4)}`)}
                    >
                      一键加企微领加赠
                    </button>
                    <button
                      className="btn-primary-full"
                      style={{ marginBottom: 0, background: '#D9462B' }}
                      onClick={() => { setMerchantMode('crm'); setPage('merchant') }}
                    >
                      去商家台看线索
                    </button>
                  </div>
                </div>
              ) : (
                <form className="card-box" onSubmit={handleLeadSubmit}>
                  <div style={{ fontSize: 14, fontWeight: 700, marginBottom: 10 }}>
                    快速留资预约（30秒锁券 + 企微专属服务）
                  </div>
                  <div className="field-group">
                    <label>您的称呼</label>
                    <input
                      className="field-input"
                      placeholder="例如：林女士 / 张先生"
                      value={leadName}
                      onChange={(e) => setLeadName(e.target.value)}
                    />
                  </div>
                  <div className="field-group">
                    <label>联系手机号</label>
                    <div className="phone-row">
                      <input
                        className="field-input"
                        placeholder="请输入手机号"
                        value={leadPhone}
                        onChange={(e) => setLeadPhone(e.target.value)}
                      />
                      <button
                        type="button"
                        className="btn-wx-fill"
                        onClick={() => { setLeadPhone('18685106688'); showToast('已模拟微信一键授权填充手机号') }}
                      >
                        微信一键填
                      </button>
                    </div>
                  </div>
                  <div className="field-group">
                    <label>所在贵阳城区</label>
                    <select className="field-select" value={leadDistrict} onChange={(e) => setLeadDistrict(e.target.value)}>
                      <option value="观山湖区·金融城">观山湖区（金融城/世纪城）</option>
                      <option value="南明区·青云市集/花果园">南明区（花果园/青云市集/甲秀楼）</option>
                      <option value="云岩区·喷水池/未来方舟">云岩区（喷水池/大十字/未来方舟）</option>
                      <option value="花溪区·青岩/大学城">花溪区（溪北/大学城/青岩）</option>
                      <option value="白云区/乌当区">白云区 / 乌当区</option>
                    </select>
                  </div>
                  <div className="field-group">
                    <label>到店/咨询偏好</label>
                    <input
                      className="field-input"
                      value={leadNote}
                      onChange={(e) => setLeadNote(e.target.value)}
                    />
                  </div>
                  <button type="submit" className="btn-primary-full">
                    立即锁券留资 · 生成贵阳核销码
                  </button>
                  <button
                    type="button"
                    className="btn-secondary-full"
                    onClick={() => { setPosterOfferId(selectedOffer.id); setPage('fission') }}
                  >
                    分享给贵阳好友赚 ¥{selectedOffer.commission} 推荐佣金
                  </button>
                </form>
              )}

              {selectedOffer.reviews.length > 0 && (
                <div className="card-box">
                  <div style={{ fontSize: 13.5, fontWeight: 700, marginBottom: 8 }}>贵阳本地用户真实反馈</div>
                  {selectedOffer.reviews.map((r, idx) => (
                    <div key={idx} style={{ padding: '6px 0', borderTop: idx ? '1px solid #E2E8E5' : 'none' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, fontWeight: 600 }}>
                        <span>{r.user}</span>
                        <span style={{ color: '#B7791F' }}>★ {r.score}</span>
                      </div>
                      <p style={{ fontSize: 12, color: '#56635F', marginTop: 3 }}>{r.text}</p>
                    </div>
                  ))}
                </div>
              )}
            </>
          )}

          {/* SCREEN 4: FISSION & POSTER */}
          {page === 'fission' && (
            <>
              <div className="voucher-box">
                <div style={{ fontSize: 12, opacity: 0.9 }}>筑城推荐官 · 贵阳同城裂变分销中心</div>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end', marginTop: 10 }}>
                  <div>
                    <div style={{ fontSize: 28, fontWeight: 800 }}>¥486.00</div>
                    <div style={{ fontSize: 11.5, opacity: 0.85 }}>可随时提现至微信零钱 · 本月邀约 34 位贵阳好友</div>
                  </div>
                  <button
                    className="btn-claim"
                    style={{ background: '#fff', color: '#0F5C4D' }}
                    onClick={() => showToast('已发起 ¥486.00 微信零钱提现申请（演示）')}
                  >
                    去提现
                  </button>
                </div>
              </div>

              <div className="chip-row">
                {offers.slice(0, 4).map((o) => (
                  <button
                    key={o.id}
                    className={`chip ${posterOffer.id === o.id ? 'active' : ''}`}
                    onClick={() => setPosterOfferId(o.id)}
                  >
                    推单赚¥{o.commission} · {o.merchant.slice(0, 6)}
                  </button>
                ))}
              </div>

              <div className="poster-card">
                <div className="poster-top">
                  <span className="hero-badge" style={{ background: '#B7791F' }}>爽爽贵阳 · 好友专属福利海报</span>
                  <h3 style={{ fontSize: 16, marginTop: 4 }}>{posterOffer.title}</h3>
                  <p style={{ fontSize: 12, opacity: 0.9, marginTop: 4 }}>
                    {posterOffer.districtLabel} · 限时仅 {posterOffer.price === 0 ? '0元预约' : `¥${posterOffer.price}`}（原价 ¥{posterOffer.originalPrice}）
                  </p>
                </div>
                <div className="poster-bottom">
                  <div>
                    <div style={{ fontSize: 12.5, fontWeight: 700, color: '#0F5C4D' }}>长按识别贵阳小程序码领券</div>
                    <div style={{ fontSize: 11, color: '#56635F', marginTop: 2 }}>
                      好友留资/核销后，您立得 <strong style={{ color: '#D9462B' }}>¥{posterOffer.commission}</strong> 佣金
                    </div>
                  </div>
                  <div className="qr-mock" aria-label="小程序二维码示意">
                    {QR_PATTERN.map((bit, i) => <span key={i} className={`qr-dot ${bit ? '' : 'empty'}`} />)}
                  </div>
                </div>
              </div>

              <button
                className="btn-primary-full"
                onClick={() => showToast(`已保存「${posterOffer.merchant}」贵阳裂变海报至相册（演示）`)}
              >
                一键保存高清推广海报（发朋友圈/贵阳本地群）
              </button>
              <button
                className="btn-secondary-full"
                onClick={() => showToast('已复制口令：【爽爽贵阳福利】青云市集/观山湖限时补贴，戳小程序立领！')}
              >
                复制微信群高转化推广文案
              </button>
            </>
          )}

          {/* SCREEN 5: MERCHANT CRM / MY VOUCHERS */}
          {page === 'merchant' && (
            <>
              <div className="seg-switch">
                <button
                  className={`seg-btn ${merchantMode === 'crm' ? 'active' : ''}`}
                  onClick={() => setMerchantMode('crm')}
                >
                  B端 · 商家获客看板
                </button>
                <button
                  className={`seg-btn ${merchantMode === 'user' ? 'active' : ''}`}
                  onClick={() => setMerchantMode('user')}
                >
                  C端 · 我的核销券 ({myVouchers.length})
                </button>
              </div>

              {merchantMode === 'crm' ? (
                <>
                  <div className="crm-grid">
                    <div className="crm-stat">
                      <strong>{38 + leads.length}</strong>
                      <span>今日贵阳线索</span>
                    </div>
                    <div className="crm-stat">
                      <strong>76.4%</strong>
                      <span>企微添加率</span>
                    </div>
                    <div className="crm-stat">
                      <strong>8.4x</strong>
                      <span>获客投产 ROI</span>
                    </div>
                  </div>

                  <div className="card-box">
                    <div style={{ fontSize: 13.5, fontWeight: 700, marginBottom: 8 }}>贵阳同城获客转化漏斗</div>
                    {[
                      ['同城 LBS 曝光', '18,420', 100],
                      ['领券/表单留资', String(424 + leads.length), 64],
                      ['沉淀门店企微', '316', 46],
                      ['到店核销成交', '192', 31],
                    ].map(([label, val, pct]) => (
                      <div key={label} style={{ marginBottom: 8 }}>
                        <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12 }}>
                          <span>{label}</span>
                          <strong>{val}</strong>
                        </div>
                        <div className="progress-track">
                          <div className="progress-fill" style={{ width: `${pct}%` }} />
                        </div>
                      </div>
                    ))}
                  </div>

                  <div className="card-box">
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                      <strong style={{ fontSize: 13.5 }}>实时线索池（点击状态可切换跟进）</strong>
                      <button
                        className="btn-wx-fill"
                        style={{ padding: '4px 9px' }}
                        onClick={() => setShowPublish(!showPublish)}
                      >
                        {showPublish ? '收起发布' : '+ 发新活动'}
                      </button>
                    </div>

                    {showPublish && (
                      <form onSubmit={handlePublishOffer} style={{ background: '#F5F6F4', padding: 10, borderRadius: 10, marginBottom: 10 }}>
                        <div className="field-group">
                          <label>新获客活动标题</label>
                          <input
                            className="field-input"
                            placeholder="如：观山湖普拉提3次体验卡"
                            value={pubTitle}
                            onChange={(e) => setPubTitle(e.target.value)}
                          />
                        </div>
                        <div className="field-group">
                          <label>门店名称</label>
                          <input
                            className="field-input"
                            placeholder="如：林城悦动馆（世纪城店）"
                            value={pubMerchant}
                            onChange={(e) => setPubMerchant(e.target.value)}
                          />
                        </div>
                        <div className="phone-row" style={{ marginBottom: 8 }}>
                          <input
                            className="field-input"
                            placeholder="引流价(元)"
                            value={pubPrice}
                            onChange={(e) => setPubPrice(e.target.value)}
                          />
                          <select className="field-select" value={pubDistrict} onChange={(e) => setPubDistrict(e.target.value)}>
                            <option value="guanshanhu">观山湖区</option>
                            <option value="nanming">南明区</option>
                            <option value="yunyan">云岩区</option>
                            <option value="huaxi">花溪区</option>
                          </select>
                        </div>
                        <button type="submit" className="btn-primary-full" style={{ marginBottom: 0, padding: '8px 12px' }}>
                          确认上架到贵阳同城首页
                        </button>
                      </form>
                    )}

                    {leads.map((ld) => {
                      const cls = ld.status === '待回访' ? 'pending' : ld.status === '已加企微' ? 'wecom' : 'done'
                      return (
                        <div key={ld.id} className="lead-item">
                          <div className="lead-head">
                            <span style={{ fontSize: 13, fontWeight: 700 }}>{ld.customer} · {ld.phone}</span>
                            <button className={`status-pill ${cls}`} onClick={() => cycleLeadStatus(ld.id)}>
                              {ld.status}
                            </button>
                          </div>
                          <div style={{ fontSize: 11.5, color: '#56635F' }}>
                            {ld.district} · {ld.offer} · <strong style={{ color: '#0F5C4D' }}>{ld.value}</strong>
                          </div>
                          <div style={{ fontSize: 10.5, color: '#8A9691', marginTop: 2 }}>
                            来源：{ld.source} · {ld.time}
                          </div>
                        </div>
                      )
                    })}
                  </div>
                </>
              ) : (
                <div className="card-box">
                  <div style={{ fontSize: 14, fontWeight: 700, marginBottom: 8 }}>我的贵阳到店核销券</div>
                  {myVouchers.length === 0 ? (
                    <div style={{ fontSize: 12.5, color: '#56635F', padding: '14px 0' }}>
                      您暂未领取核销券，去首页挑选贵阳酸汤鱼/头疗/量房福利提交留资即可立刻生成核销码！
                      <button
                        className="btn-primary-full"
                        style={{ marginTop: 12 }}
                        onClick={() => setPage('home')}
                      >
                        去首页领贵阳专属福利
                      </button>
                    </div>
                  ) : (
                    myVouchers.map((v, i) => (
                      <div key={i} className="voucher-box" style={{ marginBottom: 10 }}>
                        <div style={{ fontSize: 13, fontWeight: 700 }}>{v.offerTitle}</div>
                        <div className="voucher-code">{v.code}</div>
                        <div style={{ fontSize: 11.5, opacity: 0.9 }}>
                          {v.merchant} · {v.districtLabel} · 领取于 {v.time}
                        </div>
                      </div>
                    ))
                  )}
                </div>
              )}
            </>
          )}
        </section>

        {/* Bottom TabBar */}
        <nav className="wx-tabbar" aria-label="底部导航">
          {[
            ['home', '首页'],
            ['radar', '商圈雷达'],
            ['fission', '赚佣裂变'],
            ['merchant', '商家台'],
          ].map(([id, label]) => (
            <button
              key={id}
              className={`tab-btn ${page === id ? 'active' : ''}`}
              onClick={() => { setToast(''); setPage(id) }}
            >
              <Icon name={id} active={page === id} />
              <span>{label}</span>
            </button>
          ))}
        </nav>
      </main>
    </div>
  )
}
"""


def _render_standalone_screen_html(project: Dict[str, Any], screen: Dict[str, Any], all_screens: List[Dict[str, Any]]) -> str:
    """Render an individual self-contained 390x844 HTML canvas artboard for Modao AI Canvas."""
    t = project["tokens"]
    sw = int(screen.get("width", 390))
    sh = int(screen.get("height", 844))
    idx_map = {s["id"]: f"{i + 1:02d}-{s['id']}.html" for i, s in enumerate(all_screens)}

    blocks = []
    for w in screen.get("widgets", []):
        st = w.get("style", {})
        bg = st.get("bg", "#FFFFFF")
        color = st.get("color", t["ink"])
        radius = int(st.get("radius", 12))
        font_size = int(st.get("fontSize", 13))
        border = f"1px solid {t['border']}" if w["type"] in ("card", "input", "search", "tabbar") else "none"
        link_href = idx_map.get(w.get("linkTo")) if w.get("linkTo") else None
        tag_open = f'<a href="{link_href}" class="widget" ' if link_href else '<div class="widget" '
        tag_close = "</a>" if link_href else "</div>"
        align = "center" if w["type"] in ("button", "tabbar", "badge") else "flex-start"
        weight = "700" if w["type"] in ("button", "banner", "text") else "500"
        blocks.append(
            f'{tag_open}style="left:{w["x"]}px;top:{w["y"]}px;width:{w["w"]}px;height:{w["h"]}px;'
            f'background:{bg};color:{color};border-radius:{radius}px;border:{border};'
            f'font-size:{font_size}px;font-weight:{weight};justify-content:{align};">'
            f'<span>{w["label"]}</span>{tag_close}'
        )

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{screen['title']} - {project['name']}</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: "PingFang SC", "HarmonyOS Sans SC", "Microsoft YaHei", sans-serif;
      background: #E9ECE8;
      display: flex;
      justify-content: center;
      padding: 20px;
    }}
    .artboard {{
      position: relative;
      width: {sw}px;
      height: {sh}px;
      background: {screen.get('background', t['background'])};
      border-radius: 28px;
      overflow: hidden;
      box-shadow: 0 20px 50px rgba(9, 62, 52, 0.16);
      border: 1px solid {t['border']};
    }}
    .widget {{
      position: absolute;
      display: flex;
      align-items: center;
      padding: 10px 14px;
      text-decoration: none;
      line-height: 1.4;
      transition: opacity 150ms ease;
    }}
    a.widget:hover {{ opacity: 0.9; outline: 2px solid {t['primary']}; }}
  </style>
</head>
<body>
  <div class="artboard" data-screen-id="{screen['id']}">
    {''.join(blocks)}
  </div>
</body>
</html>
"""


def _render_storyboard_html(project: Dict[str, Any]) -> str:
    """Render all screens side-by-side in one overview HTML board for Modao AI Canvas."""
    cards = []
    for i, s in enumerate(project.get("screens", [])):
        fname = f"{i + 1:02d}-{s['id']}.html"
        cards.append(
            f"""<div class="board-col">
              <div class="board-head">
                <strong>{i + 1}. {s['title']}</strong>
                <span>{s.get('subtitle', '')}</span>
              </div>
              <iframe src="{fname}" title="{s['title']}" width="430" height="888"></iframe>
            </div>"""
        )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <title>{project['name']} - 全流程 5 屏原型故事板</title>
  <style>
    body {{
      margin: 0;
      padding: 28px;
      font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
      background: #ECEFE9;
      color: #18201E;
    }}
    h1 {{ font-size: 22px; margin-bottom: 6px; }}
    p {{ font-size: 13px; color: #56635F; margin-bottom: 22px; }}
    .strip {{ display: flex; gap: 24px; overflow-x: auto; padding-bottom: 20px; }}
    .board-col {{ flex-shrink: 0; }}
    .board-head {{ margin-bottom: 10px; }}
    .board-head strong {{ display: block; font-size: 14px; color: #0F5C4D; }}
    .board-head span {{ font-size: 11.5px; color: #56635F; }}
    iframe {{ border: none; border-radius: 20px; background: transparent; }}
  </style>
</head>
<body>
  <h1>{project['name']} — 墨刀AI 故事板总览（{len(project.get('screens', []))} 屏）</h1>
  <p>{project.get('description', '')}</p>
  <div class="strip">{''.join(cards)}</div>
</body>
</html>
"""


def export_modao_workspace(project: Dict[str, Any], target_dir: Path) -> Dict[str, Any]:
    """Export complete Modao AI workspace: Vite+React, HTML screens, DESIGN.md, Proto2, Sketch & ZIP."""
    root = Path(target_dir).resolve()
    root.mkdir(parents=True, exist_ok=True)

    # 1. Vite + React Live Preview App (auto-detected by Modao AI projectPreview)
    (root / "package.json").write_text(_package_json(project), encoding="utf-8")
    (root / "vite.config.js").write_text(_vite_config(), encoding="utf-8")
    (root / "index.html").write_text(_index_html(project), encoding="utf-8")

    src_dir = root / "src"
    data_dir = src_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (src_dir / "main.jsx").write_text(_main_jsx(), encoding="utf-8")
    (src_dir / "styles.css").write_text(_styles_css(project), encoding="utf-8")
    (src_dir / "App.jsx").write_text(_app_jsx(), encoding="utf-8")

    domain_js = (
        "export const GUIYANG_DATA = "
        + json.dumps(project.get("domainData", {}), ensure_ascii=False, indent=2)
        + ";\n"
    )
    (data_dir / "guiyangData.js").write_text(domain_js, encoding="utf-8")

    # 2. Standalone HTML Canvas Artboards (for Modao AI Canvas drag/pin)
    screens_dir = root / "screens"
    screens_dir.mkdir(parents=True, exist_ok=True)
    screen_files: List[str] = []
    screens = project.get("screens", [])
    for i, screen in enumerate(screens):
        fname = f"{i + 1:02d}-{screen['id']}.html"
        fpath = screens_dir / fname
        fpath.write_text(_render_standalone_screen_html(project, screen, screens), encoding="utf-8")
        screen_files.append(str(fpath))

    storyboard_path = screens_dir / "storyboard-all.html"
    storyboard_path.write_text(_render_storyboard_html(project), encoding="utf-8")
    screen_files.append(str(storyboard_path))

    # 3. Official Modao AI DESIGN.md (validated via validateDesignSystem.mjs)
    ds_result = design_system.write_and_validate_design_md(project, root / "DESIGN.md")

    # 4. Official Modao Proto2 update plan (validated via validate-plan.mjs)
    proto2_result = proto2.export_and_validate_proto2(project, root / "modao-proto")

    # 5. Standard .sketch export (importable into modao.cc Web)
    exports_dir = root / "exports"
    exports_dir.mkdir(parents=True, exist_ok=True)
    slug = project.get("slug", "modao-prototype")
    sketch_result = sketch_export.export_sketch(project, exports_dir / f"{slug}.sketch")

    # 6. Portable HTML prototype ZIP (screens + DESIGN.md)
    zip_path = exports_dir / f"{slug}-html-proto.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(root / "DESIGN.md", arcname="DESIGN.md")
        for sf in screen_files:
            sf_p = Path(sf)
            zf.write(sf_p, arcname=f"screens/{sf_p.name}")

    # Save canonical project JSON inside workspace too
    (root / "modao-project.json").write_text(json.dumps(project, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return {
        "workspace": str(root),
        "vite_react": {
            "package_json": str(root / "package.json"),
            "app_jsx": str(src_dir / "App.jsx"),
            "can_preview_in_modao_ai": True,
        },
        "canvas_screens": screen_files,
        "design_system": ds_result,
        "proto2": proto2_result,
        "sketch": sketch_result,
        "html_zip": {
            "path": str(zip_path),
            "bytes": zip_path.stat().st_size,
        },
    }
