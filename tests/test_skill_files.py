"""Check that the skill's files agree with each other."""
import re
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "specimen"


def read(path):
    return path.read_text(encoding="utf-8")


class SkillFiles(unittest.TestCase):
    def test_paths_named_in_skill_exist(self):
        text = "\n".join(read(f) for f in
                         [SKILL / "SKILL.md", *(SKILL / "references").glob("*.md")])
        for path in set(re.findall(r"(?:references|scripts)/[\w-]+\.(?:md|py)", text)):
            self.assertTrue((SKILL / path).is_file(), path)

    def test_frontmatter_limits(self):
        front = read(SKILL / "SKILL.md").split("---")[1]
        self.assertIn("name: specimen", front)
        self.assertLessEqual(len(front.split("description:")[1].strip()), 1024)

    def test_concept_numbers_match_table(self):
        text = read(SKILL / "references/concepts.md")
        defined = [int(n) for n in re.findall(r"^\*\*(\d+)\. ", text, re.M)]
        self.assertEqual(defined, list(range(1, 28)))
        rows = re.findall(r"\| ([\d, ]+) \|$", text, re.M)
        used = {int(n) for r in rows for n in r.split(",")}
        self.assertEqual(used, set(range(1, 25)))


if __name__ == "__main__":
    unittest.main()
