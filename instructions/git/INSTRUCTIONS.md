---
name: "git"
description: "Use for any git work: status, diffs, history, branches, commits, syncing and worktrees."
argument-hint: "a git task, e.g. 'commit my work' or 'show what changed'"
labels: [git, commits, branches, history]
---

# Git

Scope: git operations and commit messages. Branch naming, pull requests and merge approval follow project-workflow. If the project or setup has a dedicated git agent, hand commits to it. Otherwise use an installed skill for Conventional Commits, if there is one.

## Rules

- Commit only when asked, either by me or by a project-workflow step that needs a commit for its pull request. Push only when asked in the same way.
- Never force-push, rewrite pushed history, or discard uncommitted work unless I explicitly ask.
- Never commit passwords, keys, tokens or personal data. Personal data includes names of real people, mail addresses, paths with a user name, names of computers, and logs or settings of real users. Tests and examples use invented data.
- If the repository has `.githooks/install.sh`, run `sh .githooks/install.sh` once after every clone. Hooks are not part of a clone.
- When a hook stops a commit or push, fix the commit that caused it. Never get around it with `--no-verify`. If the hook is wrong, propose an exception in the repository's allow list.
- Before the first commit in a clone, check `git config user.email`. In public repositories and all BloodApps repositories it is a GitHub noreply address; if not, set one for this repository only.
- Keep commits small: one step that can be understood on its own.
- Stage the intended files by name, not everything at once. Leave build output and unrelated changes out.
- Do not commit while the project's own build or tests fail; report the failure instead.

### Pull requests

- Merge only as a squash merge. The pull request title becomes the commit on the main branch, so it follows the rules for a commit header.
- Bring a pull request up to date by merging the main branch into it.

### Commit messages (Conventional Commits 1.0.0)

- Header: `<type>[(scope)][!]: <description>`, under 72 characters.
- Description: imperative present tense, lowercase first letter, no trailing period.
- Types: `feat` (new feature), `fix` (bug fix), `build`, `ci`, `docs`, `perf`, `refactor`, `style`, `test`, `chore`, `revert`. A custom type the project already uses is fine.
- Scope: optional noun naming the affected code area.
- Body: optional, one blank line after the header; explains why, when that is not obvious.
- Footers: one blank line after the body, e.g. `Refs: #123`. A revert uses type `revert` and lists the reverted commits in `Refs:`.
- Breaking change: `!` before the colon, a `BREAKING CHANGE: <description>` footer, or both. With only `!`, the description names the break.

## Steps

1. Look first: status, current branch, diff, recent log and `user.email`. Use output without a pager.
2. For a commit: run the project's checks, stage explicitly, write the message, commit, then check log and status.
3. Before a push: read the whole diff against the main branch once more, looking for private data. A hook knows patterns, not names.
4. For a branch: check for uncommitted changes before switching. Use a separate worktree when work must run in parallel or the current changes must stay untouched.
5. For syncing: pull with the `pullStrategy` setting (default: rebase) before pushing. Rebase only commits that are not pushed yet. Resolve conflicts before reporting; ask if the right resolution is unclear.
6. If the changelog or release notes are involved, follow the `changelog` instruction, if active.

## Report

Branch, files staged, commit hash and message, and anything left to do (conflicts, unpushed commits). If nothing was committed, say so.
