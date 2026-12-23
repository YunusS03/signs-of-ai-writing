"""Tests for the scanner. Run them with: python -m unittest discover -s tests

The files in tests/files were written by Claude for these tests, so don't use them as a source: the
places and facts in them may be invented. The exception is human-1863.txt, the Gettysburg Address.
"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "signs-of-ai-writing"
SCRIPT = SKILL / "scripts" / "scan.py"
FILES = ROOT / "tests" / "files"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPT.parent))
import scan  # noqa: E402

GUIDE = (SKILL / "references" / "signs.md").read_text(encoding="utf-8")


def check(name):
    return scan.analyze(*scan.load(FILES / name))


def leftovers(result):
    return {found["name"] for found in result["leftovers"]}


def run(*args, **options):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, **options)


class Leftovers(unittest.TestCase):
    def test_link_hidden_in_a_word_file(self):
        self.assertEqual(leftovers(check("hidden-link.docx")),
                         {"Link that passed through a chatbot", "Word file made by a program"})

    def test_code_in_a_footnote(self):
        self.assertIn("ChatGPT citation code", leftovers(check("footnote.docx")))

    def test_code_in_plain_text(self):
        self.assertEqual(leftovers(check("chatgpt-code.txt")), {"ChatGPT citation code"})

    def test_every_example_in_the_guide_is_found(self):
        table = GUIDE.split("## 1. Leftovers")[1].split("Limits:")[0]
        ordinary_markdown = {"**bold**", "## Heading"}
        examples = [e for e in re.findall(r"`([^`]+)`", table) if e not in ordinary_markdown]
        self.assertGreater(len(examples), 15)
        for example in examples:
            with self.subTest(example=example):
                self.assertTrue(leftovers(scan.analyze(f"Some text here. {example} and more text.")))

    def test_brackets_that_reporters_use_are_not_blanks(self):
        self.assertEqual(leftovers(scan.analyze('"We told [the company] and [your] office," she said.')), set())


class Style(unittest.TestCase):
    def test_typical_2024_text_shows_a_cluster(self):
        self.assertGreaterEqual(len(check("ai-2024-style.txt")["kinds"]), 3)

    def test_newer_ai_text_can_pass_clean(self):
        """A known blind spot. If this starts failing, the scanner got better or started guessing."""
        self.assertEqual(check("ai-2026.txt")["kinds"], [])

    def test_human_text_shows_no_cluster(self):
        self.assertLess(len(check("human-1863.txt")["kinds"]), 3)

    def test_other_languages_are_skipped(self):
        german = "Der Verein wurde gegründet und hat heute viele Mitglieder in der ganzen Stadt. " * 10
        self.assertFalse(scan.analyze(german)["english"])

    def test_word_lists_match_the_guide(self):
        rows = {label.lower(): words for label, words in re.findall(r"^\| ([^|]+) \| ([^|]+) \|$", GUIDE, re.M)}
        for period, listed in scan.WORDS.items():
            with self.subTest(period=period):
                words = {w.split("|")[0].replace("_", " ") for w in listed.split()}
                row = rows[re.sub(r"^2026 ", "", period).lower()]
                self.assertEqual(words, {re.sub(r" \([^)]*\)", "", w) for w in row.split(", ")})


class CommandLine(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def write(self, name, data):
        path = self.folder / name
        path.write_bytes(data)
        return path

    def test_text_encodings(self):
        for encoding in ("utf-8", "utf-8-sig", "utf-16", "cp1252"):
            with self.subTest(encoding=encoding):
                path = self.write("text.txt", "The café opened in 1932.\r\nIt closed.".encode(encoding))
                self.assertEqual(scan.load(path)[0], "The café opened in 1932.\nIt closed.")

    def test_unreadable_files_get_a_clear_message(self):
        for name, message in (("empty.txt", "no text found"), ("scan.pdf", "save it as .docx or .txt first"),
                              ("broken.docx", "damaged or password-protected")):
            with self.subTest(name=name):
                result = run(self.write(name, b"" if name == "empty.txt" else b"not a document"))
                self.assertEqual(result.returncode, 1)
                self.assertIn(message, result.stderr.decode())
                self.assertNotIn("Traceback", result.stderr.decode())

    def test_missing_file_and_missing_argument(self):
        self.assertEqual(run(self.folder / "nothing.txt").returncode, 1)
        self.assertEqual(run().returncode, 2)

    def test_standard_input_and_json(self):
        result = run("--json", "-", input=b"See turn0search3 for the details.")
        self.assertEqual(json.loads(result.stdout.decode())["text"]["leftovers"][0]["name"], "ChatGPT citation code")

    def test_several_files_start_with_a_summary(self):
        lines = run(FILES / "*.txt").stdout.decode().splitlines()
        self.assertTrue(lines[0].startswith("SUMMARY"))
        self.assertIn("chatgpt-code.txt", lines[1])


if __name__ == "__main__":
    unittest.main()
