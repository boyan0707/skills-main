import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "check_texlog.py"
FOOTER = "Output written on main.pdf (1 page).\n"
PACKAGE = "Package demo Warning: Check the settings."
REFERENCE = "LaTeX Warning: Reference `sec:a' on page 1 undefined on input line 7."
SUMMARY = "LaTeX Warning: There were undefined references."
MISSING = "Missing character: There is no 中 (U+4E2D) in font Latin Modern Roman!"


class CheckTexlogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.log = self.root / "main.log"

    def check(self, body, *options, footer=FOOTER, expected=1):
        self.log.write_text(body + "\n" + footer, encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(CHECKER), str(self.log), *options],
            capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        self.assertIn("result: FAIL" if expected else "result: PASS", result.stdout)
        return result.stdout

    def test_independent_diagnostics_after_full_line(self):
        output = self.check("\n".join(["x" * 79, PACKAGE, REFERENCE, MISSING]))
        for item in ("total warnings: 3", "package demo: 1",
                     "undefined references: 1", "missing characters: 1"):
            self.assertIn(item, output)

    def test_missing_glyph_reports_character_and_font(self):
        self.assertIn(MISSING, self.check(MISSING))

    def test_summary_alone_fails_and_is_counted_separately(self):
        self.assertIn("summary: undefined references: 1", self.check(SUMMARY))
        output = self.check(REFERENCE + "\n" + SUMMARY)
        self.assertIn("\n  undefined references: 1", output)
        self.assertIn("total warnings: 2", output)

    def test_overfull_box(self):
        self.assertIn("overfull hbox: 1", self.check(r"Overfull \hbox (1pt too wide)"))

    def test_wrapped_citation_ends_at_short_physical_line(self):
        prefix = "LaTeX Warning: Citation `" + "x" * 120 + "' on page 1 "
        warning = prefix.ljust(76 + 79) + "undefined."
        wrapped = "\n".join(warning[i:i + 79] for i in range(0, len(warning), 79))
        output = self.check(wrapped + "\n" + PACKAGE)
        self.assertIn("undefined citations: 1", output)
        self.assertIn("total warnings: 2", output)

    def test_chinese_path_and_wrapped_glyph(self):
        self.log = self.root / ("论文项目" * 12) / "初稿.log"
        self.log.parent.mkdir()
        message = MISSING.replace("Latin Modern Roman", "Latin Modern Roman Extended Regular")
        output = self.check("目录" * 45 + "\n" + message[:79] + "\n" + message[79:])
        self.assertIn(str(self.log), output)
        self.assertIn(message, output)

    def test_duplicate_label(self):
        self.assertIn("duplicate labels: 1", self.check("LaTeX Warning: Label `a' multiply defined."))

    def test_package_citation_is_blocking_and_counted_once(self):
        output = self.check("Package natbib Warning: Citation `abc' on page 1 undefined.")
        self.assertIn("undefined citations: 1", output)
        self.assertIn("total warnings: 1", output)

    def test_file_line_error_with_output(self):
        output = self.check("./main.tex:4: Undefined control sequence.")
        self.assertIn("errors: 1", output)

    def test_short_continuation_ends_wrapping(self):
        first = "LaTeX Warning: Reference to another section".ljust(79)
        output = self.check(first + "\ncontinues here.\nUnrelated undefined text.", expected=0)
        self.assertIn("total warnings: 1", output)

    def test_wrapped_pdftex_footer(self):
        header = "Output written on " + "x" * 72 + ".pdf (2 pages, 12345 bytes)."
        self.check("", footer=header[:79] + "\n" + header[79:], expected=0)

    def test_incomplete_logs(self):
        for body in ("", "This is XeTeX\n[1", "Output written on main.pdf (1 pa", "No pages of output."):
            with self.subTest(body=body):
                self.check(body, footer="")

    def test_nonzero_exit_even_with_clean_log(self):
        self.assertIn("exit code: 1", self.check("", "--build-exit-code", "1"))

    def test_fresh_outputs_required(self):
        marker = self.root / "start"
        pdf = self.root / "main.pdf"
        marker.touch()
        os.utime(marker, (100, 100))
        options = ("--build-exit-code", "0", "--pdf", str(pdf), "--since", str(marker))
        self.check("", *options)
        pdf.touch()
        self.check("", *options)
        pdf.write_bytes(b"%PDF-1.5\n%%EOF\n")
        os.utime(pdf, (90, 90))
        self.check("", *options)
        os.utime(pdf, (110, 110))
        self.check("", *options, expected=0)

    def test_advisory_warning_and_strict_mode(self):
        self.check(PACKAGE, expected=0)
        self.check(PACKAGE, "--all")


if __name__ == "__main__":
    unittest.main()
