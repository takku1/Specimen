"""Offline tests: network calls are replaced."""
import io
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

SKILL = Path(__file__).resolve().parents[1] / "skills" / "specimen"
sys.path.insert(0, str(SKILL / "scripts"))
import arxiv_lookup  # noqa: E402


class Arxiv(unittest.TestCase):
    def error(self, code):
        return urllib.error.HTTPError("u", code, "m", {}, None)

    def test_retries_then_succeeds(self):
        with mock.patch("urllib.request.urlopen",
                        side_effect=[self.error(429), io.BytesIO(b"ok")]):
            self.assertEqual(arxiv_lookup.get("u", waits=(0,)), b"ok")

    def test_failure_is_not_reported_as_missing_paper(self):
        with mock.patch("urllib.request.urlopen", side_effect=self.error(429)):
            with self.assertRaisesRegex(SystemExit, "did not run"):
                arxiv_lookup.get("u", waits=())


if __name__ == "__main__":
    unittest.main()
