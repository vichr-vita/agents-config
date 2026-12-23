---
name: research
description: Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Also reports what people have been saying about a tool, product, or topic lately, with dated sources. Use when the user wants a topic researched, docs or API facts gathered, recent opinion checked, or reading legwork delegated to a background agent.
---

Spin up a **background agent** to do the research, so you keep working while it reads. Start it with a fresh context window.

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Save it where the repo already keeps such notes; match the existing convention, and if there is none, put it somewhere sensible and say where.

## When the question is about recent opinion

Questions such as "what are people saying about X lately" or "is X still any good" need community sources beside the primary ones. The steps above still apply, with these changes:

- **Window.** Use the last 30 days unless the user gives a period, and state it with exact dates.
- **Dates.** Give every source its publication date, read from the page itself when the search result does not show one. An undated page supports no claim about what is recent. Label anything older than the window as background.
- **Order of search.** Start with release notes, the issue tracker, and the vendor's own statements, opened directly because search summaries lag behind them. Then read community sources that allow automated access: Hacker News through its public search API, GitHub issues and discussions, the project's forum, and dated blog posts. When X is also an ordinary word, search it together with a related term and drop hits about something else.
- **Facts and opinion.** Primary sources settle facts such as versions, prices, and whether a bug is fixed. Community posts show experience and opinion. When they disagree on a fact, report the primary source and say that users report otherwise.
- **Weight.** Upvotes and views measure reach, not truth. Trace posts back to their origin and count all copies of one origin as one source. Comments under one thread are one conversation, so say when most of the evidence comes from it. Point out affiliate links, sponsorship, and authors writing about their own product.
- **Quotes.** Use a few short comments at most, each with its link and date.
- **Gaps.** Use only what is public without a login, cookie, or paid key, under the tool's own identity. The configured `gh` CLI is fine for GitHub. When a site or the search tool refuses access, name that place as a gap and move on. Mirrors, archives, and imitated browsers are ways around a refusal, so they are out too. A gap is not evidence that nobody is talking.
- **Answer.** Lead with what matters most to someone using X, not with the loudest post. If the window holds little evidence, say so. Answer a quick question in chat, and write the file only when the user wants to keep the findings.
