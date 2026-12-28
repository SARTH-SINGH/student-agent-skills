import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"dsa-tutor", "notes-maker", "resume-checker", "linkedin-post", "github-readme"}


def read(path):
    return path.read_text(encoding="utf-8")


def skill_text(name):
    return read(ROOT / "skills" / name / "SKILL.md")


def section(text, title):
    match = re.search(rf"^## {title}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1).strip() if match else ""


class SkillTests(unittest.TestCase):
    def test_all_skills_present(self):
        found = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
        self.assertEqual(found, EXPECTED)

    def test_frontmatter(self):
        for name in EXPECTED:
            with self.subTest(skill=name):
                match = re.match(r"---\n(.*?)\n---\n", skill_text(name), re.S)
                self.assertIsNotNone(match)
                meta = dict(line.split(": ", 1) for line in match.group(1).splitlines())
                self.assertEqual(set(meta), {"name", "description"})
                self.assertEqual(meta["name"], name)
                self.assertTrue(0 < len(meta["description"]) <= 1024)
                self.assertNotIn(": ", meta["description"])

    def test_required_sections(self):
        for name in EXPECTED:
            for title in ("Steps", "Example", "Safety"):
                with self.subTest(skill=name, section=title):
                    self.assertTrue(section(skill_text(name), title))

    def test_readme_links_resolve(self):
        links = re.findall(r"\]\(([^)#]+)\)", read(ROOT / "README.md"))
        # Only relative links point at files in this repo; external
        # (http/https/mailto) links cannot be checked on disk.
        local_links = [
            link for link in links
            if not link.startswith(("http://", "https://", "mailto:"))
        ]
        self.assertTrue(local_links)
        for link in local_links:
            with self.subTest(link=link):
                self.assertTrue((ROOT / link).is_file())

    def test_dsa_example(self):
        code = re.search(r"```python\n(.*?)```", skill_text("dsa-tutor"), re.S).group(1)
        scope = {}
        exec(code, scope)  # trusted code from this repository
        two_sum = scope["two_sum"]
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(two_sum([3, 3], 6), [0, 1])
        self.assertEqual(two_sum([-1, 4, 1], 0), [0, 2])
        self.assertEqual(two_sum([5], 10), [])
        self.assertEqual(two_sum([], 0), [])


if __name__ == "__main__":
    unittest.main()
