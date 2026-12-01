---
name: pill-design
description: Style pill-shaped UI components so the icon sits concentric in the round end and the text spacing looks even. Use when creating, styling, or reviewing a pill or rounded button, chip, tag, or badge.
---

# Pill design

A pill's round ends distort its padding. A plain `padding: 0.5em 1em; border-radius: 999px` puts the icon off-center in its round end, and the curve cuts the corners beside the text, so the text looks closer to the edge than its padding says (about 12px against a 16px padding). Fix both with geometry, not by nudging pixels.

When building or changing a pill, apply every rule and use the example as the base. When asked to review one, report violations rule by rule before changing anything.

## Rules

1. **Derive the radius from the height.** The icon and the line are both `1lh` tall, so the pill is `1lh + 2 × py` tall and a full pill's radius is `py + 0.5lh` (`--pill`). Set `--r` to the real rendered radius: `var(--pill)` for a full pill, or a smaller length for a rounded rectangle. `--r` never exceeds `--pill`; a `999px` radius makes the label math produce thousands of pixels.
2. **Make the icon concentric.** Size the icon `1lh` square and pull it into the padding with a margin of `py - px`, so its space to the edge equals `py` on every side and it sits centered in the round end.
3. **Give the label its optical edge.** The curve removes two corners of area `r² × (1 - π/4)` each. Spread over the height, that strip is `r × (1 - π/4) × r / pill` wide. Add it to the label's outer side so the average space matches `px`.
4. **Let each child name its own edge.** Icon and label each set `--edge`; two rules give it to the first and last child. The same CSS then works with the icon at the start, at the end, with only a label, and as a lone icon, which renders a circle.
5. **Keep it relative.** Write padding, gap, and edges in `em`, `lh`, and `cap`, so changing the font size, the padding, or the radius keeps the spacing right with no new numbers.

## Example

```css
.pill {
  --py: 0.5em;
  --px: 1em;
  --pill: calc(var(--py) + 0.5lh); /* half the height */
  --r: var(--pill); /* the real radius; a length up to --pill for rounded rectangles */
  display: inline-flex;
  align-items: center;
  padding: var(--py) var(--px);
  gap: max(var(--py), var(--px) - (1lh - 1cap) / 2);
  border-radius: var(--r);
  white-space: nowrap;
}

.pill-icon {
  flex: none;
  width: 1lh;
  height: 1lh;
  --edge: calc(var(--py) - var(--px));
}

.pill-label {
  --edge: calc(var(--r) * (1 - pi / 4) * var(--r) / var(--pill));
}

.pill > :first-child { margin-inline-start: var(--edge); }
.pill > :last-child { margin-inline-end: var(--edge); }
```

```html
<button class="pill"><svg class="pill-icon" aria-hidden="true">…</svg><span class="pill-label">Approve</span></button>
<button class="pill"><span class="pill-label">Approve</span><svg class="pill-icon" aria-hidden="true">…</svg></button>
<button class="pill" aria-label="Approve"><svg class="pill-icon" aria-hidden="true">…</svg></button>
```

At 16px with `line-height: 1.25`, this renders 36px tall with an 18px radius, the icon 8px from the top and the start edge, and the label about 20px from the end edge, which reads as 16.

Port the CSS into the project's styling system with the custom properties intact, so the math stays in one place. Icons and labels inherit the pill's font size and line height, because the `em` and `lh` inside the custom properties resolve on the child that reads them. A pill holds one line of text; multi-line content needs a rounded rectangle.

## Checks

Render the pill in a browser and measure it with `getBoundingClientRect`:

- The icon's offset from the start edge equals its offset from the top.
- The label's margin on the round side is `r × (1 - π/4) × r / pill` (about 3.9px for the example), and for a radius of a few pixels it is near zero.
- The icon-only variant is a circle, and moving the icon to the end mirrors the spacing.
- Changing `--py`, `--px`, `--r`, or the font size keeps all three checks true.
