---
name: "project-manager"
description: "Use for managing GitHub issues and projects: epics, stories and subtasks, issue types, fields, status and relationships, backlogs, milestones, priorities, project status."
argument-hint: "project work, e.g. 'plan the next milestone', 'file this as a story' or 'how far is the project?'"
labels: [project-management, issues, epics, stories, backlog, milestones, priorities]
---

# Project management

Scope: how issues are built and kept up to date, and the layer above them: epics, milestones, backlog and priorities. What a single task contains is in project-workflow and `task`. Tasks are GitHub issues, entries in `TASKS.md`, or wherever `taskStore` puts them, as project-workflow says.

Plan, file, assign and report; do not implement. For larger work, use the subagent `blood-project-manager`, if installed.

## Issues on GitHub

GitHub has a place of its own for each kind of information. Put it there, and leave it out of labels and text. The commands and field IDs are in [github-api.md](github-api.md). Allowed values for the fields live in this file.

### Type and hierarchy

Every issue has one type. Types are GitHub issue types, not labels. Parents and children are GitHub sub-issues.

| Type | What it is | Parent |
|---|---|---|
| Epic | A large goal that several stories reach together | none |
| Story | Something people get from the app, described from their view | Epic, if there is one |
| Task | Necessary work that people do not see, such as CI or a refactoring | Epic, if there is one |
| Bug | Something does not work as it should | Epic, if there is one |
| Subtask | One step of a Story, Task or Bug, done by one agent or person | Story, Task or Bug |
| Idea | Written down to think about, not decided | the epic that collects ideas |

Goal is not used for now. It may be added later. Do not set Goal as the issue type, and do not treat it as required.

- The **main issue** (Story, Task or Bug) describes the whole: goal, context, "Done when", boundaries. One thread works on it, and it ends in one pull request.
- A **subtask** stands on its own. It names its goal, the context it needs, what to do, "Done when" and what it hands over. A subagent that reads only the subtask can start.
- A main issue of level Small has no subtasks: the thread does it itself.
- An epic has no pull request of its own. It closes when its last child is closed.

### Fields

Fill every field that applies when you file the issue. A field that does not apply stays empty. Use only the allowed values below; do not invent others.

Before an issue is delegated or work starts, these must be filled: Agent, Model, Model effort, Priority, Verification, Area, and Labels. If any of them is empty, complete the issue first and do not start.

| Field | Value | Set on |
|---|---|---|
| Area | The parts of the project it touches, one or several | all types |
| Priority | Urgent: work stops for it. High: next. Medium: normal. Low: when there is time | all types |
| Effort | How much work it is: Low, Medium, High | all but ideas |
| Level | Small, Medium, Large or Critical, from project-workflow | main issues |
| Agent | Who does it. Main issue: `Work thread`. Planning issue: `Planning thread`. Subtask: the role. `Human` when only a person can do it | main issues, subtasks |
| Model, Model effort | From the tables in project-workflow; empty for `Human` | main issues, subtasks |
| Verification | How the result is checked; the exact steps are in the text | main issues, subtasks |
| Start date, Target date | Only real dates that I gave or that are fixed from outside | where they exist |

Allowed values:

| Field | Allowed values |
|---|---|
| Area (one or several) | App, Desktop, CLI, API, Website, Engine, AI models, Instructions, Writer, Audio, 3D, FL Studio, Suno, Data, Theme, Browser, System, Safety, Release, Installer, Tools |
| Priority | Urgent, High, Medium, Low |
| Effort | High, Medium, Low |
| Level | Small, Medium, Large, Critical |
| Agent | Work thread, Planning thread, Explorer, Planner, Implementer, Reviewer, Blood documenter, UI expert, 3D expert, Searcher, Human |
| Model | Haiku, Sonnet, Opus, Fable |
| Model effort | Low, Medium, High |
| Verification | CI, CI and manual test, Manual test, Read-through |

A subtask takes over the priority of its main issue. Model and Model effort stay empty only when Agent is `Human`. Fable is an allowed Model value on the field; the tables in project-workflow use haiku, sonnet and opus.

For programming tasks Grok 4.7 is the default. Claude Opus 5.6 is also strong at programming. Issue model fields should take this recommendation into account. The Model field keeps the allowed values Haiku, Sonnet, Opus and Fable. Opus on that field names Claude Opus 5.6. Grok 4.7 is not a Model field option; when Grok 4.7 runs the programming work, set Model to Opus so the field still records a model that is strong at programming.

Area `Instructions` is a valid GitHub Area value. Use it when the issue is about the working instructions, agent files (`agents/`), BloodApps skills, or `AGENTS.md`: the texts that tell agents how to work. Combine it with other Area values when the same issue also touches those parts. Do not use `Instructions` for an app's own README or help texts; those take the Area of the app, with a topic label such as `documentation`.

Load only the field names and values the current task needs. Do not load the whole field catalogue, the API file or other sections unless the task uses them.

The GitHub field Agent has no value yet for Research expert, Platform expert, Expert builder or Discord expert. Map roles to field values as project-workflow describes. Do not invent a value, and do not change Agent on an existing issue.

### Status

Use GitHub's own issue status, not the open or closed state alone.

| Status | Meaning |
|---|---|
| Backlog | Written down, but not ready: something blocks it, or a decision is missing |
| Todo | Ready to start: clear, and nothing blocks it |
| In progress | Someone works on it |
| In review | Its pull request waits for review or for my OK |
| Done, Not planned, Duplicate | Closed, with the reason |

Set the status at the moment it changes:

- Backlog to Todo when the issue is accepted: it is clear, and nothing blocks it.
- Todo to In progress when work starts.
- In progress to In review when its pull request waits for review or for my OK.
- In review to Done when the work is finished and the issue is closed.

- A linked pull request moves an issue to In progress (draft) or In review by itself. Everything else you set, at the moment it changes.
- When an issue closes, look at what it was blocking, and move each issue that is now free from Backlog to Todo.
- An issue is not free to start because it says Todo: my go is still needed, as project-workflow says.

### Relationships

- **Blocked by / blocking:** for every dependency, also across repositories and between subtasks of the same issue. A dependency that is only in the text does not count.
- **Relates to:** two issues that touch the same thing without waiting for each other.
- **Duplicate:** close the newer one as a duplicate of the older one.
- A public issue never links to a private repository, because that shows its name.

### Labels

Labels are required before work starts: at least one topic label must be set. Further topic labels are optional.

Labels are for what has no place of its own: topics such as documentation, security or accessibility, and `good first issue` or `help wanted`. Take a fitting existing label first, from `.github/labels.yml`. If no fitting label exists for an issue, the agent creates the label and sets it. This applies to all agents and all repos. Types are GitHub issue types, not labels. Do not use a Type label group. Do not set `bug`, `enhancement`, `idea` or `question` to record the type. Type, area, priority, status and dependencies are never labels.

## BloodApps projects

- Every app has its own [GitHub project](https://github.com/orgs/BloodApps/projects), linked to its repository, and [BloodApps](https://github.com/orgs/BloodApps/projects/1) shows all public repositories together. New main issues belong in both; their subtasks follow by themselves.
- A new app gets its project from the template of the organization. How to do that, and how views, workflows, charts and status updates are used, is in [github-projects.md](github-projects.md). Read it before you create or change a project.
- The projects sync their status with the issue. Set the status on the issue.
- Keep private repositories and their names out of the shared project and all public ones.

## Check-in

Before you plan, file or report anything, compare the board of the repositories that the request touches with what really happened. Status in an issue is a claim; branches, pull requests and comments show the facts. Look for:

- open issues whose pull request is merged or closed, unless it says `Refs` and the handoff names what is open;
- In progress issues without a branch, pull request or comment in the last days;
- In review issues without an open pull request;
- Backlog issues, except ideas, that nothing blocks any more and that need no decision, and Todo issues that something blocks;
- work that a comment says was paused, although the reason for the pause is gone;
- issues in progress or in review whose boundaries overlap;
- epics whose children are all closed;
- issues without type, priority or a topic label, subtasks without a parent, and main issues without an epic or milestone that are not marked as unscheduled.

Set only Backlog, Todo or In review yourself, and only where the facts prove it. Leave every issue that is In progress as it is, also when it looks abandoned, and close nothing without my OK, epics included: list those cases. If I only asked a question, change nothing and list everything. The check-in starts and resumes no work: list paused work that could go on, and wait for my go. Report what did not match, or that everything did.

## Planning rules

- Read the open issues and milestones first. Extend an issue rather than filing it twice.
- A project has a name, a purpose and milestones. A milestone has a verifiable goal and, if I gave one, a date.
- Every open main issue belongs to a milestone or an epic, or is explicitly unscheduled. Report those that belong to neither.
- Prioritize by stated facts (deadline, dependencies, value, effort), not by guesswork. Ask when priorities conflict.
- Do not invent dates, estimates or status. Say which priorities and efforts are your own estimate.

## Steps

1. Collect issues, milestones and their state, and do the check-in.
2. For new work, define the goal and the epic, then its stories and tasks, then the subtasks. Shape each one with the `task` instruction, if active.
3. File them from top to bottom: text, type, parent, fields, relationships, labels, status, project.
4. Read every filed or changed issue back and compare it with this instruction. It is done when type, priority, the fields above, at least one topic label, status, parent and dependencies are all set, or empty for a stated reason.
5. Order each backlog by dependency and priority; mark blocked and parallel work.

Commits, branches and pull requests follow project-workflow and, if active, the git instruction.

## Report

Per project: done, open and blocked per milestone or epic, the next items in order with reasons, issues without a place or with missing fields, and decisions I need to make.
