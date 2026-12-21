---
name: Developer Portfolio — "Teal Field"
description: Engineering and product portfolio. Calm neutral pages with one teal accent, broken up by bold full-bleed teal fields and oversized monogram letterforms (after Rahmat Hub). Soft, rounded shapes; no 3D, no glows.
colors:
  light:
    bg: "#f7f8fa"
    bg-alt: "#f0f2f5"
    surface: "#ffffff"
    surface-2: "#f2f4f7"
    line: "#e4e7ec"
    line-strong: "#cfd4dc"
    fg: "#0f1115"
    muted: "#4b5565"
    faint: "#6b7484"
    accent: "#0a7f79"          # teal text/icons on light bg (AA on white)
    accent-solid: "#0d9488"    # fills, buttons, the brand field
    accent-solid-hover: "#0b7f75"
    on-accent: "#ffffff"
    accent-soft: "rgba(13,148,136,0.10)"
  dark:
    bg: "#0f1115"
    bg-alt: "#12151a"
    surface: "#161920"
    surface-2: "#1d222b"
    line: "#262c38"
    line-strong: "#353d4c"
    fg: "#f3f5f8"
    muted: "#9aa3b2"
    faint: "#667085"
    accent: "#4fd6cc"
    accent-solid: "#39c5bb"
    accent-solid-hover: "#6ff7ec"
    on-accent: "#04100f"
    accent-soft: "rgba(57,197,187,0.12)"
typography:
  display:
    fontFamily: "Manrope, Inter, system-ui, sans-serif"
    weight: 700 (800 for giant letterforms)
    lineHeight: "0.95–1.0"
    letterSpacing: "-0.03em to -0.045em (giant letters: -0.09em)"
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    size: "16–20px (17px in long copy, 18px in case bullets)"
    lineHeight: 1.5
  mono:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    size: "12–13px"
    weight: 500–600
radius:
  inner-control: "8–10px"    # icon tiles, lang switch
  card: "24px"               # .card, case articles (rounded-3xl)
  feature: "28px"            # hero portrait, contact card
  image-in-feature: "22px"   # photo inside the 28px frame (frame padding 6px)
  pill: "999px"              # every button, chip, tag, switcher
layout:
  maxWidth: "1120px content (calc(70rem + 2.5rem/3rem) incl. padding)"
  pagePadding: "20px mobile, 24px ≥640px"
  sectionPadding: "32px mobile, 48px ≥640px (block)"
  gridGap: "20px"
motion:
  easing: "ease / cubic-bezier(0.16,1,0.3,1) for entrances"
  durations: "0.2s hover, 0.3s nav, 0.7s hero entrance, 40s marquee loop"
---

# Design System: Portfolio — "Teal Field"

## 1. Idea

**North Star: "Shipped Work Over Noise", with one loud gesture.**

The page is quiet: light grey background, white cards, hairline borders, readable copy, one teal accent. Against that calm, two moments are deliberately loud:

1. **The brand field.** A full-bleed band of solid teal (`--accent-solid`), the way Rahmat Hub puts its login on a full red screen.
2. **Giant letterforms.** The "IG" monogram set at poster size behind the hero and on the teal field, cropped by the edges, a few percent off the background, like Rahmat's huge "rah" behind its form.

On top of that, shapes are soft: every button is a pill and cards have 24–28px corners. Everything else stays restrained. **Contrast comes from color fields and type scale, not from effects.**

Reference: Rahmat Hub (hub.rhmt.uz), a full brand-color screen, oversized cropped letters, a single white rounded card on top.

---

## 2. Color

### Tokens
CSS variables live in `src/style.css` (`:root` = light, `:root[data-theme="dark"]` = dark) and are exposed to Tailwind via `@theme inline` as `bg-bg`, `bg-alt`, `bg-surface`, `bg-surface-2`, `border-line`, `border-line-strong`, `text-fg`, `text-muted`, `text-faint`, `text-accent`, `bg-accent-solid`, `bg-accent-hover`, `text-on-accent`, `bg-accent-soft`.

### Rules
- **One accent, teal.** `--accent` for teal *text and icons*, `--accent-solid` for *fills*. Never a second hue. (The old pink, "Miku Pulse", is retired.)
- **Neutrals carry ~90%** of the UI: page, cards, hairlines, body copy.
- **Teal is used for:** primary CTA fill, the second half of every section headline, active nav underline, live/availability dots, focus rings, list bullets, the key metric, and the brand field.
- **Text on teal** always uses `--on-accent` (white in light, near-black `#04100f` in dark, because the dark-theme teal is bright).
- **Soft teal** (`--accent-soft`) only for badges/pills behind teal text and for `::selection`.
- **No** gradients, glows, neon, or colored shadows.

### Theme
- Default theme = the visitor's system setting (`prefers-color-scheme`), until they toggle; the choice is stored in `localStorage.user_theme`.
- The theme is applied in an inline script in `index.html` before first paint (no flash).
- Switching adds `html.theme-switching` for two frames to kill transitions, so everything changes in one step.

---

## 3. The expressive layer

### 3.1 Brand field — `.brand-field`
```css
.brand-field { position: relative; isolation: isolate; overflow: hidden;
               background: var(--accent-solid); color: var(--on-accent); }
```
- **Allowed in exactly two places:**
  1. **Marquee band** (`MarqueeStrip.vue`): teal band, rotated `-1.5deg`, `scale-x-[1.03]` so its ends bleed off-screen; wrapper `overflow-x-clip py-6`. Items in Manrope bold 16–18px, separated by 6px dots in `on-accent/60`. 40s linear loop, pauses on hover.
  2. **Contact block** (`ContactSection.vue`): the whole footer is the field (`pt-20 sm:pt-28`, `pb-8`).
- **On the field, content sits in a card:** `bg-surface text-fg rounded-[28px]`, `px-5 py-12 sm:px-12 sm:py-16`, centered, `max-w-4xl`. No border, no shadow; the color contrast does the work. In dark theme the card is the dark surface on bright teal.
- Footer meta (copyright, "built with") sits directly on the field in `on-accent`, secondary parts at `opacity-80`.
- For a ghost button placed directly on teal (outside the card) use `.btn-on-brand` (pill, `on-accent` 35% border, 10% fill on hover).
- **Don't** add a third brand field. Two loud moments per page is the budget.

### 3.2 Giant letterforms — `.giant-letters`
```css
.giant-letters { position: absolute; z-index: -1; pointer-events: none; user-select: none;
  font-family: var(--font-display); font-weight: 800; line-height: .78;
  letter-spacing: -.09em; white-space: nowrap;
  color: color-mix(in srgb, var(--fg) 4.5%, transparent); }
.brand-field .giant-letters { color: color-mix(in srgb, #fff 11%, transparent); }
:root[data-theme="dark"] .brand-field .giant-letters { color: color-mix(in srgb, #000 10%, transparent); }
```
- Content: the **"IG" monogram only.** Never real copy; always `aria-hidden="true"`.
- The parent must be `relative isolate` (the hero section, the brand field) so `z-index:-1` stays inside it.
- **Placement and size:**
  - Hero: bottom-right, `-right-[4vw] bottom-[2vh]`, `text-[clamp(18rem,44vw,40rem)]`.
  - Contact: bottom-left, `-left-[3vw] -bottom-[6vw]`, `text-[clamp(20rem,52vw,48rem)]`.
- Letters are **cropped by the edges** on purpose. They must never cause horizontal scroll: the containers clip (`overflow-x-clip` on the app root, `overflow: hidden` on the field).
- Contrast stays at 4–11%: you notice the shape, never read it as text.

---

## 4. Typography

| Role | Font | Size | Weight / tracking / leading |
|---|---|---|---|
| Hero name | Manrope | `clamp(2.75rem, 8.5vw, 6.25rem)` | 700, `-0.03em`, `0.95` |
| Section headline | Manrope | `clamp(2.5rem, 6.2vw, 5rem)` | 700, `-0.04em`, `0.98` |
| Contact headline (in card) | Manrope | `clamp(2.25rem, 5.6vw, 4.5rem)` | 700, `-0.04em`, `0.98` |
| Case company (desktop) | Manrope | `clamp(2.75rem, 4.6vw, 4.25rem)` | 700, `-0.045em`, `0.95` |
| Card title | Manrope | 20–28px | 700, `-0.02em` |
| Big metric | Manrope | 30–36px | 700, `-0.03em`, `.num` |
| Lead paragraph | Inter | 18px → 20px (`sm`) | 400, `1.5`, `text-muted` |
| Body | Inter | 16–17px | 400, `1.5–1.55` |
| Meta / labels | JetBrains Mono | 12–13px | 500–600, UPPERCASE, `0.04em`, `text-faint` |

- **Headline pattern:** first part in `text-fg`, the second part in `text-accent` ("Опыт работы и **банковские системы.**"). Every section headline follows it.
- Display = **Manrope** because it has full basic Cyrillic. (Plus Jakarta Sans was dropped: only cyrillic-ext on Google Fonts.) **Never use a font without Cyrillic**: the site ships in RU / EN / UZ.
- All numbers, dates, counters and metrics use `.num` (`tabular-nums`).
- Monospace only for metadata: tags, stack badges, dates, stat labels, the clock.
- **Hero stats:** keep the big value short ("2+", "−70%", "C1") and move words into the mono label ("ГОДА В ФИНТЕХЕ", "СВОБОДНЫЙ АНГЛИЙСКИЙ"). Long values wrap or clip on mobile.

---

## 5. Shape

- **Pills everywhere you click:** `.btn-primary` and `.btn-ghost` set `border-radius: 999px` in unlayered CSS, so it overrides any `rounded-*` utility left in templates. Chips, tags, switchers and badges are `rounded-full` too.
- **Cards:** `.card` = 24px, 1px `--line` border, `--surface` background, no shadow in dark, a 1px hairline shadow in light. Case articles use `rounded-3xl` (24px).
- **Feature frames:** hero portrait and contact card are 28px. The portrait is a frame with 6px padding (`p-1.5`) and the photo inside at 22px, so the corners stay concentric.
- **Small controls:** icon tiles 10px, the language switch 8px (`rounded-lg` and `rounded-md` inside).
- **Hover:** borders strengthen (`--line` → `--line-strong`, ghost → `--fg`). Cards do **not** lift or scale. Buttons press `translateY(1px)` on `:active`.

---

## 6. Components

**Buttons** (`src/style.css`, unlayered so the pill radius beats any `rounded-*` utility)
- `.btn-primary`: teal fill, `on-accent` text, pill, a faint inner top highlight (`inset 0 1px 0 rgba(255,255,255,.16)`). Hover = `--accent-solid-hover`. Press = `translateY(1px) scale(.985)`.
- `.btn-ghost`: `--surface` fill, 1px `--line-strong` border, teal icon. **Hover turns it teal:** border `--accent-solid`, fill `--accent-soft`. Same press as primary. Trailing `ArrowUpRight` in `text-faint` nudges up-right on hover; download icons nudge down.
- Sizes: hero/contact `px-6–7 py-4` 16px semibold; header CTA `h-10 px-5` 14px; mobile drawer CTAs full width `h-13` 16px; small ghost (contacts row) `px-4 py-2.5`.

**Header controls** (`@layer components`, so `hidden` / `sm:grid` utilities still win). Every header control is **40px tall** and lines up on one baseline.
- `.icon-btn`: 40px circle, `--surface` fill, `--line` border, `text-muted` icon (16px). Hover = teal icon, teal border, `--accent-soft` fill. Press = `scale(.92)`. Used for theme, sound, menu and close.
- Icon swap (sun/moon, sound on/off): `<Transition name="icon-swap" mode="out-in">`, the icon rotates ±90° and scales from .6 while fading.
- **Language switch** (`LangSwitch.vue`, `.seg`): a pill track (`--surface-2`, `--line` border, 4px padding) with equal 40px cells in JetBrains Mono 12px/600. A **teal thumb slides** under the active language (`.seg-thumb`, `translateX(idx × 100%)`, 0.35s `cubic-bezier(.16,1,.3,1)`); the active label turns `on-accent`. Size `lg` (mobile drawer) = 48px tall, 64px cells, 14px.

**Navbar**: fixed, transparent at top. After scroll it becomes `bg-surface/90 backdrop-blur-xl border-line rounded-2xl`. Logo = 36px teal tile with "IG". Active link = 2px teal underline that scales in from the left. Right side, in order: language switch, theme, sound, resume CTA (≥1280px), menu (<1024px).

**Badges**: `rounded-full bg-accent-soft text-accent px-3.5 py-1 font-semibold` (e.g. "Флагманский проект").

**Tags / stack**: `rounded-full border-line bg-surface px-3 py-1 font-mono text-[13px]`.

**Segmented switch** (screens per case): container `rounded-full bg-surface ring-1 ring-line p-1`; active item `bg-fg text-bg`.

**Bullets**: 6px teal dot + `text-lg text-fg/85`.

**Live clock pill**: `rounded-full border-line bg-surface-2`, mono time in `text-fg`, "UTC+5" in teal.

---

## 7. Layout & pacing

- Content column 1120px (`.section-wrap`, `.container-x`), padding 20px → 24px.
- Page order: **Hero → teal marquee band → Work → Stack → About → Education → Contact field.** The page opens calm, gets one teal "beat" right after the hero, stays calm through the content, and ends on the big teal field. Keep that rhythm.
- **Hero:** 12-column grid, copy in 7, portrait in 5; `min-h-[92vh]` (mobile) / `min-h-screen`. Order: name → role · sub-role → pitch → CTAs (resume, Telegram) → 3 stats on a top hairline. The portrait has a location chip overlapping its bottom edge.
- **Work:** on desktop the section pins and each scroll step swaps one case (story left, metrics + screenshots + stack right, 320–380px). On mobile cases stack under a sticky pill strip with a progress underline.

---

## 8. Motion

- **Hero entrance:** staggered fade + 16–20px rise, 700ms, delays 100–500ms.
- **Marquee:** 40s linear infinite, pauses on hover.
- **Wheel scrolling** is smoothed (lerp 0.085, `utils/smoothScroll.ts`). Touch, keys and the scrollbar stay native.
- **Case swap:** a directional slide (`case-next` / `case-prev`) and a progress bar on the active chip.
- **Controls:** the language thumb slides (0.35s), theme/sound icons rotate-swap (0.25s), buttons press down 1px.
- **`prefers-reduced-motion`:** no marquee, no fades, no smooth scroll, no thumb slide or icon swap.
- Motion supports reading, it is never the show.

---

## 9. Accessibility & content

- Contrast: `--accent` (#0a7f79) passes AA on white; on teal fields text is `--on-accent`.
- `:focus-visible` = 2px teal outline, 3px offset.
- `<html lang>` follows the chosen language (ru / en / uz).
- Decorative layers (`.giant-letters`, the marquee) are `aria-hidden`.
- Copy is in three languages in `src/i18n/index.ts`. Every new string needs RU, EN and UZ.
- Backend stack is presented as **Python / FastAPI first** (Django second, Node.js as secondary).

---

## 10. Do / Don't

### Do
- Lead every case with what was built, the stack, and a measurable result.
- Use the two-tone headline (fg + teal) for every section.
- Put loud moments only in the brand field and the giant letters.
- Keep CTAs as pills, with one primary per group.
- Design mobile and desktop on purpose; check both themes.

### Don't
- Don't add 3D scenes, floating widgets, glassmorphism or glows. Tried and rejected: the style is color fields and type.
- Don't add a second accent color or gradients.
- Don't put drop shadows on cards; use surface contrast and borders.
- Don't add more than two brand fields per page.
- Don't put readable text in giant letterforms.
- Don't use generic filler, buzzwords or fake testimonials.
- Don't add skill bars or percentage meters.
- Don't use a font without Cyrillic.

---

## 11. Where it lives

| What | File |
|---|---|
| Tokens, `.card`, buttons, `.brand-field`, `.giant-letters`, `.btn-on-brand` | `src/style.css` |
| Theme logic | `src/utils/theme.ts` + inline script in `index.html` |
| Header, icon buttons, mobile drawer | `src/components/Navbar.vue` |
| Language switch (sliding thumb) | `src/components/LangSwitch.vue` |
| Hero (monogram, stats, portrait) | `src/components/HeroSection.vue` |
| Teal band | `src/components/MarqueeStrip.vue` |
| Contact field + card | `src/components/ContactSection.vue` |
| Cases | `src/components/WorkExperienceSection.vue` |
| Copy (RU/EN/UZ) | `src/i18n/index.ts` |
| PDF resume generator | `scripts/build_resume.py` → `public/Ismail_Gayratov_Resume.pdf` |
