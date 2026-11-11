"""Regression tests for the four defects found in v1 of the bundled scripts.

S1  safe_replace rescans text produced by earlier replacements (not a single pass).
S2  safe_replace rewrites line endings, crashes on non-UTF-8 files, has no preview.
S3  find_residual_patterns treats '#' / '*' lines as comments (misses CSS code) and
    reports lines inside block comments.
S4  validate_task_map accepts maps that are plainly invalid and crashes on malformed input.

These tests are written first.  Run against the frozen v1 copy they FAIL for the
stated reasons:   AMTK_SCRIPTS_DIR=<v1>/scripts python3 -m unittest test_s_regressions
Run against v2 they PASS.
"""
import json
import unittest

from helpers import TmpCase, load, run

sr = load("safe_replace")
fr = load("find_residual_patterns")
vt = load("validate_task_map")


class TestS1SinglePass(unittest.TestCase):
    def test_output_of_one_pair_is_not_rescanned_by_another(self):
        out, _ = sr.apply_replacements("foo bar", [("foo", "foobar"), ("bar", "baz")])
        self.assertEqual(out, "foobar baz")

    def test_swapping_two_keys_does_not_cascade(self):
        out, _ = sr.apply_replacements("messages msg", [("messages", "msgs"), ("msg", "messages")])
        self.assertEqual(out, "msgs messages")

    def test_counts_describe_the_original_text(self):
        _, counts = sr.apply_replacements("messages msg", [("messages", "msgs"), ("msg", "messages")])
        self.assertEqual(counts, {"messages": 1, "msg": 1})


class TestS2FileFidelity(TmpCase):
    def _replace(self, name, data, mapping):
        f = self.write(name, data)
        r = self.write_json("r.json", mapping)
        res = run("safe_replace.py", r, f, cwd=self.tmp)
        return f, res

    def test_crlf_line_endings_are_preserved(self):
        f, _ = self._replace("a.css", b".msg {\r\n  color: red;\r\n}\r\n", {".msg": ".message"})
        self.assertEqual(f.read_bytes(), b".message {\r\n  color: red;\r\n}\r\n")

    def test_lf_line_endings_are_preserved(self):
        f, _ = self._replace("a.css", b".msg {\n  color: red;\n}\n", {".msg": ".message"})
        self.assertEqual(f.read_bytes(), b".message {\n  color: red;\n}\n")

    def test_mixed_line_endings_are_preserved(self):
        f, _ = self._replace("a.txt", b"a\r\nb\nc\r\n", {"b": "B"})
        self.assertEqual(f.read_bytes(), b"a\r\nB\nc\r\n")

    def test_non_utf8_file_does_not_crash_and_keeps_its_encoding(self):
        f, res = self._replace("a.html", "caf\u00e9 .msg\n".encode("latin-1"), {".msg": ".message"})
        self.assertNotIn("Traceback", res.err)
        self.assertEqual(f.read_bytes(), "caf\u00e9 .message\n".encode("latin-1"))


class TestS3CommentHeuristic(TmpCase):
    def hits(self, name, content, *patterns):
        f = self.write(name, content)
        return [n for n, _ in fr.find_residual(str(f), list(patterns))]

    def test_css_id_selector_line_is_code(self):
        self.assertEqual(self.hits("s.css", "#header { color: red; }\n", "#header"), [1])

    def test_css_universal_selector_line_is_code(self):
        self.assertEqual(self.hits("s.css", "* { box-sizing: border-box; }\n", "box-sizing"), [1])

    def test_line_inside_a_block_comment_is_not_reported(self):
        css = "/* multi-line\n   header comment mentioning #header here\n*/\n.x { y: 1 }\n"
        self.assertEqual(self.hits("s.css", css, "#header"), [])


class TestS4Validator(TmpCase):
    def base(self):
        return {"meta": {"total_issues": 1, "guide_version": "g"},
                "files": [{"file": "a.py", "issues": [{
                    "id": "a-1", "category": "C", "severity": "HIGH", "change_type": "ADD",
                    "location": {"lines": {"start": 1, "end": 2}, "context": "x"},
                    "current": "c", "expected": "e", "status": "pending"}]}]}

    def problems(self, data):
        return vt.validate(str(self.write_json("m.json", data)))

    def test_start_after_end_is_rejected(self):
        d = self.base(); d["files"][0]["issues"][0]["location"]["lines"] = {"start": 9, "end": 3}
        self.assertTrue(self.problems(d))

    def test_total_issues_must_match_the_count(self):
        d = self.base(); d["meta"]["total_issues"] = 99
        self.assertTrue(self.problems(d))

    def test_self_dependency_is_rejected(self):
        d = self.base(); d["files"][0]["issues"][0]["dependencies"] = [{"issue_id": "a-1"}]
        self.assertTrue(self.problems(d))

    def test_non_object_issue_does_not_crash(self):
        d = self.base(); d["files"][0]["issues"] = ["not-an-object"]
        self.assertTrue(self.problems(d))

    def test_non_string_context_does_not_crash(self):
        d = self.base(); d["files"][0]["issues"][0]["location"]["context"] = 12345
        self.assertTrue(self.problems(d))

    def test_top_level_list_does_not_crash(self):
        self.assertTrue(self.problems([1, 2, 3]))


if __name__ == "__main__":
    unittest.main()
