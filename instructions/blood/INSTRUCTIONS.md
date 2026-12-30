---
name: "blood"
description: "Blood code work: writing, testing, reviewing or porting `.blood` files, packages and C bindings. Use for any task touching Blood."
argument-hint: "a Blood task, e.g. 'add a parser for this format'"
labels: [blood, code, packages, tests, review]
---

# Blood

For any task that writes, changes or reviews Blood code. New code in BloodApps is written in Blood; other languages change only where Blood has not replaced them yet.

## Rules

- Blood is the language of https://blood-lang.org/, source at https://github.com/anomalyco/blood. Ignore results about `jkindrix/blood`, another language with the same name.
- Learn the language from the installed compiler, not from memory, because it changes between releases: `blood guide` for the basics, `blood guide std` for the standard library, `blood guide list` for all topics. The release also contains a skill, `share/skill/SKILL.md`.
- Use the version pinned as `toolchain` in `workspace.blood`, or in `package.blood` if there is no workspace, installed by the project's setup script. A new version is a task of its own.
- Look for a ready solution before writing a helper: `blood guide std`, `blood map` for the project, `blood pkg search` for Blood's own packages.
- Give every `package.blood` a `caps` line with only the rights the package needs. Without the line it has all rights. `caps` does not limit C code.
- Use C only for what Blood cannot do, such as calling a system library, and keep it behind an `extern service`.
- Blood's own cryptography and TLS are not audited. Ask me before user data depends on them.
- Document public code in the same change, following the `blood-doc` instruction, if active.
- Use an installed skill for Blood if there is one.
- Commits, branches and pull requests follow project-workflow and, if active, the git instruction.

## Steps

1. Read the affected package, its `package.blood`, its tests and the `workspace.blood`, if there is one.
2. Make the change with a test. `blood test <package>` is the quick check while working.
3. Finish with the project's check script. Without one, run `blood check`, `blood lint` and `blood test`; all three, because `blood test` skips code that no test reaches. Then build every program with `blood build <package>.main -o <file>`, because only a build links the C code.

## Report

State what changed, which checks ran with what result, on which systems, new rights in `caps`, and what is still open.
