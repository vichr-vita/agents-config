# Feedback, focus, and choice examples

Source: [David Feldman's reel](https://www.instagram.com/reel/DgOXXIOtR2O/). It demonstrates nine examples in about 49 seconds; the caption offers a tenth elsewhere. These are options to test, not default effects or performance benchmarks.

| Approx. | Example | Apply when useful |
| --- | --- | --- |
| 0:00–0:04 | Save confirmation | Swap the label/icon in place after confirmation. A single settle can reinforce success; never pulse continuously or show success while a save can still fail. |
| 0:04–0:10 | Expand in place | Keep the clicked control or card as the visual anchor as it reveals detail. Keep focus predictable; don't force motion to understand the new state. |
| 0:10–0:14 | Icon changes | Crossfade the old and new glyph inside one stable button, without shifting its label or hit area. Blur is decorative; omit it by default and skip transitions for reduced motion. |
| 0:14–0:20 | Drag at an edge | A small elastic overshoot can signal a custom gesture has reached a boundary. Don't override native scroll or pull-to-refresh just to add it. |
| 0:20–0:24 | Image reveal | Reveal within a reserved frame, with no layout jump. Keep the final artwork and accessible name available without animation; preserve focus outlines. |
| 0:24–0:30 | Dialog focus | Make the active surface easy to distinguish from its background. For modal dialogs, move focus into the dialog, keep it there, and restore it on close. A scrim is not a substitute for focus management. |
| 0:30–0:38 | Easier targets and choices | Give important controls generous, stable hit areas. Group competing choices by meaning before hiding any; keep needed options discoverable. |
| 0:38–0:48 | Fast acknowledgment | Acknowledge the interaction promptly, even if the operation is still pending. Show the real result when it arrives; if using optimistic state, handle failure and repeat taps. The reel's timing is illustrative, not a universal deadline. |

Review one path end to end: trigger, acknowledgment, pending state, success, failure, second activation, and keyboard/touch use. Keep the state readable without motion.
