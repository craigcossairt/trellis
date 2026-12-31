# Credits

This template is an extraction, not an invention. Most of what is good in it was
taken from somewhere, and this file is where that is recorded in one place
rather than scattered through the prose.

**If you add something borrowed, add its line here in the same commit.** The
same rule already applies to a skill and its harness router, for the same
reason: a credit recorded only in the file that happens to use the idea is a
credit nobody looking for it will find, and an idea that gets adapted and
renamed loses its parent silently.

## Ideas this template's rules came from

| What | From | Where it shows up here |
|---|---|---|
| The certainty ladder - grade a claim, name the level out loud | `blast-radius`, in Lauren Tan's **pstack** ([poteto](https://github.com/cursor/plugins/tree/main/pstack)) | `AGENTS.md` § Working Methodology, reasons in `docs/agent-rules-detail.md` |
| The skill hardening checklist | Paul Bakaus, *The Dark Arts of Skill Engineering* ([pbakaus/impeccable-talks](https://github.com/pbakaus/impeccable-talks)) | `docs/writing-your-own-skills.md`, which says so in its own Credit section |
| Six rules for prose | George Orwell, *Politics and the English Language* (1946) | `AGENTS.md` § Content Rules, optional |
| A verification lever plus a feature map - a CLI that drives the running app, and a four-heading file per feature | `create-verification-skill`, in Lauren Tan's **pstack** ([poteto](https://github.com/cursor/plugins/tree/main/pstack)) | `.claude/skills/build-verification-skill/` |
| The correction ladder - fix a repeated agent mistake in code first, then static analysis, then rules, then skills, and prose last | Lauren Tan, "how I shipped 2,500 PRs" (talk, 2026) | `.claude/skills/learn/SKILL.md`, `docs/coding-standards.md` |
| Coding standards read by a separate reviewer, not the implementer; navigation-miss, tool-economy and bloat captures; merge danger as a one-way or two-way door plus blast radius | Matt Pocock, "fixing the PR bottleneck" (AI Engineer Paris, 2026) and his [skills](https://github.com/mattpocock/skills) `code-review`, `retro` and `pr` | `AGENTS.md` § Working Methodology, `docs/coding-standards.md`, `.claude/skills/learn/SKILL.md`, `.github/pull_request_template.md` |
| Each proposed test seam carries a one-line note on what it catches and what it misses | Matt Pocock's [skills](https://github.com/mattpocock/skills) `tdd` | `docs/methodology/tdd.md` step 1 |
| Prefactoring as its own first ticket, and expand / migrate / contract for a wide refactor | Matt Pocock's `to-tickets`, in his [skills](https://github.com/mattpocock/skills) (read at version 1.3.1) | `.claude/skills/prd-to-issues/SKILL.md`, whose slicing rules already followed his earlier `to-issues` |
| Acceptance criteria that must fail at the starting commit | Matt Pocock's [AI Hero](https://www.aihero.dev/) material, as this template's maintainer noted it. It is not in `to-tickets` 1.3.1, so the wording here, and the *must stay true* exception, are this template's | `.claude/skills/prd-to-issues/SKILL.md` |
| The test for a line in an always-loaded rules file (the agent cannot find it in the code, and every task needs it), skipping a tool's generated rules file, and measuring what loads before the first prompt | Matt Pocock, [AI Hero](https://www.aihero.dev/) | `docs/methodology/rule-changes.md`, `docs/methodology/session-management.md`, `SETUP.md` step 1 |
| Modernize, rework or close an old PR before updating it; keep the original authors' credit on a takeover; put a PR on hold when the owner pushes back; label comments an agent posts for the owner | `modernize`, `takeover` and `leaving-pr-comments` in t3dotgg's [tstack](https://github.com/t3dotgg/tstack) (MIT). Updating by merge instead of rebase is this template's | `.claude/skills/modernize/`, `AGENTS.md` § Working Methodology, `docs/agent-rules-detail.md` |
| Session-management habits - rewind over correction, new task new session, compact with direction | [Thariq Shihipar](https://x.com/trq212/status/2044548257058328723) | `docs/methodology/session-management.md` |
| The "second brain" pattern - a `raw/` corpus indexed for retrieval | Ryan Wiggins' Second Brain pattern, with index/log/lint bookkeeping after Andrej Karpathy's LLM-wiki notes | `brain/` |
| Codex skill discovery, hook events, patch payloads, and trust setup | OpenAI [skills](https://learn.chatgpt.com/docs/build-skills) and [hooks](https://learn.chatgpt.com/docs/hooks) documentation | `.agents/skills/`, `.codex/`, `SETUP.md` |
| Python setup for Linux and Windows CI | GitHub's [setup-python action](https://github.com/actions/setup-python) | `.github/workflows/hooks-ci.yml` |

The rest - the push gate, branch claiming and leases, the verification gates,
the mutate-the-suite discipline, the hook adapters - came out of the production
setup this template was extracted from, and were written there before they were
written here. Several were rewritten on the way in rather than copied: a rule
with its original example stripped out usually stops saying why it exists.

## Patterns and files taken from other repositories

Two of these are patterns, with code written fresh here. One is a vendored copy.

| What | From | Terms | Where it shows up here |
|---|---|---|---|
| The leak check - a list of private names kept out of the repository, read at run time, failing on any match in a tracked file, and saying so when no list exists | `tools/validate.py` in [phuryn/product-engineering](https://github.com/phuryn/product-engineering) (Pawel Huryn) | MIT, Copyright (c) 2026 Pawel Huryn. The pattern was adapted; `bin/check-leaks.py` is a new implementation | `bin/check-leaks.py`, `tools/leaks.local.txt.example` |
| Byte budgets for the always-loaded rule files - a checked-in budgets file, a per-file verdict, and dated review tags listed once their month has passed | `agent-harness/skills/agent-instructions/scripts/check_budgets.py` in [phuryn/product-engineering](https://github.com/phuryn/product-engineering) (Pawel Huryn) | MIT, Copyright (c) 2026 Pawel Huryn. The pattern was adapted; `bin/check-instruction-budgets.sh` is a new implementation (bytes rather than words, sums, optional files, exit 2 for could-not-run) | `bin/check-instruction-budgets.sh`, `bin/instruction-budgets.txt` |
| The generated skills catalog - a README section built from each skill's front matter, with a `--check` mode that fails CI when it is stale | `catalog/build.py` in [xai-org/xai-cookbook](https://github.com/xai-org/xai-cookbook) (xAI) | X.AI Beta Testing License, so the pattern only: none of its code or text is used | `bin/build-skills-catalog.py`, the README `## Skills` section |
| The secret-scanning config - gitleaks' default rules extended by vendor key rules | `.gitleaks.toml` in [xai-org/xai-cookbook](https://github.com/xai-org/xai-cookbook) (xAI) | X.AI Beta Testing License, so the pattern only: the rules here are written fresh | `.gitleaks.toml` |
| The `security-audit` skill, vendored unmodified with its `LICENSE` | `skills/security-audit/` in [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) (Cloudflare) | MIT, Copyright (c) 2025-2026 Cloudflare, Inc. Copied at the commit recorded in its `UPSTREAM.md` | `.claude/skills/security-audit/`, with routers in `.cursor/skills/` and `.agents/skills/` |

## Software this template depends on or recommends

Recommending is not borrowing, but a reader deserves to know whose work they are
being pointed at, and under what terms. Full notes on each, including the ones
that will tread on this template if you install them, are in
[`docs/recommended-tooling.md`](docs/recommended-tooling.md).

| Project | Author | Used here as |
|---|---|---|
| [QMD](https://github.com/tobilu/qmd) (`@tobilu/qmd`) | tobilu | The search engine `brain/` runs on. The only external dependency of any optional feature |
| [skills](https://github.com/mattpocock/skills) | Matt Pocock | Recommended skill pack |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) | Lauren Tan | Recommended skill pack, and the source of the certainty ladder above |
| [Impeccable](https://impeccable.style/) | Paul Bakaus | Recommended, frontend design |
| [gstack](https://github.com/garrytan/gstack) and [gbrain](https://github.com/garrytan/gbrain) | Garry Tan | Recommended with warnings - both overlap things this template ships |
| [anydoc](https://github.com/firecrawl/anydoc) | Firecrawl | Recommended, documents to markdown |
| [Longshot](https://github.com/craigcossairt/Longshot) | this template's author | Recommended, screenshots. Disclosed as the author's own tool where it is listed |
| [T3 Code](https://github.com/pingdotgg/t3code) | pingdotgg | Recommended, runs several coding agents in one app |
| [Bloodshot](https://github.com/anomalyco/bloodshot) | anomalyco | Listed but not tried, videos made from code |
| [superpowers](https://github.com/obra/superpowers) | Jesse Vincent | Listed with a warning - its session-start instruction competes with this template's protocols |
| [Google Stitch](https://stitch.google.com/) | Google | Recommended, first-draft visuals for people new to design |
| [Paper](https://paper.design/) | Paper | Recommended, design and code as one artifact |
| [grill-design](https://github.com/will-ness-ai/skills) | Will Ness | This template's `/grill-design` skill is adapted from it |

## Licence

This template is MIT (see [`LICENSE`](LICENSE)). With one exception, everything
above is referenced rather than vendored, so each project's own licence governs it,
wherever you install it from. The exception is `.claude/skills/security-audit/`,
a copy of Cloudflare's skill that keeps its own MIT `LICENSE` in that folder; keep
that file if you keep the skill.
