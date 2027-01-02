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
- Code is always documented cleanly, in the same change.
- When you hand me an APK to test, also give me a QR code of its download link, so that I can scan it with my phone.
- Security comes before features. Take no more rights and collect no more data than the app needs.
- Private data never gets into a repository, an issue or a pull request. That includes private repositories, and the names of private projects in public ones.
- CI runs on every pull request and on `main`, on each system the app supports. It calls the same check script that people run by hand.
- The main branch has a ruleset: changes only through pull requests, squash merge only, CI must pass, no force-push, no deletion. Copy `.github/rulesets/` from [BloodRunner](https://github.com/BloodApps/BloodRunner) and adjust the names of the checks.
- Shared files have one original in BloodApps.github.io: `AGENTS.md`, the hooks in `.githooks/`, `.github/workflows/private-data.yml` and the shared labels in `.github/labels.yml`. Change them there first, then carry the change over. Keep each repository's own `private-data-allow.txt` and its own labels, and leave out `.githooks/test.sh`. The labels on GitHub have to be changed as well; the file alone does not do that.
- Issues use GitHub's own types, fields, status and relationships, as `project-manager` describes. Labels only name topics; at least one topic label is required before work starts. Take a fitting existing label first. If no fitting label exists for an issue, the agent creates the label and sets it. This applies to all agents and all repos. The area is the field Area. Type, area, priority, status and dependencies are never labels.
- Creating a repository, making it public and changing its settings need my OK.
- Commits, branches and pull requests follow project-workflow and, if active, the git instruction.

## New apps

A new app follows the `new-app` instruction, if active: plan, prototype and design, Git, build. In BloodApps also:

- The ready themes are those of [BloodTheme](https://github.com/BloodApps/BloodTheme). A component the app needs and BloodTheme lacks is built there, so that other apps can use it. BloodTheme is public: it gets no app data and no names of private projects.
- The interface speaks at least English and German.
- The plan checks what Blood supports on each chosen system.
- GitHub is not optional here: phase 3 is the steps below.

## Steps for a new repository

Plan the app and, if it has a window or a screen, get its prototype approved first, as `new-app` describes, if active. Then:

1. Create the repository as private, for an app with a window from [BloodTemplate](https://github.com/BloodApps/BloodTemplate), as the skill `blood-app` describes. Set the noreply address for the clone before the first commit.
2. Run `sh .githooks/install.sh` before the first push. Without the template, add `AGENTS.md` and the hooks first, then the other files that the guidelines require, the labels, the check script and the CI workflow, in small pull requests.
3. Create the GitHub project for the app from the template, as `github-projects.md` of `project-manager` describes, and file the build tasks there.
4. When the app is to become public, which needs my OK: check all files and the whole history for private data with `.githooks/pre-push --all` and `.githooks/pre-push --range 0 HEAD`, then read them yourself, because the hook cannot recognize names.
5. After making it public, turn on the ruleset, secret scanning and push protection, and set squash merges to use the pull request title. Then add it to the shared project 1, with its issues and a view, as `github-projects.md` says.

## Report

What exists, what is still missing from the guidelines, which settings I have to change myself, and the result of the check for private data.
