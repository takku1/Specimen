"""Run from the repo root: python -m unittest discover -s tests"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
SKILL = TESTS.parent / "skills" / "specimen"
sys.path.insert(0, str(SKILL / "scripts"))
import prose_check as pc  # noqa: E402


def found(text, tex=False, allow=()):
    return [(h[1], h[2]) for h in pc.lint_text(text, tex, allow)]


def diff(before, after, suffix=".md"):
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d, "a" + suffix), Path(d, "b" + suffix)
        a.write_text(before, encoding="utf-8")
        b.write_text(after, encoding="utf-8")
        return pc.compare(pc.load(a), pc.load(b))


class Lint(unittest.TestCase):
    def test_each_category_fires(self):
        samples = {
            "significance": "This is a pivotal result.",
            "self-praise": "We present a seamless tool.",
            "metaphor": "The parser is the backbone of the system.",
            "staging": "It is worth noting that it runs.",
            "contrast": "It is not just a linter, but a workflow.",
            "vague source": "Studies show this works.",
            "tacked-on -ing": "Latency fell 3%, highlighting the design.",
            "indirect verb": "The CLI serves as the interface.",
            "stacked hedge": "It could potentially fail.",
            "absolute claim": "This guarantees correctness.",
            "intensifier": "It is extremely fast.",
        }
        self.assertEqual(set(samples), {c for c, _, _ in pc.LINT})
        for category, text in samples.items():
            with self.subTest(category):
                self.assertIn(category, [c for c, _ in found(text)])

    def test_two_sentence_contrast(self):
        self.assertIn("contrast", [c for c, _ in found("It isn't just a tool. It's a method.")])

    def test_plain_text_is_clean(self):
        self.assertEqual(found("The parser reads a file and returns 3 fields."), [])

    def test_phrase_across_line_break_reports_first_line(self):
        self.assertEqual(pc.lint_text("One.\nIt is worth\nnoting that.")[0][0], 2)

    def test_markdown_code_quotes_and_urls_skipped(self):
        text = ('---\ndescription: powerful\n---\n```\npowerful\n```\n`robust` and '
                '"a pivotal study" [x](https://a.b/novel)\n')
        self.assertEqual(found(text), [])

    def test_line_numbers_survive_masking(self):
        self.assertEqual(pc.lint_text("```\na\nb\n```\nA pivotal step.")[0][0], 5)

    def test_tex_skips_comments_math_verbatim_and_commands(self):
        text = ("% pivotal\n\\begin{verbatim}\nrobust\n\\end{verbatim}\n"
                "\\texttt{novel} $very$ 5\\% done\n")
        self.assertEqual(found(text, tex=True), [])

    def test_tex_escaped_percent_is_not_a_comment(self):
        self.assertTrue(found(r"A 5\% gain is pivotal.", tex=True))

    def test_allow(self):
        self.assertEqual(found("We use robust regression.", allow=["Robust"]), [])


class Compare(unittest.TestCase):
    def test_faithful_cleanup_passes(self):
        self.assertEqual(diff(
            "It is worth noting that the powerful parser may fail on 3% of the 1,200 files.",
            "The parser may fail on 3% of the 1200 files."), [])

    def test_lost_hedge(self):
        out = diff("The cache may reduce latency on small files.",
                   "The cache reduces latency on small files.")
        self.assertTrue(any("hedge lost" in f for f in out), out)

    def test_lost_negation(self):
        out = diff("The tests do not establish correctness of the parser.",
                   "The tests cover correctness of the parser.")
        self.assertTrue(any("negation" in f for f in out), out)

    def test_lost_scope(self):
        out = diff("The speedup holds only for sorted input.",
                   "The speedup holds for sorted input.")
        self.assertTrue(any("scope limit lost" in f for f in out), out)

    def test_dropped_limitation_sentence(self):
        out = diff("The tool parses files. Memory usage was never measured.",
                   "The tool parses files.")
        self.assertTrue(any("no counterpart" in f for f in out), out)

    def test_stronger_verb(self):
        out = diff("The results support the caching design.",
                   "The results prove the caching design.")
        self.assertTrue(any("stronger wording: prove" in f for f in out), out)

    def test_number_change(self):
        out = diff("Runtime fell by 12%.", "Runtime fell by 21%.")
        self.assertEqual(out, ["number removed: 12%", "number added: 21%"])

    def test_tex_citation_and_percent(self):
        out = diff("Fell 5\\% \\citep[see][]{a2020, b2021}.", "Fell 5\\% \\citep{a2020}.", ".tex")
        self.assertEqual(out, ["citation removed: b2021"])

    def test_bibtex_entry_types_are_not_citations(self):
        self.assertEqual(pc.citations("Use @article or @smith2020."), {"smith2020"})

    def test_list_renumbering_ignored(self):
        self.assertEqual(diff("1. Read files\n2. Write files\n", "- Read files\n- Write files\n"), [])

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
            a, b = Path(d, "a.md"), Path(d, "b.md")
            a.write_text("It may work.", encoding="utf-8")
            b.write_text("It works 9 times.", encoding="utf-8")
            self.assertEqual(pc.main(["compare", str(a), str(a)]), 0)
            self.assertEqual(pc.main(["compare", str(a), str(b)]), 1)
            self.assertEqual(pc.main(["lint", str(a)]), 0)
            with self.assertRaises(SystemExit):
                pc.main(["lint", str(Path(d, "missing.md"))])


class Examples(unittest.TestCase):
    def example(self, name):
        return pc.load(TESTS / "examples" / name)

    def test_good_example_edit_passes(self):
        self.assertEqual(pc.compare(self.example("before.md"), self.example("after.md")), [])
        self.assertEqual(found(pc.read(TESTS / "examples/after.md")), [])

    def test_overclaimed_example_is_caught(self):
        out = "\n".join(pc.compare(self.example("before.md"), self.example("overclaimed.md")))
        for expected in ("number removed: 5", "ensures", "Results may differ",
                         "has not been tested"):
            self.assertIn(expected, out)


if __name__ == "__main__":
    unittest.main()
