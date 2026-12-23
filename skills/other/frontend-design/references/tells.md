<!-- Adapted from Leonxlnx/taste-skill and Hallmark `gates.md` (both MIT). Changed; see ../licenses/NOTICE.md. -->
# Tells

Patterns that make a page look generated. Check the plan against them before building, and the rendered page before finishing.

**Waive** says whether a reason can keep the pattern. `Yes` means the project's design language, the brief, or the subject can justify it: write that reason, specific to this page, in one line of your reply. `No` marks a fault in correctness, access, or honesty, so fix it.

## Every screen

| Tell | Fix | Waive |
| --- | --- | --- |
| Purple-to-blue or cyan-on-dark gradients, gradient text, glows, blurred color blobs | Solid ink on neutral ground. Shadows are small, offset, and tinted to the background | Yes |
| A framework's stock palette, or a component library in its default state | Set colors, radii, shadows, and type to the project | Yes |
| Several accents, or an accent that changes between sections | One accent, calm enough to sit with the neutrals, meaning the same thing everywhere | Yes |
| A section that flips between light and dark mid-page | One theme for the whole page, with tints inside it | Yes |
| A second theme that was never checked | Color tokens by role, with the same hierarchy and contrast verified in both themes | No |
| Text under 4.5:1 contrast, or 3:1 from 24 px: button labels, placeholders, form labels, text over photos | Change the pair, or put a scrim behind it | No |
| Inter or a system face as the display face by reflex | A face chosen for the subject. A neutral face fits Operate or a public-service brief | Yes |
| A serif because the brief sounds creative or premium; Fraunces or Instrument Serif by reflex | A sans, unless the subject is a publication or heritage and you can say why this serif fits it | Yes |
| One headline word in a second family, italics, or color; a headline split by `<br>` and italics | Set the headline one way. When a word needs emphasis, use weight or italic of the same face | Yes |
| Italic display type clipped at its descenders; stacked capitals that touch | `line-height` of 1.1 or more for italics and 1.0 or more for capitals, with a little bottom padding | No |
| Small tracked capitals; monospace labels for text that is not code or figures | The body face, one step smaller, in sentence case | Yes |
| Cards everywhere, a card inside a card, an icon tile above every heading, a thick colored side stripe | Spacing and alignment. A card means real elevation | Yes |
| Corner radii with no rule behind them | One documented scale, applied everywhere | Yes |
| A line above and below every row; crosshair and hairline grids as decoration | A divider between groups only | Yes |
| Status dots on everything; middle dots between every item; an arrow on every link | A dot for a real state. Line breaks, columns, and a verb for the rest | Yes |
| Hand-drawn icons, mixed icon families, emoji as icons | The project's icon library, in one stroke width | Yes |
| A placeholder standing in for a label | Label above the field, help and error text below it | No |
| Full-height sections in `100vh` or `h-screen` | `min-height: 100dvh` | No |
| A multi-column layout with no written phone version | Declare the one-column version in the same component | No |
| The same gap between all sections; a heading as close to the text above it as to its own | Vary the gaps with the content, and leave more space above a heading than below it | Yes |

## Pages that persuade

| Tell | Fix | Waive |
| --- | --- | --- |
| A hero that does not fit the first screen | At most two headline lines and 20 words below it on desktop, with the action visible. Plan type and picture sizes together, and shrink type or cut copy | Yes |
| A crowded hero: tagline under the buttons, trust strip, price teaser, avatar row | At most four text elements: an optional label, headline, sentence, actions. The rest moves below | Yes |
| A hero floating halfway down, with more than 6rem of top padding | Larger type or picture | Yes |
| A centered headline over a dark gradient; a color blob where a picture belongs | Show the subject. Center only when the message itself is the design | Yes |
| Three equal feature cards; hero, features, call to action, footer in that order | The arrangement and order the content asks for | Yes |
| The same section layout twice, or three picture-and-text splits in a row | Change the composition. Eight sections need at least four | Yes |
| A label above every heading | At most one per three sections, the hero included. The heading is enough | Yes |
| Numbered labels, `01 / 4` counters, "Stage 1" | Name the step or topic itself | Yes |
| A big heading left with a small paragraph floating right | Stack them | Yes |
| A bento grid with empty cells, or only white text tiles | Exactly as many cells as items, two or three of them carrying a picture, pattern, or tint | Yes |
| Navigation on two lines, or taller than 80 px on desktop | Shorten the labels, or use a menu | Yes |
| A button label that wraps; two labels for one action, such as "Contact us" and "Let's talk" | Three words or fewer, and one label per action across the page | No |
| A long list or spec sheet with a line under each row; comparison bars on filled tracks | Two or three groups, or the top few with a link to the rest. Numbers instead of bars | Yes |
| A logo wall inside the hero, set as plain text, or captioned by industry | Its own strip below the hero, with real logos only | Yes |
| Invented proof: metrics, reviews, customers, stock counters, precise specs | A fact the user gave, a marked slot, or nothing | No |
| A product mocked up from styled boxes, with drawn browser bars, fake terminals, and version footers | A real screenshot, a working component, or no preview | No |
| Drawn illustrations of objects and scenes; pictures laid under labels; photo credits as decoration | Pictures as in [page-anatomy.md](page-anatomy.md), with a plain caption below. Credit real photographers only | Yes |
| Version badges, build numbers, city and weather strips, "BRAND. MOTION." lines, rotated text, scroll cues, custom cursors | Delete them, unless a real launch or place makes them facts | Yes |
| The same price, date, or claim repeated in four sections | Say it once, where it does work | Yes |
| Copy clichés: Jane Doe, Acme, "Elevate", "Seamless", "Quietly trusted by", "From the field", a sentence explaining the section, quotes over three lines | Plain statements in the subject's own words. Quotes carry a name and a role | Yes |
