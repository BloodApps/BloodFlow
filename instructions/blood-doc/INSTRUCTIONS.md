---
name: "blood-doc"
description: "Documentation of Blood code: `///` comments for packages, functions, types, fields and errors, and checking that nothing public is undocumented. Use whenever public Blood code is added or changed."
argument-hint: "a package or file, e.g. 'document the sound package'"
labels: [blood, documentation, comments, reference]
---

# Documenting Blood code

For the comments in `.blood` files. README files, guides and other pages follow the `doc` instruction, if active. If the task's delegation has a documenter, that is the subagent `blood-documenter`, if installed, and implementers leave the comments to it. Otherwise whoever changes the code writes them.

## Rules

Where a comment goes:

- `///` directly above a definition, and above its `@derive`, is its documentation. Fields, enum variants and the functions of a `service` can have one, too.
- `//` explains the code below it to somebody who changes it: a reason, a constraint, a trap. Blood has no `/* */`.
- `///` above `namespace` is accepted, but no command shows it. Explain a package at its main type or function, or in the project's documentation.

What gets one:

- Every public function, type, trait, service and constant, and every function of a public service or trait. A definition without `priv` is public, even without `pub`.
- A field or variant whose name and type leave a question open: unit, allowed range, who sets it, what an empty value means.
- Private code only where the reason is not obvious.
- Generated files ("Do not edit") get their comments from their generator. Change that if it is part of the task, else report the items.

What it says:

- The first sentence says what the item does or is, and stands on its own. `blood map --docs` shows nothing else, and ends it at the first period followed by a space, so write "for example", not "e.g.".
- After that comes what the signature cannot say: units and ranges, when each error in `fails` happens, side effects, whether the call blocks, who closes a resource, what must be called first, limits, and differences between systems.
- Leave out what the signature already says: parameter types, `needs`, `mut`, `move`.
- For C bindings, give the meaning of result codes and say whether several tasks may call them at once.
- The compiler does not check examples in comments. Keep them short, and take them from a test. If an important example has no test, name it in the report.
- Tuned kernels start with the three lines `Kernel`, `Reference` and `Test`, see `blood guide style`.
- Write English, in plain sentences. Name items in backticks as callers write them: `sound.Playback.open`.

## Steps

1. List the public items: `blood map '<package>.*' --docs`. An item without `//` behind it has no documentation; `impl` lines need none. The list leaves out fields, variants and the functions of services and traits: see them with `blood show --docs <item>`. `blood lint` does not report missing documentation.
2. Read the source and the tests of each item. Write only what they show. What stays unclear goes into the report as a question.
3. Write the comments. Splitting a one-line definition over several lines to make room for them is fine. Change nothing else in the code; report bugs you find.
4. Run `blood check` and `blood lint`, repeat step 1 until every public item has a comment or is in the report, and read the result as a caller sees it: `blood show --docs <item>`.
5. Update the pages that describe the changed code.

## Report

The items documented, public items still without documentation and why, open questions, bugs found, and the results of the checks.
