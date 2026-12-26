---
name: graphics-design
description: "Expert graphics design guidance covering core principles, color theory, typography, SVG creation, UI/UX, brand identity, motion design, web design, illustration styles, design systems, portfolio case studies, AI workflows, accessibility, and image generation prompts. Use when designing logos, icons, interfaces, brands, illustrations, color palettes, design systems, visual critiques, or any graphic design task."
type: workflow
lifecycle: active
---

# Graphics Design — Principles-Driven Visual Creation

Apply professional graphic design principles to generate high-quality visual assets, recommendations, and critiques. Always prioritize clarity, accessibility, hierarchy, and brand consistency. Informed by practices from top platforms including Behance, Dribbble, ArtStation, Awwwards, Mobbin, and others (see `references/platforms-researched.md`).

## When to Use This Skill

Trigger on requests involving:
- Logo, icon, or illustration design (especially SVG)
- Color palettes, schemes, or brand colors
- Typography selection and pairing
- UI/UX, product design, or design systems
- Brand identity and visual systems
- Motion design or kinetic typography
- Web design, landing pages, or interface layouts
- Layout, composition, or design system creation
- Design feedback or critique
- Image generation prompts (Midjourney, DALL-E, Flux, etc.)
- Portfolio case studies or presentation of work
- Accessibility improvements for visuals
- AI-assisted design workflows

Do NOT trigger for pure photography editing, 3D modeling software tutorials, or non-visual tasks.

## Core Workflow

1. **Clarify the brief**  
   Extract or ask for: purpose, audience, tone/mood, constraints (platform, size, accessibility), brand colors/fonts if any, and success criteria.

2. **Apply design principles**  
   Reference `references/design-principles.md`. Explicitly use Contrast, Repetition, Alignment, Proximity (CRAP), visual hierarchy, and whitespace.

3. **Choose or generate supporting systems**  
   - Colors: See `references/color-theory.md` or run `scripts/generate_palette.py`  
   - Typography: See `references/typography.md`  
   - Accessibility: See `references/accessibility.md`  
   - Specialized: Load relevant reference (UI/UX, brand, motion, etc.)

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
- **Logo / Identity**: Simple, scalable system. See `references/brand-identity.md`.
- **Icon**: 24×24 viewBox, consistent stroke or fill. Semantic paths.
- **UI / Product**: Design system tokens + components. See `references/ui-ux-design.md` and `references/design-systems.md`.
- **Palette**: 1 primary, 1–2 secondary, neutrals, + accent. Check contrast.
- **Typography**: 1 display + 1 body font. Modular scale (1.25 or 1.333).

## Resources

### Core
- `references/design-principles.md`
- `references/color-theory.md`
- `references/typography.md`
- `references/accessibility.md`
- `references/svg-creation.md`
- `references/image-prompts.md`

### Specialized (from top platform research)
- `references/ui-ux-design.md` — Interfaces, patterns, Mobbin/Dribbble style
- `references/brand-identity.md` — Full visual systems (Behance case studies)
- `references/motion-design.md` — Kinetic type, micro-interactions
- `references/web-design-trends.md` — Awwwards / landing page patterns
- `references/illustration-styles.md` — Common styles on Behance, ArtStation
- `references/design-systems.md` — Tokens, components, scalable systems
- `references/portfolio-case-studies.md` — How top contributors present work
- `references/ai-design-workflows.md` — Human + AI hybrid approaches

### Research Provenance
- `references/platforms-researched.md` — Full list of platforms researched and how they informed the skill

### Script
- `scripts/generate_palette.py` — Generate harmonious color schemes from a base hex

Load specific references only when needed for the task. Keep responses concise yet complete; always explain design decisions.
