---
name: table-design
description: Design UI data tables so rows read at a glance and say what to do next. Use when designing, building, or reviewing a table or data grid in a UI, such as an HTML table or TanStack Table, including its mobile layout.
---

# Table design

A table is a scan surface. The reader runs an eye down the rows looking for the ones that matter to them, and every column, label, and button either helps that scan or slows it.

These rules cover tables in application UIs. Markdown tables in replies and tables in CLI or TUI output are out of scope.

When building or changing a table, apply every rule. When asked to review one, report violations rule by rule before changing anything. When a rule does not fit, say why.

## The act-to-compare scale

Place the table on one scale. At one end, the reader **acts** on each row: clients, tickets, orders. At the other, the reader **compares** rows: prices, benchmarks, specs. Toward the act end, columns turn into exceptions and to-dos. Toward the compare end, every column the comparison needs survives.

Rules 2 and 3 fade out toward the compare end. The rest apply everywhere.

## Rules

1. **One entity, one cell.** Merge columns that describe the same thing into one cell with a primary and a secondary line. Name and email become one "Client" cell; programme and "Week 5 of 8" become one "Programme" cell. Give people and organizations an avatar: their real image when the data has one, initials otherwise. Other rows, such as transactions, logs, and jobs, get no avatar.

2. **Show exceptions, not the norm.** Drop a column whose value is the same in most rows, such as a status that reads "Active" almost everywhere. Show the unusual value inline in the row it affects ("Paused until 23 Nov" under the programme). A blank cell means normal.

3. **Name the next action, not just the problem.** Replace each alert label with the action that resolves it. "Missed push" becomes an "Add push again" button, and "New clip" becomes "Reply to clip". Group these in a "To do" column that stays empty when nothing is due.

4. **Visible actions are the frequent ones.** Keep only the actions people take on most visits visible in the row. Move rare and destructive actions, such as edit and delete, into a per-row overflow menu. Make the identity cell a real link to the record, and let a mouse click anywhere else on the row follow that link, so "View" needs no button.

5. **Find and narrow.** Add a search field over the identifying text and filters that match what the reader scans for, with counts: "All 8", "Needs you 5". Summarize the set under the title ("Seven active, one paused").

6. **Fit the phone.** The page never scrolls sideways. Act-end tables render each record as a stacked block below the width where the columns fit: identity, then the merged secondary lines, then the to-do actions, with the overflow menu at the top right. Drop details that only matter at desk width. Compare-end tables stay a real table on mobile with the identity column plus the one or two most-compared columns, and a selector swaps which metric is shown.

7. **Basics.**
   - Right-align numbers and set them in tabular figures.
   - Keep the header row sticky while the body scrolls.
   - Make the columns people compare sortable.
   - Give an empty table a line saying what to do next, and give a filtered-to-nothing table a clear-filters action.
   - Add checkbox selection only when a real bulk action exists.

## Visual style

Exceptions render as colored text with an icon. To-do actions are text buttons with an icon. Mobile blocks are separated by hairline dividers. Use no tinted pill badges, and give blocks no border, background, or shadow.

## Implementation

Use the project's table library and the same row model for every layout.

- A merged cell is one column with a custom cell renderer, not two columns with one hidden.
- The mobile layout renders the row model through a stacked-block component instead of hiding cells with CSS.
- Search and filters run through the library's filtering state, so the filter counts stay correct.

## Checks

Render the table with realistic data, including a long name, an empty to-do, and one exceptional row, at desktop width and at 375 px. Confirm the following:

- Rows that need attention stand out within a second.
- No column repeats one value down the page.
- Every visible row button is one people press often.
- Nothing scrolls sideways.
