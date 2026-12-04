# Concentric radius

Giving a nested element the same radius as its container makes the gap uneven: with a 12px card, a 12px button, and 4px of padding, the gap is 4px on the sides and almost 6px in the corner. Every rounded corner is an arc of a circle. The fix is to make the two arcs share a center, then stop following that rule once the edges are far enough apart that the corners no longer read as a pair.

When setting a nested radius, compute it with the formula below for every nested element. When reviewing one, report each nested element as its inputs, the expected radius, and the actual radius before changing anything.

A nested pill keeps its pill radius; style it with `pill-design`. A pill inside a pill-shaped container needs no extra math, because the container's radius minus the gap already equals the inner pill's half height.

## Inputs

- `R`: the container's outer radius.
- `d`: the distance from the container's outer edge to the nested element's outer edge. This is the container's border plus its padding. Every pixel between the two edges counts, so a 1px border changes the answer. When the horizontal and vertical gaps differ, use the larger one: the corners pair only while both gaps are small. Measure at the corners that sit inside a container corner, and give the whole element the result.
- `own`: the radius the nested element has on its own, outside any container. It defaults to `R`.

## Formula

The floor is `f = min(R/2, own)`. Half the container's radius keeps the pair related; an element whose own radius is smaller than that keeps its own, near-square character.

1. **Share the center** while `R − d > f`: `r = R − d`. A 12px card with a 1px border and 4px padding gives `12 − 1 − 4 = 7`.
2. **Hold the floor** from there until `d = 1.25R`: `r = f`.
3. **Ease back** while `1.25R < d < 2R`: interpolate linearly from `f` to `own`.
4. **Use its own radius** once `d ≥ 2R`: `r = own`. The corners are far enough apart to be judged separately.

The reel this comes from shows the floor and the return to `own` at `2R`. The `1.25R` start of the ease is read from its graph.

```ts
// Radius for an element nested `distance` px inside a container with radius `outerRadius`.
function nestedRadius(outerRadius: number, distance: number, ownRadius = outerRadius) {
  const floor = Math.min(outerRadius / 2, ownRadius)
  const easeProgress = Math.min(1, Math.max(0, (distance - 1.25 * outerRadius) / (0.75 * outerRadius)))
  return Math.max(outerRadius - distance, floor + (ownRadius - floor) * easeProgress)
}
```

In CSS, keep the inputs unitless so the division is valid:

```css
/* Set --outer-radius, --edge-distance, and --own-radius as unitless px numbers. */
.nested {
  --floor: min(var(--outer-radius) / 2, var(--own-radius));
  border-radius: calc(
    max(
      var(--outer-radius) - var(--edge-distance),
      var(--floor) + (var(--own-radius) - var(--floor))
        * clamp(0, (var(--edge-distance) - 1.25 * var(--outer-radius)) / (0.75 * var(--outer-radius)), 1)
    ) * 1px
  );
}
```

## Worked values

For `R = 12`:

| d | 4 | 5 | 8 | 10 | 15 | 17 | 19 | 22 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| r, `own = 12` | 8 | 7 | 6 | 6 | 6 | 7.3 | 8.7 | 10.7 | 12 |
| r, `own = 4` | 8 | 7 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
