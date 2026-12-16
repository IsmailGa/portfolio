---
name: Developer Portfolio
description: Engineering and product portfolio; crisp editorial layout, restrained surfaces, and one high-signal teal accent for live status and primary actions.
colors:
  dark:
    bg: "#0f1115"
    surface: "#161920"
    surface-alt: "#1d222b"
    border: "#262c38"
    ink: "#f3f5f8"
    ink-muted: "#9aa3b2"
    ink-subtle: "#667085"
    accent: "#4fd6cc"
    accent-solid: "#39c5bb"
    accent-ink: "#04100f"
  light:
    bg: "#f7f8fa"
    surface: "#ffffff"
    surface-alt: "#f2f4f7"
    border: "#e4e7ec"
    ink: "#0f1115"
    ink-muted: "#4b5565"
    ink-subtle: "#6b7484"
    accent: "#0a7f79"
    accent-solid: "#0d9488"
    accent-ink: "#ffffff"
typography:
  display:
    fontFamily: "Manrope, Inter, system-ui, sans-serif"
    fontSize: "clamp(40px, 6vw, 80px)"
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: "-0.04em"
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "16–20px"
    fontWeight: 400
    lineHeight: 1.5
  mono:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: "13px"
    fontWeight: 500
radius:
  card: "16px"
  button: "10px"
  pill: "999px"
layout:
  maxWidth: "1120px"
  sectionGap: "96px (64px mobile)"
  gridGap: "20px"
---

# Design System: Portfolio

## Overview
**Creative North Star: "Shipped Work Over Noise"**

A focused portfolio for real engineering and product work. Case studies sit in clean, structured surfaces with clear hierarchy. The project teal is the only accent: active states, live availability, primary actions, and the measured result in each case.

## Color & Accent Rules
- One accent: the project teal (`--accent` for text and icons, `--accent-solid` for fills). It is used for active states, key CTAs, the second line of section headlines, and focus rings.
- Neutrals carry 90%+ of the interface: background, cards, hairlines, readable copy.
- No gradients, glows, or a second accent (the old pink is retired).
- Icon tiles are neutral (surface-alt + border); teal only appears on hover or when active.

## Typography & Metrics
- Display: Manrope 700, tight tracking. Plus Jakarta Sans was the original pick, but its Google Fonts build has no basic Cyrillic (only cyrillic-ext), so RU/UZ headings would fall back to another font. Manrope is the closest geometric grotesk with full Cyrillic.
- Body: Inter, 16–20px.
- All numbers, metrics, dates and counters use `.num` (`font-variant-numeric: tabular-nums`).
- Monospace (JetBrains Mono) only for tags, stack badges, dates, and metadata labels.

## Layout & Pacing
- A 1120px content column (`.section-wrap`, `.container-x`), with 96px between sections (64px on mobile).
- Cards: 16px radius, 1px border, no drop shadow. Hover strengthens the border; it does not lift.
- Buttons: 10px radius. Choice chips and the company switcher: full pills.
- The work section pins on desktop and swaps one case per scroll step; on mobile, cases stack under a sticky pill strip.

## Do's and Don'ts

### Do:
- Lead every case with what was built, the stack, and the measurable result.
- Keep navigation minimal and predictable.
- Design mobile and desktop intentionally.

### Don't:
- Don't use generic filler copy, vague buzzwords, or fake testimonials.
- Don't put heavy drop shadows on cards; rely on surface contrast and borders.
- Don't clutter the hero with skill bars or percentage meters.
- Don't use a font without Cyrillic.
