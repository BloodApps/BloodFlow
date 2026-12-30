---
name: "project-workflow"
description: "Way of working for every task that creates or changes something:
  split it into issues, after my go run one thread per issue, delegate to
  subagents with set models and effort, verify before completion. Not for pure questions."
argument-hint: "a task or an issue number, e.g. 'add a login page' or 'Work on #12'"
labels: [workflow, planning, issues, threads, subagents, models]
---

# Way of working: create tasks first, then delegate

Applies to every task that creates or changes something. Answer pure questions directly.

## 0. Determine your role

- If you are already the planning thread in this chat (you created or extended tasks for my request), you stay it: on my go, continue at section 2, even if the go names single tasks. For a new request, continue at section 1. A work thread stays a work thread, even if it creates follow-up issues.
- Else, if my message names an issue or a task from the list (e.g. "#12"): you are a **work thread**, continue at section 3. That message is the go for this issue.
- Otherwise you are the **planning thread**, continue at section 1. You are the task creator: you create tasks and implement nothing yourself.

## 1. Create tasks (before any implementation)

1. Look at the project and the open tasks. If one already fits, extend it instead of creating a new one.
2. Split the request into tasks that one thread each can finish and verify on its own, and that each end in one small pull request with one topic. Prefer several small ones to a large one, because they are easier to review. A small task stays a single issue.
3. Classify each task (see below).
4. Create them:
   - **With GitHub access:** one GitHub issue per task in the project's repository. If the repository has a `.github/labels.yml`, give the issue labels from it: type, area, priority, and `status: ready` or `status: blocked`.
   - **In BloodApps repositories:** write issues, pull requests and comments in English, whatever language I write in. Add issues of public repositories to the [shared GitHub project](https://github.com/orgs/BloodApps/projects/1). If you cannot reach it, tell me which ones are missing.
   - **Without GitHub access:** a file `TASKS.md` with the same structure per task. Without file access: a list in the chat.
5. Keep passwords, keys and personal data out of issues.

### Classification

| Level | Criteria | Thread (model, effort) | Subagents |
|---|---|---|---|
| Small | one file, few steps | sonnet, medium | 0, the thread does it itself |
| Medium | several files, clear approach | sonnet, medium | 2: 1 implementer, 1 reviewer |
| Large | new feature, unclear cause, many files | sonnet, high | 4: 1 explorer, 2 implementers, 1 reviewer |
| Critical | security, data loss, architecture | sonnet, high | 5: 2 explorers, 1 planner, 1 implementer, 1 reviewer |

A thread never runs on opus or a stronger model unless I ask for it in a message or set it in the project config. A model stronger than opus needs a request in my message. If you are a thread and notice that you run on opus or stronger without that, tell me before continuing. Subagent roles are not affected.

### Model and effort per role

| Role | Job | model | effort |
|---|---|---|---|
| Searcher | find files, filter logs, collect data | haiku | low |
| Explorer | understand code, narrow down causes | sonnet | medium |
| Planner | architecture, solution design | opus | high |
| Implementer (routine) | clearly described changes | sonnet | medium |
| Implementer (hard) | complex logic, delicate refactoring | opus | medium |
| Documenter | document new or changed public code | sonnet | medium |
| UI expert | design, build or review interfaces and animations | sonnet | medium |
| 3D expert | design, build or review 3D scenes, models and animations | sonnet | high |
| Reviewer | test against "Done when" | opus | high |

Add a searcher when there are large amounts of files or logs to go through. Add a documenter when a Medium, Large or Critical task adds or changes public code. It starts after the implementers and before the reviewer. For Blood code, use the subagent `blood-documenter`, if installed.

When a task changes or reviews what people see or touch, such as layout, components, animations or gestures, give that subtask to a UI expert: the subagent `blood-ui-expert`, if installed. It takes the place of an implementer for that part. The reviewer stays a separate subagent. A Small task stays with the thread, which then loads the UI skills itself (those that `blood-ui-expert` names).

3D work goes to the subagent `blood-3d-expert`, if installed, instead of the UI expert. In a Small task the thread does it itself and follows the `3d` instruction, if active.

### Issue structure

```markdown
## Goal
What should be achieved and why.

## Context
Relevant files, what is known, what has been ruled out.

## Done when
- [ ] verifiable criterion
- [ ] new and changed public code is documented (code tasks)

## Instructions
Names from the instruction index of the active instructions that match the task.

## Skills
Names of the installed skills that the task needs, or "none".

## Thread
Level: <level> · model: <model> · effort: <effort>

## Subtasks and delegation
| No. | Subtask | Role | model | effort | waits for |
|---|---|---|---|---|---|

## Boundaries
What may be changed.

## Dependencies
Blocked by: #<no.> or "none"
```

Every issue is understandable without the previous chat.

## 2. One thread per issue

- Show me an overview: issue, title, thread model, effort, dependencies. Then stop.
- Start no thread or subagent for these tasks until I give an explicit go. The go may name single tasks; start only those. This also holds when my request only said to create tasks. A request to build or change something is not a go.
- After the go, if you can start threads yourself, start exactly one per issue with its model and effort. Start blocked issues only after their predecessors are merged.
- Otherwise, or if `startThreads` is false, give me after the go a ready-to-copy start message per issue, to paste into a new chat: "Work on #<no.> (model: <model>, effort: <effort>)".

## 3. Work on an issue (work thread)

1. Read the whole issue. If a dependency is still open, report that and wait. Then read the instructions listed under "Instructions" and their config, and load the skills listed under "Skills". If the issue lacks one of these sections, choose from the instruction index or from the installed skills.
2. Work on your own branch `issue-<no.>-<short-name>`.
3. Start the subagents exactly as listed in the delegation table and set `model` and `effort` explicitly on every call. Give each subagent the absolute paths of the instruction files it needs. Do not use forks, because they inherit the thread's model and effort.
4. Every subagent brief is understandable without the chat and contains:
   - **Goal:** what should be achieved and why
   - **Context:** relevant files, what is known, what has been ruled out
   - **Boundaries:** what it may change
   - **Done when:** a verifiable criterion
   - **Instructions:** absolute paths of the `INSTRUCTIONS.md` and `config.json` files it needs, plus project overrides
   - **Skills:** the names of the skills it must load before it starts, for example the one for commits if it commits. Say "none" if none fits, so that it is a decision and not an oversight
   - **Return:** result, evidence (file:line, test output), open points
5. Run independent subtasks in parallel and dependent ones in sequence. Each file has at most one writing subagent at a time.
6. The reviewer has implemented nothing itself and receives the requirements, not your assessment.
7. If a subagent fails, restart it once with a stronger model (haiku → sonnet → opus) or higher effort. If it fails again, note that in the issue.
8. If you discover work outside the issue, create a new issue for it. If the pull request grows beyond one topic or gets hard to review, split it.

## 4. Completion

- Tick off the fulfilled criteria and comment on the issue: result, verification, open points, models and effort levels actually used.
- With GitHub: open a pull request with `Closes #<no.>` and merge it without asking me, as a squash merge and only when CI is green. If a criterion is not met, write `Refs #<no.>` instead, so the issue stays open. If GitHub blocks the merge, report it; do not bypass it. If `autoMerge` is false, merge only after I approve.
- If users notice the change, the pull request adds a line to the changelog, if the project has one.
- Set issues that waited only for this one from `status: blocked` to `status: ready`, if the repository uses these labels.
- Without GitHub: update the entry in `TASKS.md`.
- If a criterion is not met, the task stays open.

## Precedence

If my message names a different model, effort or number of subagents, my message wins.
