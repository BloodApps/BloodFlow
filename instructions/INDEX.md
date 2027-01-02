# Instructions index

One row per instruction. Paths are `<name>/INSTRUCTIONS.md` and `<name>/config.json` in this folder. "Default" mirrors `active` in the instruction's `config.json`; a project can override it.

Load only what the current task needs: the matching instruction rows, their fields and rules, and the documentation they point to. Do not load every instruction, every field list or every extra file at once. Read a section of an instruction only when that section applies.

| Name | Default | Use when | Labels |
|---|---|---|---|
| working-rules | on | every task and question: facts, uncertainty, sources, short answers and briefs | accuracy, sources, answers, communication |
| project-workflow | on | any task that creates or changes something: issues, threads, subagents, completion | workflow, planning, issues, threads, subagents |
| bloodapps | on | starting an app or repository of BloodApps, or changing its name, description, required files, CI, branch rules, labels | bloodapps, repository, guidelines |
| new-app | on | starting a new app, or a new part of one with new screens or a new platform: plan, platforms, research, prototype, design, before anything is built | app, planning, prototype, design |
| git | on | git work: status, diffs, history, branches, commits, syncing, worktrees | git, commits, branches |
| doc | on | writing or improving documentation, README, guides, reference, runbooks, code comments | documentation, readme, guides |
| blood-doc | on | adding or changing public Blood code, `///` comments, undocumented packages | blood, documentation |
| task | on | breaking work into tasks, acceptance criteria, task status, what is next | tasks, planning, status |
| project-manager | on | GitHub issues with type, fields, status and relationships; epics, stories, subtasks; backlogs, milestones, priorities, project status | project-management, issues, epics, backlog, milestones |
| changelog | on | changelog, release notes, next version number | changelog, release-notes, semver |
| blood | on | Blood code, packages, tests, C bindings, porting code to Blood | blood, code |
| 3d | on | creating, changing or reviewing 3D scenes, models, explainers or animations | 3d, threejs, blender |
| rust | off | Rust code, APIs, Cargo, async, performance | rust, cargo |
| sqlite | off | SQLite schemas, migrations, queries, indexes, database errors | sqlite, database, sql |
| ascii | off | terminal banners, loaders, progress displays, ASCII art and animations | ascii, terminal, animation |
| bash | off | shell scripts for automation, CI, deployment, backup | bash, shell, ci |
| create-agent | off | creating a new instruction | instructions, authoring |
| cli-ux | off | CLI commands, flags, help, prompts, output, errors, exit codes | cli, ux |
| delegator | off | splitting and coordinating work across several domains | coordination, delegation |
| opentui | off | terminal UIs with OpenTUI: layout, widgets, keymaps, themes | opentui, tui |
| typescript | off | TypeScript code, type errors, tsconfig, packages, Node APIs | typescript, node |

## Adding an instruction

1. Create `<name>/INSTRUCTIONS.md`, starting with a header: `name`, `description`, `argument-hint`, `labels`.
2. Create `<name>/config.json` with `defaults` and `options`. It always has `active`.
3. Put examples and other material in the same folder.
4. Add a row to the table above, with the same default as `config.json`.
