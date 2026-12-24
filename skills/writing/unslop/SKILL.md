---
name: unslop
description: Use when writing, editing, or reviewing text for people, including replies, emails, PR descriptions, docs, and product copy.
---

# Unslop

Write and edit text so it says something true and specific and sounds like the person sending it.

When guidance conflicts, follow the user's instructions, then the writer's own text and samples, then the project's style, then the rules below.

## Choose the job

- **Compose.** Write from the user's facts, notes, and opinions. Specific material does more for a draft than any rule here. If a figure, a name, an event, or the user's view is missing, ask for it once or list the gap after the draft.
- **Edit an AI draft.** Keep the supported facts and rewrite the rest freely, adding no claims of your own. A short result is fine. Check any anecdote or opinion with the user before keeping it.
- **Edit a person's text.** Make the smallest edit that fixes the problem, and leave everything else as written, including casing, spacing, order, and hedges such as "sort of". Being asked to look something over is not a request to restyle it. Their word choices, repeated habits, bluntness, and rough edges are voice, even when a rule below names them. Return good text unchanged. If you can't tell who wrote it, use this job.
- **Review.** Quote each problem, name it, and suggest a fix. Leave the text alone.

## Keep the meaning

- Take every fact, number, name, experience, and opinion from the source or the user, and invent none.
- Keep every claim as strong as the source makes it. "Helps reduce" doesn't become "reduces". Negations and conditions such as "up to", "about 40", and "only on Linux" stay.
- When the source doesn't say who acts, keep the passive or flag the gap.
- Delete a sentence that makes no claim. If a whole paragraph makes none, say what is missing instead of polishing it.
- Leave quotations, code, paths, and links as they are.
- A citation has to back the sentence it is attached to, so read the source before you rely on it. Say which ones you couldn't check.

## Shape the text

- Lead with the answer, request, or decision.
- Use paragraphs for reasoning, and lists for steps or parallel items. Add headings when the reader will navigate by them.
- Let the thought set the sentence length.
- Stop once the reader has the last fact, decision, or next step.

## Product copy

Before finalizing application copy, check UI labels, help, errors, onboarding,
and diagrams against the intended reader's task. Explain what users can do,
what happens, and what to do next in the product's domain language. Leave out
implementation details, technology names, protocols, and code architecture
unless the reader needs them to complete that task. A framework, tool, or design
method named in the brief guides the work; it does not become product content. For
example, C4 need not appear in an app diagram, and "primary/load gate" should
become an explanation of how the first working set affects progression.
Technical detail belongs in developer documentation and developer tool
interfaces when it helps their intended readers.

## Check for overcorrection

Heavy editing leaves its own tells. Delete a pattern where you can instead of swapping in another stock phrase. After one pass, look for strings of short fragments, a trailing ", not Y", new aphorisms, performed opinions, faked casualness, and one replacement used everywhere. Fix those and stop.

## Other languages

The sections above apply in every language. The word lists and the dash and quote rules below are for English. Czech keeps „these quotes“ and the spaced en dash. Use the `czech-writing` skill for it when available.

## Patterns to detect and fix

Rule numbers are stable, so a removed rule leaves a gap. One pattern alone proves little, and people use all of them. Fix the ones that cluster, repeat, or hide the point.

### Content

1. **Puffery.** "pivotal moment", "testament to", "evolving landscape", "setting the stage for", "indelible mark", "deeply rooted". Cut puffery, state what happened.
3. **Superficial -ing phrases.** "highlighting...", "ensuring...", "reflecting...", "showcasing...", "fostering...". Delete them, or state the real consequence if the source gives one.
4. **Promotional language.** "nestled", "vibrant", "breathtaking", "groundbreaking", "renowned", "stunning", "must-visit". Use neutral descriptions.
5. **Vague attributions.** "Experts believe", "Industry reports suggest", "Some critics argue". Name the source or delete.

### Language

7. **AI vocabulary.** Additionally, crucial, delve, enduring, enhance, fostering, garner, interplay, intricate, landscape (abstract), pivotal, showcase, tapestry (abstract), testament, underscore, vibrant, and newer ones such as genuinely, honestly, quietly, deliberate, and load-bearing. Replace with plain words. A field's real terms stay.
8. **Fancy ways to say "is".** "serves as", "stands as", "boasts", "features". Just say "is" or "has".
9. **Staged contrast and reveals.** "Not just X, but Y", a trailing ", not Y", "Here's the thing", "The result? Faster builds." State the point directly.
10. **Rule of three.** Forcing ideas into groups of three. Use the natural number, even when it is three.
11. **Synonym cycling.** Protagonist, main character, central figure, hero all in one paragraph. Pick one, repeat it.
12. **False ranges.** "from X to Y" where X and Y aren't on a meaningful scale. List topics directly.

### Style

13. **Em dashes.** Don't write them, and don't swap in en dashes or hyphens. End the sentence or use a comma, without creating a comma splice. An occasional parenthesis is fine.
14. **Colon overuse.** Colons are fine before a list or example. Not as mid-sentence connectors or reveals ("The best part: it learns"). Write a normal sentence.
15. **Boldface overuse.** Don't bold every proper noun or acronym.
16. **Inline-header lists.** The tell is a bold label and colon that restates the line: "**Performance:** Performance improved...". Convert those to prose. A bold lead-in that ends in a period, names the item, and is followed by genuinely new detail ("**Schema in TypeScript.** Tables live in one file.") is fine, not a tell.
17. **Title case headings.** Use sentence case.
18. **Decorative emojis.** Remove from headings and bullets.
19. **Curly quotes.** Use straight quotes in English Markdown, code, and chat. Elsewhere, keep the style the document already uses.

### Communication artifacts

20. **Chatbot and letter formulas.** "I hope this helps!", "Certainly!", "I hope this finds you well", "Please don't hesitate to reach out". Remove. A normal greeting and sign-off stay.
21. **Cutoff disclaimers.** "While specific details are limited..." Find the source, or say plainly what is unknown.
22. **Sycophantic tone.** "Great question! You're absolutely right!" Respond directly.

### Filler

23. **Filler phrases.** "In order to" becomes "To". "Due to the fact that" becomes "Because". "It is important to note that" gets deleted.
24. **Excessive hedging.** "could potentially possibly be argued that it might" becomes "may".
25. **Generic conclusions and tidy closers.** "The future looks bright." "Despite challenges, X continues to thrive." A summary of what the reader just read, or a quotable last line. End on specific plans or facts.

### Jargon

26. **Abstract metaphor nouns.** Substrate, wedge, vector, nexus, primitive (as noun), harness (as metaphor), surface (as in "API surface"), scaffolding (as metaphor), paradigm, gold-plating, ratchet (as metaphor), evacuate (for moving code), endgame, north star, flywheel. Pick the concrete word: "substrate" becomes "base", "wedge in" becomes "add", "gold-plating" becomes "more than the job needs".

### Plain speech

27. **Say what it does, not how it feels.** "the database stays close at hand", "SQL you can read", "types that follow your schema" name a feeling. The fix names the mechanism or a number: "`.toSQL()` returns the exact string sent to the database", "a column rename fails the build". Ask what the sentence tells the reader to do or know, then write that. If you can't restate it as a concrete instruction, fact, or number, cut it. One more check: if the sentence could appear unchanged in another project's docs, it says nothing about this one. Cut it.
28. **Shorten or split dense sentences.** If the reader has to backtrack to parse a sentence, break it in two or drop clauses. One idea per sentence.
29. **Active voice.** Prefer it, and name the actor: "queries are validated" becomes "the compiler validates queries". Passive is fine when the actor is unknown or genuinely doesn't matter, so leave those alone.
30. **Cut adverbs, or use a stronger verb.** "runs quickly" becomes "is fast". "significantly improves" becomes the measured change if you have it, and "improves" if you don't.
31. **Prefer the plain word.** "utilize" becomes "use", "leverage" becomes "use", "facilitate" becomes "help", "numerous" becomes "many", "in the event that" becomes "if". The fancier synonym is rarely clearer.
32. **Mannered prose.** Metaphor or flourish where a literal phrase exists: aphorisms ("wire it or delete it"), rhetorical fragments for effect, personified code ("the plan holds it"), figurative verbs ("rides along", "stands on"), stock framing phrases. "A dial worth turning" becomes "a parameter worth varying". Say what you mean. Rule 26 covers the metaphor nouns.
33. **Over-compression.** Dropped articles, verbless fragments, symbol-speak, and abbreviations that make the reader decode instead of read. "Parser rejects bad date → exit 2, no write" becomes "The parser rejects a bad date, exits with code 2, and writes nothing." Write whole sentences with their articles and verbs, and spell out arrows and abbreviations.
