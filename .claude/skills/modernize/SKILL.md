---
name: modernize
description: "Bring an old, stale or inherited pull request up to date, or decide it should not land. Use when asked to 'modernize this PR', 'rebase this PR', 'update this old branch', 'take over this PR', 'finish this branch', or before resuming any PR whose branch is far behind its base."
---

# Modernize an old or inherited PR

Modernize the idea, not just the branch. A clean merge does not prove the PR still belongs.

## Guardrails

- Work in a linked worktree (`.claude/commands/worktree.md`), never in the main checkout.
- Do not merge, close or retarget the PR, and do not post comments, unless the owner asked.
- **Update by merge, not rebase, and never force-push.** A rebased branch needs
  `git push --force-with-lease`, which agents must not run; this template's
  `.claude/settings.json` deny list refuses the ordinary forms. When the repository
  squash-merges, a merge commit on the branch never reaches the base.
- **Hold the PR before any push to it**, whatever the disposition, and before you hand the owner
  a push to run. Read its state: if it is marked ready or has auto-merge on, turn auto-merge off
  and convert it back to draft, because the push must not merge before the new head is reviewed.
  If you lack permission to do either, stop and tell the owner instead of pushing. A push voids
  any earlier review: the new head needs its own.

## 1. Check intent and drift

Fetch the base and the PR head. `<base>` is the PR's fetched base branch (`origin/main`, or the
parent branch of a stacked PR). Record the head SHA (`<old-head>`) and the old base
(`git merge-base <old-head> <base>`, call it `<old-base>`) before you touch anything. Read the
PR's goal, its reviews, its ticket and its full diff. Then read what landed on the base since
the branch split, and answer:

- Was the problem already solved or replaced?
- Did APIs, types, schemas, permissions or ownership boundaries change?
- Was the touched code deleted, moved or deliberately simplified?
- Would landing this restore old behavior, or add a second way to do one thing?

## 2. Pick one disposition before you push

- **MODERNIZE**: the goal and shape still fit. Merge `<base>` into the branch and resolve
  conflicts toward the newer invariants; if a conflict reveals a design clash, reassess. Check
  that the PR's own change survived by comparing `git diff <old-base>...<old-head>` with
  `git diff <base>...HEAD`, read the final diff and run the affected checks, then hold the PR
  (see Guardrails) and push.
- **REWORK**: the goal holds but the design no longer fits. Describe the smallest rewrite and stop
  before pushing unless rework was asked for.
- **CLOSE**: superseded, obsolete or not worth the cost. Cite the PR or commit that superseded it
  and stop. Never close it without the owner's permission.

If a rebase is truly needed (a history the owner wants linear before merge), rebase locally,
compare `git range-diff <old-base>..<old-head> <base>..HEAD`, which skips merge commits, so
also compare `git diff <old-base>...<old-head>` with `git diff <base>...HEAD` to catch a conflict
resolution the old branch kept only in a merge commit. Record the rebased commit's SHA
(`<new-head>`, from `git rev-parse HEAD`). Hold the PR (see Guardrails), then stop and hand the
owner that comparison, the path of the worktree where you rebased, and an explicit command to run
there. Name the SHA, never `HEAD`, so the command pushes the commit you verified wherever it runs,
and use the remote and branch you verified are the PR's head repository and branch (on a fork
they differ from your `origin`):
`git push --force-with-lease=refs/heads/<branch>:<old-head> <head-remote> <new-head>:refs/heads/<branch>`.
Tell the owner to confirm, just before running it, that the PR is still a draft with auto-merge
off, and not to push if either changed.

## 3. Keep the original authors' credit

When you finish someone else's PR or branch, keep their commits and their existing
`Co-authored-by:` lines, add your fixes as separate commits, and name the original PR and
authors in the PR body. In the squash message keep human co-authors under verified identities
only, never guessed emails. A model's attribution line is not a substitute for a person's
credit. If the branch is still someone else's live work, stop and ask them or the owner first.

Treat the handoff (the old PR, a branch, another agent's notes) as context, not proof: verify the
original failure and the fix yourself, and say what stays unverified.

## 4. Report

Lead with `MODERNIZE`, `REWORK` or `CLOSE` and the reason. Then: a link to the PR, the base
changes or design conflicts that mattered, what you merged and pushed, check results, and the
decision still open.

## Credit

Adapted from the `modernize` and `takeover` skills in t3dotgg's tstack (MIT), changed to update
by merge instead of rebase. See `CREDITS.md`.
