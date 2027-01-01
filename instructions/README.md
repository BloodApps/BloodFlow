# Instructions

Instructions for coding agents (Cursor, Claude, and future agents). They work in every project; what only holds for BloodApps says so. Each one has its own folder with `INSTRUCTIONS.md` (header and text) and `config.json` (defaults and allowed options). Examples and other material go in the same folder. Claude Code installs them as below; Cursor and other agents follow them through `AGENTS.md`.

- `INDEX.md`: all instructions with default state, use and labels
- `CLAUDE.template.md`: the `CLAUDE.md` that loads the index
- `../agents/`: subagents that work by these instructions, one file each
- `../skills/`: BloodApps' own skills, one folder each
- `<name>/`: one instruction. The index says which ones are on by default.

Only the index is in context. An instruction's text is read when it is active and matches the task. Load only the fields, rules and documentation that apply; read a section only when it is needed.

## Skills

The subagents `blood-ui-expert`, `blood-3d-expert`, `blood-project-manager`, `blood-android-expert`, `blood-ios-expert` and `blood-animotion-expert` use skills that are not part of this repository:

- `ui-animation` from [mblode/agent-skills](https://github.com/mblode/agent-skills): `npx skills add https://github.com/mblode/agent-skills --skill ui-animation -g -a claude-code` installs it for all projects. Without `-g` it goes into the current project.
- `ui-ux-pro-max` from [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): `npx skills add https://github.com/nextlevelbuilder/ui-ux-pro-max-skill --skill ui-ux-pro-max -g -a claude-code`. It needs Python 3. Install only this skill: the project's own installer adds further ones that call paid services.
- `minimalist-ui` from [Leonxlnx/taste-skill-classics](https://github.com/Leonxlnx/taste-skill-classics): `npx skills add https://github.com/Leonxlnx/taste-skill-classics --skill minimalist-ui -g -a claude-code`
- `gsap-core` from [greensock/gsap-skills](https://github.com/greensock/gsap-skills), for `blood-animotion-expert` on websites (checked at `aed9cfd`): `npx skills add greensock/gsap-skills@aed9cfd3277740755f6bfc1155c7aa645403b760 --skill gsap-core -g -a claude-code`
- `gsap-timeline` from [greensock/gsap-skills](https://github.com/greensock/gsap-skills), for `blood-animotion-expert` on websites (checked at `aed9cfd`): `npx skills add greensock/gsap-skills@aed9cfd3277740755f6bfc1155c7aa645403b760 --skill gsap-timeline -g -a claude-code`
- `gsap-scrolltrigger` from [greensock/gsap-skills](https://github.com/greensock/gsap-skills), for `blood-animotion-expert` on websites (checked at `aed9cfd`): `npx skills add greensock/gsap-skills@aed9cfd3277740755f6bfc1155c7aa645403b760 --skill gsap-scrolltrigger -g -a claude-code`
- `gsap-plugins` from [greensock/gsap-skills](https://github.com/greensock/gsap-skills), for `blood-animotion-expert` on websites (checked at `aed9cfd`): `npx skills add greensock/gsap-skills@aed9cfd3277740755f6bfc1155c7aa645403b760 --skill gsap-plugins -g -a claude-code`
- `gsap-react` from [greensock/gsap-skills](https://github.com/greensock/gsap-skills), for `blood-animotion-expert` on websites (checked at `aed9cfd`): `npx skills add greensock/gsap-skills@aed9cfd3277740755f6bfc1155c7aa645403b760 --skill gsap-react -g -a claude-code`
- `gsap-frameworks` from [greensock/gsap-skills](https://github.com/greensock/gsap-skills), for `blood-animotion-expert` on websites (checked at `aed9cfd`): `npx skills add greensock/gsap-skills@aed9cfd3277740755f6bfc1155c7aa645403b760 --skill gsap-frameworks -g -a claude-code`
- `gsap-utils` from [greensock/gsap-skills](https://github.com/greensock/gsap-skills), for `blood-animotion-expert` on websites (checked at `aed9cfd`): `npx skills add greensock/gsap-skills@aed9cfd3277740755f6bfc1155c7aa645403b760 --skill gsap-utils -g -a claude-code`
- `gsap-performance` from [greensock/gsap-skills](https://github.com/greensock/gsap-skills), for `blood-animotion-expert` on websites (checked at `aed9cfd`): `npx skills add greensock/gsap-skills@aed9cfd3277740755f6bfc1155c7aa645403b760 --skill gsap-performance -g -a claude-code`
- `3dviz-pro-max` from [viettranx/3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max), for `blood-3d-expert`: `npx skills add https://github.com/viettranx/3dviz-pro-max --skill 3dviz-pro-max -g -a claude-code`. It needs Python 3, and Node for its web scenes.
- `github-issues` from [github/awesome-copilot](https://github.com/github/awesome-copilot), for `blood-project-manager`: `npx skills add https://github.com/github/awesome-copilot --skill github-issues -g -a claude-code`
- `github-project-management` from [ruvnet/ruflo](https://github.com/ruvnet/ruflo), for `blood-project-manager`: `npx skills add https://github.com/ruvnet/ruflo --skill github-project-management -g -a claude-code`. The agent takes only its planning ideas. Its commands run the packages `ruv-swarm` and `claude-flow`, which BloodApps does not use.
- `android-jni-security` from [android/skills](https://github.com/android/skills), for `blood-android-expert` (checked at `c3391a1`): `npx skills add android/skills@c3391a1fd07434c7d4e4b34838cbca26e5f569d0 --skill android-jni-security -g -a claude-code`
- `android-intent-security` from [android/skills](https://github.com/android/skills), for `blood-android-expert` (checked at `c3391a1`): `npx skills add android/skills@c3391a1fd07434c7d4e4b34838cbca26e5f569d0 --skill android-intent-security -g -a claude-code`
- `android-permissions-security` from [android/skills](https://github.com/android/skills), for `blood-android-expert` (checked at `c3391a1`): `npx skills add android/skills@c3391a1fd07434c7d4e4b34838cbca26e5f569d0 --skill android-permissions-security -g -a claude-code`
- `ios-simulator` from [dpearson2699/swift-ios-skills](https://github.com/dpearson2699/swift-ios-skills), for `blood-ios-expert` (checked at `0f7263c`): `npx skills add dpearson2699/swift-ios-skills@0f7263c13e8617e9d07bb63887c214120320e8d4 --skill ios-simulator -g -a claude-code`. Its license, PolyForm Perimeter, forbids offering a competing product with it, so copy no text from it into this repository.
- `frontend-design`: a plugin for Claude Code, installed with `/plugin install frontend-design@claude-plugins-official`.

`blood-expert-builder` and the check of skills use `writing-for-agents` from [mattpocock/skills](https://github.com/mattpocock/skills) (checked at `558baad`): `npx skills add mattpocock/skills@558baad362af1352fb24c7998d758ba15ed8d581 --skill writing-for-agents -g -a claude-code`. For a skill of its own, the builder also uses `skill-creator` or `writing-skills`, from the plugins `/plugin install skill-creator@claude-plugins-official` and `/plugin install superpowers@claude-plugins-official`.

BloodApps' own skills are in [`skills/`](../skills/):

- `blood-skill-vetting`: how a third-party skill is checked before it is used, for `blood-expert-builder` and for everyone who adds a skill.

A skill is text that the agent follows, so check a new or updated one with `blood-skill-vetting` before you use it.

## Install by prompt

Paste the matching prompt into a new Claude Code chat.

For all projects on this machine:

```text
Install or update the instructions from https://github.com/BloodApps/BloodFlow (folder instructions/) for all my projects.
Clone the repository into a temporary folder and copy instructions/ to ~/.claude/instructions/, the files in agents/ to ~/.claude/agents/ and the folders in skills/ to ~/.claude/skills/.
Install the skills listed under "Skills" in instructions/README.md, and show me each before you install it.
If ~/.claude/CLAUDE.md does not exist, create it from instructions/CLAUDE.template.md. If it exists, replace its old instructions section with the template and keep everything else. No instruction text may be imported with @, only the index.
Where an existing file differs, show me the difference and ask before replacing it.
Afterwards check that every @ reference in ~/.claude/CLAUDE.md points to an existing file.
```

For the current project only (also for cloud and teams):

```text
Install or update the instructions from https://github.com/BloodApps/BloodFlow (folder instructions/) in this project.
Clone the repository into a temporary folder and copy instructions/ to .claude/instructions/, the files in agents/ to .claude/agents/ and the folders in skills/ to .claude/skills/.
Install the skills listed under "Skills" in instructions/README.md into this project, and show me each before you install it.
If .claude/CLAUDE.md does not exist, create it from instructions/CLAUDE.template.md. If it exists, replace its old instructions section with the template and keep everything else. No instruction text may be imported with @, only the index.
Where an existing file differs, show me the difference and ask before replacing it.
Afterwards check that every @ reference in .claude/CLAUDE.md points to an existing file. Commit only after my OK.
```

## Install by command

Fresh installs only: existing files are kept, so use the prompt above to update. Run in the root of this repository.

```bash
mkdir -p ~/.claude/agents ~/.claude/skills
cp -rn instructions ~/.claude/
cp -rn skills/* ~/.claude/skills/
cp -n agents/*.md ~/.claude/agents/
cp -n instructions/CLAUDE.template.md ~/.claude/CLAUDE.md
```

Into a single project, with `BLOODFLOW` set to the path of this repository. Commit `.claude/` afterwards.

```bash
mkdir -p .claude/agents .claude/skills
cp -rn "$BLOODFLOW/instructions" .claude/
cp -rn "$BLOODFLOW"/skills/* .claude/skills/
cp -n "$BLOODFLOW"/agents/*.md .claude/agents/
cp -n "$BLOODFLOW/instructions/CLAUDE.template.md" .claude/CLAUDE.md
```

## Adjust per project

`.claude/instructions.json` holds only what differs from `config.json`. `.claude/instructions.local.json` applies only to you and is not committed.

```json
{
  "instructions": {
    "rust": { "active": true },
    "project-workflow": { "taskStore": "file" }
  }
}
```

`"active": false` switches an instruction off.
