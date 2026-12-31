# Issue metadata through the GitHub API

Checked on 2026-12-30 with the REST API version `2026-03-10`. Issue status is a public preview, so look at the [documentation](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses) when a call fails.

Set these once per shell. `$R` is the repository, `$N` the number of the issue.

```sh
R=repos/BloodApps/BloodRunner
N=1
api() { gh api -H 'X-GitHub-Api-Version: 2026-03-10' "$@"; }
```

## Read an issue

```sh
api "$R/issues/$N" --jq '{type: .type.name, status: .status.name, parent: .parent_issue_url,
  fields: [.issue_field_values[] | "\(.issue_field_name)=\(.single_select_option.name // .value)"],
  dependencies: .issue_dependencies_summary}'
```

Area, Priority and Effort are public. The other fields are missing for people who are not members.

## Type and status

Both take the name. They can be set when the issue is created or later.

```sh
api -X PATCH "$R/issues/$N" -f type=Story -f status=Todo
api "$R/issue-types" --jq '.[].name'
api "$R/planning-statuses" --jq '.[].name'
```

## Fields

`POST` adds or changes the named fields and keeps the others. `PUT` replaces all of them. A multi-select
field such as Area takes a list, and the list replaces its earlier values.

```sh
api -X POST "$R/issues/$N/issue-field-values" --input - <<'JSON'
{"issue_field_values": [
  {"field_id": 52227771, "value": ["App", "Tools"]},
  {"field_id": 52123519, "value": "High"},
  {"field_id": 52194329, "value": "Reviewer"}
]}
JSON
```

| Field in BloodApps | ID | Values |
|---|---|---|
| Area (one or several) | 52227771 | App, Desktop, CLI, API, Website, Engine, AI models, Instructions, Writer, Audio, 3D, FL Studio, Suno, Data, Theme, Browser, System, Safety, Release, Installer, Tools |
| Priority | 52123519 | Urgent, High, Medium, Low |
| Effort | 52123522 | High, Medium, Low |
| Level | 52194257 | Small, Medium, Large, Critical |
| Agent | 52194329 | Work thread, Planning thread, Explorer, Planner, Implementer, Reviewer, Blood documenter, UI expert, 3D expert, Searcher, Human |
| Model | 52194370 | Haiku, Sonnet, Opus, Fable |
| Model effort | 52194411 | Low, Medium, High |
| Verification | 52194456 | CI, CI and manual test, Manual test, Read-through |
| Start date | 52123520 | `YYYY-MM-DD` |
| Target date | 52123521 | `YYYY-MM-DD` |

With access to the organization, `api orgs/BloodApps/issue-fields` shows the current list.

## Relationships

These calls want the database ID of the other issue, not its number. It may be in another repository.

```sh
ID=$(api "$R/issues/2" --jq .id)
api -X POST "$R/issues/$N/sub_issues" -F sub_issue_id="$ID"                # $N is the parent
api -X POST "$R/issues/$N/dependencies/blocked_by" -F issue_id="$ID"        # $N has to wait
api "$R/issues/$N/dependencies/blocked_by" --jq '.[] | "\(.number) \(.state)"'
api "$R/issues/$N/dependencies/blocking" --jq '.[] | "\(.number) \(.state)"'
api -X POST "$R/issues/$N/relates_to" -F issue_id="$ID"
api "$R/issues/$N/relates_to" --jq '.[].number'
```

`-X DELETE` with `/$ID` at the end removes a dependency or a "relates to".

## Many issues at once

GitHub slows down more than about 80 new issues or comments in a minute and 500 in an hour. Write in small steps with a pause, and read everything back at the end.

## Projects

```sh
gh project item-add 1 --owner BloodApps --url https://github.com/BloodApps/BloodRunner/issues/1
```

Everything else about projects, such as the template for a new app, views and workflows, is in [github-projects.md](github-projects.md).
