<!-- The depths and the wiring rule are adapted from Hallmark `redesign.md` (MIT). Changed; see ../licenses/NOTICE.md. -->
# Redesign

Work out what the existing site is worth before changing how it looks. The usual failure is treating a refresh as a new build.

## Choose how far to go

| Depth | Fits when | Stays | Changes |
| --- | --- | --- | --- |
| **Polish** | "Keep our look", "only fix what looks generated" | The system and the layout | Only the faults. Follow [refine.md](refine.md) |
| **Restyle** | Structure, content, and search ranking are sound | The layout | Color, type, radius, shadow, motion, controls: levers 1 to 4 below |
| **Full** | The visual debt is structural, such as no consistent system or a broken mobile layout | Content and wiring | The system and the composition |
| **New build** | The brand itself is changing, or the user asked to start from scratch | The facts | Everything else |

When the request does not say, take the lightest depth that solves the complaint, and name it in your reply. Do not blend depths: a polish that finds the idea wrong says so and recommends the full redesign. An existing `DESIGN.md` is the system at every depth.

## Audit first

Write down the current state before proposing changes:

- **Brand:** primary and accent colors, typefaces, logo treatment, radii.
- **Structure:** page tree, main navigation, and the paths that lead to a sale, booking, or sign-up.
- **Content:** what exists, what works, and what is filler.
- **Keep:** signature interactions, a recognizable hero, the voice of the copy.
- **Retire:** rows from [tells.md](tells.md), broken layouts, dead links, generic stock pictures, slow parts.
- **Search baseline:** ranking pages, titles, structured data, and social cards. Losing search traffic is the largest risk in a redesign.

## What stays

Change these only with the user's explicit approval:

- URLs, route slugs, and anchor IDs.
- The structure of the site and the labels in its main navigation.
- Form field names and order, because analytics and autofill depend on them.
- The logo and wordmark.
- Facts, claims, names, prices, dates, and quotes. Carry them over as found, add none, and list the doubtful ones in your reply.
- Legal, consent, and cookie text.

Keep these through the work:

- The brand's own colors, read from the project before you apply any color rule. A brand that is already purple stays purple.
- The voice of the copy. A visual refresh is not a rewrite.
- Focus states, alt text, keyboard paths, and contrast that already work.
- The wiring: links, handlers, IDs, test hooks, scripts, and the names analytics events depend on. Edit markup inside the component that owns it.

## Levers, in order

Stop as soon as the request is satisfied.

1. **Typography.** The largest visible gain for the least risk.
2. **Spacing.** Section padding and vertical rhythm.
3. **Color.** Calm the saturation and unify the neutrals. Keep the brand accent.
4. **Motion.** Small interactions on components that already exist.
5. **Hero and key sections.** Recompose the top of the page.
6. **Whole blocks.** Replace one only when it cannot be saved.
