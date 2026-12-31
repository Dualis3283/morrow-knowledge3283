"""Protect the paths from a practical question to the evidence behind it."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "02-KNOWLEDGE/CONTEXT_BRIDGE.md"
ANCHOR = "what-have-we-seen-before"


def headings(path):
    # The experience index uses simple, unformatted ATX headings.
    for title in re.findall(r"^#+ +(.+)$", path.read_text(encoding="utf-8"), re.M):
        yield re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


class ExperienceLinks(unittest.TestCase):
    def test_entry_points(self):
        self.assertIn(ANCHOR, list(headings(INDEX)))
        for name in ("README.md", "03-WORKING_STATE/CURRENT.md",
                     "02-KNOWLEDGE/BEST_PRACTICES.md", "apps/deck-lab/README.md"):
            path = ROOT / name
            links = re.findall(r"\]\(([^)#]+)#" + ANCHOR + r"\)", path.read_text(encoding="utf-8"))
            self.assertIn(INDEX, [(path.parent / link).resolve() for link in links], name)

    def test_each_question_reaches_local_evidence(self):
        section = INDEX.read_text(encoding="utf-8").split("## What have we seen before?", 1)[1]
        rows = [line for line in section.split("\n##", 1)[0].splitlines() if line.startswith("|")]
        self.assertGreater(len(rows), 2)
        for row in rows[2:]:
            with self.subTest(question=row.split("]")[0]):
                match = re.search(r"\]\(([^)#]+)#([^)]+)\)", row)
                self.assertIsNotNone(match)
                target = (INDEX.parent / match[1]).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file())
                self.assertIn(match[2], list(headings(target)))
