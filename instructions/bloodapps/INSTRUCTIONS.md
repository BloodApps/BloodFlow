---
name: "bloodapps"
description: "Rules for every BloodApps app and repository: name, description, required files, language, security, CI, branch rules, labels. Use when starting an app or repository, or changing one of these."
argument-hint: "a repository task, e.g. 'set up the repository for a new app'"
labels: [bloodapps, repository, guidelines, ci, security]
---

# BloodApps repositories

For starting an app or repository of BloodApps, and for changes to its name, description, basic files, CI or settings.

The rules are in [GUIDELINES.md](https://github.com/BloodApps/BloodApps.github.io/blob/main/GUIDELINES.md) of BloodApps.github.io. Read them first; where they differ from this text, they win. Below is what they leave open or what is easy to miss.

## Rules

- The name is `Blood` and a word that says what the app is about, written as one word: `BloodRunner`. Check that it is not taken in the organization.
- One sentence describes what the app does and for whom. Use the same sentence as the description on GitHub, at the top of the README and on bloodapps.org.
- Everything in a repository is in English: files, comments, commits, issues and pull requests. Answers to me are in the language I write in.
- Apps are written in Blood. Follow the `blood` and `blood-doc` instructions, if active.
- Security comes before features. Take no more rights and collect no more data than the app needs.
- Private data never gets into a repository, an issue or a pull request. That includes private repositories, and the names of private projects in public ones.
- CI runs on every pull request and on `main`, on each system the app supports. It calls the same check script that people run by hand.
- The main branch has a ruleset: changes only through pull requests, squash merge only, CI must pass, no force-push, no deletion. Copy `.github/rulesets/` from [BloodRunner](https://github.com/BloodApps/BloodRunner) and adjust the names of the checks.
- Shared files have one original in BloodApps.github.io: the hooks in `.githooks/`, `.github/workflows/private-data.yml` and the shared labels in `.github/labels.yml`. Change them there first, then carry the change over. Keep each repository's own `private-data-allow.txt` and its own labels, and leave out `.githooks/test.sh`. The labels on GitHub have to be changed as well; the file alone does not do that.
- Issues use GitHub's own types, fields, status and relationships, as `project-manager` describes. Labels only name areas and topics.
- Creating a repository, making it public and changing its settings need my OK.
- Commits, branches and pull requests follow project-workflow and, if active, the git instruction.

## Steps for a new repository

1. Settle the name and the description with me.
2. Create the repository as private. Set the noreply address for the clone before the first commit.
3. Add the hooks and run `sh .githooks/install.sh` before the first push. Then add the other files that the guidelines require, the labels, the check script and the CI workflow, in small pull requests.
4. Check all files and the whole history for private data: `.githooks/pre-push --all` and `.githooks/pre-push --range 0 HEAD`, then read them yourself, because the hook cannot recognize names.
5. After my OK, make it public. Then turn on the ruleset, secret scanning and push protection, set squash merges to use the pull request title, and create the GitHub project for the app from the template, as `github-projects.md` of `project-manager` describes.

## Report

What exists, what is still missing from the guidelines, which settings I have to change myself, and the result of the check for private data.
