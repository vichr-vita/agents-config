---
name: reporting
description: House style for reports the user (Vít) reads, such as findings, summaries, plans, comparisons, status pages, and mocks rendered as HTML, Markdown, an Artifact, or a Planpost page. Use when the report's reader is the user, or to draw a diagram for any reader.
---

# Reporting

A report is a rendered document about work: something to read and act on, not shipped UI. Decide its reader before styling it.

## Pick the style by reader

- **Vít is the reader**: apply the house style below. This covers Planpost write-ups, Artifacts, and HTML previews made to show Vít results.
- **Someone else is the reader** (a team, a client, a reviewer, a public audience): use the project's design language, as the global visual rules describe. The house style is Vít's preference and stays out of their documents.

When a report is for both Vít and others, it is for others.

Before drawing boxes and arrows for any reader, read [diagrams](references/diagrams.md). The house style below still applies only when Vít is the reader.

## House style

- Dark mode only: true black `#000` background and white primary text. Dark gray is for secondary surfaces, rules, and accents. When a host's page contract asks for light and dark themes, give both the same dark values.
- Information-dense: lead with the result, then the evidence. Use tables for tabular data and short lists for parallel items. Skip the hero.
- Group content with headings, spacing, and hairline rules. Leave out decorative cards, pills, badges, and boxed chrome.
- Each section starts with its heading. Put no light-gray subtitle or eyebrow line above it.
- Minimal copy, written with the `unslop` skill. No em dashes.

Where a report is published comes from the `html-communication` skill or the host tool, not from this skill.
