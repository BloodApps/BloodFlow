---
name: blood-app
description: Use when creating the repository or first code of a new BloodApps app, starting from BloodTemplate, or running its `new-app.sh`.
---

# Blood app

A new app starts as a copy of [BloodTemplate](https://github.com/BloodApps/BloodTemplate): a Blood window app with BloodTheme, English and German, checks, CI, hooks and branch rules. Do not build these by hand.

## Before

- [new-app](../../instructions/new-app/INSTRUCTIONS.md): plan and design are approved. The copy is phase 3, not earlier.
- [bloodapps](../../instructions/bloodapps/INSTRUCTIONS.md): name, one-sentence description, and the OK to create the repository and change its settings.
- The template is for an app with a window. For a library or a command line tool, ask me first.

## Steps

1. Create a private repository from the template (or **Use this template** on GitHub):

   ```sh
   gh api repos/BloodApps/BloodTemplate/generate -f owner=BloodApps -f name=BloodName -F private=true
   ```

2. In its clone, with `<n>` the number of an issue filed there:

   ```sh
   git config user.email "<your GitHub noreply address>"
   sh .githooks/install.sh
   git switch -c issue-<n>-setup
   ./new-app.sh BloodName "One sentence: what the app does and for whom."
   ./check.sh
   ```

3. Commit, push and open a pull request.

## What `new-app.sh` does

- Puts name and sentence into the files and makes `README.app.md` the README.
- On GitHub: squash merges, labels, branch rules. This needs `gh` with admin rights.
- `--local` changes only the files, `--github` only GitHub.

## Traps

- The script is `new-app.sh`; `setup.sh` installs the Blood compiler.
- A private repository of a free organization gets no branch rules: the script ends with exit code 3. Run `./new-app.sh --github` again once the repository is public.
- The GitHub part has not been run yet, and its `gh label create` fails where GitHub's GraphQL API is blocked, as in Claude's cloud sessions. There use `--local` and leave `--github` to a computer with `gh`.
- `./check.sh` needs the packages in `CONTRIBUTING.md` for the window.

## Still by hand

The GitHub project of the app and its entry on [bloodapps.org](https://bloodapps.org/): see steps 3 to 5 of `bloodapps`.

## Sources

[BloodTemplate](https://github.com/BloodApps/BloodTemplate) and a local trial run of `new-app.sh --local`.
