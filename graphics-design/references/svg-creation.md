# SVG Creation Best Practices

Generate clean, scalable, accessible SVGs.

## Structure

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  <!-- paths here -->
</svg>
```

- Prefer `viewBox` over fixed width/height for scalability.
- Use `currentColor` so it inherits text color.
- Set `aria-hidden="true"` for decorative icons; add `<title>` or `aria-label` for meaningful ones.
- Minimize paths; prefer simple geometric shapes when possible.

## Optimization Rules

- Remove unnecessary groups, transforms, and metadata.
- Use relative units or percentages where appropriate.
- Prefer `stroke` for line icons, `fill` for solid shapes.
- Keep stroke-width consistent within a set.
- Round coordinates reasonably (e.g., 0.5 precision is often enough).

## Logo Guidelines

- Provide primary, inverse, and monochrome versions.
- Ensure it works at 16px and large sizes.
- Avoid fine details that disappear when scaled down.
- Test on light and dark backgrounds.

## Icon Sets

- Consistent style (all outline or all filled).
- Same visual weight and bounding box.
- Optical alignment (not just mathematical).

When outputting SVG, also provide a short description of the concept and any variations.
