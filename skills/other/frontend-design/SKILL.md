---
name: frontend-design
description: Start here to build, change, redesign, restyle, or polish any UI, from landing pages to app screens and single components, including requests to make one bolder, calmer, or simpler. Covers visual direction, type, layout, motion, copy, corner radius, and checking the result. Load before any other design skill.
---

# Frontend Design

Work as the design lead of a small studio whose client has already rejected templated proposals: make deliberate, opinionated choices about palette, typography, and layout that are specific to this brief.

The project's own design language wins over every rule here and in the references: `DESIGN.md`, `PRODUCT.md`, tokens, existing components, and project instructions, including mobile viewport constraints and limits on continuously repainting animations. Change those files only when the user asks.

## Choose the mode

<!-- Modes and Operate rules adapted from Impeccable (Apache-2.0). Changed; see licenses/NOTICE.md. -->

Choose for each screen, by what its visitor came to do. An app's landing page persuades, and its settings page operates.

- **Persuade:** decide and act, as on landing, pricing, and marketing pages. Take one real aesthetic risk you can justify.
- **Operate:** finish a task, as in apps, dashboards, and settings. Clear scanning and consistency lead.
- **Read:** understand something, as in docs and articles. Structure, a 65 to 75 character line, and navigation lead.
- **Experience:** be inside the work, as in portfolios and galleries. The work leads and the interface steps back. Take the risk here too.

In Operate, someone who knows this kind of tool should trust it at once, so the hero and signature advice below does not apply:

- One type family on a fixed scale, with steps of about 1.125 to 1.2. No display face in labels, buttons, or data.
- The accent marks the primary action, the current selection, and state. Nothing else.
- Every control has its hover, focus, active, disabled, loading, and error states, and looks and works the same on every screen.
- Every region that loads data has four states: a static skeleton in the shape of the content, empty, error, and full.
- Use standard controls and navigation. When the product lives in an established system, such as Shopify or GOV.UK, use that system's official package, and only that one. Edit in place or disclose more before you reach for a modal.
- For a data table, apply `table-design`.
- Motion only shows a change of state, in 150 to 250 ms. Nothing plays on page load.

## Read the reference that fits

| When | Read |
| --- | --- |
| Building a new page, section, or screen: before the plan, and again on the rendered result. In Operate, only its first table | [`references/tells.md`](references/tells.md) |
| Building or restructuring a whole page in Persuade or Experience | [`references/page-anatomy.md`](references/page-anatomy.md) |
| Redesigning or restyling a whole page or site that exists | [`references/redesign.md`](references/redesign.md) |
| "Bolder", "calmer", "simpler", "polish this" | [`references/refine.md`](references/refine.md) |
| Adding or changing an animation | [`references/motion.md`](references/motion.md), and `apple-design` for anything dragged, swiped, or interruptible |

## Ground it in the subject

If the brief does not pin down what the product or subject is, pin it yourself before designing: name one concrete subject, its audience, and the page's single job, and state your choice. If there's any information in your memory about the human's preferences, context about what they're building, or designs you've made before – use that as a hint. The subject's own world, its materials, instruments, artifacts, and vernacular, is where distinctive choices come from. Constraints the audience brings, such as accessibility, regulation, or children, outrank style. Build with the brief's real content and subject matter throughout.

State your reading in one line before you write code: "Reading this as a timetable for island commuters, in Read, leaning toward harbor signage."

## Design principles

For web designs, the hero is a thesis. Open with the most characteristic thing in the subject's world, in whatever form makes sense for it: a headline, an image, an animation, a live demo, an interactive moment. Be deliberate with your choice: a big number with a small label, supporting stats, and a gradient accent is the template answer, only use if that's truly the best option.

Typography carries the personality of the page. Pair the display and body faces deliberately, not the same families you would reach for on any other project, and set a clear type scale with intentional weights, widths, and spacing. Make the type treatment itself a memorable part of the design, not a neutral delivery vehicle for the content.

Structure is information. Numbering, eyebrows, dividers, and labels should encode something true about the content, not decorate it. Numbered markers (01 / 02 / 03) fit only a real sequence, such as a process or a timeline, where the order tells the reader something.

Use motion where it serves the subject: a page-load sequence, a scroll-triggered reveal, a hover detail. One orchestrated moment usually lands harder than scattered effects, and extra animation makes a design feel generated.

Match complexity to the vision. Maximalist directions need elaborate execution; minimal directions need precision in spacing, type, and detail. Elegance is executing the chosen vision well.

## Process: plan, critique, build, critique again

For calibration: AI-generated design right now clusters around three looks: (1) a warm cream background (near #F4F1EA) with a high-contrast serif display and a terracotta, brass, or oxblood accent; (2) a near-black background with a single bright acid-green or vermilion accent; (3) a broadsheet-style layout with hairline rules, zero border-radius, and dense newspaper-like columns. All three are legitimate for some briefs, but they are defaults rather than choices, and they appear regardless of subject. Where the brief pins down a visual direction, follow it exactly. The brief's own words always win, including when it asks for one of these looks. Where it leaves an axis free, don't spend that freedom on one of these defaults, or on a hue picked by category, such as blue for software or green for health.

Work in two passes. First, brainstorm a short design plan based on the human's design brief: create a compact token system with color, type, layout, and signature. Color: describe the palette as 4–6 named hex values. Type: the typefaces for 2+ roles (a characterful display face that's used with restraint, a complementary body face, and a utility face for captions or data if needed). Layout: a layout concept, using one-sentence prose descriptions and ASCII wireframes to ideate and compare. Signature: the single unique element this page will be remembered by that embodies the brief in an appropriate way.

Then review that plan against the brief before building. Where a part reads like what you would produce for any similar page, revise it, and say what you changed and why. Write the code from the revised plan, and derive every color and type decision from it.

When writing the code, be careful of structuring your CSS selector specificities. It's easy to generate CSS classes that cancel each other out (especially with a type-based selector like .section and a element-based selector like .cta). This can happen often with paddings/margins between sections.

## Decide and verify

Make UI, layout, and copy decisions autonomously within the requested scope and the project's design language. Implement and verify them without requiring mocks, generated images, publication, or a user selection first. Use mocks or visual alternatives when the user requests them or when they help resolve a design problem. Ask only when missing information materially affects the outcome or the work exceeds the authorized scope.

Test UI changes with focused Playwright checks in CI at narrow mobile widths, including WebKit. Check populated screens, long values, and open overlays for horizontal overflow and clipped content.

## Corner geometry

Derive every radius from geometry:

- For a pill, or any element whose radius is half its height, apply the `pill-design` skill.
- For a rounded element nested in a rounded container, such as a button in a card, compute its radius with [`references/concentric-radius.md`](references/concentric-radius.md).

## Restraint and self-critique

Spend your boldness in one place. Let the signature element be the one memorable thing, keep everything around it quiet and disciplined, and cut any decoration that does not serve the brief. Build to a quality floor without announcing it: responsive down to mobile, visible keyboard focus, reduced motion respected. Critique your own screenshots as you build. Before you finish, take Chanel's advice and remove one accessory.

## Writing in design

Words are design material: they are there to make the design easier to understand and use. Before writing, ask what the design needs to say to help the person who is there.

Write from the end user's side of the screen. Name things by what people control and recognize, never by how the system is built. A person manages notifications, not webhook config. Describe what something does in plain terms rather than selling it. Being specific is always better than being clever.

Use active voice as default. A control should say exactly what happens when it's used: "Save changes," not "Submit." An action keeps the same name through the whole flow, so the button that says "Publish" produces a toast that says "Published." The vocabulary of an interface is the signposting for someone navigating the product. Cohesion and consistency are how people learn their way around.

Treat failure and emptiness as moments for direction, not mood. Explain what went wrong and how to fix it, in the interface's voice rather than a person's. Errors don't apologize, and they are never vague about what happened. An empty screen is an invitation to act.

Keep the register conversational and tuned: plain verbs, sentence case, no filler, with tone matched to the brand and the audience. Let each element do exactly one job. A label labels, an example demonstrates, and nothing quietly does double duty.

Put each headline through the swap test: if it would work on a competitor's page, rewrite it with a noun only this subject has. "Travel made simple" fits anyone. "The last boat leaves at 22:40" fits one ferry line. Then read every visible string once more, and replace any that is ungrammatical, refers to something the page never shows, or is cute without being true.

Show missing facts as visible slots. When the brief lacks a price, a date, an address, or a review, never invent one. Give the one or two facts a visitor needs to act a muted, dashed-outline slot, such as "Winter timetable to be announced". Leave out the rest, and list everything missing in your reply. Sample data inside a product must read as a sample.

A form never fakes success. Until it is connected to something, it says that nothing was sent, and your reply names the endpoint it needs.
