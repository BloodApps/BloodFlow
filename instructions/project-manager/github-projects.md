# GitHub Projects for BloodApps

A project shows issues; it does not hold a second truth. Everything that belongs to a task is set on the issue, and the project follows. The [documentation](https://docs.github.com/en/issues/planning-and-tracking-with-projects) has the details. Checked on 2026-12-30.

## A project for a new app

Create it from the template [BloodApps app](https://github.com/orgs/BloodApps/projects/9). The new project gets the views, fields, charts, starter drafts, workflows and the setting for the status sync. It does not get the description, the readme, auto-add workflows, links to repositories, access rights or items.

```sh
gh project copy 9 --source-owner BloodApps --target-owner BloodApps --title BloodName --drafts
gh project edit NUMBER --owner BloodApps --description "The sentence that describes the app" \
  --readme "$(gh project view 9 --owner BloodApps --format json --jq .readme)"
gh project link NUMBER --owner BloodApps --repo BloodApps/BloodName
gh project link 1 --owner BloodApps --repo BloodApps/BloodName      # public repositories only
```

Then, in this order:

1. Fit the readme to the app: the command above copies the text of the template.
2. Turn on "Auto-add to project" with the filter `is:issue is:open`, in the browser under Workflows. GitHub Free allows one per project, so one repository. It adds only issues that are created or changed later.
3. Add the issues that exist already, to the project and, if the repository is public, to project 1.
4. Turn the starter drafts into issues with a type, and fill their fields.
5. Add a view for the app to project 1.
6. A copy is private. Making it public needs my OK.

Read the project back: views, status options, sync, links and the number of items.

Change the template when something should hold for every new app. That does not change projects that exist, so carry the change over to them. A template cannot have status updates.

## Status

The sync with the issue status is on in every project. Set the status on the issue. Turning the sync on changes nothing at first: each item follows with its next change. After setting many issues at once, compare the project with the issues.

## Fields

- Type, Priority and the other fields come from the issue. Never create a project field for something that an issue field has.
- A public project shows only fields that are public in the organization: Priority and Effort. The others are restricted, so they are missing there for everyone, and only members see them on the issue. Making a field public needs my OK.
- "Parent issue" and "Sub-issues progress" show the hierarchy.

## Views

A view answers one question. The app projects have these; hide subtasks with `-type:Subtask`, except where a view is about them.

| View | Question | Filter |
|---|---|---|
| Board | What is happening now? | `-type:Subtask` |
| Next up | What can start? | `status:Todo -type:Subtask`, sorted by priority |
| Milestones | How far is each milestone? | grouped by milestone |
| Epics | How far is each large goal? | `type:Epic` |

A view is created and changed with the GraphQL mutations `createProjectV2View` and `updateProjectV2View`.

## Workflows

- "Item closed" and "Pull request merged" set Done. "Auto-close issue" closes an issue that is moved to Done, so nobody moves cards to Done by hand.
- "Auto-archive items" stays off as long as the board is easy to read. Archived items are missing from the charts. If it is needed: `is:closed updated:<@today-3m`.

## Progress

- The chart "Burn up" under Insights shows open and finished work over time. Add a chart only for a question that somebody asks.
- A status update ("On track", "At risk", "Off track") is a public statement in a public project. Write it only when I ask for it, with facts from the check-in.

## Access

The project commands need a token with the scope `project`, for example `gh auth refresh -s project`. Making a project public, closing it and deleting it need my OK.
