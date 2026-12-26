---
name: graphics-design
description: "Expert graphics design guidance covering core principles, color theory, typography, SVG creation, layout systems, branding, accessibility, and image generation prompts. Use when designing logos, icons, illustrations, color palettes, design systems, visual critiques, brand identities, or any graphic design task."
type: workflow
lifecycle: active
---

# Graphics Design — Principles-Driven Visual Creation

Apply professional graphic design principles to generate high-quality visual assets, recommendations, and critiques. Always prioritize clarity, accessibility, hierarchy, and brand consistency.

## When to Use This Skill

Trigger on requests involving:
- Logo, icon, or illustration design (especially SVG)
- Color palettes, schemes, or brand colors
- Typography selection and pairing
- Layout, composition, or design system creation
- Design feedback or critique
- Image generation prompts (Midjourney, DALL-E, Flux, etc.)
- Brand identity, mood boards, or visual style guides
- Accessibility improvements for visuals

Do NOT trigger for pure photography editing, 3D modeling, or non-visual tasks.

## Core Workflow

1. **Clarify the brief**  
   Extract or ask for: purpose, audience, tone/mood, constraints (platform, size, accessibility), brand colors/fonts if any, and success criteria.

2. **Apply design principles**  
   Reference `references/design-principles.md`. Explicitly use Contrast, Repetition, Alignment, Proximity (CRAP), visual hierarchy, and whitespace.

3. **Choose or generate supporting systems**  
   - Colors: See `references/color-theory.md` or run `scripts/generate_palette.py`  
   - Typography: See `references/typography.md`  
   - Accessibility: See `references/accessibility.md`

4. **Produce the deliverable**  
   - For vector graphics: Generate clean, semantic SVG (see `references/svg-creation.md`)  
   - For prompts: Follow `references/image-prompts.md`  
   - For systems: Output CSS custom properties, design tokens, or structured guidelines  
   - Always include rationale (why this color/type/layout)

5. **Critique and iterate**  
   Offer specific, principle-based feedback. Suggest 1–2 alternatives.

## Quick Reference Tables

### Design Principles (CRAP)
| Principle   | Application                          | Common Failure          |
|-------------|--------------------------------------|-------------------------|
| Contrast    | Size, weight, color, style differences | Low contrast text       |
| Repetition  | Consistent elements, patterns        | Inconsistent icons      |
| Alignment   | Strong visual connections            | Random placement        |
| Proximity   | Group related items                  | Scattered information   |

### Recommended Starting Points
- **Logo**: Simple, scalable, memorable. Prefer geometric or wordmark. Provide SVG + variations.
- **Icon**: 24×24 viewBox, consistent stroke or fill. Semantic paths.
- **Palette**: 1 primary, 1–2 secondary, neutrals, + accent. Check contrast.
- **Typography**: 1 display + 1 body font. Modular scale (1.25 or 1.333).

## Resources

- **Principles & Systems**: `references/design-principles.md`, `references/color-theory.md`, `references/typography.md`
- **Creation Guides**: `references/svg-creation.md`, `references/image-prompts.md`
- **Accessibility**: `references/accessibility.md`
- **Script**: `scripts/generate_palette.py` — generate harmonious color schemes from a base hex

Load specific references only when needed for the task. Keep responses concise yet complete; always explain design decisions.
