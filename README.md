# Claude Graphics Design Skill

![Repository Cover](cover.jpg)

A complete, production-ready custom skill for Claude (or compatible agents) that provides expert graphics design guidance.

## Platforms Researched

The specialized design skills and references in this skill were informed by research across leading design platforms and communities. These sites showcase top contributor work, trends, case studies, and professional practices.

| Platform | Focus | What Informed the Skill |
|----------|-------|-------------------------|
| [Behance](https://www.behance.net/) | Full project case studies, portfolios | Brand systems, process, presentation, trends |
| [Dribbble](https://dribbble.com/) | Visual shots, UI, branding, illustration | UI patterns, motion, visual polish |
| [ArtStation](https://www.artstation.com/) | 3D, concept art, illustration | Illustration styles, 3D/concept approaches |
| [The Dots](https://the-dots.com/) | Creative networking & portfolios | Professional presentation |
| [Layers.to](https://layers.to/) | Design resources & community | Modern design systems & tools |
| [Cara](https://cara.app/) | Artist portfolios (anti-AI focus) | Human-craft emphasis |
| [Coroflot](https://www.coroflot.com/) | Design portfolios & jobs | Professional structure |
| [Awwwards](https://www.awwwards.com/) | Award-winning websites | Web design trends, landing pages |
| [SiteInspire](https://www.siteinspire.com/) | Curated web design | Layout & visual trends |
| [Land-book](https://land-book.com/) | Landing page inspiration | Conversion-focused web patterns |
| [Mobbin](https://mobbin.com/) | Mobile UI patterns | UI/UX patterns, product design |
| [CollectUI](https://collectui.com/) | UI design inspiration | Interface components |
| [Designspiration](https://www.designspiration.com/) | Visual inspiration | Color, composition, style |
| [Savee.it](https://savee.it/) | Design bookmarks | Curation of strong work |
| [Cosmos.so](https://www.cosmos.so/) | Design discovery | Emerging trends |
| [Muz.li](https://muz.li/) | Design inspiration aggregator | Broad trend scanning |
| [Pinterest](https://www.pinterest.com/) | Visual discovery | Mood boards, style references |
| [DeviantArt](https://www.deviantart.com/) | Illustration & digital art | Illustration approaches |
| [Are.na](https://www.are.na/) | Research & mood boards | Conceptual research |
| [Adobe Portfolio](https://portfolio.adobe.com/) | Portfolio hosting | Clean presentation |
| [Cargo](https://cargo.site/) | Designer portfolios | Editorial & experimental layouts |
| [Framer](https://www.framer.com/) | Interactive web design | Motion & prototype thinking |
| [Webflow](https://webflow.com/) | No-code web design | Production web systems |
| [Squarespace](https://www.squarespace.com/) | Website templates | Accessible web patterns |
| [Carbonmade](https://carbonmade.com/) | Creative portfolios | Portfolio structure |

Full research notes: [`graphics-design/references/platforms-researched.md`](graphics-design/references/platforms-researched.md)

## Features

- Core design principles (CRAP, hierarchy, whitespace)
- Color theory and palette generation
- Typography guidelines and pairing
- SVG creation and optimization best practices
- Accessibility (WCAG) checklists
- Image generation prompt frameworks
- Python script for generating harmonious color palettes
- Evaluation cases and trigger phrases
- Specialized references for UI/UX, brand identity, motion, web trends, illustration, design systems, and more

## Structure

```
graphics-design/
├── SKILL.md
├── CHANGELOG.md
├── evals/
│   ├── evals.json
│   └── triggers.json
├── references/
│   ├── design-principles.md
│   ├── color-theory.md
│   ├── typography.md
│   ├── svg-creation.md
│   ├── accessibility.md
│   ├── image-prompts.md
│   ├── ui-ux-design.md
│   ├── brand-identity.md
│   ├── motion-design.md
│   ├── web-design-trends.md
│   ├── illustration-styles.md
│   ├── design-systems.md
│   ├── portfolio-case-studies.md
│   ├── ai-design-workflows.md
│   └── platforms-researched.md
└── scripts/
    └── generate_palette.py
```

## Installation

1. Clone this repository.
2. Copy the `graphics-design` folder into Claude's skills directory (or your agent's equivalent).
3. The skill will trigger on design-related requests based on the description in `SKILL.md`.

## Usage

Ask Claude things like:
- "Design a minimalist logo for my brand"
- "Create a color palette based on #3B82F6"
- "Generate an accessible SVG icon"
- "Critique this layout for hierarchy and contrast"

See `evals/` for example test cases.

## License

MIT
