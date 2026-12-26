# UI/UX & Product Design Principles

Guidance for interface and experience design. Informed by practices visible on Mobbin, Dribbble, Behance, Layers.to, and foundational research (Nielsen heuristics, Laws of UX, Gestalt psychology, WCAG).

## Foundational Mindset

- **Clarity over cleverness**: Users should understand what to do without thinking.
- **Reduce cognitive load**: Minimize memory demands, decision points, and visual noise.
- **Consistency + standards**: Reuse patterns users already know (Jakob's Law).
- **Feedback on every action**: System status must be visible within a reasonable time.
- **Accessibility first**: Design so the widest range of people can perceive, operate, and understand the interface.
- **Progressive disclosure**: Show only what's needed now; reveal complexity on demand.

## Nielsen's 10 Usability Heuristics

Jakob Nielsen's heuristics (1994, still the most widely used framework):

1. **Visibility of system status** — Keep users informed (progress, confirmation, loading, success/error states).
2. **Match between system and the real world** — Use familiar language, concepts, and mental models. Avoid jargon.
3. **User control and freedom** — Provide clear "emergency exits" (undo, cancel, back). Support recovery from mistakes.
4. **Consistency and standards** — Same words, icons, and actions mean the same things. Follow platform conventions.
5. **Error prevention** — Prefer designs that prevent problems (constraints, confirmation for destructive actions, smart defaults).
6. **Recognition rather than recall** — Make options, actions, and information visible. Don't force users to remember from previous screens.
7. **Flexibility and efficiency of use** — Support both novices and experts (shortcuts, accelerators, customization where useful).
8. **Aesthetic and minimalist design** — Remove irrelevant or rarely needed information. Every extra element competes for attention.
9. **Help users recognize, diagnose, and recover from errors** — Plain-language error messages with constructive solutions.
10. **Help and documentation** — Prefer self-explanatory interfaces, but provide searchable, task-oriented help when needed.

## Key UX Laws

| Law | Principle | Practical Application |
|-----|-----------|-----------------------|
| **Fitts's Law** | Time to hit a target depends on its size and distance | Make primary buttons large and place them in easy reach (thumb zone on mobile, near cursor on desktop). Minimum ~44×44 px touch targets. |
| **Hick's Law** | Decision time increases with the number and complexity of choices | Reduce options at each step. Use progressive disclosure, grouping, and smart defaults. Avoid long flat menus. |
| **Miller's Law** | Working memory holds roughly 4–7 chunks | Chunk information (phone numbers, forms into sections, navigation into groups). Prefer recognition over recall. Note: modern research often cites ~4 chunks under load. |
| **Jakob's Law** | Users expect your product to work like others they already know | Follow established patterns for navigation, search, cart, forms, etc. Innovate only where it creates clear value. |
| **Doherty Threshold** | Productivity rises when system response is under ~400 ms | Provide immediate feedback (optimistic UI, skeletons, micro-animations) even if the full result takes longer. |
| **Aesthetic-Usability Effect** | Attractive interfaces are perceived as more usable | Visual polish supports trust and perceived quality, but never at the expense of function. |

## Gestalt Principles (Visual Grouping)

How the brain organizes visual elements:

- **Proximity**: Elements close together are seen as related. Keep labels near fields; use tighter spacing inside groups than between groups.
- **Similarity**: Shared color, shape, size, or style implies relatedness. Consistent button styles, icon sets, and type hierarchy.
- **Common Region**: Elements inside a boundary (card, container, background) are perceived as a group.
- **Continuity**: Eyes follow lines, curves, and aligned edges. Align elements and use clear visual flow.
- **Closure**: The mind completes incomplete shapes. Useful for icons and subtle illustrations, but avoid ambiguity in functional UI.
- **Figure-Ground**: Clear distinction between foreground (content/controls) and background.
- **Connectedness**: Lines or visual links join elements even when distant (process steps, related data points).

## Accessibility Essentials (WCAG-aligned)

Design to the POUR principles (Perceivable, Operable, Understandable, Robust):

- **Contrast**: Body text ≥ 4.5:1; large text and UI components ≥ 3:1. Never rely on color alone.
- **Touch targets**: Minimum 44×44 px (iOS) / 48×48 dp (Android).
- **Keyboard & focus**: Full keyboard operability; visible focus indicators (WCAG 2.4.7).
- **Text**: Base size ~16 px; line height ~1.5; support 200% zoom without loss of content or function.
- **Semantics**: Proper heading hierarchy, labels, landmarks, and ARIA only when native HTML is insufficient.
- **Motion**: Respect `prefers-reduced-motion`; avoid essential information in animation alone.
- **Forms**: Clear labels, error messages associated with fields, and sufficient spacing.

Embed these in the design system (tokens for contrast, focus rings, spacing, type scale) so they scale automatically.

## Practical Workflow

1. Understand users, goals, and constraints (jobs-to-be-done, context of use).
2. Map information architecture and primary flows.
3. Wireframe structure and hierarchy (low fidelity).
4. Apply design system tokens and components for high-fidelity UI.
5. Define interaction states (default, hover, focus, active, disabled, error, loading, success).
6. Prototype key flows and micro-interactions.
7. Test with real users or heuristic evaluation; iterate.

## Common High-Quality Patterns

- Clear visual hierarchy (size, weight, color, position)
- Consistent spacing scale (typically 4/8 px base)
- Semantic color tokens (brand + success/warning/error/info)
- Empty, loading, and error states with clear next actions
- Progressive disclosure for advanced options
- Bottom navigation or thumb-friendly primary actions on mobile
- Card-based layouts for scannable content groups
- Immediate feedback and optimistic updates where appropriate

Always explain the rationale for layout, interaction, and visual choices using the principles above.
