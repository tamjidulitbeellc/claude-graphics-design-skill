# Typography Guidelines & Advanced Techniques

Professional typography for interfaces, brands, and editorial work. Covers fundamentals through modern systems (fluid type, variable fonts, optical sizing, hierarchy, responsive techniques).

## Font Selection & Pairing

- **Display / Heading**: Distinctive personality. Used sparingly. Higher contrast, tighter spacing at large sizes.
- **Body**: Highly legible at small sizes. Neutral or mildly characterful. Prioritize x-height and open counters.
- **Monospace**: Code, data, technical UI.
- **UI / Product**: Screen-optimized (high x-height, clear at small sizes). Inter, system-ui, or similar.

**Pairing principles**:
- Contrast in style (serif + sans is classic) or hierarchy within a superfamily.
- Match or complement x-height and mood.
- Limit to 2–3 families.
- One primary for hierarchy, one for sustained reading.

**Strong pairs**:
- Playfair Display + Source Sans 3 / Inter
- Fraunces + Inter
- Space Grotesk + IBM Plex Sans
- Single variable superfamily (weight + width axes for full hierarchy)

Prefer system fonts or well-optimized web fonts. Load variable fonts when possible for performance and flexibility.

## Modular Type Scale

Establish harmonious sizes from a base (usually 16 px) using a consistent ratio.

| Ratio              | Value  | Character                          |
|--------------------|--------|------------------------------------|
| Minor Second       | 1.067  | Subtle                             |
| Major Second       | 1.125  | Gentle                             |
| Minor Third        | 1.2    | Balanced                           |
| Major Third        | 1.25   | Classic UI                         |
| Perfect Fourth     | 1.333  | Strong hierarchy                   |
| Golden Ratio       | 1.618  | Dramatic / editorial               |

Example (base 16 px, Major Third 1.25):
- 12–13 px (caption / small)
- 16 px (body)
- 20 px
- 25 px
- 31 px
- 39 px
- 49 px (display)

Define as design tokens or CSS custom properties. Round to whole numbers or multiples of 4 where practical.

## Responsive Typography Techniques

Responsive typography adapts size, weight, spacing, and hierarchy to available space while preserving readability and accessibility.

### Fluid Typography with `clamp()`

Scale type smoothly between a minimum and maximum instead of jumping at breakpoints.

**Syntax**: `clamp(min, preferred, max)`

**Critical rules for accessibility**:
- Always mix `rem` + `vw` (or `cqi`) in the preferred value. Never use pure `vw` alone (ignores user font-size settings and zoom).
- Set min and max in `rem`.
- Keep the range modest for body text (e.g. 16→18 px). Headings can scale more aggressively.
- Maximum should not exceed ~2.5× the minimum for most text.

**Example fluid scale** (approx. 360 px → 1440 px):

```css
:root {
  --font-body:  clamp(1rem, 0.95rem + 0.25vw, 1.125rem);     /* 16→18 px */
  --font-h3:    clamp(1.25rem, 1.1rem + 0.6vw, 1.5rem);       /* 20→24 px */
  --font-h2:    clamp(1.75rem, 1.4rem + 1.5vw, 2.5rem);       /* 28→40 px */
  --font-h1:    clamp(2.25rem, 1.6rem + 2.5vw, 3.75rem);      /* 36→60 px */
  --font-hero:  clamp(2.75rem, 1.8rem + 4vw, 5.5rem);         /* 44→88 px */
}
```

**How to calculate the preferred value** (simplified):
1. Decide min size (at narrow viewport) and max size (at wide viewport).
2. Preferred slope ≈ (max − min) / (max-viewport − min-viewport).
3. Add a rem base so the formula respects user settings: `preferred = rem-base + slope * vw`.
4. Verify the ends match your targets.

### Container Query Units (Component-Level Fluid Type)

Use `cqi` (container query inline size) when type should respond to its parent container rather than the full viewport (cards, sidebars, reusable components).

```css
.card-wrapper {
  container-type: inline-size;
}

.card-title {
  font-size: clamp(1rem, 2.5cqi + 0.5rem, 1.75rem);
}

.card-body {
  font-size: clamp(0.875rem, 1.2cqi + 0.5rem, 1rem);
}
```

This keeps typography proportional inside variable-width layouts.

### Adaptive Hierarchy Across Viewports

Size differentials shrink on small screens. Compensate with other signals:

- Increase heading weight relative to body on mobile (e.g. body 400 → headings 700).
- Add generous vertical space above headings as a separator.
- Slightly open tracking on very small text; tighten on large display type.
- Prefer fluid scales so relationships stay proportional.
- Limit to 3–4 distinct text levels per view.

### When to Use What

| Technique              | Best for                          | Notes |
|------------------------|-----------------------------------|-------|
| Fluid `clamp()` + `vw` | Page-level headings & body        | Primary modern approach |
| Container units (`cqi`)| Reusable components in variable layouts | Cards, sidebars, design system components |
| Media queries          | Major layout shifts or weight/style changes | Combine with fluid type |
| Variable fonts         | Continuous weight/optical size adjustments | Pair with fluid sizing |

### Responsive Spacing & Measure

- Keep body measure at 45–75 characters (`max-width: 65ch` or similar).
- Scale vertical rhythm (margins, padding) with the same fluid approach when possible.
- On mobile, reduce large display sizes more aggressively than body.

### Testing Checklist

- Mobile (320–375 px), tablet, desktop, and ultra-wide.
- 200% browser zoom.
- User font-size settings (do not break).
- Long words / internationalization (overflow-wrap, hyphens).
- Hierarchy still clear when size contrast is reduced.

## Variable Fonts & Optical Sizing

Variable fonts store continuous axes in one file (weight, width, optical size, etc.).

**Key axes**:
- `wght` (weight): Fine-tune beyond 400/700 (e.g. 420, 550, 680).
- `wdth` (width): Condensed ↔ expanded without distorting stems.
- `opsz` (optical size): Adjusts contrast, x-height, counters, and spacing for the rendered size. Display cuts are more refined; text cuts are sturdier.
- `ital` / `slnt`: Italic or slant.

```css
.heading {
  font-family: "InterVariable", system-ui, sans-serif;
  font-variation-settings: "wght" 620, "opsz" 48;
  font-optical-sizing: auto; /* preferred when available */
}
```

Benefits: smaller payload, continuous hierarchy, better optical performance across sizes. Always enable kerning and common ligatures (`font-feature-settings: "kern", "liga", "calt"`).

## Spacing: Kerning, Tracking, Leading

| Concept   | What it controls              | When to adjust                          |
|-----------|-------------------------------|-----------------------------------------|
| **Kerning**   | Space between specific letter pairs | Problematic pairs (AV, To, WA). Mostly automatic via font metrics. Manual for logos/display. |
| **Tracking**  | Uniform letter-spacing across a range | All-caps (+), small text (+), tight display headlines (−). CSS: `letter-spacing`. |
| **Leading**   | Vertical space between baselines | Body: 1.4–1.6 (or 1.5–1.7 for long measure). Headings: tighter (1.1–1.3). CSS: `line-height`. |

Guidelines:
- Measure (line length): 45–75 characters for body. Use `ch` or max-width.
- Avoid full justification on the web (rivers, poor hyphenation).
- Open tracking slightly for all-caps and very small text.
- Negative tracking on large sans-serif headlines can improve density.

## Typography Hierarchy

Hierarchy is the system that guides the reader’s eye: what to see first, second, and third. Without clear hierarchy, every element competes equally and nothing is read with the right weight.

Hierarchy is created through **contrast** across multiple dimensions. Do not rely on size alone.

### Primary Hierarchy Signals

| Signal | How it works | Practical use |
|--------|--------------|---------------|
| **Size** | Larger = more important | Use a modular scale. Aim for clear steps (≥ 1.2–1.25 ratio between adjacent levels). One primary (display/H1) per view. |
| **Weight** | Heavier strokes draw the eye | Body Regular (400); headings Semibold–Bold (600–700). Variable fonts allow fine-tuning (e.g. 520, 640). |
| **Color / Contrast** | Higher contrast ranks higher | Darkest for primary text; medium for secondary; lightest for captions/metadata. Never rely on color alone. |
| **Spacing** | Isolation and proximity create groups | More space around an element increases its prominence. Generous margin-top on headings. Tighter leading on display. |
| **Style** | Different family, italic, all-caps, optical size | Serif display + sans body, or weight/width variation within one superfamily. |
| **Position** | Placement in the visual flow | Top, left (in LTR), or isolated elements are seen first. |

### Typical Roles & Starting Points

| Role | Typical size (desktop) | Weight | Leading | Notes |
|------|------------------------|--------|---------|-------|
| Display / Hero | 48–88 px+ | Bold / Black | 1.05–1.15 | One per view; strong personality |
| H1 | 32–60 px | Bold | 1.1–1.2 | Page title |
| H2 | 24–40 px | Semibold / Bold | 1.15–1.25 | Section heading |
| H3 | 20–28 px | Medium / Semibold | 1.2–1.3 | Subsection |
| Body | 16–18 px | Regular | 1.5–1.6 | Sustained reading |
| Caption / Small | 12–14 px | Regular / Medium | 1.3–1.4 | Metadata, labels |

### Maintaining Hierarchy Across Viewports

- Size differentials shrink on small screens. Compensate with **weight**, **spacing**, and **contrast**.
- Increase heading weight relative to body on mobile (e.g. body 400 → headings 700).
- Use generous vertical space above headings as a separator when size contrast is reduced.
- Prefer fluid scales (`clamp()`) so relationships stay proportional.
- Limit distinct text levels to 3–4 per view for clarity.

### Practical Workflow

1. Establish hierarchy in grayscale first (size + weight + spacing).
2. Apply a modular or fluid scale.
3. Assign semantic roles (Display, H1–H3, Body, Caption, Label).
4. Add color only after structure is clear.
5. Test at mobile, desktop, and with 200% zoom.
6. Document as design tokens so the system stays consistent.

### Common Mistakes

- Too many size steps that are too close together (looks accidental).
- Relying only on color for hierarchy.
- Insufficient space around headings.
- Same weight and size for heading and body on mobile.
- Overusing bold or all-caps (dilutes emphasis).

## Accessibility & Readability

- Body minimum ~16 px (1 rem).
- Support 200% zoom without loss of content or function.
- Sufficient contrast (see accessibility reference).
- Line height ≥ 1.5 for body in most cases (WCAG 1.4.12).
- Avoid justified text.
- Respect user font preferences and system settings where appropriate.
- Never use pure `vw` for font-size.

## Type System Best Practices

- Define roles (display, h1–h6, body, caption, label, mono) as semantic tokens.
- Pair fluid sizing with optical sizing when available.
- Test at extreme viewports and with zoom.
- Keep the system maintainable: fewer families, clear scale, documented tokens.

Provide CSS custom properties, design tokens, or concrete examples when building or critiquing type systems.
