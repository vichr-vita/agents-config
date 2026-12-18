# State-transition examples

Design reference: [@theecommguy’s Instagram reel](https://www.instagram.com/reel/Dg_YniKNg2k/). The timestamps are approximate. The examples describe what the reel shows; the safeguards are implementation guidance.

| Moment | Treatment | Safeguard |
| --- | --- | --- |
| 0:02 · Toggle | Briefly stretch the thumb in the direction of travel, then restore its shape. | Keep checked state and hit area independent of the animation. |
| 0:06 · Deliberate confirmation | Show progress during a hold; release early to cancel and clear it. | Never require a hold as the only way to confirm. Offer an ordinary confirm/cancel path that works by keyboard and touch. |
| 0:10 · Hover feedback | Let a decorative button layer lean toward the pointer, with slightly more movement in the label. | Keep the hit box stationary; skip the effect for touch, keyboard focus, and reduced motion. |
| 0:14 · Active tab | Move one indicator between tabs; let its leading edge arrive first. | Change selection without waiting for motion. Keep focus and tab semantics intact. |
| 0:19 · Content arrival | Replace a static placeholder with content in the same footprint and use a single reveal if needed. | Reserve space, expose loading state, and avoid looping shimmer. |
| 0:24 · Upload progress | Keep the upload control in place as it changes into a progress display, then show the result. | Use measured progress or mark it indeterminate. Keep cancellation, failures, and retry discoverable. |
| 0:29 · Anchored menu | Start the reveal from its trigger so the menu feels attached to it. | Position to fit the viewport; support Escape and return focus to the trigger. |
| 0:34 · Expanding search | Expand the search control in place and keep the icon as the input’s leading affordance. | Focus the input immediately and give it an accessible label. Keep a plain input as the reduced-motion option. |
| 0:38 · Drag feedback | Tilt a slider’s floating value bubble slightly with drag speed, then settle it. | Let the actual thumb and readable value follow the input directly. Skip tilt for keyboard and reduced motion. |
| 0:43 · Like feedback | Fill the heart and settle once after the tap. | Distinguish pressed and unpressed states without color or motion; honor a second tap immediately. |

Use the shortest effect that makes the change easier to follow. Test repeated actions, cancellation, failure, keyboard and reduced motion. Do not let a visual transition decide the underlying state.
