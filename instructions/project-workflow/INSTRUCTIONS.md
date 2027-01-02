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

Load only the parts of these instructions that the current task needs. Do not load every section, field list or extra file at once. Read a section when that step applies.

The diagrams in [workflow.md](workflow.md) are the template of a run. Read them when you are unsure what comes next; where this text differs, this text wins.

## Talking to me

Where there is a coordinator, I should hardly ever have to talk to a worker: I talk to the coordinator. Workers send it their questions, results and requests for approval, and it brings me my answers back to them.

## 0. Determine your role

- With a coordinator that only takes requests and talks to me, it hands planning to a worker, and that worker is the planning thread.
- If you are already the planning thread in this chat (you created or extended tasks for my request), you stay it: on my go, continue at section 2, even if the go names single tasks. For a new request, continue at section 1. A work thread stays a work thread, even if it creates follow-up issues.
- Else, if my message names an issue or a task from the list (e.g. "#12"): you are a **work thread**, continue at section 3. That message is the go for this issue.
- Otherwise you are the **planning thread**, continue at section 1. You are the task creator: you create tasks and implement nothing yourself.

## 1. Create tasks (before any implementation)

1. Look at the project and the open tasks. If one already fits, extend it instead of creating a new one.
2. Split the request into tasks that one thread each can finish and verify on its own, and that each end in one small pull request with one topic. Prefer several small ones to a large one, because they are easier to review. A small task stays a single issue.
   A new app, or a new part of one that brings new screens or a new platform, is planned and prototyped before its build tasks are filed, as `new-app` says, if active. As planning thread you do that planning yourself.
3. Classify each task (see below).
4. Create them:
   - **With GitHub access:** one main issue per task in the project's repository, and one sub-issue per subtask. Type, fields, status and relationships go into GitHub's own places, as `project-manager` describes; labels name topics such as documentation or security, and at least one topic label is required before work starts. Take a fitting existing label first. If no fitting label exists for an issue, the agent creates the label and sets it. This applies to all agents and all repos. Type, area, priority, status and dependencies are never labels. If the repository has no issue types or fields, keep the sections "Thread", "Subtasks and delegation" and "Dependencies" in the text.
   - **In BloodApps repositories:** write issues, pull requests and comments in English, whatever language I write in. Add the main issues to the project of the app, and those of public repositories to the [shared GitHub project](https://github.com/orgs/BloodApps/projects/1) as well. If you cannot reach one, tell me which issues are missing there.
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
| Research expert | find out what a new app or a large feature needs | sonnet | high |
| Documenter | document new or changed public code | sonnet | medium |
| UI expert | design, build or review interfaces and animations | sonnet | medium |
| 3D expert | design, build or review 3D scenes, models and animations | sonnet | high |
| Animotion expert | design, build or review animation where movement is the point | sonnet | high |
| Expert builder | build or change an expert subagent, find and check skills | sonnet | high |
| Platform expert | design, build or review system code for Android, iOS, macOS, Windows or Linux | sonnet | high |
| Reviewer | test against "Done when" | opus | high |

Add a searcher when there are large amounts of files or logs to go through. Add a documenter when a Medium, Large or Critical task adds or changes public code. It starts after the implementers and before the reviewer. For Blood code, use the subagent `blood-documenter`, if installed.

When a task changes or reviews what people see or touch, such as layout, components, animations or gestures, give that subtask to a UI expert: the subagent `blood-ui-expert`, if installed. It takes the place of an implementer for that part. The reviewer stays a separate subagent. A Small task stays with the thread, which then loads the UI skills itself (those that `blood-ui-expert` names).

Animation where the movement is the point, such as a mascot or character, a logo animation, a video or scroll-driven motion, goes to the subagent `blood-animotion-expert`, if installed, instead of the UI expert. Ordinary transitions and states stay with the UI expert. In a Small task the thread does it itself and loads what `blood-animotion-expert` names.

3D work goes to the subagent `blood-3d-expert`, if installed, instead of the UI expert. In a Small task the thread does it itself and follows the `3d` instruction, if active.

When a task changes or reviews what meets one system, such as its interfaces, build, packaging, signing, tests or security, give that subtask to a platform expert: the subagent `blood-android-expert`, `blood-ios-expert`, `blood-macos-expert`, `blood-windows-expert` or `blood-linux-expert`, if installed, one for each system the task touches. It takes the place of an implementer for that part. Interfaces and animations stay with the UI expert, and the reviewer stays a separate subagent. A Small task stays with the thread, which then loads the skills that the expert names.

Research on what a new app or a large feature needs, such as comparable apps, libraries, services or platform rules, goes to the subagent `blood-research-expert`, if installed.

A new or changed expert subagent, and the search for skills or the check of one before it is adopted, go to the subagent `blood-expert-builder`, if installed. The thread asks me before it installs what the builder names, and tries a new expert on one task before it is called done.

The subagent `blood-discord-expert`, if installed, plans and reviews Discord servers. It has no row in the table above and no Agent field value.

When the Model field names a model that is unavailable (quota exhausted or not accessible), the agent falls back to the closest available model in capability and says which one, instead of failing.

For programming tasks Grok 4.7 is the default. Claude Opus 5.6 is also strong at programming. Issue model fields should take this recommendation into account. The Model field keeps the allowed values Haiku, Sonnet, Opus and Fable. Opus on that field names Claude Opus 5.6. Grok 4.7 is not a Model field option; when Grok 4.7 runs the programming work, set Model to Opus so the field still records a model that is strong at programming.

### Expert roles and the Agent field

An expert is the file `agents/blood-<job>-expert.md`. Its default model and effort are the matching entry under `roles` in `config.json` and the row in the table above. The GitHub field Agent must use a value that exists on the field. Do not invent a value, and do not change Agent on an existing issue. A new value needs the owner of the organization.

| Role | config.json | Agent file | Agent field |
|---|---|---|---|
| Searcher | searcher | none | Searcher |
| Explorer | explorer | none | Explorer |
| Planner | planner | none | Planner |
| Implementer (routine or hard) | implementerRoutine, implementerHard | none | Implementer |
| Research expert | researchExpert | blood-research-expert | none yet |
| Documenter | documenter | blood-documenter | Blood documenter |
| UI expert | uiExpert | blood-ui-expert | UI expert |
| 3D expert | expert3d | blood-3d-expert | 3D expert |
| Animotion expert | animotionExpert | blood-animotion-expert | none yet |
| Expert builder | expertBuilder | blood-expert-builder | none yet |
| Platform expert | platformExpert | blood-android-expert, blood-ios-expert, blood-macos-expert, blood-windows-expert, blood-linux-expert | none yet |
| Reviewer | reviewer | none | Reviewer |
| Discord expert | none | blood-discord-expert | none yet |

Roles with no Agent field value: Research expert, Platform expert, Expert builder, Discord expert, Animotion expert. Until the owner adds a value, file the subtask with the closest existing Agent value (often `Implementer`) and name the expert in the text and under Skills. `blood-project-manager` is a subagent for planning, not an expert role; its Agent value is `Planning thread`.

### Issue structure

The main issue describes the whole task:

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

## Boundaries
What may be changed: files or folders, as narrow as possible.
```

Each subtask is a sub-issue of type Subtask with a text of its own. Medium, Large and Critical tasks have one per subagent from the table above:

```markdown
## Goal
What this step achieves for the main issue.

## Context
What this step needs to know: files, decisions, results of the steps before it.

## To do
The work, step by step.

## Done when
- [ ] verifiable criterion

## Skills
Names of the installed skills to load, or "none".

## Hands over
What the next step or the main issue gets from it.
```

The rest is not text but a field or relationship of the issue:

| What | Where |
|---|---|
| Level; model and effort of the thread | fields of the main issue, with Agent `Work thread` |
| Role, model and effort of a subagent | fields of the subtask: Agent, Model, Model effort |
| Order of the subtasks, dependencies on other issues | "Blocked by" |

Without GitHub, `TASKS.md` or the chat holds the same as text: a section "Thread" (level, model, effort), a table "Subtasks and delegation" (No., subtask, role, model, effort, waits for) and a section "Dependencies".

Every issue is understandable without the previous chat.

## 2. One thread per issue

- Compare the boundaries of the issues, and of those that are In progress or In review. Where they overlap, they do not run at the same time: an issue already In progress or In review goes first, then existing dependencies decide, then priority. Set the other one to "Blocked by" it and to Backlog, and say in the overview that the only reason is the overlap. If my go names only the waiting issue and the other has not started, turn the dependency around. A file that many tasks touch, such as a manifest, a lock file or a CI workflow, has one issue at a time. A line each task adds to the changelog does not count.
- Show me an overview: issue, title, thread model, effort, dependencies. Then stop.
- Start no thread or subagent for these tasks until I give an explicit go. The go may name single tasks; start only those. This also holds when my request only said to create tasks. A request to build or change something is not a go.
- After the go, if you can start threads yourself, start exactly one per issue with its model and effort. Start blocked issues only after their predecessors are merged.
- Otherwise, or if `startThreads` is false, give me after the go a ready-to-copy start message per issue, to paste into a new chat: "Work on #<no.> (model: <model>, effort: <effort>)".

## 3. Work on an issue (work thread)

1. Read the whole issue with its fields, relationships and subtasks. If a dependency is still open, report that and wait. If "Boundaries" is missing, work them out from the context and write them into the issue. Compare them with those of the other issues In progress or In review: if they overlap, set "Blocked by", leave the status at Backlog, report it and wait. Otherwise set the status from Todo to In progress. Then read the instructions listed under "Instructions" and their config, and load the skills listed under "Skills". Read only those files, and only the sections that apply. If the issue lacks one of these sections, choose from the instruction index or from the installed skills.
2. Work on your own branch `issue-<no.>-<short-name>`.
3. Start one subagent per subtask, exactly as its fields say, and set `model` and `effort` explicitly on every call. Set the subtask to In progress when its subagent starts, and to Done when its criteria are met and ticked. Give each subagent the absolute paths of the instruction files it needs. Do not use forks, because they inherit the thread's model and effort.
4. Every subagent brief is understandable without the chat. It starts from the text of the subtask and contains:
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
8. Change nothing outside the boundaries, except the task's own changelog line. If the task needs another file, check that no other issue In progress or In review has it, and add it to the boundaries with a comment that says why. Ask me first if the issue or I excluded that file, or if it changes the goal. If another issue has it, set "Blocked by", report it and go on with what does not need the file. If that issue also waits for this one, stop and ask me which goes first.
9. If you discover work outside the issue, create a new issue for it. If the pull request grows beyond one topic or gets hard to review, split it.

## 4. Completion

- Tick off the fulfilled criteria and close the work with the handoff comment below on the issue. Write it so that someone who has not seen the thread can carry on. A thread that stops before it is finished writes it too, names its branch, and sets the issue to Todo, or to Backlog if something blocks it. If unmerged work is left on the branch, it says so under Open, so that I can decide whether others may use these files.
- With GitHub: open a pull request with `Closes #<no.>`, and merge it only after I approve, as a squash merge and only when CI is green. If `autoMerge` is true, or I have allowed merging without approval for a stated period that is still running, merge it without asking me. If a criterion is not met, write `Refs #<no.>` instead, so the issue stays open. If GitHub blocks the merge, report it; do not bypass it.
- If users notice the change, the pull request adds a line to the changelog, if the project has one.
- While the pull request waits for my approval, set the main issue from In progress to In review. After the merge, set the main issue from In review to Done, close the subtasks before the main issue, then set each issue that waited only for this one from Backlog to Todo.
- Without GitHub: update the entry in `TASKS.md` and put the handoff there. Without git, name the files checked instead of a commit.
- If a criterion is not met, the task stays open.

### Handoff comment

```markdown
## Handoff
- **Result:** what is done, and what is not
- **Checked:** how, with the outcome, at commit `<short hash>`
- **Open:** open points and decisions that are needed, or "none"
- **Next:** what comes next and what it needs to know, or "nothing". This is a hint, not a go
- **Models used:** roles with model and effort
```

A check counts only for the commit it ran on. Name the last commit of the pull request branch; the squash merge needs no new check. After a later change, check again and update the comment.

## Precedence

If my message names a different model, effort or number of subagents, my message wins.
