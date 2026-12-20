# A final UI polish pass

Source: [Charles Liu's before-and-after reel](https://www.instagram.com/reel/Dg2mDu4Rx75/), reviewed from the video. Times below are approximate. These are inspection prompts, not a requirement to add decoration or override the product's design system.

| Reel time | What to check in your UI |
| --- | --- |
| 0:04 | Align related elements to a few shared edges. A list icon can protrude if the text still lines up with its heading and adjacent content. |
| 0:06 | For a public page, check the actual link preview: meaningful title, description and representative image. Keep previews for private routes free of private information. |
| 0:07–0:08 | Profile a real interaction on representative hardware. Prefer smooth frame pacing or simplify the motion. The reel's frame-rate comparison is an illustration, not a universal performance threshold. |
| 0:09–0:10 | On one surface, use related neutral tints rather than a pile of unrelated grays. Keep semantic colors distinct and contrast intact. |
| 0:11 | Keep short action labels intact at normal widths. At narrow widths, with translations or enlarged text, let the buttons stack before labels clip or shrink. |
| 0:12–0:13 | If a decorative gradient ends in a visible stripe, redistribute its stops or ease its falloff. Check the real background, especially under text. |
| 0:14–0:15 | Use a font with a slashed zero for codes where O and 0 can be confused. Check the actual glyphs and preserve copy/paste unchanged. |
| 0:16–0:17 | Composite overlapping items at normal opacity, then fade their wrapper. Fading the children independently can reveal the overlap through the stack. |
| 0:18–0:19 | Extend a selected row's background into the gutter without moving the label or icon. Keep its click target stable too. |
| 0:20 | Use the project design system for status treatments. Tune a shade with its semantic token, not by stripping away what success or failure means. |
| 0:21–0:22 | Tab through the real page. Keep a visible, unclipped keyboard focus ring, including on colored surfaces. |
| 0:23 | Reflow long URLs, labels and rows on narrow screens. Find the element causing overflow instead of hiding the entire page's overflow. |
| 0:24–0:25 | Use a readable weight for small text. Check the actual font on a phone rather than relying on a zoomed-in design screenshot. |
| 0:26–0:27 | Put urgency in words the reader can act on. Color or an icon can reinforce it, but should not be the only signal. |
| 0:28–0:30 | For a hero that must stay stable as mobile browser chrome moves, consider a minimum size based on the small viewport. For deliberately dynamic panels, keep the dynamic viewport convention. Neither choice should clip grown or translated content. |
| 0:31–0:32 | On a saturated background, compare a subtle hue-related shadow with the default neutral shadow. Drop it if the edge already reads clearly. |
| 0:33–0:37 | In large display quotes, try moving the opening quotation mark outside the text edge. Keep the quote semantic and confirm the mark stays visible when the text wraps. |

Start with the problems the user can feel: can they tab to the action, read the status without color, and use the page without sideways scrolling? Check appearance at the same width before and after each fix. Verify share metadata in a real preview or the rendered document head; a screenshot of the site can't test it.
