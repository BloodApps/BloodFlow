# Changelog

All notable changes to BloodFlow are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Basic rule of `project-workflow`: with a coordinator, the maintainer talks to it and hardly ever to a worker.
- Diagrams of how a request runs, in `instructions/project-workflow/workflow.md`, as the template of a run; a coordinator hands planning to a worker.
- The instruction `working-rules`: no guessing, say what is uncertain, check facts on the web and cite them, ask when unclear, short answers and briefs.
- `bloodapps`: code is always documented, and a test APK comes with a QR code.
- `project-workflow`: a permission to merge without approval can be given for a stated period.
- The skill `blood-app` for starting a new app from BloodTemplate; `bloodapps` names the template.
- The skills `blood-code` (traps, checks and where to look in Blood) and `blood-ui` (BloodTheme's controls, UI traps and tests).
- The subagent `blood-animotion-expert` (Animotion) for work where the movement is the point, such as mascots, logo animations, videos and scroll-driven motion. It uses the GSAP skills on websites.
- For programming tasks Grok 4.7 is the default. Claude Opus 5.6 is also strong at programming. Issue model fields take this recommendation into account.
- Issue status is updated at each step of the work: Backlog to Todo when the issue is accepted, Todo to In progress when work starts, In progress to In review, and In review to Done.
- If no fitting label exists for an issue, the agent creates the label and sets it. This applies to all agents and all repos. A fitting existing label is still taken first.
- When the Model field names a model that is unavailable (quota exhausted or not accessible), the agent falls back to the closest available model in capability and says which one, instead of failing.
- Area `Instructions` is defined: use it for working instructions, agent files and skills that tell agents how to work.
- Agents load only the fields, rules and documentation that apply to the current task. Sections load only when needed.
- Every BloodApps repository has an `AGENTS.md` that leads other AI models and coding tools to these instructions.

### Changed

- Labels are required before work starts: at least one topic label. Allowed values for Area, Priority, Effort, Level, Agent, Model, Model effort and Verification live in the project-manager working instructions, including Verification `CI`, `CI and manual test`, `Manual test` and `Read-through`.
- Goal is not used as an issue type for now. It may be added later.
- The README and the install guide speak to Cursor, Claude and future agents, not only to Claude Code.
- Expert roles are mapped to `config.json`, agent files and the Agent field. Research expert, Platform expert, Expert builder and Discord expert have no Agent field value yet.
- After the maintainer's OK, the maintainer or the agent may squash-merge a pull request, once CI is green. `CONTRIBUTING.md` and the `AGENTS.md` fallback now say so.
- Task pull requests are merged only after the maintainer's OK: `autoMerge` of project-workflow is now off by default.
- The part of a project that an issue touches is the multi-select field Area, no longer an `area:` label.
- Every design and prototype is a clickable HTML page that marks can be set on, with a checklist of the points to check. This replaces Canva.
- A new app with an interface starts with a prototype: mockups to draw on and comment, built only after approval.
- project-manager compares the board with reality before it plans or reports.
- Every task ends with a handoff comment in a fixed form that names the checked commit and the next step.
- Issues whose boundaries overlap run one after the other, and a work thread stays inside its boundaries.
- Issues follow Epic, Story and Subtask, and use GitHub's own types, fields, status and relationships instead of labels and text sections. project-manager describes how, project-workflow files each subtask as a sub-issue.

### Removed

- The Type label group from `.github/labels.yml`. Types are GitHub issue types, not labels.

### Added

- The instruction `new-app`, on by default: a new app is planned completely, including its platforms and devices, then prototyped and designed, then set up with Git, issues and a project, and only then built.
- The subagent `blood-research-expert`, which finds out what a new app needs: comparable apps, libraries, costs and platform rules.
- The subagents `blood-android-expert`, `blood-ios-expert`, `blood-macos-expert`, `blood-windows-expert` and `blood-linux-expert` for each platform's system code, builds, tests and security. project-workflow sends that work to them.
- The subagent `blood-expert-builder`, which builds experts: it searches skills, checks them, assigns those that fit and writes its own where none does.
- The skill `blood-skill-vetting` in the new folder `skills/`, installed like the agents.
- The subagent `blood-discord-expert`, which plans and reviews Discord servers: channels, roles, safety settings, texts and GitHub webhooks.
- A guide to GitHub Projects in project-manager: the template for new apps, views, workflows, charts and status updates.
- The subagent `blood-project-manager`, which plans, files and maintains issues and projects. It can use the skills `github-issues` and `github-project-management`.
- The subagent `blood-ui-expert` for interfaces and animations. project-workflow sends UI work to it.
- `blood-ui-expert` can use the skills `ui-ux-pro-max` and, on request, `minimalist-ui`.
- The instruction `3d` and the subagent `blood-3d-expert` for 3D work.
- Both experts are set up for Blood: in apps they write interfaces and 3D in Blood.
- Eighteen instructions with their index, settings and install guide. On by default: `project-workflow`, `bloodapps`, `git`, `doc`, `blood-doc`, `task`, `project-manager`, `changelog`, `blood`. Off by default: `rust`, `sqlite`, `ascii`, `bash`, `create-agent`, `cli-ux`, `delegator`, `opentui`, `typescript`.
- The subagent `blood-documenter`, which documents Blood code.
- Tasks are cut into small pull requests with one topic, and merged by squash.
- Every subagent brief names the skills to load, and new public code is always documented.

[Unreleased]: https://github.com/BloodApps/BloodFlow/commits/main
