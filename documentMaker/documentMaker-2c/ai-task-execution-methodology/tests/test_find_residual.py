"""find_residual_patterns.py: per-language comment masking, exceptions, CLI behaviour."""
import json
import unittest

from helpers import TmpCase, load, run

fr = load("find_residual_patterns")


class TestMasking(TmpCase):
    def hits(self, name, content, *patterns):
        f = self.write(name, content)
        return [n for n, _ in fr.find_residual(str(f), list(patterns))]

    def test_javascript_comments_are_ignored_but_code_is_not(self):
        self.assertEqual(self.hits("a.js", "var a = 1; // foo\n"), [])
        self.assertEqual(self.hits("a.js", "var a = 1; // foo\n", "foo"), [])
        self.assertEqual(self.hits("a.js", "var foo = 1; // note\n", "foo"), [1])

    def test_a_comment_marker_inside_a_string_is_not_a_comment(self):
        self.assertEqual(self.hits("a.js", 'var u = "http://foo.example";\n', "foo"), [1])

    def test_block_comments_span_lines_in_javascript(self):
        self.assertEqual(self.hits("a.js", "/* foo\n   foo */\nfoo();\n", "foo"), [3])

    def test_python_hash_comments_vs_strings_and_docstrings(self):
        src = 'x = 1  # foo\ns = "# foo"\n"""foo in a docstring"""\n'
        self.assertEqual(self.hits("a.py", src, "foo"), [2, 3])

    def test_html_comments_and_embedded_style_and_script(self):
        html = ("<!-- foo -->\n<style>/* foo */ .a{}</style>\n<script>// foo\nvar b=1;</script>\n<p>foo</p>\n")
        self.assertEqual(self.hits("a.html", html, "foo"), [5])

    def test_json_ld_script_is_not_treated_as_javascript(self):
        html = '<script type="application/ld+json">{"url":"http://foo.example"}</script>\n'
        self.assertEqual(self.hits("a.html", html, "foo"), [1])

    def test_markdown_masks_only_html_comments(self):
        self.assertEqual(self.hits("a.md", "<!-- foo -->\n# foo heading\n", "foo"), [2])

    def test_yaml_hash_needs_leading_whitespace(self):
        self.assertEqual(self.hits("a.yaml", "key: v#foo # foo\n# foo\n", "foo"), [1])

    def test_sql_comments(self):
        self.assertEqual(self.hits("a.sql", "-- foo\nSELECT foo; /* foo */\n", "foo"), [2])

    def test_scss_line_comments_but_not_urls(self):
        self.assertEqual(self.hits("a.scss", "// foo\n.a { background: url(http://foo.test/x.png); }\n", "foo"), [2])

    def test_unknown_extension_is_not_masked(self):
        self.assertEqual(self.hits("a.xyz", "// foo\n", "foo"), [1])

    def test_masking_keeps_line_numbers_with_crlf(self):
        self.assertEqual(self.hits("a.css", b"/* a\r\n b */\r\n#foo {}\r\n", "#foo"), [3])

    def test_include_comments_flag_searches_comments_too(self):
        f = self.write("a.js", "// foo\n")
        res = run("find_residual_patterns.py", "--include-comments", "foo", "--", f, cwd=self.tmp)
        self.assertEqual(res.code, 1)


class TestCli(TmpCase):
    def test_v1_output_format_and_exit_codes(self):
        f = self.write("a.css", "#old { }\n.ok { }\n")
        res = run("find_residual_patterns.py", "#old", "--", f, cwd=self.tmp)
        self.assertEqual(res.code, 1)
        self.assertIn("%s:" % f, res.out)
        self.assertIn("  1: #old { }", res.out)
        self.assertIn("1 residual match(es) found", res.out)
        clean = run("find_residual_patterns.py", "#nothere", "--", f, cwd=self.tmp)
        self.assertEqual(clean.code, 0)
        self.assertIn("Clean: 0 matches across 1 file(s) for 1 pattern(s)", clean.out)

    def test_usage_errors_exit_2(self):
        self.assertEqual(run("find_residual_patterns.py", cwd=self.tmp).code, 2)
        self.assertEqual(run("find_residual_patterns.py", "x", cwd=self.tmp).code, 2)
        self.assertEqual(run("find_residual_patterns.py", "(", "--", "a", cwd=self.tmp).code, 2)

    def test_unreadable_file_counts_as_a_problem(self):
        res = run("find_residual_patterns.py", "x", "--", self.tmp / "nope.css", cwd=self.tmp)
        self.assertEqual(res.code, 1)
        self.assertIn("could not read file", res.out)

    def test_binary_files_are_skipped_and_do_not_fail_the_run(self):
        f = self.write("a.bin", b"\x00\x01foo\x00")
        res = run("find_residual_patterns.py", "foo", "--", f, cwd=self.tmp)
        self.assertEqual(res.code, 0)
        self.assertIn("Skipped", res.out)

    def test_non_utf8_files_are_searched(self):
        f = self.write("a.html", "caf\u00e9 foo\n".encode("latin-1"))
        res = run("find_residual_patterns.py", "foo", "--", f, cwd=self.tmp)
        self.assertEqual(res.code, 1)

    def test_unknown_extension_produces_a_warning_note(self):
        f = self.write("a.xyz", "nothing\n")
        res = run("find_residual_patterns.py", "zzz", "--", f, cwd=self.tmp)
        self.assertIn("comments are NOT masked", res.out)

    def test_json_output_shape(self):
        f = self.write("a.css", "#old { }\n")
        res = run("find_residual_patterns.py", "--json", "#old", "--", f, cwd=self.tmp)
        data = json.loads(res.out)
        self.assertFalse(data["clean"])
        self.assertEqual(data["violations"][0]["line"], 1)
        self.assertIn(str(f), data["masking"])


class TestExceptions(TmpCase):
    def exc(self, entries):
        return self.write_json("exc.json", entries)

    def test_legal_exceptions_are_listed_but_not_counted(self):
        f = self.write("a.css", "#legacy { }\n#new-violation { }\n")
        e = self.exc([{"line_regex": "legacy", "reason": "documented third-party hook"}])
        res = run("find_residual_patterns.py", "--exceptions", e, "#", "--", f, cwd=self.tmp)
        self.assertEqual(res.code, 1)           # #new-violation is still a violation
        self.assertIn("Legal exceptions", res.out)
        self.assertIn("documented third-party hook", res.out)
        self.assertIn("1 residual match(es)", res.out)

    def test_only_legal_hits_means_exit_zero(self):
        f = self.write("a.css", "#legacy { }\n")
        e = self.exc([{"file": "*.css", "pattern": "#legacy", "reason": "kept on purpose"}])
        res = run("find_residual_patterns.py", "--exceptions", e, "#legacy", "--", f, cwd=self.tmp)
        self.assertEqual(res.code, 0, res.out)
        self.assertIn("1 legal exception(s) listed above", res.out)

    def test_an_exception_with_only_a_reason_is_rejected(self):
        f = self.write("a.css", "#x {}\n")
        res = run("find_residual_patterns.py", "--exceptions", self.exc([{"reason": "everything"}]),
                  "#x", "--", f, cwd=self.tmp)
        self.assertEqual(res.code, 2)

    def test_malformed_exceptions_file_is_rejected(self):
        f = self.write("a.css", "#x {}\n")
        res = run("find_residual_patterns.py", "--exceptions", self.write("e.json", "{}"), "#x", "--", f, cwd=self.tmp)
        self.assertEqual(res.code, 2)

    def test_exceptions_do_not_hide_hits_in_other_files(self):
        a = self.write("a.css", "#x {}\n")
        b = self.write("b.css", "#x {}\n")
        e = self.exc([{"file": "a.css", "reason": "legacy file"}])
        res = run("find_residual_patterns.py", "--exceptions", e, "#x", "--", a, b, cwd=self.tmp)
        data = run("find_residual_patterns.py", "--json", "--exceptions", e, "#x", "--", a, b, cwd=self.tmp)
        parsed = json.loads(data.out)
        self.assertEqual([v["file"] for v in parsed["violations"]], [str(b)])
        self.assertEqual(res.code, 1)


if __name__ == "__main__":
    unittest.main()
