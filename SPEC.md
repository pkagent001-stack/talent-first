# Talent First — Design Specification

**Version:** 1.0 | **Date:** May 10, 2026
**Classification:** Internal — Design & Engineering Teams
**Reference:** Brand Guidelines v1.0, Production Website (index.html)

---

## Table of Contents

1. [Overview](#1-overview)
2. [Color System](#2-color-system)
3. [Typography](#3-typography)
4. [Spacing & Layout](#4-spacing--layout)
5. [Components](#5-components)
6. [Sections & Page Structure](#6-sections--page-structure)
7. [Animation & Motion](#7-animation--motion)
8. [Responsive Breakpoints](#8-responsive-breakpoints)
9. [Accessibility](#9-accessibility)
10. [Iconography](#10-iconography)

---

## 1. Overview

### 1.1 Purpose

This document specifies the visual design language, component patterns, and implementation details for the Talent First marketing website. It serves as the authoritative reference for:

- **Design decisions** — color values, type scales, spacing tokens, component specs
- **Implementation guidance** — CSS patterns, HTML structure expectations, responsive behavior
- **Brand consistency** — ensuring all pages maintain the premium dark navy + gold aesthetic

### 1.2 Source of Truth

This spec is derived from two authoritative sources:

1. **Brand Guidelines** (`talent-first-brand-guidelines.md`) — Brand team directives on voice, color, typography
2. **Production Website** (`/talent-first/index.html`) — Live implementation which takes precedence for any conflicts

### 1.3 Visual Identity Summary

| Attribute | Value |
|-----------|-------|
| **Brand Name** | Talent First |
| **Tagline** | On-Demand Executive Caliber. Without the Fixed Overhead. |
| **Primary Palette** | Dark Navy + Gold |
| **Primary Typeface** | Inter |
| **Aesthetic** | Premium, authoritative, professional |
| **Mood** | Confident, selective, transparent |

---

## 2. Color System

### 2.1 Primary Palette

| Name | Hex | Usage | CSS Variable |
|------|-----|-------|--------------|
| **Navy (Primary)** | `#0A1628` | Header, hero backgrounds, dark section backgrounds, footer | `--navy` |
| **Navy Light** | `#1E3A5F` | Secondary navy variants, gradients | `--navy-light` |
| **Navy Mid** | `#142440` | Hero gradient endpoint, subtle overlays | `--navy-mid` |
| **Gold (Accent)** | `#C9A227` | Primary CTAs, trust indicators, highlights, talent accents | `--gold` |
| **Gold Light** | `#D4B547` | Hover states for gold elements | `--gold-light` |
| **Gold Pale** | `#F5ECD7` | Badge backgrounds, subtle gold highlights | `--gold-pale` |

### 2.2 Neutral Palette

| Name | Hex | Usage | CSS Variable |
|------|-----|-------|--------------|
| **White** | `#FFFFFF` | Primary background, card backgrounds, text on dark | `--white` |
| **Gray 100** | `#F7F8FA` | Alternate section backgrounds | `--gray-100` |
| **Gray 200** | `#E8ECF0` | Card borders, dividers | `--gray-200` |
| **Gray 300** | `#C5CBD3` | Muted text on light, secondary borders | `--gray-300` |
| **Gray 500** | `#7A8494` | Helper text, meta info, secondary text | `--gray-500` |
| **Gray 700** | `#4A5164` | Body text on light backgrounds | `--gray-700` |

### 2.3 Semantic Colors

| Name | Hex | Usage | CSS Variable |
|------|-----|-------|--------------|
| **Text Dark** | `#0A1628` | Headlines, primary text on light | `--text-dark` |
| **Text Body** | `#3D4556` | Body copy | `--text-body` |
| **Text Muted** | `#6B7280` | Captions, tertiary text | `--text-muted` |
| **Success** | `#16a34a` | Positive states, checkmarks | (inline SVG) |
| **Error/Alert** | `#dc3232` | Error states, negative indicators | (inline SVG) |

### 2.4 Color Usage Rules

```
HERO / DARK SECTIONS:
  - Background: --navy, --navy-mid (gradients)
  - Text: --white, --gray-300, --gray-500
  - Accent: --gold (highlights, trust values)
  - Decorative: radial gradients with rgba(201,162,39,0.08-0.15)

LIGHT SECTIONS:
  - Background: --white, --gray-100
  - Text: --text-dark (headlines), --text-body (body), --text-muted (helpers)
  - Borders: --gray-200
  - Accent: --gold (buttons, links, checkmarks)

CARDS (LIGHT):
  - Background: --white
  - Border: 1px solid --gray-200
  - Shadow on hover: rgba(10,22,40,0.1)
  - Featured card border: --gold (with shadow glow)

DARK CARDS (CASE STUDIES, FT-VISUAL):
  - Background: --navy
  - Text: --white, --gray-300, --gray-400
  - Decorative: radial gold gradients
```

---

## 3. Typography

### 3.1 Typeface

**Primary Font:** Inter (Google Fonts)
**Fallback Stack:** `-apple-system, BlinkMacSystemFont, sans-serif`

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
```

### 3.2 Type Scale

| Element | Weight | Size | Line Height | Letter Spacing |
|---------|--------|------|-------------|----------------|
| **H1 (Hero)** | 800 | clamp(36px, 5vw, 56px) | 1.1 | -0.03em |
| **H2 (Section)** | 700 | clamp(28px, 4vw, 40px) | 1.2 | -0.02em |
| **H3 (Subsection)** | 700 | 22px | 1.3 | 0 |
| **H4 (Card Head)** | 700 | 17px | 1.4 | 0 |
| **Body Large** | 400 | 18px | 1.7 | 0 |
| **Body** | 400 | 15px | 1.6 | 0 |
| **Body Small** | 400 | 14px | 1.5 | 0 |
| **Caption/Label** | 500-600 | 11-13px | 1.4 | 0.05-0.1em |

### 3.3 Type Style Rules

- **Hero headline**: Bold (800), tight tracking (-0.03em), white with gold accent span
- **Section titles**: Bold (700), -0.02em tracking, `--text-dark`
- **Section labels**: 12px, 600 weight, `--gold`, uppercase, 0.1em tracking
- **Body text**: 400 weight, 1.6 line-height for readability
- **CTAs**: 600 weight, slight tracking (0.01em)
- **No italics** for emphasis — use weight or color
- **Line length**: 65-75 characters max for body copy

---

## 4. Spacing & Layout

### 4.1 Spacing Scale

| Token | Value | Usage |
|-------|-------|-------|
| `space-1` | 4px | Icon padding, tight gaps |
| `space-2` | 8px | Form field gaps |
| `space-3` | 12px | Card internal padding adjustments |
| `space-4` | 16px | Standard element spacing |
| `space-5` | 20px | Section sub-element spacing |
| `space-6` | 24px | Card padding, section gaps (mobile) |
| `space-8` | 32px | Section padding (mobile) |
| `space-10` | 40px | Card padding (desktop) |
| `space-12` | 48px | Large section gaps |
| `space-16` | 64px | Section padding (desktop) |
| `space-20` | 80px | Hero section padding |
| `space-24` | 96px | Major section dividers |

### 4.2 Layout Max Widths

| Container | Max Width | Usage |
|-----------|-----------|-------|
| **Content** | 1200px | Footer, talent grid, page wrapper |
| **Narrow** | 1100px | Most section content |
| **Hero/Narrow** | 880px | Hero inner, trust bar, FAQ |
| **Text-heavy** | 800px | FAQ answers, long-form content |

### 4.3 Section Padding

```
Desktop:  96px vertical (padding: 96px 24px)
Tablet:   64px vertical
Mobile:   64px vertical, 16px horizontal
```

---

## 5. Components

### 5.1 Header

**Structure:**
- Sticky positioning, z-index: 1000
- Background: `--navy`
- Border-bottom: 1px solid rgba(255,255,255,0.08)
- Height: 72px

**Inner Layout (max-width: 1280px):**
- Logo: Left-aligned
- Nav: Center-aligned, 32px gap
- CTAs: Right-aligned, 12px gap

**Logo:**
- Mark: 36x36px, 8px border-radius, gold gradient background, inline SVG icon
- Text: 18px, 700 weight, white, -0.02em tracking

**Nav Links:**
- Font: 14px, 500 weight
- Color: `--gray-300` default, `--white` hover
- Transition: color 0.2s

**CTA Buttons:**
- Outlined: transparent bg, 1px solid rgba(255,255,255,0.2), white text
- Filled: `--gold` bg, `--navy` text

### 5.2 Buttons

**Primary (Filled):**
```css
background: var(--gold);
color: var(--navy);
padding: 14px 28px;  /* Hero CTAs: 16px 40px */
border-radius: 8px;
font-size: 14px;     /* Hero: 16px */
font-weight: 600;
border: none;
cursor: pointer;
transition: background 0.2s;
```
Hover: `background: var(--gold-light)`

**Secondary (Outlined):**
```css
background: transparent;
color: var(--white);
border: 1px solid rgba(255,255,255,0.2);
padding: 10px 20px;
border-radius: 8px;
font-size: 14px;
font-weight: 600;
transition: all 0.2s;
```
Hover: `background: rgba(255,255,255,0.08); border-color: rgba(255,255,255,0.3)`

**Light Section Outlined (Pricing cards):**
```css
border: 1px solid var(--gray-200);
color: var(--navy);
background: transparent;
```

### 5.3 Cards

**Talent Card (Light background card):**
```css
background: var(--white);
border-radius: 16px;
padding: 32px 28px;
border: 1px solid var(--gray-200);
transition: box-shadow 0.3s, transform 0.3s;
```
Hover: `box-shadow: 0 12px 40px rgba(10,22,40,0.1); transform: translateY(-4px)`

**Case Study Card (Dark card):**
```css
background: var(--navy);
border-radius: 16px;
padding: 40px;
position: relative;
overflow: hidden;
```
Decoration: `::before` radial gradient with gold at 10% opacity, 200x200px, top-right

**Pricing Card:**
```css
background: var(--white);
border-radius: 16px;
padding: 40px 32px;
border: 1px solid var(--gray-200);
```
Featured: `border-color: var(--gold); box-shadow: 0 0 0 1px var(--gold), 0 20px 50px rgba(201,162,39,0.12)`

### 5.4 Trust Bar / Stats

```css
background: var(--navy);
border-top: 1px solid rgba(255,255,255,0.06);
padding: 32px 24px;
```
Inner: flex, center, gap 48px, wrap

**Stat:**
- Value: 28px, 700 weight, `--gold`
- Label: 13px, uppercase, 0.05em tracking, `--gray-500`

### 5.5 Section Label

```css
font-size: 12px;
font-weight: 600;
color: var(--gold);
text-transform: uppercase;
letter-spacing: 0.1em;
margin-bottom: 16px;
```

### 5.6 Form Elements

**Text Input:**
```css
padding: 12px 16px;
border-radius: 8px;
border: 1px solid rgba(255,255,255,0.1);  /* Dark bg variant */
background: rgba(255,255,255,0.06);
color: var(--white);
font-size: 14px;
font-family: inherit;
```
Focus: `border-color: var(--gold)`

**FAQ Accordion:**
- Question button: 100% width, flex between, no border, 24px padding vertical
- Icon: 24x24, transforms to 45deg (plus→X) on open
- Answer: `max-height: 0; overflow: hidden; transition: max-height 0.3s ease-out`

---

## 6. Sections & Page Structure

### 6.1 Section Order & Variants

| Section | Class | Background | Notes |
|---------|-------|------------|-------|
| Header | `.header` | `--navy` | Sticky |
| Hero | `.hero` | Navy gradient | Gold radial accent |
| Trust Bar | `.trust-bar` | `--navy` | Stats strip |
| Logo Bar | `.logo-bar` | `--gray-100` | Grayscale logos |
| Problem/Solution | `.problem-solution` | `--white` | 2-column grid |
| How It Works | `.how-it-works` | `--navy` | Dark bg |
| Talent Showcase | `.talent-showcase` | `--gray-100` | 4-col grid |
| Case Studies | `.case-studies` | `--white` | 2-col dark cards |
| Pricing | `.pricing` | `--gray-100` | 3-col cards |
| For Talent | `.for-talent` | `--white` | 2-col layout |
| Testimonials | `.testimonials` | `--gray-100` | 2-col cards |
| FAQ | `.faq` | `--white` | Accordion list |
| Final CTA | `.final-cta` | Navy gradient | Centered |
| Footer | `.footer` | `--navy` | 4-col grid |

### 6.2 Hero Section

```css
background: linear-gradient(180deg, var(--navy) 0%, var(--navy-mid) 100%);
padding: 100px 24px 80px;
text-align: center;
position: relative;
overflow: hidden;
```

**Decoration:** `::before` pseudo-element with `radial-gradient(ellipse at 50% 0%, rgba(201,162,39,0.08) 0%, transparent 60%)`

**Content:**
- H1: "On-Demand Executive Caliber.\nWithout the Fixed Overhead."
  - Second line or span gets `.gold` class (--gold color)
- Subhead: 18px, --gray-300, max-width 640px, centered
- CTAs: flex, gap 16px, center, wrap
- Note: 13px, --gray-500, dot separators (4px gold circles)

### 6.3 Problem/Solution Grid

- 2-column grid at 1100px container
- Cards: 16px border-radius, 40px padding
- "Old" card: --gray-100 background, red icons
- "New" card: border with green checkmarks
- Lists: flex column, 16px gap, icon + text items

### 6.4 How It Works (Dark)

- 4-column grid (responsive to 2-col, then 1-col)
- Cards: `rgba(255,255,255,0.04)` bg, `rgba(255,255,255,0.08)` border
- Step number: 28x28px badge, --gold bg at 12% opacity, --gold text
- Step icon: 48x48px, --gold at 10% opacity bg, --gold icon

### 6.5 Talent Showcase Grid

- 4-column grid at 1200px max-width
- Avatar: 64x64px circle, --navy bg, --gold initials, centered

### 6.6 For Talent Section

- 2-column grid, 80px gap
- Left: text content + list + CTA
- Right: `.ft-visual` dark card with stats
  - Gradient: `linear-gradient(135deg, var(--navy) 0%, var(--navy-light) 100%)`
  - Large stat values: 48px, 800 weight, --gold
  - Radial gold glow decoration

### 6.7 Footer

```css
background: var(--navy);
padding: 64px 24px 32px;
```
4-column grid at 1200px:
- Brand col (2fr): logo, tagline, newsletter form
- 3 link cols (1fr, 1fr, 1.5fr)

Newsletter form: dark input + gold button

---

## 7. Animation & Motion

### 7.1 Keyframe: FadeInUp

```css
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}
```

Applied via `.animate-in` class with delays:
- `.delay-1`: 0.1s
- `.delay-2`: 0.2s
- `.delay-3`: 0.3s
- `.delay-4`: 0.4s

Animation is initially paused, triggered by Intersection Observer when element enters viewport.

### 7.2 Micro-interactions

| Element | Interaction | Effect |
|---------|-------------|--------|
| Button (filled) | Hover | `background: var(--gold-light)` |
| Button (outlined) | Hover | `background: rgba(255,255,255,0.08)` |
| Talent card | Hover | `translateY(-4px)` + shadow increase |
| FAQ item | Click | Toggle `.open` class, rotate icon 45° |
| FAQ icon | Item open | `transform: rotate(45deg)` |
| Nav link | Hover | `color: var(--white)` |
| Social icon | Hover | `background: var(--gold); color: var(--navy)` |
| Talent link arrow | Hover | `transform: translateX(4px)` |

### 7.3 Animation Rules

- **Duration**: 150-300ms for micro-interactions, 600ms for fade-in-up
- **Easing**: `ease-out` for entering, `ease-in` for exiting
- **Reduce motion**: Respect `prefers-reduced-motion` media query (not currently implemented but should be)

---

## 8. Responsive Breakpoints

### 8.1 Breakpoint Values

| Breakpoint | Width | Primary Target |
|------------|-------|----------------|
| **Mobile** | 320-767px | Smartphones |
| **Tablet** | 768-1023px | Tablets, small laptops |
| **Desktop** | 1024-1439px | Standard laptops, monitors |
| **Large** | 1440px+ | Large monitors |

### 8.2 Responsive Rules

**At 1024px:**
```css
.steps-grid { grid-template-columns: repeat(2, 1fr); }
.talent-grid { grid-template-columns: repeat(2, 1fr); }
.pricing-grid { grid-template-columns: repeat(2, 1fr); }
.pricing-card:last-child { grid-column: span 2; max-width: 50%; margin: 0 auto; }
.footer-grid { grid-template-columns: 1fr 1fr; }
```

**At 768px:**
```css
.nav, .header-ctas { display: none; }
.mobile-menu-toggle { display: block; }

.hero { padding: 64px 24px 56px; }
.hero-ctas { flex-direction: column; align-items: center; }
.hero-ctas .btn { width: 100%; max-width: 320px; }

.ps-grid, .steps-grid, .talent-grid, .cs-grid,
.pricing-grid, .ft-inner, .test-grid, .footer-grid
  { grid-template-columns: 1fr; }

.footer-bottom { flex-direction: column; align-items: flex-start; }
```

### 8.3 Mobile Typography Adjustments

| Element | Desktop | Mobile |
|---------|---------|--------|
| H1 | clamp(36px, 5vw, 56px) | clamp(36px, 5vw, 56px) — same |
| H2 | clamp(28px, 4vw, 40px) | clamp(28px, 4vw, 40px) — same |
| Hero padding | 100px 24px 80px | 64px 24px 56px |
| Section padding | 96px 24px | 64px 16px |

---

## 9. Accessibility

### 9.1 Color Contrast

| Element | Color | Background | Ratio | WCAG Level |
|---------|-------|------------|-------|------------|
| Body text | `--text-body` (#3D4556) | White | ~7.5:1 | AAA |
| Section title | `--text-dark` (#0A1628) | White | ~14:1 | AAA |
| Muted text | `--text-muted` (#6B7280) | White | ~4.5:1 | AA |
| Gold accent | `--gold` (#C9A227) | Navy (#0A1628) | ~4.2:1 | AA |
| White on gold | White | `--gold` | ~3.1:1 | AA (large text) |

### 9.2 Keyboard & Screen Reader

- All interactive elements are natively focusable (buttons, links)
- `aria-label` on icon-only buttons (mobile menu, social icons)
- Semantic HTML: `<header>`, `<nav>`, `<section>`, `<footer>`, `<main>`
- Single `<h1>` per page (hero headline)
- Logical heading hierarchy: h1 → h2 → h3 → h4

### 9.3 Form Accessibility

- Labels associated via `<label for>` or wrapping
- Error messages should use `aria-describedby`
- Focus states visible with `outline: none` only when replaced with custom focus indicator

### 9.4 Motion

- Scroll behavior: `scroll-behavior: smooth`
- No motion should play when `prefers-reduced-motion: reduce` is set (implementation needed)

---

## 10. Iconography

### 10.1 Style

- **Type:** Outlined icons, 24px grid
- **Stroke width:** 2px
- **Color:** Inherits from parent (currentColor) or specific gold/navy
- **Library:** Inline SVG (not external icon font)

### 10.2 Key Icons Used

| Icon | Purpose | Color |
|------|---------|-------|
| Diamond/arrow logo mark | Header logo | Navy on gold |
| Document (submit) | How It Works step 1 | currentColor |
| Users (matching) | How It Works step 2 | currentColor |
| Heart (engage) | How It Works step 3 | currentColor |
| Check circle (outcomes) | How It Works step 4 | currentColor |
| X circle (old way) | Problem card | #dc3232 |
| Check (new way) | Solution card | #16a34a |
| Arrow right | Links, CTAs | currentColor |
| Plus (FAQ toggle) | FAQ questions | currentColor |
| LinkedIn, Twitter/X | Social icons | currentColor |

### 10.3 SVG Approach

All icons are inline SVG for:
- Crisp rendering at any DPI
- CSS color control via `currentColor` or direct fill/stroke
- No external dependencies or font loading

---

## Appendix A: CSS Variable Reference

```css
:root {
    /* Navy palette */
    --navy: #0A1628;
    --navy-light: #1E3A5F;
    --navy-mid: #142440;

    /* Gold palette */
    --gold: #C9A227;
    --gold-light: #D4B547;
    --gold-pale: #F5ECD7;

    /* Neutrals */
    --white: #FFFFFF;
    --gray-100: #F7F8FA;
    --gray-200: #E8ECF0;
    --gray-300: #C5CBD3;
    --gray-500: #7A8494;
    --gray-700: #4A5164;

    /* Semantic text */
    --text-dark: #0A1628;
    --text-body: #3D4556;
    --text-muted: #6B7280;
}
```

---

## Appendix B: Implementation Notes

### B.1 Known Deviations from Brand Guidelines

The production HTML uses slightly different color values than the brand guidelines document:

| Element | Brand Guidelines | Production HTML |
|---------|------------------|------------------|
| Primary Navy | `#1B2A4A` | `#0A1628` |
| Gold | `#D4A853` | `#C9A227` |
| Gray-700 | `#4A5568` | `#4A5164` |
| Text Dark | `#1A202C` | `#0A1628` |
| Text Body | `#718096` | `#3D4556` |
| Text Muted | `#718096` | `#6B7280` |
| Border Gray | `#E2E8F0` | `#C5CBD3` (gray-300) |

**Resolution:** Production HTML values are authoritative for this spec. Brand guidelines should be updated in a future revision to match.

### B.2 Missing Implementations

The following are specified in brand guidelines but not implemented in current HTML:

- `prefers-reduced-motion` media query for accessibility
- Skip-to-content link
- Full responsive font size adjustments at mobile breakpoint

### B.3 Performance Notes

- Single HTML file with embedded CSS (~75KB)
- Google Fonts loaded via preconnect + stylesheet link
- All icons are inline SVG (no icon font overhead)
- No JavaScript frameworks — vanilla JS for interactivity only

---

**Document Control**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | May 10, 2026 | Design Agent | Initial design spec from brand guidelines + production website |