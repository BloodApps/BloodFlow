---
name: "new-app"
description: "From an idea to the first line of code: plan the app completely, prototype and design it, set up Git with issues and a project, and only then build. Use when starting a new app, or a new part of one that brings new screens or a new platform."
argument-hint: "the idea, e.g. 'an app that sorts my photos'"
labels: [app, planning, research, platforms, prototype, design]
---

# Building a new app: plan first, build last

For a new app, and for a new part of one that brings new screens or a new platform. project-workflow says how tasks, threads and subagents work. This says what has to be settled before anything is built.

## Rules

- Four phases, in this order: plan, prototype and design, Git, build. Each of the first three ends with something I see and approve, and the next one does not start before that.
- Write no code of the app before phase 4. A small experiment that answers a question of the plan is fine, and you throw it away.
- An open question is written down as open. The plan is not finished while one of them could change what gets built.
- The plan of a small app is short, but it answers every point.
- Phases 1 to 3 are planning, and the planning thread of project-workflow does them itself. It may start the research expert and the UI expert for them without a further go. Build tasks are filed in phase 3, not before.
- A new app has no repository yet, so phases 1 and 2 need no issues. An app that has one gets an issue for the plan and the prototype, and the build tasks are blocked by it.
- In BloodApps, `bloodapps` adds its own rules to these phases, if active.

## 1. Plan

1. Read what I already said, then ask me what is missing: a few questions at a time, each with your suggestion.
2. Have the research done: give it to the subagent `blood-research-expert`, if installed, else do it yourself. It finds out what comparable apps do, what this one needs, and whether it can be built for the chosen systems.
3. Write the plan. Until the app has a repository, it is a document or a file that I can read.

| Part | What it says |
|---|---|
| Purpose | the name, what the app does and for whom, in one sentence |
| Features | what the first version must do, what comes later, what it will not do |
| Kind and platforms | see below |
| Needs | data and where it lives, accounts and sign-in, services and what they cost, rights on the system, libraries, hardware |
| Security and privacy | which data it handles, what leaves the device, what it asks permission for |
| Languages | of the interface |
| Done | how we know that the first version works |
| Risks and open questions | what could stop or change the plan |

### Kind and platforms

Always settle which kind of app it is, and for which systems and devices. Do not assume one.

| Kind | Settle |
|---|---|
| Web | which browsers, and whether it also has to work on a phone |
| Desktop | Windows, macOS, Linux (which distributions) |
| Mobile | Android only or iOS too; phone, tablet or both |

For each chosen system, say the oldest version, how the app reaches people (store, download), and whether we can build and test it. Building for iOS and macOS needs an Apple computer. List the features that differ between systems or are left out on one; the app hides them there. Where a system raises doubts, ask its platform expert, if installed, such as `blood-android-expert`.

**Approval:** I approve the plan.

## 2. Prototype and design

An app with a window or a screen is drawn before it is built. An app without an interface, such as a library, skips this phase.

1. Ask me about the design: one of the ready themes, or a design system of its own with colours, type, spacing, components and their states, in dark and light.
2. Draw it as a design page (below). This is the standard for every design and prototype, also for a change to an app that already exists.
3. Give me the link or the file and tell me what I can do there: try it out, mark spots, tick off points and comment.
4. Wait until I say that I am done. Only then work my marks and comments into the design.
5. Before every change, read all marks and comments. Keep what I changed.
6. Repeat until I approve.

### The design page

One clickable HTML page per app that I can try out like the app.

- **Try out:** the screens respond to clicks, with the empty, loading and error states where they matter. A phone and a desktop get layouts of their own.
- **No real services:** AI, accounts and other services are simulated, and all data is made up.
- **Mark:** a button "Mark" lets me click any spot and write a note there.
- **Checklist:** a list beside the design names every point to check, each with a checkbox, a counter or progress bar and a switch that hides what is done. A click on a point jumps to its spot.
- **Each point** opens and says how it is today, what is new and what to try, with an example before and after where something changes, and a comment field that saves by itself.
- **Reading back:** marks, ticks and comments are stored where you can read them yourself, such as a published page with a database. Where that is not possible, the page has a button that copies them for the chat.

Build it with the subagent `blood-ui-expert`, if installed, and with `blood-animotion-expert` where movement matters. Where a ready theme of the app exists, the page uses it.

**Approval:** I approve the screens and the design. Note it with its date: the tasks that build the interface name the approved screens and that date.

## 3. Git, issues and project

1. Put the app under Git, on GitHub if possible, because of its issues and projects. Without GitHub, tasks go to `TASKS.md`, as project-workflow says.
2. Add the approved plan to the repository as `docs/PLAN.md`, with pictures of the approved screens. No private data, and no edit link of a design.
3. File the build tasks as project-workflow and `project-manager` say, and put them on the project board. Each names its systems.

**Approval:** I have seen the tasks and give the go.

## 4. Build

- Start only the tasks my go names, as project-workflow says.
- Build what the plan says. If something turns out wrong or a new wish comes up, change the plan first, ask me, then build.

## Report

The phase you are in, what is settled, the open questions, and what you need from me.
