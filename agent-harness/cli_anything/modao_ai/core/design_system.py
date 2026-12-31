"""Generate and validate Modao AI / Google Labs compliant DESIGN.md files."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from cli_anything.modao_ai.utils import modao_backend


def render_design_md(project: Dict[str, Any]) -> str:
    """Render a zero-error, zero-warning DESIGN.md for Modao AI's validateDesignSystem.mjs."""
    t = project["tokens"]
    brand = project.get("brand", {})
    name = brand.get("title") or project["name"]
    city = project.get("city", "贵州省贵阳市")

    return f"""---
version: alpha
name: {name} Design System
description: Editorial local customer acquisition mini-program design system tailored for {city}.
motion:
  fast:
    duration: 150ms
    delay: 0ms
    timingFunction: "cubic-bezier(0.2, 0.8, 0.2, 1)"
  standard:
    duration: 240ms
    delay: 0ms
    timingFunction: "cubic-bezier(0.22, 1, 0.36, 1)"
colors:
  primary: "{t['primary']}"
  primary-dark: "{t['primaryDark']}"
  primary-soft: "{t['primarySoft']}"
  secondary: "{t['gold']}"
  secondary-soft: "{t['goldSoft']}"
  tertiary: "{t['accent']}"
  tertiary-soft: "{t['accentSoft']}"
  neutral-canvas: "{t['background']}"
  neutral-surface: "{t['surface']}"
  neutral-ink: "{t['ink']}"
  neutral-muted: "{t['inkMuted']}"
  neutral-border: "{t['border']}"
typography:
  display:
    fontFamily: "PingFang SC, HarmonyOS Sans SC, Microsoft YaHei, sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.01em
  headline:
    fontFamily: "PingFang SC, HarmonyOS Sans SC, Microsoft YaHei, sans-serif"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: 0em
  title:
    fontFamily: "PingFang SC, HarmonyOS Sans SC, Microsoft YaHei, sans-serif"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0em
  body:
    fontFamily: "PingFang SC, HarmonyOS Sans SC, Microsoft YaHei, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0em
  caption:
    fontFamily: "PingFang SC, HarmonyOS Sans SC, Microsoft YaHei, sans-serif"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: 0.01em
spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
rounded:
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  full: 999px
components:
  hero-banner:
    backgroundColor: "{{colors.primary-dark}}"
    textColor: "{{colors.neutral-surface}}"
    typography: "{{typography.display}}"
    rounded: "{{rounded.lg}}"
    padding: "{{spacing.lg}}"
  button-primary:
    backgroundColor: "{{colors.tertiary}}"
    textColor: "{{colors.neutral-surface}}"
    typography: "{{typography.title}}"
    rounded: "{{rounded.full}}"
    height: 48px
  button-secondary:
    backgroundColor: "{{colors.primary-soft}}"
    textColor: "{{colors.primary}}"
    typography: "{{typography.title}}"
    rounded: "{{rounded.full}}"
    height: 44px
  card-offer:
    backgroundColor: "{{colors.neutral-surface}}"
    textColor: "{{colors.neutral-ink}}"
    typography: "{{typography.body}}"
    rounded: "{{rounded.lg}}"
    padding: "{{spacing.lg}}"
  card-flash:
    backgroundColor: "{{colors.tertiary-soft}}"
    textColor: "{{colors.tertiary}}"
    typography: "{{typography.headline}}"
    rounded: "{{rounded.lg}}"
    padding: "{{spacing.md}}"
  badge-commission:
    backgroundColor: "{{colors.secondary-soft}}"
    textColor: "{{colors.secondary}}"
    typography: "{{typography.caption}}"
    rounded: "{{rounded.sm}}"
    padding: "{{spacing.xs}}"
  page-canvas:
    backgroundColor: "{{colors.neutral-canvas}}"
    textColor: "{{colors.neutral-muted}}"
    typography: "{{typography.body}}"
    padding: "{{spacing.lg}}"
  divider-hairline:
    backgroundColor: "{{colors.neutral-border}}"
    height: 1px
---

## Overview

{name} serves local merchants and residents across {city} (Guanshanhu, Nanming, Yunyan, Huaxi, Baiyun, and Wudang districts). The visual identity balances Karst-emerald trust with warm Guizhou culinary vibrancy: crisp limestone surfaces keep dense local offers scannable on 390px WeChat Mini-Program viewports, while high-contrast cinnabar CTAs drive coupon claims, lead capture submissions, and WeCom referrals.

## Colors

The palette pairs Guiyang's deep forest emerald with warm red-sour-soup cinnabar accents on clean warm-paper surfaces to maximize mobile legibility and conversion clarity.

- **Primary ({t['primary']}):** Lincheng Deep Jade — anchors navigation headers, verified district badges, and B2B merchant metrics.
- **Secondary ({t['gold']}):** Jiaxiu Warm Amber — signals referral commissions, VIP perks, and verified merchant ratings.
- **Tertiary ({t['accent']}):** Miao Cinnabar Red — reserved strictly for high-intent lead capture buttons, flash-deal prices, and scarcity indicators.
- **Neutral ({t['background']} / {t['surface']} / {t['ink']}):** Warm karst paper canvas, pure white elevated cards, and deep ink-jade text exceeding WCAG AA contrast.

## Typography

Clear Chinese UI legibility on iOS and Android WeChat Mini-Program webviews using system PingFang SC / HarmonyOS Sans / Microsoft YaHei fallbacks with tabular numerals for prices, distances, and CRM conversion metrics.

## Layout

All screens are authored for a 390×844 WeChat Mini-Program viewport with 16px horizontal outer gutters, 12px card rhythm, and a sticky 76px bottom navigation dock accommodating safe-area insets.

## Elevation & Depth

Cards rely primarily on crisp 1px subtle borders (`neutral-border`) over the warm `neutral-canvas` background rather than heavy drop shadows. Only floating conversion bars and lead capture panels use soft diffused elevation.

## Shapes

Friendly yet structured corner radii distinguish nested hierarchy: pill-shaped primary CTAs and filter chips (`rounded.full`), 16px hero banners (`rounded.lg`), 14px merchant cards, and 8px status chips (`rounded.sm`).

## Motion & Micro-interaction

Transitions remain brisk and utilitarian (150ms–240ms cubic-bezier ease-out) to mimic native WeChat Mini-Program responsiveness across tab switches, Guiyang district filters, voucher redemption, and merchant CRM status cycling.

## Voice & Content Strategy

Copy is grounded in authentic Guiyang local geography and merchant economics: always pair offers with specific business districts (观山湖金融城, 南明青云市集, 花果园, 云岩喷水池, 花溪青岩) and concrete conversion numbers (distance, remaining quota, commission amount, verification code).

## Components

Core interactive primitives (`hero-banner`, `button-primary`, `button-secondary`, `card-offer`, `card-flash`, `badge-commission`, `page-canvas`, `divider-hairline`) map cleanly across Modao AI live Vite+React previews, Modao Proto2 widgets, and Sketch imports.

## Do's and Don'ts

### Do

- Show the exact Guiyang district and real walking/driving distance on every local offer card.
- Keep lead-capture forms concise (name, phone, district) with instant `GY851-XXXX` verification code feedback.
- Maintain WCAG AA contrast between white text and `primary` / `tertiary` surfaces.

### Don't

- Mix multiple competing accent reds or neon gradients on the same mobile viewport.
- Bury the merchant CRM lead funnel behind deep menus—keep a one-tap C-end / B-end view switch in the profile workspace.
"""


def write_and_validate_design_md(project: Dict[str, Any], dest_path: Path) -> Dict[str, Any]:
    """Write DESIGN.md (with single-brace Design Token references) and validate via Modao AI."""
    content = render_design_md(project).replace("{{", "{").replace("}}", "}")
    dest = Path(dest_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")
    validation = modao_backend.validate_design_system(dest)
    return {
        "path": str(dest.resolve()),
        "bytes": dest.stat().st_size,
        "validation": validation,
    }
