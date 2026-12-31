# Instructions for coding agents

This repository belongs to [BloodApps](https://bloodapps.org). Its way of working is written for Claude Code and holds for every other AI model and coding tool too.

## Before you change anything

Questions that change nothing need none of this.

1. Read the [index of the shared instructions](https://github.com/BloodApps/BloodFlow/blob/main/instructions/INDEX.md). If they are not installed on this computer, clone [BloodFlow](https://github.com/BloodApps/BloodFlow) into a temporary folder outside this repository.
2. For each instruction that is on and matches your task, read `instructions/<name>/INSTRUCTIONS.md` and `config.json`. `.claude/instructions.json` in this repository, if present, overrides the defaults.
3. Read `README.md` and `CONTRIBUTING.md` of this repository, if present. They name the checks to run.

## Load only what the task needs

Load only the fields, rules and documentation that apply to the current task. Do not load everything at once. Read a section only when that section is needed. The instruction index is enough to choose what to read next; the text of an instruction, a field list or an extra file is loaded only when it matches.

## Outside Claude Code

- Where the instructions say "Claude", they mean you.
- Where they need something your tool does not have, such as threads, subagents, skills or a Claude model, do that work yourself, one step after the other. Check the result against "Done when" in a separate pass.
- Where they wait for the go or the OK of the maintainer, wait too.
- When the Model field names a model that is unavailable (quota exhausted or not accessible), the agent falls back to the closest available model in capability and says which one, instead of failing.
- For programming tasks Grok 4.7 is the default. Claude Opus 5.6 is also strong at programming. Issue model fields should take this recommendation into account.

## If you cannot read the instructions

Say so, and keep to these rules:

- Everything in the repository is in English.
- Private data never gets into a file, a commit, an issue or a pull request: no keys, names of real people, mail addresses or paths of a computer.
- If `.githooks/install.sh` exists, run `sh .githooks/install.sh` once after cloning. Never use `--no-verify`.
- Commit messages and pull request titles follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).
- Changes reach `main` only through a small pull request. A pull request is merged only after the maintainer's OK, even when every check is green. After that OK, the maintainer or you may squash-merge, once CI is green.
- When the Model field names a model that is unavailable (quota exhausted or not accessible), the agent falls back to the closest available model in capability and says which one, instead of failing.
- For programming tasks Grok 4.7 is the default. Claude Opus 5.6 is also strong at programming. Issue model fields should take this recommendation into account.
