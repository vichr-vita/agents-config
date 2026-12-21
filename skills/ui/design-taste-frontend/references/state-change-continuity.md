# State changes people can follow

Source: [Shiv (@shiv.remastered), 13 microinteractions, part 1](https://www.instagram.com/reel/DgsEoveSQFd/). Approximate times refer to the examples in the reel. The implementation checks below are recommendations, not claims about the source's code.

Use these only when the transition explains what changed or where it went. Keep the end state correct without animation.

| Example | What to keep | What to check |
| --- | --- | --- |
| 0:10–0:13 · Press feedback | A small compression on press can acknowledge the gesture before any server response. | Keep the hit box still. Show pending, success, or failure separately; a spring back is not a saved state. |
| 0:19–0:22 · Changing numbers | Reserve width with tabular digits so the amount can change without shifting neighbors. | Expose the true, formatted amount immediately to assistive tech; animate only the visual value if it helps. Never count from zero just to decorate a stable or critical figure. |
| 0:23–0:28 · Expanding cards | Open from the existing card so the expanded content feels attached to the item selected. | Keep a real disclosure button and preserve focus. With animation off, the same contents appear in the same order. |
| 0:43–0:49 · Forward and back | Reverse the direction on Back when the flow has an actual sequence. | Derive direction from navigation intent, not whichever component rendered last. Preserve inputs and move focus to the new step where appropriate. |
| 0:49–0:58 · Sort and reorder | Keep row identity visible as rows change order; during a drag, let surrounding rows show the prospective gap. | Key rows by item ID, not index. Persist only a committed move. Test cancel, failed save and the keyboard reorder path so the final layout, focus, and announcement agree. |
| 0:58–1:04 · Interruption | When the user reverses an action mid-transition, retarget from the current visual state. | Latest input wins; do not queue stale transitions or block controls until an animation ends. Test rapid toggles and interrupted navigation. |
| 1:04–1:13 · Undo | A restored row should return to its logical place so the user can see what Undo did. | Restore by stable identity and position when the current sort or filter permits. Keep Undo keyboard reachable, announce the result once, and handle failed restoration explicitly. |

The reel also shows sliding tab highlights, magnetic buttons, pointer spotlights, icon morphs, and hover labels. Don't stack them onto an interface as a checklist. A tab still needs a non-motion selected state, and a label that explains an action must be available to keyboard and touch users too. For reduced motion, commit the same state and focus without travel, bounce, or number roll.
