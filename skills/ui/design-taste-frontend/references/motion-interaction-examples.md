# Interaction motion examples

Design reference: [@theecommguy's Instagram reel](https://www.instagram.com/reel/DhB18uut7Kn/). The table adapts the examples from the post caption. The implementation and accessibility notes below are ours.

Pick an effect only when it clarifies a state change. Start with the project's existing primitives. Every interaction must still work with motion disabled.

| Moment | What to animate | What to preserve |
| --- | --- | --- |
| Theme change | Reveal the new theme outward from the toggle, then remove the reveal layer. | Switch immediately with reduced motion. Update the actual theme state even if the animation is interrupted. |
| Changing quantity | Roll only the digits that changed and reserve the width with tabular figures. | Keep one accessible value; hide the animated digit layers from assistive technology. Skip the roll for rapidly changing values. |
| Decorative headline reveal | Briefly replace visual glyphs before resolving to the real title. | Keep the actual heading available from the start. Don't scramble instructions, error messages, or controls. |
| Reordering cards | Raise the grabbed card and move neighboring items to show the drop position. | Offer keyboard reordering and a way to cancel. Keep focus on the moved item. |
| Stacked avatars | Spread overlapping avatars to reveal more faces when requested. | Make the expanded view available by focus or tap too. Names and actions must not depend on hover. |
| Multiple toasts | Keep secondary notifications compact and expand when the user asks to inspect them. | Don't hide actionable errors. Keep Undo reachable by keyboard and don't announce each animation frame. |
| Row actions | Let the row track a horizontal swipe so the actions behind it become clear. | Provide a menu or equivalent button. A small accidental drag must not trigger a destructive action. |
| Completion | Draw a brief check or outline once, after the action succeeds. | Give the result a readable label or status announcement. Don't communicate success by motion or color alone. |
| Carousel position | Use restrained differences in scale or opacity to show which card is active. | Keep partial cards legible. Avoid blur, autoplay, and making offscreen copies focusable. |
| Removing a row | Collapse the space left by the row after removal. | Move focus logically and preserve a working Undo where the action is reversible. Under reduced motion, close the gap immediately. |

Before shipping, test the chosen effect with reduced motion, keyboard input, touch where supported, and repeated or cancelled actions. The final state should be the same with or without animation.
