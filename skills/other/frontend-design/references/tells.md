# Tells

Patterns that make a page look generated. Check the plan against them before building and the rendered page before finishing. When the brief asks for one of these, build it well.

## Every screen

| Tell | Fix |
| --- | --- |
| Purple or blue glow, neon shadows, gradient text on large headings | Solid ink on neutral ground. Shadows are small, offset, and tinted to the background |
| A component library in its default state | Set its radii, colors, shadows, and type to the project |
| Several accents, or an accent that changes between sections | One accent, calm enough to sit with the neutrals, meaning the same thing everywhere |
| A section that flips between light and dark mid-page | One theme for the whole page, with tints inside it |
| A second theme that was never checked | Color tokens by role, with the same hierarchy and contrast verified in both themes |
| Text under 4.5:1 contrast, or 3:1 from 24 px: button labels, placeholders, form labels, text over photos | Change the pair, or put a scrim behind it |
| Inter as the display face by reflex | A face chosen for the subject. Inter fits a neutral or public-service brief |
| A serif because the brief sounds creative or premium; Fraunces or Instrument Serif by reflex | A sans, unless the subject is a publication or heritage and you can say why this serif fits it |
| A headline word in a second family, or a headline split by `<br>` and italics | Set the headline one way. Emphasis uses weight or italic of the same face |
| Italic display type clipped at its descenders | `line-height` of 1.1 or more, with a little bottom padding |
| Small tracked capitals and monospace labels | The body face, one step smaller, in sentence case |
| Cards everywhere | Spacing and alignment. A card means real elevation |
| Corner radii with no rule behind them | One documented scale, applied everywhere |
| A line above and below every row; crosshair and hairline grids as decoration | A divider between groups only |
| Status dots on everything; middle dots between every item | A dot for a real state. Line breaks or columns for the rest |
| Hand-drawn icons, mixed icon families, emoji as icons | The project's icon library, in one stroke width |
| A placeholder standing in for a label | Label above the field, help and error text below it |
| Full-height sections in `100vh` or `h-screen` | `min-height: 100dvh` |
| A multi-column layout with no written phone version | Declare the one-column version in the same component |
| Custom mouse cursors | The system cursor |

## Pages that persuade

| Tell | Fix |
| --- | --- |
| A hero that does not fit the first screen | At most two headline lines and 20 words below it on desktop, with the action visible. Plan type and picture sizes together, and shrink type or cut copy |
| A crowded hero: tagline under the buttons, trust strip, price teaser, avatar row | At most four text elements: an optional label, headline, sentence, actions. The rest moves below |
| A hero floating halfway down, with more than 6rem of top padding | Larger type or picture |
| A centered headline over a dark gradient; a color blob where a picture belongs | Show the subject. Center only when the message itself is the design |
| Three equal feature cards | An arrangement the content asks for |
| The same section layout twice, or three picture-and-text splits in a row | Change the composition. Eight sections need at least four |
| A label above every heading | At most one per three sections, the hero included. The heading is enough |
| Numbered labels, `01 / 4` counters, "Stage 1" | Name the step or topic itself |
| A big heading left with a small paragraph floating right | Stack them |
| A bento grid with empty cells, or only white text tiles | Exactly as many cells as items, two or three of them carrying a picture, pattern, or tint |
| Navigation on two lines, or taller than 80 px on desktop | Shorten the labels, or use a menu |
| A button label that wraps; two labels for one action, such as "Contact us" and "Let's talk" | Three words or fewer, and one label per action across the page |
| A long list or spec sheet with a line under each row; comparison bars on filled tracks | Two or three groups, or the top few with a link to the rest. Numbers instead of bars |
| A logo wall inside the hero, set as plain text, or captioned by industry | Its own strip below the hero, with real logos only |
| Invented proof: metrics, reviews, customers, stock counters, precise specs | A fact the user gave, or nothing |
| A product mocked up from styled boxes, with fake terminals and version footers | A real screenshot, a working component, or no preview |
| Drawn illustrations and decorative SVGs | A supplied or generated picture, or a labeled empty slot |
| Labels laid over pictures; photo credits as decoration | A plain caption below. Credit real photographers only |
| Version badges, build numbers, city and weather strips, "BRAND. MOTION." lines, rotated text, scroll cues | Delete them, unless a real launch or place makes them facts |
| Copy clichés: Jane Doe, Acme, "Elevate", "Quietly trusted by", "From the field", a sentence explaining the section, quotes over three lines | Plain statements in the subject's own words. Quotes carry a name and a role |
