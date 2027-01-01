---
name: blood-code
description: Use when writing, fixing or reviewing `.blood` files, packages or tests, or when `blood check`, `blood lint`, `blood test` or `blood build` rejects code.
---

# Blood code

Adds to the [blood instruction](../../instructions/blood/INSTRUCTIONS.md) what costs time to find out. Checked with Blood 0.0.30; the language changes between releases, so the pinned compiler wins over this page.

## Where to look

| Question | Look |
|---|---|
| Syntax, effects, ownership | `blood guide language`, `effects`, `ownership` |
| Known traps | `blood guide traps` |
| Signature of a `std` function | `blood guide std`, `blood map --sig 'std.text.*'` |
| Does a package exist? | `blood pkg search <word>` |
| A definition | `blood show --docs <symbol>` |
| Rules, errors, examples | `share/skill/` in the compiler folder |

The project's setup script (often `setup.sh`) installs the compiler and prints its folder.

## Check

The project's check script if there is one. Else all of:

```sh
blood check && blood lint && blood test && blood build <package>.main -o <file>
```

- `blood test` compiles what tests reach. It passes while `blood check` finds a type error elsewhere.
- Only `build` links C code.
- There is no `blood fmt`.
- `blood test -k <text>` exits 2 when nothing matches.

## Traps

| Wrote | Compiler says | Write |
|---|---|---|
| `s.trim().to_owned()` | `no method .to_owned on str` | `.clone()`; `to_owned` is for `view` values |
| `@derive(Clone)` | `remove Clone` | nothing, cloning is automatic |
| `std.Vec.remove(mut v, i)` | `raises std.NotFound` (also `take`) | `std.Vec.remove(mut v, i) ?? ""` or `?` |
| `provide { std.sys.Fs }` | `is a service, not a provider` | `provide { std.sys.Host }` |
| `g(x)` where `g` takes `mut` | `convention_mismatch` | `g(mut x)`, same for `move` |
| `{ text => Draft { text } }`, closure owns `text` | `expects move, but is view` | `{ move text => .. }` |
| `"$u.age"` | `no impl of std.Show` | `"${u.age}"` |
| `if v.filter { .. }.len() > 0` | `trailing brace closure` | parenthesize the closure |
| `a ?? "" == x` | `expected str, found bool` | `(a ?? "") == x`; `??` binds looser than `==` |
| `catch { .. => {} }` | lint `empty_catch_swallow` | handle it, or `??` |
| a `test` named like a `fn` | `duplicate_definition` | distinct names; test files share the package |

## Also

- `package.blood` without a `caps` line has every right. `caps: []` means none.
- Text from outside: collect bytes, then `to_str()?`. Slicing a `str` inside a character traps.
- `Map` and `Set` are unseeded: for untrusted keys use `std.SecureMap`. Its `new()` fails `std.sys.IoError` and needs `.Random` in `caps`.
- Upgrading: `blood rewrite --to <new> --from <old>`. Without `--from` it changes nothing and reports no error.

## Sources

Own trial runs with Blood 0.0.30, its `guide` and `share/skill/`, and [BloodTheme](https://github.com/BloodApps/BloodTheme).
