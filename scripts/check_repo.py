#!/usr/bin/env python3
"""Check that the instructions in this repository are not broken.

Usage: python3 scripts/check_repo.py [repository root]

The check fails when
  * a relative link or image in a Markdown file points to nothing or leaves
    the repository (code blocks, inline code, external URLs and pure anchors
    are ignored, and anchors are not verified),
  * a config.json is not valid JSON,
  * a folder under instructions/ lacks config.json or INSTRUCTIONS.md, or
  * the table in instructions/INDEX.md and those folders disagree: a missing
    row, a row without a folder, or a Default (on/off) that differs from
    defaults.active in config.json.

Each problem is printed as "file:line: message". The exit status is 0 without
problems, 1 with problems and 2 when the root is not a folder.
"""

import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

FENCE = re.compile(r"^[ \t]*(?:>[ \t]*)*(`{3,}|~{3,})(.*)$")
# A code span ends at a backtick run of the same length, within one block.
CODE_SPAN = re.compile(r"(?<![`\\])(`+)(?!`).+?(?<!`)\1(?!`)", re.S)
# Lines that begin a new block: blank, list item, table row, heading or rule.
# The last two groups cannot continue on the next line either.
BLOCK_START = re.compile(
    r"""[ \t]*(?:>[ \t]*)*(?:
    $
    | (?:[-+*]|\d{1,9}[.)])(?:[ \t]|$)
    | (?P<row>\|)
    | (?P<title>\#{1,6}(?:[ \t]|$) | (?:=+|-{3,})[ \t]*$)
    )""",
    re.X,
)
# What follows "](" in an inline link or image: a destination, maybe a title.
INLINE_LINK = re.compile(
    r"""(?<!\\)\]\(\s*
    (?P<target><[^<>\n]*>|(?:[^\s()]|\((?:[^\s()]|\([^\s()]*\))*\))+)
    (?:\s+(?:"[^"]*"|'[^']*'|\([^()]*\)))?\s*\)""",
    re.X,
)
# "[label]: destination"; "[^label]:" is a footnote and not a link.
REFERENCE = re.compile(
    r"^ {0,3}(?:>[ \t]*)*\[(?!\^)[^\]\n]+\]:[ \t]*\n?[ \t]*(?P<target><[^<>\n]*>|\S+)",
    re.M,
)
SCHEME = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)")


def read_text(path, name, problems):
    """Return the text of a UTF-8 file, or None after reporting why not."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        problems.append((name, 1, f"cannot be read: {error}"))
        return None


def find_files(root):
    """Yield every file below root, leaving out .git."""
    for folder, subfolders, files in os.walk(root):
        subfolders[:] = sorted(sub for sub in subfolders if sub != ".git")
        for file in sorted(files):
            yield Path(folder, file)


def blank_spans(text):
    """Blank out the code spans of one block, keeping the line breaks."""
    return CODE_SPAN.sub(lambda span: re.sub(r"[^\n]", " ", span[0]), text)


def blank_code_spans(lines):
    """Blank out code spans, none of which reaches into another block."""
    blocks = []
    closed = True  # whether the next line has to begin a block
    for line in lines:
        start = BLOCK_START.match(line)
        if closed or start:
            blocks.append([])
        blocks[-1].append(line)
        closed = bool(start and (start["row"] or start["title"] or not line.strip(" \t>")))
    result = []
    for block in blocks:
        text = "\n".join(block)
        if text.lstrip(" \t>").startswith("|"):  # a table row: each cell on its own
            result.append("|".join(map(blank_spans, re.split(r"(?<!\\)\|", text))))
        else:
            result.append(blank_spans(text))
    return "\n".join(result)


def without_code(text):
    """Blank out fenced code blocks and code spans, keeping the line numbers."""
    lines = []
    fence = None  # the marker that opened the current block
    for line in text.split("\n"):
        match = FENCE.match(line)
        if fence is None:
            # A backtick fence cannot have a backtick after it on the line.
            if match and not (match[1][0] == "`" and "`" in match[2]):
                fence = match[1]
                line = ""
        else:
            if match and match[1].startswith(fence) and not match[2].strip():
                fence = None
            line = ""
        lines.append(line)
    return blank_code_spans(lines)


def find_links(text):
    """Yield (line number, destination) for every link in a Markdown text."""
    text = without_code(text)
    for pattern in (INLINE_LINK, REFERENCE):
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start("target")) + 1
            yield line, match["target"].strip("<>")


def link_problem(root, source, target):
    """Say what is wrong with a link in the file source, or return None.

    A destination that starts with "/" counts from the repository root, as on
    GitHub. External URLs and links within the same page are accepted.
    """
    if SCHEME.match(target):
        return None
    path = unquote(re.split(r"[?#]", target, maxsplit=1)[0])
    if not path:
        return None
    base = root if path.startswith("/") else source.parent
    resolved = Path(os.path.normpath(base / path.lstrip("/")))
    try:
        # normpath catches "..", realpath catches symlinks that point elsewhere.
        real = Path(os.path.realpath(resolved))
        if not resolved.is_relative_to(root) or not real.is_relative_to(root):
            return f"link leaves the repository: {target}"
        if not resolved.exists():
            return f"link target does not exist: {target}"
    except (OSError, ValueError):  # for example a null byte or a name that is too long
        return f"link target cannot be checked: {target}"
    return None


def check_links(root, problems):
    """Check the relative links of all Markdown files."""
    for path in find_files(root):
        if path.suffix.lower() != ".md":
            continue
        name = path.relative_to(root).as_posix()
        text = read_text(path, name, problems)
        for line, target in sorted(find_links(text or "")):
            message = link_problem(root, path, target)
            if message:
                problems.append((name, line, message))


def reject_constant(value):
    """Refuse NaN and Infinity, which Python accepts but JSON does not have."""
    raise ValueError(f"{value} is not a JSON value")


def check_json(root, problems):
    """Parse every config.json and return {path: content} for the valid ones."""
    configs = {}
    for path in find_files(root):
        if path.name != "config.json":
            continue
        name = path.relative_to(root).as_posix()
        text = read_text(path, name, problems)
        if text is None:
            continue
        try:
            configs[path] = json.loads(text, parse_constant=reject_constant)
        except json.JSONDecodeError as error:
            problems.append((name, error.lineno, f"not valid JSON: {error.msg}"))
        except ValueError as error:
            problems.append((name, 1, f"not valid JSON: {error}"))
        except RecursionError:
            problems.append((name, 1, "cannot be parsed: nested too deeply"))
    return configs


def index_rows(text):
    """Return (line, name, default) for each row of the index table, or None.

    The index table is the first one whose columns start with Name and Default.
    """
    rows = None
    for number, line in enumerate(text.split("\n"), 1):
        line = line.strip()
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if rows is None:
            if line.startswith("|") and cells[:2] == ["Name", "Default"]:
                rows = []
        elif not line.startswith("|"):
            break
        elif not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            rows.append((number, cells[0], cells[1] if len(cells) > 1 else ""))
    return rows


def check_instructions(root, configs, problems):
    """Compare the folders under instructions/ with instructions/INDEX.md."""
    folder = root / "instructions"
    index_name = "instructions/INDEX.md"
    if not (folder / "INDEX.md").is_file():
        problems.append((index_name, 1, "file is missing"))
        return
    text = read_text(folder / "INDEX.md", index_name, problems)
    if text is None:
        return
    rows = index_rows(text)
    if rows is None:
        problems.append((index_name, 1, "no table with the columns Name and Default"))
        return

    names = sorted(
        entry.name for entry in folder.iterdir() if entry.is_dir() and not entry.name.startswith(".")
    )
    for name in names:
        for required in ("config.json", "INSTRUCTIONS.md"):
            if not (folder / name / required).is_file():
                problems.append((f"instructions/{name}", 1, f"folder has no {required}"))

    listed = set()
    for line, name, default in rows:
        if name in listed:
            problems.append((index_name, line, f"second row for {name}"))
            continue
        listed.add(name)
        if name not in names:
            problems.append((index_name, line, f"row {name} has no folder instructions/{name}"))
            continue
        if default not in ("on", "off"):
            problems.append((index_name, line, f"Default of {name} must be 'on' or 'off', not {default!r}"))
        path = folder / name / "config.json"
        if path not in configs:
            continue  # missing or invalid, reported already
        content = configs[path]
        defaults = content.get("defaults") if isinstance(content, dict) else None
        active = defaults.get("active") if isinstance(defaults, dict) else None
        if not isinstance(active, bool):
            config_name = path.relative_to(root).as_posix()
            problems.append((config_name, 1, "defaults.active must be true or false"))
        elif default in ("on", "off") and active != (default == "on"):
            problems.append((
                index_name,
                line,
                f"Default of {name} is {default!r}, "
                f"but defaults.active in its config.json is {json.dumps(active)}",
            ))

    for name in names:
        if name not in listed:
            problems.append((index_name, 1, f"no row for the folder instructions/{name}"))


def check(root):
    """Run all checks and return the problems as (file, line, message)."""
    root = Path(os.path.realpath(root))
    problems = []
    check_links(root, problems)
    configs = check_json(root, problems)
    check_instructions(root, configs, problems)
    return problems


def main(arguments):
    """Check the given repository, by default the one that holds this script."""
    root = Path(arguments[0]) if arguments else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"{root}: not a folder", file=sys.stderr)
        return 2
    problems = check(root)
    for name, line, message in problems:
        print(f"{name}:{line}: {message}", file=sys.stderr)
    if problems:
        print(f"{len(problems)} problem(s) found", file=sys.stderr)
        return 1
    print("No problems found")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
