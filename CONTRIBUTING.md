# Contributing to BloodFlow

Thank you for helping. Contributions are released under the [MIT license](LICENSE).

## In short

1. Open or pick an [issue](https://github.com/BloodApps/BloodFlow/issues) first.
2. Make a branch from the current `main`, called `issue-<number>-<short-name>`.
3. Change one thing.
4. Open a pull request against `main` with `Closes #<number>`.

An issue with the status Todo that nothing blocks is free to take. The labels are listed in [.github/labels.yml](.github/labels.yml). At least one topic label is required before work starts. All open issues are also in the [BloodApps project](https://github.com/orgs/BloodApps/projects/1).

## Writing instructions

- Write in English, short, and addressed to the agent. Keep the text useful in every project; what only holds for BloodApps says so.
- To add an instruction, follow the steps at the end of [instructions/INDEX.md](instructions/INDEX.md).
- Keep the default in the index table and `active` in `config.json` the same.
- A setting in `config.json` needs an entry under both `defaults` and `options`, and the text has to say what it does.

## Writing experts and skills

- An expert is `agents/blood-<job>-expert.md`, a skill of our own `skills/blood-<topic>/SKILL.md`. The subagent `blood-expert-builder` writes both.
- Check a third-party skill with [blood-skill-vetting](skills/blood-skill-vetting/SKILL.md) before anyone uses it. A skill of our own names what it drew on, under "Sources".

## Checks

Before you open a pull request, run the check from the repository root. It needs Python 3 and nothing else.

```sh
python3 scripts/check_repo.py
```

It reports broken relative links in Markdown files, invalid `config.json` files and differences between [instructions/INDEX.md](instructions/INDEX.md) and the instruction folders. After a change to the script, also run its tests:

```sh
python3 -B -m unittest discover -s scripts -v
```

CI runs both on every pull request and on every push to `main`.

## Commits

Commit messages follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/). Use the name of the instruction as the scope, for example `feat(git): ask before deleting a branch`.

Commit with your GitHub noreply address (`<id>+<user>@users.noreply.github.com`, shown in your [email settings](https://github.com/settings/emails)):

```sh
git config user.email "<your noreply address>"
```

Never commit private data: names of people, mail addresses, keys, names of devices or paths of a computer.

## Pull requests

- One topic per pull request. Link the issue with `Closes #<number>`.
- The title has the format of a commit message, because it becomes the commit message on `main`.
- Say what changed, why and how you checked it.
- A change in how agents work adds a line to [CHANGELOG.md](CHANGELOG.md) under `Unreleased`, which follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

A pull request is merged only after the maintainer's OK, even when every check is green. After that OK, the maintainer or the agent may squash-merge, once CI is green.
