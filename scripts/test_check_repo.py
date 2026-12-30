"""Tests for check_repo.py: every failure is provoked in a temporary repository.

Run from the repository root:

    python3 -B -m unittest discover -s scripts -v
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "check_repo.py"


def config(active):
    """Return the text of a config.json with the given default."""
    return json.dumps({"defaults": {"active": active}, "options": {}})


def index(*rows):
    """Return the text of an INDEX.md with one (name, default) row per argument."""
    lines = ["# Index", "", "| Name | Default | Use when |", "|---|---|---|"]
    lines += [f"| {name} | {default} | x |" for name, default in rows]
    return "\n".join(lines) + "\n"


GOOD_INDEX = index(("alpha", "on"), ("beta", "off"))


class CheckRepoTest(unittest.TestCase):
    """Each test starts from a small repository that passes, then breaks it."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.write("instructions/INDEX.md", GOOD_INDEX)
        for name, active in (("alpha", True), ("beta", False)):
            self.write(f"instructions/{name}/INSTRUCTIONS.md", f"# {name}\n")
            self.write(f"instructions/{name}/config.json", config(active))

    def write(self, name, text):
        """Write a file of the temporary repository, creating its folders."""
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def run_check(self):
        """Run the script on the temporary repository."""
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), str(self.root)],
            capture_output=True,
            text=True,
            check=False,
        )

    def assert_passes(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)

    def assert_fails(self, *messages):
        """Assert that the check fails and reports exactly these problems."""
        result = self.run_check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        found = result.stderr.splitlines()[:-1]  # the last line is the count
        self.assertEqual(len(found), len(messages), result.stderr)
        for message, line in zip(messages, found):
            self.assertIn(message, line)

    def test_good_repository_passes(self):
        self.assert_passes()

    def test_valid_links_pass(self):
        self.write("docs/a b.md", "# A\n")
        self.write("docs/pic (1).png", "")
        self.write(
            "docs/page.md",
            "[rel](a%20b.md#part) [angle](<a b.md>) [root](/instructions/INDEX.md)\n"
            '![img](pic%20(1).png "Title") [paren](<pic (1).png>) [dir](../instructions/)\n'
            "[![badge](pic%20(1).png)](a%20b.md)\n"
            "[web](https://example.com/x.md) [mail](mailto:someone@example.com)\n"
            "[anchor](#part) [proto](//example.com/x) [ref][r] [query](a%20b.md?plain=1)\n"
            "\n[r]: <a b.md> 'Title'\n[^1]: a footnote, not a link\n",
        )
        self.assert_passes()

    def test_links_in_code_are_ignored(self):
        self.write(
            "page.md",
            "`[a](no.md)` and ``[b](`no.md`)``\n"
            "`a code span over\ntwo lines [c](no.md)`\n"
            "```md\n[d](no.md)\n```\n"
            "  ~~~~\n[e](no.md)\n~~~\n[f](no.md)\n  ~~~~\n"
            "> ```\n> [g](no.md)\n> ```\n"
            "- item\n\n      ```\n      [h](no.md)\n      ```\n"
            "\\[i\\](no.md)\n",
        )
        self.assert_passes()

    def test_stray_backtick_does_not_hide_a_link_in_another_block(self):
        cases = {
            "blank line": ("a ` b\n\n[x](no.md) ` c\n", 3),
            "list item": ("- one ` x\n- [a](no.md)\n- two ` y\n", 2),
            "numbered item": ("1. one ` x\n2. [a](no.md) ` y\n", 2),
            "heading": ("a ` b\n## [x](no.md) `\n", 2),
            "after a heading": ("# a `\n[x](no.md) `\n", 2),
            "table row": ("| a ` | b |\n| [x](no.md) | ` |\n", 2),
            "table cell": ("| a ` | [x](no.md) ` |\n", 1),
            "fence": ("a ` b\n```\ncode\n```\n[x](no.md) `\n", 5),
            "quoted blank line": ("> a `\n>\n> [x](no.md) `\n", 3),
        }
        for case, (text, line) in cases.items():
            with self.subTest(case):
                self.write("page.md", text)
                self.assert_fails(f"page.md:{line}: link target does not exist: no.md")

    def test_code_after_a_stray_backtick_in_another_item_is_ignored(self):
        self.write("page.md", "- use ` once\n- write `[a](no.md)` here\n")
        self.assert_passes()

    def test_broken_link_names_file_and_line(self):
        self.write("docs/page.md", "# Page\n\nSee [this](gone.md#part).\n")
        self.assert_fails("docs/page.md:3: link target does not exist: gone.md#part")

    def test_broken_image(self):
        self.write("page.md", "![logo](gone.png)\n")
        self.assert_fails("page.md:1: link target does not exist: gone.png")

    def test_broken_outer_link_of_an_image(self):
        self.write("pic.png", "")
        self.write("page.md", "[![badge](pic.png)](gone.md)\n")
        self.assert_fails("page.md:1: link target does not exist: gone.md")

    def test_broken_reference_definition(self):
        self.write("page.md", "See [this][r].\n\n[r]: gone.md\n")
        self.assert_fails("page.md:3: link target does not exist: gone.md")

    def test_broken_link_after_code(self):
        self.write("page.md", "```\ncode\n```\n`a` and ` alone\n\n[x](gone.md) `b`\n")
        self.assert_fails("page.md:6: link target does not exist: gone.md")

    def test_link_that_leaves_the_repository(self):
        (self.root.parent / "outside.md").write_text("x", encoding="utf-8")
        self.write("page.md", "[out](../outside.md)\n")
        self.assert_fails("page.md:1: link leaves the repository: ../outside.md")

    def test_symlink_that_leaves_the_repository(self):
        outside = self.root.parent / "outside.md"
        outside.write_text("x", encoding="utf-8")
        (self.root / "shortcut.md").symlink_to(outside)
        self.write("page.md", "[out](shortcut.md)\n")
        self.assert_fails("page.md:1: link leaves the repository: shortcut.md")

    def test_link_that_cannot_be_looked_up(self):
        for case, target in (("null byte", "%00"), ("long name", "a" * 300)):
            with self.subTest(case):
                self.write("page.md", f"[a]({target})\n[b](no.md)\n")
                result = self.run_check()
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                self.assertIn("page.md:1: link target ", result.stderr)
                self.assertIn("page.md:2: link target does not exist: no.md", result.stderr)

    def test_json_nested_too_deeply(self):
        self.write("other/config.json", "[" * 1_000_000 + "]" * 1_000_000)
        self.write("page.md", "[b](no.md)\n")
        self.assert_fails(
            "page.md:1: link target does not exist: no.md",
            "other/config.json:1: cannot be parsed: nested too deeply",
        )

    def test_invalid_json(self):
        self.write("other/config.json", '{\n  "a": 1\n  "b": 2\n}\n')
        self.assert_fails("other/config.json:3: not valid JSON")

    def test_nan_is_not_json(self):
        self.write("other/config.json", '{"a": NaN}')
        self.assert_fails("other/config.json:1: not valid JSON")

    def test_invalid_json_of_an_instruction_is_reported_once(self):
        self.write("instructions/alpha/config.json", "{")
        self.assert_fails("instructions/alpha/config.json:1: not valid JSON")

    def test_folder_missing_from_index(self):
        self.write("instructions/INDEX.md", index(("alpha", "on")))
        self.assert_fails("instructions/INDEX.md:1: no row for the folder instructions/beta")

    def test_default_on_but_config_off(self):
        self.write("instructions/alpha/config.json", config(False))
        self.assert_fails(
            "instructions/INDEX.md:5: Default of alpha is 'on', "
            "but defaults.active in its config.json is false"
        )

    def test_default_off_but_config_on(self):
        self.write("instructions/beta/config.json", config(True))
        self.assert_fails("instructions/INDEX.md:6: Default of beta is 'off'")

    def test_default_that_is_neither_on_nor_off(self):
        self.write("instructions/INDEX.md", index(("alpha", "yes"), ("beta", "off")))
        self.assert_fails("instructions/INDEX.md:5: Default of alpha must be 'on' or 'off'")

    def test_active_that_is_not_a_boolean(self):
        self.write("instructions/alpha/config.json", '{"defaults": {"active": "true"}}')
        self.assert_fails("instructions/alpha/config.json:1: defaults.active must be true or false")

    def test_config_without_defaults(self):
        self.write("instructions/alpha/config.json", "[]")
        self.assert_fails("instructions/alpha/config.json:1: defaults.active must be true or false")

    def test_row_without_folder(self):
        self.write("instructions/INDEX.md", GOOD_INDEX + "| gamma | on | x |\n")
        self.assert_fails("instructions/INDEX.md:7: row gamma has no folder instructions/gamma")

    def test_duplicate_row(self):
        self.write("instructions/INDEX.md", GOOD_INDEX + "| alpha | on | x |\n")
        self.assert_fails("instructions/INDEX.md:7: second row for alpha")

    def test_folder_without_config(self):
        (self.root / "instructions/alpha/config.json").unlink()
        self.assert_fails("instructions/alpha:1: folder has no config.json")

    def test_folder_without_instructions(self):
        (self.root / "instructions/alpha/INSTRUCTIONS.md").unlink()
        self.assert_fails("instructions/alpha:1: folder has no INSTRUCTIONS.md")

    def test_missing_index(self):
        (self.root / "instructions/INDEX.md").unlink()
        self.assert_fails("instructions/INDEX.md:1: file is missing")

    def test_index_without_table(self):
        self.write("instructions/INDEX.md", "# Index\n")
        self.assert_fails("instructions/INDEX.md:1: no table with the columns Name and Default")

    def test_file_that_is_not_utf8(self):
        (self.root / "page.md").write_bytes(b"\xff\n")
        self.assert_fails("page.md:1: cannot be read")

    def test_root_that_does_not_exist(self):
        self.root = self.root / "nowhere"
        result = self.run_check()
        self.assertEqual(result.returncode, 2)
        self.assertIn("not a folder", result.stderr)


if __name__ == "__main__":
    unittest.main()
