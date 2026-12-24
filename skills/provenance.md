# Skill provenance

All skills and their supporting files are stored in this repository. This record documents their origins and attribution. It is not installed or loaded as skill instructions. Installation does not resolve or fetch upstream sources.

Keep historical source notes and credits here rather than in skill entrypoints or required references. Technical documentation links used to carry out a skill stay with its instructions. Available upstream licenses are included in each vendored skill directory.

| Skills | Classification | Source |
| --- | --- | --- |
| `cloudflare` | Vendored skill with local adaptation | [`cloudflare/skills`](https://github.com/cloudflare/skills/tree/41e0d19858946d18af9ee2c2feebbe2e11d829ff/skills/cloudflare) at `41e0d19858946d18af9ee2c2feebbe2e11d829ff`, including Cloudflare CLI guidance. `SKILL.md` is trimmed to a router; the need-to-product table and caching guidance moved into `references/map-*.md`. Added a DNS access rule, DNS triggers in the description, and made the dead `nextjs-on-cloudflare` link plain text. |
| `unslop` | Vendored skill with local adaptation | [`cursor/plugins`](https://github.com/cursor/plugins/tree/2776ddd2355d6d6c8747d3964600f28daf62f049/pstack/skills/unslop). The local text derives from the first pstack version (May 2026) and adds the Product copy section. Rules 32 and 33 were added from `2776ddd2355d6d6c8747d3964600f28daf62f049`. Rechecked on December 24, 2026 against [`3f7f415a493a0d5d42c8a178469f0146e8e7f6a1`](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/unslop), which dropped the "Adding soul" section and shortened every rule. The local text also drops that section and rules 2 and 6 and takes the note that rule numbers are stable, but it keeps the longer rules. The sections on choosing the job, keeping the meaning, shaping the text, overcorrection, and other languages are local. Their other sources are listed under [unslop sources](#unslop-sources). |
| `prompt-master` | Vendored skill with local adaptation | [`nidhinjs/prompt-master`](https://github.com/nidhinjs/prompt-master/tree/b9f82f6173b93bc6a2663c131262aa49150ca045) at `b9f82f6173b93bc6a2663c131262aa49150ca045`, with the MIT license and without the README. Rewrote the description so it triggers only on prompts the user will paste into an AI tool. Added the Local precedence section: the model-routing skills win over its model advice, version and parameter claims need a check against current documentation, `writing-for-agents` covers agent documents, and `unslop` covers prose around the prompt. Removed the emoji from the output line. The reference files are unchanged. |
| `copywriting` | Vendored skill with local adaptation | [`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills/tree/52e78c716af775e50b80f72025413872aa0b09b5/skills/copywriting) at `52e78c716af775e50b80f72025413872aa0b09b5` (release v2.14.65), with the repository's MIT license and without `evals/`. Rewrote the description for marketing copy only. Added the Local precedence section: `unslop` wins, and `ai-tells.md` wins over the phrase and formula lists. Banned em dashes at any length to match `unslop`. Removed pointers to skills that are not vendored (`copy-editing`, `cro`, `emails`, `offers`, `popups`, `ab-testing`, `seo-audit`, and the external `designskills` library), and replaced the `product-marketing.md` lookup, which another upstream skill writes, with a check for the project's own product documentation. Removed conversion figures cited from the upstream author's book and an unsourced "3×" result for SavvyCal. Moved credits to [copywriting sources](#copywriting-sources). |
| `research` | Vendored skill with local adaptation | [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills) at `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`, without upstream's `agents/openai.yaml`. The three steps are unchanged. Added the recent-opinion section and its trigger in the description. That section is original text. Its 30-day window and the reporting of unreachable sources were suggested by [`mvanhorn/last30days-skill`](https://github.com/mvanhorn/last30days-skill/tree/d95277f2d684b4004383158cd71772e82dfd5cdb), from which nothing was copied. |
| `triage`, `wayfinder`, `prototype`, `improve-codebase-architecture`, `codebase-design`, `domain-modeling`, `diagnosing-bugs`, `retro`, `writing-for-agents`, `grilling`, `grill-me`, `teach`, `setup-matt-pocock-skills` | Vendored upstream snapshots | [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills) at `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`, without upstream's `agents/openai.yaml` files. The skills here that set `disable-model-invocation` have a local `agents/openai.yaml` that keeps Codex from starting them on its own. `prototype` was unchanged from `959a8e9f1edc3adbe2f7e3054bb6fbefa6696260`. `setup-matt-pocock-skills/domain.md` points at `/grilling` because `grill-with-docs` is not vendored. `diagnosing-bugs` adds a model-check loop that points at `formal-verification`. |
| `tdd` | Vendored skill with local adaptation | [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills) at `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`. Added the failure-reason check and the evidence rule from [`cursor/plugins`](https://github.com/cursor/plugins/tree/2776ddd2355d6d6c8747d3964600f28daf62f049/pstack/skills/tdd). Added the keep-or-discard rule, its examples, and on-request coverage backfill, adapted from the article "AI and Test Economics" that the user pasted. Added the break-it check for backfilled tests, from the "able to fail" rule in pstack's `create-formal-verification-skill`. Added the "fix the code, not the test" rule from pstack's `tdd` at `0a7e681e52d45436846fd182ca728e7d5b5f7435`. |
| `ponytail`, `diagnosing-bugs`, `writing-for-agents`, `retro`, `typescript-coding` | Local additions adapted from pstack | [`cursor/plugins`](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills) at `0a7e681e52d45436846fd182ca728e7d5b5f7435`, MIT. `ponytail` gains rules from the principles redesign-from-first-principles, boundary-discipline, minimize-reader-load, model-the-domain, and make-operations-idempotent. `diagnosing-bugs` Phase 5 gains the legitimate-state test from fix-root-causes. `writing-for-agents` Pruning gains the enforce-before-prose rule from encode-lessons-in-structure. `retro` gains the lasting-lesson filter from `reflect`. `typescript-coding` gains type rules from type-system-discipline and `typescript-best-practices`, keeping ArkType as the default schema library. Outside `skills/`, `AGENTS.md` takes attack-the-premise, explain-the-number, build-the-lever with sequence-verifiable-units, migrate-callers-then-delete-legacy-apis, test-behavior-not-implementation, never-block-on-the-human (the Autonomy section, scoped to requested work so questions stay read-only), and the parts of `no-comments` and its `comment-sicko` agent that the local comment rules lacked: reshape before explaining, deleting commented-out code, encoding constraint comments, and checking suppressions. Its deletion of usage and `shortcut:` comments is left out, and `agents/adversarial-reviewer.md` takes the run-to-prove rule from `interrogate`. |
| `composition-patterns`, `react-best-practices`, `react-native-skills`, `react-view-transitions` | Vendored upstream snapshots | [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills/tree/063bee94c3f4df8453406c830b0a7df0f2860278/skills) at `063bee94c3f4df8453406c830b0a7df0f2860278`, from the matching directories under `skills/`. The `react-view-transitions` description is shortened. |
| `writing-guidelines` | Vendored skill with local adaptation | [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills/tree/063bee94c3f4df8453406c830b0a7df0f2860278/skills/writing-guidelines) at `063bee94c3f4df8453406c830b0a7df0f2860278`. Restricted the description and body to Vercel-specific docs, because the rules it fetches from [`vercel-labs/writing-guidelines`](https://github.com/vercel-labs/writing-guidelines) ask for curly quotes and bold labels with colons, which contradict `unslop`. |
| `web-design-guidelines` | Vendored upstream snapshot | [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills/tree/063bee94c3f4df8453406c830b0a7df0f2860278/skills/web-design-guidelines) at `063bee94c3f4df8453406c830b0a7df0f2860278` |
| `design-taste-frontend` | Vendored skill with local adaptation | [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill/tree/ce26fc25c0e5e8cab638f883de62d9a86ee5e45b/skills) at `ce26fc25c0e5e8cab638f883de62d9a86ee5e45b`, from `skills/taste-skill`, with the upstream license. Split into `references/`, removed emphasis markers and generic re-verification steps, and made the project's design language and the user's no-repaint-animation rule take precedence. |
| `awesome-design-md` | Vendored skill with local adaptation | [`aradotso/trending-skills`](https://github.com/aradotso/trending-skills/tree/2384a003145a59276aa204b10c47262aab65a3c9/skills/awesome-design-md) at `2384a003145a59276aa204b10c47262aab65a3c9`. Removed the outer Markdown code fence so agents can read its frontmatter and added local reference guidance. Bundled `design-md/`, README, and MIT license from [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md/tree/f6961238d5cddcf8042a74a70fc400ec67181abb) at `f6961238d5cddcf8042a74a70fc400ec67181abb`. |
| `rust-skills` | Vendored skill with local adaptation | [`leonardomso/rust-skills`](https://github.com/leonardomso/rust-skills/tree/fd2a861ab0406a4ac536a55274d14ea6fd1ca9c9) at `fd2a861ab0406a4ac536a55274d14ea6fd1ca9c9`, including the complete repository snapshot previously installed from the cache. `SKILL.md` is trimmed to a category index and task map, the per-rule listing and Cargo profile moved to `INDEX.md`, the description is shorter, and `checks/validate.py` and `checks/gen_index.py` target `INDEX.md`. Rule files are unchanged. |
| `frontend-design` | Local snapshot with local additions | Preserved from the existing harness configuration because no immutable upstream revision was recorded. Added the corner geometry section and `references/concentric-radius.md`, transcribed from an [Ariakit Instagram reel](https://www.instagram.com/reels/DgVq7kDSK1N/) on nested corner radii, checked December 4, 2026. The ease start at 1.25 × the container radius is read from the reel's graph, and the floor and unequal-gap rules are local choices. Formula measured in Chromium. |
| `handoff` | Local snapshot with upstream edits | Merged with the temporary-path and artifact wording from [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/productivity/handoff). Keeps the local list of objective, completed work, remaining work, and verification status. Added a local `agents/openai.yaml` that keeps Codex from starting it on its own. |
| `file-pr`, `leaving-pr-comments` | Vendored skills with local adaptation | [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack/tree/1085050f3baed1ac724caa4a8166145fb2ac88af/skills) at `1085050f3baed1ac724caa4a8166145fb2ac88af`. `file-pr` carries the PR title, branch update, and signature rules from the global instructions. |
| `babysit-pr` | Vendored skill with local adaptation | [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack/tree/1085050f3baed1ac724caa4a8166145fb2ac88af/skills) at `1085050f3baed1ac724caa4a8166145fb2ac88af`. Removed `pr-wait`, because T3 Code forbids that kind of waiting, and replaced rebasing with the global PR rules. |
| `full-stop` | Adapted skill | Combines `full-stop` and `full-send` from [`t3dotgg/tstack`](https://github.com/t3dotgg/tstack/tree/1085050f3baed1ac724caa4a8166145fb2ac88af/skills) at `1085050f3baed1ac724caa4a8166145fb2ac88af`. Uses `adversarial-reviewer` instead of `sol-loop`, never merges, and never force-pushes. |
| `correct` | Vendored skill with local adaptation | [`cursor/plugins`](https://github.com/cursor/plugins/tree/2776ddd2355d6d6c8747d3964600f28daf62f049/pstack/skills/correct) at `2776ddd2355d6d6c8747d3964600f28daf62f049`. Keeps the rule table in the README rather than the always-loaded instructions. Added a local `agents/openai.yaml` that keeps Codex from starting it on its own. |
| `formal-verification` | Vendored skill with local adaptation | [`cursor/plugins`](https://github.com/cursor/plugins/tree/e8c120c934bfba4e95da2644a9fa573181c92bff/pstack/skills) at `e8c120c934bfba4e95da2644a9fa573181c92bff`, merging `create-formal-verification-skill` into `SKILL.md` and `maintain-formal-verification-skill` into `maintain.md`, with the pstack MIT license. Model-invoked so `diagnosing-bugs` can reach it. Adds per-language tool defaults (TLA+/TLC, Kani, rapid, fast-check), makes the generated verify skill opt-in at `.claude/skills/verify-<area>/`, and drops `/statechart` and its Lean 4 mode. |
| `reporting` | Locally authored | House style for reports the user reads, moved out of the global visual rules so project work follows each project's design language. `references/diagrams.md` is adapted from [`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design/tree/aadb0331b392a43329d6bae45f5976e22a519a24/skills/diagram-design) at `aadb0331b392a43329d6bae45f5976e22a519a24`, MIT, with its notice in `references/diagrams-LICENSE`. The evidence procedure and claims ledger come from `references/type-architecture.md`, the limits and connector rules from `SKILL.md`, the arrow types from `references/type-sequence.md`, and the accessible SVG pattern from `references/primitives-core.md`. The format choice, phone-width canvas, colour rules, and render check are local. No icons, fonts, images, or scripts were taken. |
| `home-tailscale-network` | Locally authored | Added by this repository as an optional personal skill |
| `model-routing` | Locally authored | Built from Anthropic documentation: [Claude Code best practices](https://code.claude.com/docs/en/best-practices), [model configuration](https://code.claude.com/docs/en/model-config), [subagents](https://code.claude.com/docs/en/sub-agents), and [what a task costs on Opus 5.5](https://claude.dev/blog/what-a-task-costs-on-opus-5-5/), checked November 5, 2026. |
| `model-routing-openai` | Locally authored | Codex port of `model-routing`, built from the [Codex subagent docs](https://learn.chatgpt.com/docs/agent-configuration/subagents), Artificial Analysis and OrcaRouter GPT-6 benchmarks, and reports on the GPT-6.1 Terra system card, checked November 11, 2026. |
| `mental-contrasting` | Locally authored | Coaching workflow based on the user's copy of Andrew D. Huberman's *Protocols*, Learning Protocol 2. Book and WOOP sources are recorded below; Vikunja documentation stays in the working references. The book is not bundled. |
| `observability-logging`, `observability-tracing` | Vendored upstream snapshots | [`ci719/opencode-config`](https://github.deutsche-boerse.de/ci719/opencode-config/tree/dd2b692a31ebd86b751025ce66802ff12c4a02d1/skills) at `dd2b692a31ebd86b751025ce66802ff12c4a02d1`, from the matching directories under `skills/`. Imported without changes. |
| `ponytail`, `ponytail-review`, `ponytail-debt` | Vendored skills with local adaptation | [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail/tree/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills) at `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10` (plugin version 5.3.3), from the matching directories under `skills/`, with the MIT license. The plugin's hooks (session auto-activation, mode tracker, status band, task ledger) are not installed; AGENTS.md points coding tasks at `ponytail` instead. `ponytail` drops its comment rule so the AGENTS.md comment rule governs. `ponytail-review` merges upstream `ponytail-audit` behind a diff, path, or repo target and is user-invoked only, so plain review requests go to the harness `/code-review`. `ponytail-debt` is unchanged. `ponytail-help` and `ponytail-gain` are left out because they describe plugin hooks and benchmark figures. Added a local `agents/openai.yaml` that keeps Codex from starting `ponytail-review` on its own. |
| `apple-design` | Vendored skill with local adaptation | [`emilkowalski/skills`](https://github.com/emilkowalski/skills/tree/e8a175de22ae1e49370fc144c1f3bb9aeedf988d/skills/apple-design) at `e8a175de22ae1e49370fc144c1f3bb9aeedf988d`, with the MIT license. Replaced the canned initial response with guidance to follow the requested task and project UI constraints, and shortened the description. |
| `pill-design` | Locally authored | Rules and CSS transcribed from an [Ariakit Instagram reel](https://www.instagram.com/reels/DgQdaYhCFeA/) on pill button geometry, checked December 1, 2026, and measured in Chromium 155. |

The frontmatter descriptions of the skills an agent may choose on its own are local. They say only when to use the skill, so they differ from upstream even where a row above calls the skill unchanged or a snapshot.

Categories organize this repository only. Installed skill IDs remain flat and come from each skill's directory name.

Local attribution cleanup moves source appendices, author metadata, and promotional credits out of skill instructions and compiled guides. The upstream snapshots listed above identify the imported versions before these edits. License files and technical documentation links are preserved. Compiled `AGENTS.md` and `CLAUDE.md` copies from upstream are removed because `SKILL.md` and its reference files hold the same content. `awesome-design-md` also drops human install, preview, and contributing sections. `diagnosing-bugs` and `writing-for-agents` replace emphasis-based wording with concrete criteria.

## Attribution details

### Skill authors

| Skill directory | Upstream author |
| --- | --- |
| `composition-patterns` | vercel |
| `react-best-practices` | vercel |
| `react-native-skills` | vercel |
| `react-view-transitions` | vercel |
| `rust-skills` | leonardomso |
| `web-design-guidelines` | vercel |
| `writing-guidelines` | vercel |
| `understand` | Local skill that installs a pinned upstream runtime | [`KnowifyLab/Understand-Anything`](https://github.com/KnowifyLab/Understand-Anything/tree/526d0b2a29bb4d63855e4f11e1bb2d9f6d219370/understand-anything-plugin) release v2.10.6 at `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370`, MIT. The repository holds only `SKILL.md`, the upstream license, `agents/openai.yaml`, `scripts/setup.sh`, and `scripts/runtime.patch`. The local `agents/openai.yaml` keeps Codex, which ignores `disable-model-invocation`, from using the skill unless the user names it. The setup script fetches that commit, applies the patch, and builds from the upstream lockfile without lifecycle scripts. It copies the `understand` workflow, its eight agent prompts, and the core, viewer, dashboard, and Dart and Swift grammar packages. It leaves out the hooks, update check, auto-update, MCP server, and the other skills. The patch removes the update check, cloud promotion, auto-update options, worktree redirect, run-time package installation, graph queries, dashboard handoff, and Google Fonts. It also makes the workflow call `python3`, ignores `.ua` in Git, excludes common credential files, requires a Git repository for the scan, and makes the viewer refuse symbolic links and send a same-origin content security policy. |

The compiled React Best Practices and React View Transitions guides credit Vercel Engineering. The compiled Composition Patterns and React Native Skills guides use the byline "Engineering."

### Rust skills

This skill is an independent synthesis of official Rust guidance, well-known books, and patterns from widely-used crates. It is not affiliated with or endorsed by the Rust project or any crate author; the text and code examples are original.

**Official Rust documentation**

- [The Rust Reference](https://doc.rust-lang.org/reference/)
- [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/)
- [The Rustonomicon](https://doc.rust-lang.org/nomicon/) (unsafe code)
- [Rust 2024 Edition Guide](https://doc.rust-lang.org/edition-guide/rust-2024/)
- [The Cargo Book](https://doc.rust-lang.org/cargo/)
- [Standard library docs](https://doc.rust-lang.org/std/) and [release notes](https://doc.rust-lang.org/releases.html)

**Books & guides**

- [The Rust Performance Book](https://nnethercote.github.io/perf-book/), Nicholas Nethercote
- [Rust Design Patterns](https://rust-unofficial.github.io/patterns/), rust-unofficial
- [Rust Atomics and Locks](https://marabos.nl/atomics/), Mara Bos
- [Effective Rust](https://effective-rust.com/), David Drysdale

**Tooling**

- [Clippy lint documentation](https://rust-lang.github.io/rust-clippy/)
- [Miri](https://github.com/rust-lang/miri)

**Real-world codebases studied for idioms**

- ripgrep, tokio, serde, clap, polars, axum, cargo, hyper, bevy, rayon, and dtolnay's crates (thiserror, anyhow, syn)

This project is MIT-licensed. Referenced upstream materials remain under their own licenses (the official Rust docs and API Guidelines are dual MIT / Apache-2.0).

### composition-patterns bibliography

1. [https://react.dev](https://react.dev)
2. [https://react.dev/learn/passing-data-deeply-with-context](https://react.dev/learn/passing-data-deeply-with-context)
3. [https://react.dev/reference/react/use](https://react.dev/reference/react/use)

### react-best-practices bibliography

1. [https://react.dev](https://react.dev)
2. [https://nextjs.org](https://nextjs.org)
3. [https://swr.vercel.app](https://swr.vercel.app)
4. [https://github.com/shuding/better-all](https://github.com/shuding/better-all)
5. [https://github.com/isaacs/node-lru-cache](https://github.com/isaacs/node-lru-cache)
6. [https://vercel.com/blog/how-we-optimized-package-imports-in-next-js](https://vercel.com/blog/how-we-optimized-package-imports-in-next-js)
7. [https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast](https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast)

### react-native-skills bibliography

1. [https://react.dev](https://react.dev)
2. [https://reactnative.dev](https://reactnative.dev)
3. [https://docs.swmansion.com/react-native-reanimated](https://docs.swmansion.com/react-native-reanimated)
4. [https://docs.swmansion.com/react-native-gesture-handler](https://docs.swmansion.com/react-native-gesture-handler)
5. [https://docs.expo.dev](https://docs.expo.dev)
6. [https://legendapp.com/open-source/legend-list](https://legendapp.com/open-source/legend-list)
7. [https://github.com/nandorojo/galeria](https://github.com/nandorojo/galeria)
8. [https://zeego.dev](https://zeego.dev)

### Awesome Design MD

Skill by [ara.so](https://ara.so), Daily 2026 Skills collection.

- **Repo:** https://github.com/VoltAgent/awesome-design-md
- **VoltAgent Framework:** https://github.com/VoltAgent/voltagent
- **Discord:** https://s.voltagent.dev/discord
- **License:** MIT

### Unslop sources

Read on December 24, 2026. None of these skills is installed.

| Source | Licence | What `unslop` takes |
| --- | --- | --- |
| [`isatimur/de-slop`](https://github.com/isatimur/de-slop/tree/2cb3e73338cdec816a2342669f10b34cfed2fd2a) at `2cb3e73338cdec816a2342669f10b34cfed2fd2a` | MIT, notice in `LICENSE-de-slop` | Closely reused wording: keep claims as strong as the source, with its "helps reduce", "about 40", and "only on Linux" examples. Ideas: report empty text instead of polishing it, delete instead of replacing, and return good text unchanged. |
| [`TravinDSO/myvoice-skill`](https://github.com/TravinDSO/myvoice-skill/tree/cad3bd5011d2c0e219e45ab18ec26f21e859f4a5) at `cad3bd5011d2c0e219e45ab18ec26f21e859f4a5` | MIT, notice in `LICENSE-my-voice` | Closely reused wording: the colon reveal example and parts of the closers rule. Ideas: the writer's own habits outrank the rules, edit a person's text as little as possible, and treat text of unknown origin as the user's. |
| [`illien-dev/quiron`](https://github.com/illien-dev/quiron/tree/de8238aa70f4b64bc41f30145f3ad2ced74e9644) at `de8238aa70f4b64bc41f30145f3ad2ced74e9644` | AGPL-3.0 | Ideas only, no text: the writer's own facts matter more than style, and overcorrection is also a tell. |
| [`jhuse25/anti-slop-design-skills`](https://github.com/jhuse25/anti-slop-design-skills/tree/cf80583a273becde1c212bb1a2a0d133142381f5/skills/antislop-docs) at `cf80583a273becde1c212bb1a2a0d133142381f5` | MIT | Ideas only, no text: put the conclusion first, and use paragraphs for reasoning and lists for parallel items. |
| [`tlarcombe/check_citations`](https://github.com/tlarcombe/check_citations/tree/784ba1627336a8d6a59c3920713f248e341a3421) at `784ba1627336a8d6a59c3920713f248e341a3421` | README says MIT, no licence file | Idea only, no text: check that a cited source supports the sentence. |

### Copywriting sources

Upstream credits these sources for `copywriting`:

- Profound's `humanizer` and `improved-copywriting` skills and Wispr Flow's `writing` skill, published in [skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library) (MIT), for the situation diagnosis, the three-question gate, decompose-and-lock, the build-a-writer questions, and second-generation tells.
- University of Manchester Academic Phrasebank (2023) and the Plain English Campaign, for `natural-transitions.md`.
- For `ai-tells.md`: Wikipedia, [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing); Kobak et al., [arXiv 2406.07016](https://arxiv.org/abs/2406.07016); Juzek and Ward, [Why Does ChatGPT "Delve" So Much?](https://aclanthology.org/2025.coling-main.426/); Paech et al., [arXiv 2510.15061](https://arxiv.org/abs/2510.15061), and [EQ-Bench Slop Score](https://eqbench.com/slop-score.html); [tropes.fyi](https://tropes.fyi/tropes-md); Charlie Guo, [The Field Guide to AI Slop](https://www.ignorance.ai/p/the-field-guide-to-ai-slop); Blake Stockton, [Don't write like AI: negation](https://www.blakestockton.com/p/dont-write-like-ai-1-101-negation); and [A case for the defense](https://robotsatemyhomework.substack.com/p/ai-writing-patterns).

### Mental contrasting

This skill draws on Andrew D. Huberman's *Protocols: An Operating Manual for the Human Body*, Learning Protocol 2, "Use Mental Contrasting to Achieve a 'State of Urgency' and Reach Your Goals," printed pages 465 to 476. The user supplied the EPUB. The section is `index_split_055.html`, with supporting endnotes 159, 161, 162, 167, and 168 in `index_split_077.html`.

The skill's method notes paraphrase that section. The book and its text are not bundled, and the EPUB is not needed to use the skill. Huberman describes an initial written exercise of about ten minutes, followed by rereading and revision when circumstances or motivation change. That duration and his personal results are examples, not requirements or promises.

The [official WOOP practice guide](https://woopmylife.org/en/practice) emphasizes imagining, preserving the order of the four steps, and choosing one main inner obstacle with one response. The skill uses that focus for the core exercise. The book's broader obstacle inventory can inform supporting tasks afterward.

In the [2009 energization study](https://doi.org/10.1177/0146167208330856), mental contrasting linked commitment to expectations of success. The book also cites [Kappes and colleagues' 2012 study](https://doi.org/10.1016/j.jesp.2012.02.002) on linking obstacles with instrumental behavior.
