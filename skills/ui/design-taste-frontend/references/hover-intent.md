# Hover intent for submenus and hover cards

**Use when:** A mouse can cross a gap or another trigger on the way from an open trigger to a neighboring panel. Prefer the installed menu or popover primitive's pointer-intent support over custom event handlers. This is input behavior, not an animation requirement.

[Ariakit's reel](https://www.instagram.com/reel/DgdtYwuCZlV/) compares three behaviors. Around 0:21–0:33, a blanket close delay keeps the panel reachable but makes deliberate switching feel slow. Around 0:33–0:54, a corridor to just the near edge helps with a diagonal submenu path but can hold an unrelated item when the pointer pauses, especially when panels open in another direction. Around 0:55–1:21, the demo makes a five-point corridor from the pointer's exit position and all four corners of the destination panel, then briefly checks for a stop before handing off to the hovered trigger.

## Apply it

- Keep the current panel open while the mouse is moving through that corridor toward it. If implementing the geometry yourself, take the convex hull of the exit point and the panel rectangle. Use the actual placed rectangle after collision handling, not a hard-coded right-opening triangle.
- Give control back to the hovered trigger if the path leaves the corridor or the pointer stops over a different trigger. The reel uses **50 ms** as its stop check; treat that as a starting point for this demo's behavior, not a universal delay or a reason to block every close. Cancel the check when the pointer enters the intended panel or the interaction ends.
- Keep the heuristic mouse-only. Keyboard focus, Escape, and touch activation must work without the corridor or timer. For navigation disclosures, keep the existing link/button semantics rather than copying application-menu roles.
- Test diagonal entry across a sibling, a deliberate turn to another item, stopping over that item inside the corridor, and a panel flipped above or to the other side. Also check keyboard and touch, and verify that leaving both surfaces does not leave a stuck panel.
