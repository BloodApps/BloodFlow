---
name: blood-ui
description: Use when building or changing a window, view, dialog or control in a Blood app, or when a control from BloodTheme might fit.
---

# Blood UI

Apps get the window library `ui` and the packages `theme` and `controls` from [BloodTheme](https://github.com/BloodApps/BloodTheme). Follow [docs/window.md](https://github.com/BloodApps/BloodTheme/blob/main/docs/window.md) to set them up; `window-test/app/` is a whole small app. Checked with BloodTheme `72b88ab` (Blood 0.0.30).

## Rules

- Look in `controls/` before drawing anything. Each file starts with what it is for and an example call.
- A missing control that other apps can use goes into BloodTheme, not into the app.
- Colours, sizes and corners come from the theme: `controls.Look.of(theme.find("vein"), light)`.
- A control only draws and sends a message; the app holds the state.

## Controls

| Need | Functions in `controls.` |
|---|---|
| Basics | `button`, `toggle_switch`, `segmented`, `option_tiles`, `colour_swatches`, `progress_bar`, `progress_ring`, `loading` |
| Lists and pages | `card`, `caption`, `empty_card`, `list_row`, `text_row`, `order_list`, `filter_bar`, `filter_table`, `records_table`, `profile_card` |
| Window and navigation | `window_bar`, `window_menu`, `window_tab_bar`, `sidebar_nav`, `side_handle`, `search_palette`, `choice_menu`, `tag_menu` |
| Values and sound | `knob`, `fader`, `level_meter`, `value_curve`, `step_row`, `waveform`, `piano_roll`, `timeline`, `bar_chart` |
| Media | `music_player`, `player_island`, `media_row`, `comment_card`, `rising_hearts` |
| Assistants | `chat`, `prompt_bar`, `streaming_text`, `thinking`, `tool_chips`, `code_block`, `task_plan`, `question_card`, `request_card`, `agent_ask` |
| Sign-in | `sign_in_button`, `sign_in_modal`, `credential_setup` |
| Movement | `movement_fade`, `movement_curve`, `presence` ([rules](https://github.com/BloodApps/BloodTheme/blob/main/docs/motion.md)) |

The list is a snapshot: `ls controls/` is the truth.

Not in `controls`: a plain text field (`v.field`, `v.text_field`) and a general dialog (`ui.kit.dialog`, which takes `ui`'s colours, not the theme's).

```blood
v.field(key, label, value, spec, send)                 // spec: ui.FieldSpec
ui.kit.dialog(mut v, key, open, title, .Dark, on_close) { mut v => .. }
```

## Traps

- `ui.sh` leaves out `ui.app`, so `ui.app.run` from `blood guide ui` is not there. Copy the window loop of `window-test/app/window/main.blood`.
- Linux: set `BLOOD_CC="$PWD/build/cc/clang"`. Without it `blood build` succeeds and the program cannot open a window.
- `blood lint` without names also reports `ui`. Name your packages: `blood lint window`.
- `workspace.blood` lists your packages first, then `build/deps/...`. A package that opens a window needs `allow_ffi: true` on `ui` and `controls`.
- `ui` belongs to one Blood release: `ui.sh` stops when the app's `toolchain` differs.
- `Look.of` uses the window's font. For the theme's fonts, load them and set `text`, `strong`, `code`.
- `describe_live_polite` is not read by anything. Announce a status change with `ui.Window.a11y_announce`.

## Test without a window

Pattern: `controls/sign_in_modal_tests.blood` (`ui.Scene`, `ui.FakeShell`).

- Send input with `input_with`, then draw with `step_with`.
- Find nodes with `rect_of`. Controls have `*_id` functions; your own ids are `scope.child(key)`, and `.index(i)` for `row_ix` and `col_ix`. The body of `ui.kit.dialog` is under `key/center/middle/panel`.
- Type with the inputs `.Focus { id }`, then `.Commit { text }`.
- `a11y.speak(id)` gives what a screen reader says.
- `ui.lint_layout(scene, ui.LayoutLintConfig {})` finds overflow.

Look at the running app too: a test does not see how it looks.

## Sources

[BloodTheme](https://github.com/BloodApps/BloodTheme) and trial runs with it.
