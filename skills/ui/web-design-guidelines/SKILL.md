---
name: web-design-guidelines
description: Review existing UI code and report findings, without changing it. Use when asked to "review my UI", "check accessibility", "audit design", "review UX", or "check my site against best practices". To build or change UI, use `frontend-design`.
metadata:
  version: "2.0.0"
  argument-hint: <file-or-pattern>
---

# Web interface review

Report what is wrong and leave the files as they are. Fix findings only when the user asks, and load `frontend-design` first when you do.

## Steps

1. Find what to review: the files or page the user named, otherwise the UI files changed on the current branch. Ask only when neither gives you a target.
2. Read the project's `DESIGN.md` and instructions, then the overrides below, then [`references/web-interface-guidelines.md`](references/web-interface-guidelines.md). That file is a pinned copy of Vercel's guidelines, so do not download a newer one. `$ARGUMENTS` in it means your target.
3. Check every rule against every target file. For pills, tables, and nested corners, also use the review mode of `pill-design`, `table-design`, and `../frontend-design/references/concentric-radius.md`.
4. When the page can run, open it at 320, 375, and 390 px and on desktop. Look for sideways scrolling, clipped content, and controls you cannot reach.
5. Report in the format below. The review is done when each target file has findings or a pass.

## Overrides

The project's design language wins over all of these rules. These local rules win over the pinned file where the two disagree:

| Pinned rule | Do this instead |
| --- | --- |
| "spinner during request" | Static text on the control, such as "Saving…". Report spinners and other endless animation |
| "Avoid unwanted scrollbars: `overflow-x-hidden` on containers" | Find the element that is too wide. Report `overflow-x: hidden` or `clip` that masks it |
| "Muted decorative loops", "Short non-essential loops", `<video autoplay muted loop playsinline>` | Report decorative loops. Video plays once or when the user starts it |
| "Title Case for headings/buttons" | Sentence case |
| "Curly quotes" | Straight quotes, as `unslop` says |
| `truncate`, `line-clamp-*` | Prefer wrapping. Report shortened text whose full version cannot be reached |

## Report format

Order findings by their effect on the user, across all files:

1. **Blocks:** someone cannot finish a task or reach a control.
2. **Hinders:** the task works, but slowly, confusingly, or with an accessibility failure.
3. **Minor:** a visible or technical flaw that costs the user little.

Write each finding as one line: `file:line`, the problem, and the fix when it is not obvious. This order replaces the grouping by file in the pinned copy. End with the files that passed and anything you could not check.
