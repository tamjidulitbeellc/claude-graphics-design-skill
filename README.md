# Claude Graphics Design Skill

![Repository Cover](cover.jpg)

A complete, production-ready custom skill for Claude (or compatible agents) that provides expert graphics design guidance.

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
