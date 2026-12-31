# BloodFlow

Working instructions for Claude Code, shared by all BloodApps projects.

They tell Claude how to work here: plan first and write issues (a new app is planned and prototyped before it is built), start only after a go, give each issue its own thread, delegate with a set model and effort, check the result, then open a pull request. Further instructions cover Blood code and its documentation, the rules for BloodApps repositories, Git, task planning, project management and changelogs. Instructions for single topics such as Rust, SQLite or shell scripts are included but off by default.

Only a short index is always loaded. Claude reads the text of an instruction when it matches the task, so the rest costs no context.

## Start

Paste this into a new Claude Code chat to install them for all your projects:

```text
Install or update the instructions from https://github.com/BloodApps/BloodFlow (folder instructions/) for all my projects. Follow the section "Install by prompt" in instructions/README.md.
```

[instructions/README.md](instructions/README.md) also explains how to install them for a single project, by command, and how to switch instructions on or off per project.

## What is where

- [instructions/INDEX.md](instructions/INDEX.md): all instructions, when each one applies and whether it is on by default
- `instructions/<name>/`: one instruction, with its text in `INSTRUCTIONS.md` and its settings in `config.json`
- `agents/`: subagents for Claude Code, such as `blood-documenter`, which documents Blood code, `blood-ui-expert`, which designs and reviews interfaces and animations, `blood-3d-expert` for 3D work, `blood-project-manager`, which plans and maintains issues and projects, `blood-discord-expert`, which plans and reviews Discord servers, `blood-android-expert`, `blood-ios-expert`, `blood-macos-expert`, `blood-windows-expert` and `blood-linux-expert` for the system code, builds and security of each platform, `blood-research-expert`, which finds out what a new app needs before it is planned to the end, and `blood-expert-builder`, which builds further experts and checks the skills they get
- `skills/`: BloodApps' own skills, such as `blood-skill-vetting` for checking third-party skills
- [instructions/CLAUDE.template.md](instructions/CLAUDE.template.md): the `CLAUDE.md` that loads the index

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in the [changelog](CHANGELOG.md).

## License

[MIT](LICENSE)
