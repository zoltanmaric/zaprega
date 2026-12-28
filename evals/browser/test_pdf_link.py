import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / ".apm/skills/pdf-highlight/scripts/pdf_highlight.py"
)
sys.path.insert(0, str(SCRIPT.parent))
from pdf_highlight import pdf_highlight_url


class LinkTest(unittest.TestCase):
    def test_cli_preserves_query_and_replaces_fragment(self):
        result = subprocess.check_output(
            [
                sys.executable,
                SCRIPT,
                "https://example.org/a.pdf?v=2#page=1",
                "97",
                " 220-kV\n  über & / 10% ",
            ],
            text=True,
        )
        self.assertEqual(
            result.strip(),
            "https://example.org/a.pdf?v=2#page=97&phrase=true"
            "&search=220%2DkV%20%C3%BCber%20%26%20%2F%2010%25"
            ":~:text=220%2DkV%20%C3%BCber%20%26%20%2F%2010%25",
        )

    def test_invalid_inputs(self):
        url = "https://example.org/a.pdf"
        for args in [
            ("file:///a.pdf", 1, "word"),
            ("https://user:pass@example.org", 1, "word"),
            (url, 0, "word"),
            (url, 1, " "),
            (url, 1, 'say "hello"'),
        ]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                pdf_highlight_url(*args)
