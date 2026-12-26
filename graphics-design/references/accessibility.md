# Accessibility for Graphics

## WCAG Requirements Relevant to Design

| Criterion          | Requirement                                      | Design Action                          |
|--------------------|--------------------------------------------------|----------------------------------------|
| 1.4.3 Contrast     | Text 4.5:1 (AA), large text 3:1                 | Choose high-contrast pairs             |
| 1.4.11 Non-text    | UI components & graphical objects ≥ 3:1         | Ensure icons and controls are clear    |
| 1.4.1 Use of Color | Color not the only means of conveying info      | Add icons, patterns, or text labels    |
| 1.1.1 Non-text     | Provide text alternatives                        | alt text, aria-label, or title         |
| 2.3.3 Animation    | Users can pause or disable motion               | Prefer reduced-motion friendly designs |

## Practical Checklist

- Test contrast of all text and important graphics.
- Provide multiple ways to convey meaning (not just color).
- Ensure focus indicators are visible for interactive elements.
- Support both light and dark modes with sufficient contrast in both.
- Use semantic HTML when generating web visuals.
- For complex illustrations, provide a text description.

## Tools & Methods

- Relative luminance calculation for contrast ratios.
- Prefer palettes that pass AA by default.
- When generating colors, always list contrast ratios against intended backgrounds.

Accessibility is non-negotiable for professional work. Flag any design that fails basic contrast.
