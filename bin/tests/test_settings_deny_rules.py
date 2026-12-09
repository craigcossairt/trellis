#!/usr/bin/env python3
"""Pins the permission deny rules in .claude/settings.json.

Claude Code checks deny rules before any allow rule, permission mode or
classifier, so they are the one guarantee it gives that an agent will not read
a secret or rewrite published history. Other harnesses do not read this file;
for them the sensitive-file hook and the pre-push hook are the guards.

What this suite can and cannot prove. It reads the JSON and checks the list's
shape. The "matches" cases run a stand-in for Claude Code's documented Bash
rule semantics (`*` is any text, spaces included, and the rule must cover the
whole subcommand), so they pin our reading of the docs, not Claude Code's own
matcher. To prove a rule live, ask a scratch session to run the command and
watch it refused.

Known limits. The git rules cover `git <sub>` and `git -C <dir> <sub>` only.
Other globals before the subcommand (`git -c k=v push`, `--git-dir`,
`--work-tree`, `--no-pager`), an alias, and a config write that changes push
behavior (`git config remote.origin.mirror true`, `git remote add --mirror`)
all pass these rules, as does a script that runs git itself. Treat the list as
a guard against an agent's ordinary mistakes, not against a determined one:
branch protection on the server (no force push, no deletion) is the control
that holds.

A project that removes the deny list on purpose deletes this suite and its CI
step in the same change, so the removal is visible in review.
"""

from pathlib import Path
import json
import re
import unittest


SETTINGS = Path(__file__).resolve().parents[2] / ".claude" / "settings.json"

# Secrets an agent has no reason to read. `.env.example` and other templates
# stay readable (the sensitive-file hook lets an agent edit them too), so the
# .env family is listed by name rather than as `.env.*`; a project with another
# real env file adds its name here and in the settings.
REQUIRED_READS = [
    "Read(//**/.env)",
    "Read(//**/.env.local)",
    "Read(//**/.env.*.local)",
    "Read(//**/.env.development)",
    "Read(//**/.env.production)",
    "Read(//**/.env.staging)",
    "Read(//**/.env.test)",
    "Read(//**/*.pem)",
    "Read(//**/*.p8)",
    "Read(//**/*.p12)",
    "Read(//**/*.jks)",
    "Read(//**/*.keystore)",
    "Read(//**/key.properties)",
    "Read(~/.ssh/**)",
    # Tokens that grant push or API access. gh keeps hosts.yml under
    # ~/.config/gh on macOS and Linux, and under AppData on Windows.
    "Read(~/.config/gh/hosts.yml)",
    "Read(~/AppData/Roaming/GitHub CLI/hosts.yml)",
    # git's credential store reads both of these (the second is its
    # $XDG_CONFIG_HOME default).
    "Read(~/.git-credentials)",
    "Read(~/.config/git/credentials)",
    "Read(~/.netrc)",
]

# Each git form is denied as `git <tail>` and as `git -C * <tail>`, because a
# Bash rule does not match `git -C <dir> push`.
#
# Two spellings git accepts that a literal rule misses:
#   - a short-option cluster: `-uf` is `-u -f`. Each boolean short option of
#     `git push` (4 6 d n q u v) gets a `-<x>f` rule. `o` is left out: `-of`
#     is push-option "f", not a force.
#   - a unique long-option prefix: `--m` and `--mir` are --mirror. Every
#     prefix of --force shorter than `--force` is ambiguous and git refuses
#     it, so the `--force*` rules already cover each spelling that forces.
CLUSTER_LEADS = ["4", "6", "d", "n", "q", "u", "v"]
GIT_TAILS = (
    ["push --force*", "push -f*", "push * --force*", "push * -f*"]
    + ["push -%sf*" % c for c in CLUSTER_LEADS]
    + ["push * -%sf*" % c for c in CLUSTER_LEADS]
    + [
        "push * +*",
        "push --m*",
        "push * --m*",
        "filter-branch*",
        "filter-repo*",
        "reflog expire*",
        "reflog delete*",
    ]
)
GIT_PREFIXES = ["git ", "git -C * "]

MUST_DENY = [
    "git push --force origin feature",
    "git push -f origin feature",
    "git push origin feature --force",
    "git push origin --force-with-lease feature",
    "git push --force-with-lease=feature:abc origin feature",
    "git push origin +HEAD:refs/heads/feature",
    "git push --mirror origin",
    "git -C /w push --force origin HEAD:refs/heads/x",
    "git -C /w push origin +HEAD:refs/heads/x",
    "git -C /w push -f origin x",
    'git -C "/a b/w" push origin x --force-if-includes',
    "git filter-branch --msg-filter cat HEAD",
    "git -C /w filter-repo --path secrets --invert-paths",
    "git reflog expire --expire=now --all",
    "git -C /w reflog delete HEAD@{1}",
    "git push -uf origin feature",
    "git push -qf origin feature",
    "git -C /w push -uf origin HEAD:refs/heads/x",
    "git -C /w push origin x -vf",
    'git -C "/a b/w" push -nf origin x',
    "git push --mir origin",
    "git push --m origin",
    "git -C /w push origin --mirr",
    "git push origin feature -uf",
    "git push origin --mir",
]

MUST_ALLOW = [
    "git push origin feature",
    "git push -u origin feature",
    "git push origin --follow-tags",
    "git push origin --delete old-branch",
    "git -C /w push origin HEAD:refs/heads/fix-flag",
    "git -C /w push",
    "git fetch --force origin",
    "git branch -f feature abc123",
    "git reflog",
    'git commit -m "add the push guard"',
    "git push -u origin fix-pdf",
    "git -C /w push -u origin HEAD:refs/heads/fix-pdf",
    "git push -v origin feature",
    "git push -o ci.skip origin feature",
    "git push --dry-run origin feature",
    "git push origin --no-verify feature",
]


def deny_list():
    data = json.loads(SETTINGS.read_text(encoding="utf-8"))
    deny = (data.get("permissions") or {}).get("deny")
    if not isinstance(deny, list):
        raise AssertionError("permissions.deny is missing or not a list in %s" % SETTINGS)
    return deny


def to_regex(glob):
    return re.compile("^" + ".*".join(re.escape(part) for part in glob.split("*")) + "$")


def bash_rules():
    return [to_regex(r[len("Bash(") : -1]) for r in deny_list() if r.startswith("Bash(") and r.endswith(")")]


def denied(command):
    return any(rx.match(command) for rx in bash_rules())


class DenyListShape(unittest.TestCase):
    def test_deny_list_present(self):
        self.assertTrue(deny_list(), "permissions.deny is empty")

    def test_required_reads(self):
        deny = set(deny_list())
        missing = [r for r in REQUIRED_READS if r not in deny]
        self.assertEqual(missing, [], "missing Read rules: %s" % ", ".join(missing))

    def test_reads_are_anchored(self):
        # A relative Read rule covers only the session's own directory, so a
        # worktree or a second checkout elsewhere on disk would escape it.
        loose = [r for r in deny_list() if r.startswith("Read(") and not re.match(r"^Read\((//|~/)", r)]
        self.assertEqual(loose, [], "unanchored Read rules: %s" % ", ".join(loose))

    def test_no_rule_removes_a_whole_tool(self):
        # `Bash` or `Bash(*)` would take the tool away from every session.
        bare = [r for r in deny_list() if not re.search(r"\(.+\)$", r) or r.endswith("(*)")]
        self.assertEqual(bare, [], "rules that remove a whole tool: %s" % ", ".join(bare))

    def test_git_forms_in_bash_and_powershell(self):
        deny = set(deny_list())
        missing = [
            "%s(%s%s)" % (tool, pre, tail)
            for tool in ("Bash", "PowerShell")
            for pre in GIT_PREFIXES
            for tail in GIT_TAILS
            if "%s(%s%s)" % (tool, pre, tail) not in deny
        ]
        self.assertEqual(missing, [], "missing git rules: %s" % ", ".join(missing))


class DenyListMatches(unittest.TestCase):
    def test_irreversible_forms_denied(self):
        leaked = [c for c in MUST_DENY if not denied(c)]
        self.assertEqual(leaked, [], "not denied: %s" % " | ".join(leaked))

    def test_everyday_git_allowed(self):
        blocked = [c for c in MUST_ALLOW if denied(c)]
        self.assertEqual(blocked, [], "over-denied: %s" % " | ".join(blocked))

    def test_known_limit_commit_message_naming_a_force_push(self):
        # Rules match command text, quotes included, so a `git -C` commit whose
        # message says "push --force" is refused. Write such a message with
        # `git commit -F <file>`. Pinned so nobody mistakes it for a bug.
        self.assertTrue(denied('git -C /w commit -m "never push --force"'))

    def test_known_gap_f_third_in_a_cluster(self):
        # `f` third or later in a cluster (`-uvf`) still forces, and no rule
        # can match it: the glob grammar has only `*`, which crosses spaces,
        # so "an f inside one dash-token" cannot be written without refusing
        # ordinary pushes such as `git push -u origin fix-pdf`. A hook that
        # splits the command into words can close it; nothing here does. If
        # this starts failing, a rule began to match: check it does not
        # over-deny before deleting the case.
        self.assertFalse(denied("git push -uvf origin feature"))


if __name__ == "__main__":
    unittest.main()
