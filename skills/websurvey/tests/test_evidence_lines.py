"""Regression coverage for literal-newline citations, not looser quote matching."""

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "evidence.py"
SPEC = importlib.util.spec_from_file_location("survey_evidence_lines", SCRIPT)
evidence = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(evidence)


class EvidenceLineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.topic = Path(self.tmp.name)
        self.sources = self.topic / "sources"
        self.sources.mkdir()
        self.source = self.sources / "paper.txt"
        # Extra page/Unicode separators must not count as citation newlines.
        text = (
            "front\fpage\fpage\fpage\u2028segment\u2029segment\n"
            "introduction\n"
            "An exact retained quotation.\n"
            + "".join(f"tail {i}\n" for i in range(20))
        )
        self.source.write_bytes(text.encode("utf-8"))

    def quote(self, line=3, text="An exact retained quotation."):
        return {"file": "paper.txt", "line": line, "text": text}

    def test_literal_newline_reference_passes_after_pdf_page_breaks(self):
        self.assertTrue(evidence.verify(self.sources, self.quote())[0])

    def test_splitlines_builder_reference_is_not_silently_accepted(self):
        lines = self.source.read_text(encoding="utf-8").splitlines()
        shifted = lines.index("An exact retained quotation.") + 1
        self.assertGreater(shifted, 3 + 2)
        self.assertFalse(evidence.verify(self.sources, self.quote(line=shifted))[0])

    def test_page_break_within_quote_is_whitespace_not_a_line(self):
        self.assertTrue(evidence.verify(
            self.sources,
            self.quote(line=1, text="front page page page segment segment"),
        )[0])

    def test_crlf_and_cr_follow_text_readers_universal_newline_rules(self):
        self.source.write_bytes(b"first\r\nsecond\rAn exact retained quotation.\r\n")
        self.assertTrue(evidence.verify(self.sources, self.quote())[0])

    def test_two_line_tolerance_is_preserved(self):
        self.assertTrue(evidence.verify(self.sources, self.quote(line=5))[0])
        self.assertFalse(evidence.verify(self.sources, self.quote(line=6))[0])

    def test_different_text_still_fails(self):
        self.assertFalse(evidence.verify(
            self.sources, self.quote(text="A fabricated quotation."),
        )[0])

    def test_ellipsis_order_and_numeric_sign_are_not_relaxed(self):
        self.source.write_text("Result was -12 percent.\nEarlier then later.\n",
                               encoding="utf-8")
        self.assertFalse(evidence.verify(
            self.sources, self.quote(line=1, text="12 percent"),
        )[0])
        self.assertTrue(evidence.verify(
            self.sources, self.quote(line=1, text="-12 percent"),
        )[0])
        self.assertFalse(evidence.verify(
            self.sources, self.quote(line=2, text="later…Earlier"),
        )[0])

    def test_source_path_safety_is_preserved(self):
        quote = self.quote()
        quote["file"] = "../paper.txt"
        self.assertFalse(evidence.verify(self.sources, quote)[0])

    def test_checker_reports_bad_builder_then_corrected_manifest_passes(self):
        original = self.source.read_bytes()
        shifted = original.decode("utf-8").splitlines().index(
            "An exact retained quotation.") + 1
        manifest = {"claims": [{"claim": "C1: fixture",
                                "quotes": [self.quote(line=shifted)]}]}
        path = self.topic / "evidence.json"
        path.write_text(json.dumps(manifest), encoding="utf-8")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertFalse(evidence.check_manifest(self.topic))
        manifest["claims"][0]["quotes"][0]["line"] = 3
        path.write_text(json.dumps(manifest), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertTrue(evidence.check_manifest(self.topic))
        self.assertEqual(original, self.source.read_bytes())


if __name__ == "__main__":
    unittest.main()
