# Contributing to BloodFlow

Thank you for helping. Contributions are released under the [MIT license](LICENSE).

## In short

1. Open or pick an [issue](https://github.com/BloodApps/BloodFlow/issues) first.
2. Make a branch from the current `main`, called `issue-<number>-<short-name>`.
3. Change one thing.
4. Open a pull request against `main` with `Closes #<number>`.

## Writing instructions

- Write in English, short, and addressed to Claude. Keep the text useful in every project.
- To add an instruction, follow the steps at the end of [instructions/INDEX.md](instructions/INDEX.md).
- Keep three things in step: the default in the index table, `active` in `config.json`, and the list of defaults in [instructions/README.md](instructions/README.md).
- A setting in `config.json` needs an entry under both `defaults` and `options`, and the text has to say what it does.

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
- A change in how Claude works adds a line to [CHANGELOG.md](CHANGELOG.md) under `Unreleased`, which follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

**Only the maintainer merges**, always as a squash merge.
