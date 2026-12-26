# Typography Guidelines & Advanced Techniques

Professional typography for interfaces, brands, and editorial work. Covers fundamentals through modern systems (fluid type, variable fonts, optical sizing).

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

Define as design tokens or CSS custom properties.

## Fluid Typography

Scale type smoothly between viewports instead of jumping at breakpoints. Use CSS `clamp()`.

```css
:root {
  /* Viewport range roughly 360px → 1440px */
  --font-body:  clamp(1rem, 0.95rem + 0.25vw, 1.125rem);     /* 16→18 px */
  --font-h3:    clamp(1.25rem, 1.1rem + 0.6vw, 1.5rem);       /* 20→24 px */
  --font-h2:    clamp(1.75rem, 1.4rem + 1.5vw, 2.5rem);       /* 28→40 px */
  --font-h1:    clamp(2.25rem, 1.6rem + 2.5vw, 3.75rem);      /* 36→60 px */
  --font-hero:  clamp(2.75rem, 1.8rem + 4vw, 5.5rem);         /* 44→88 px */
}
```

Combine with modular thinking: the preferred value grows with viewport while min/max protect readability and prevent extremes.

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

## Hierarchy Techniques

Combine multiple signals (not size alone):
- Size (modular / fluid scale)
- Weight (variable or discrete)
- Color / contrast
- Spacing (tighter leading and tracking on display)
- Style (serif vs sans, optical size)
- Position and isolation (whitespace)

On small screens, increase relative weight or contrast when size differentials shrink.

## Accessibility & Readability

- Body minimum ~16 px (1 rem).
- Support 200% zoom without loss of content or function.
- Sufficient contrast (see accessibility reference).
- Line height ≥ 1.5 for body in most cases (WCAG 1.4.12).
- Avoid justified text.
- Respect user font preferences and system settings where appropriate.

## Type System Best Practices

- Define roles (display, h1–h6, body, caption, label, mono) as semantic tokens.
- Pair fluid sizing with optical sizing when available.
- Test at extreme viewports and with zoom.
- Keep the system maintainable: fewer families, clear scale, documented tokens.

Provide CSS custom properties, design tokens, or concrete examples when building or critiquing type systems.
