"""taskmap_build.py: issue sheet -> complete, valid task map."""
import json
import unittest

from helpers import TmpCase, load, run

tb = load("taskmap_build")
vt = load("validate_task_map")
cm = load("_common")

APP = "// header\nfunction init() {\n  start();\n}\n\nfunction stop() {\n  halt();\n}\n"


class Base(TmpCase):
    def setUp(self):
        super().setUp()
        self.write("src/app.js", APP)

    def item(self, id_="x-01", **kw):
        d = {"id": id_, "category": "NAMING", "severity": "HIGH", "change_type": "REPLACE",
             "file": "src/app.js", "anchor": {"lines": [2, 4], "regex": "function init"},
             "current": "c", "expected": "e", "evidence": [{"id": "E1", "type": "repro"}]}
        d.update(kw)
        return d

    def sheet(self, issues=None, **meta):
        m = {"guide_version": "g1"}
        m.update(meta)
        return {"meta": m, "issues": [self.item()] if issues is None else issues}

    def build(self, sheet):
        problems = []
        data = tb.build(sheet, str(self.tmp), problems)
        return data, problems


class TestBuild(Base):
    def test_context_is_copied_verbatim_from_the_anchored_line(self):
        data, problems = self.build(self.sheet())
        self.assertEqual(problems, [])
        issue = data["files"][0]["issues"][0]
        self.assertEqual(issue["location"]["context"], "function init() {")
        self.assertEqual(issue["location"]["context_line"], 2)
        self.assertEqual(issue["location"]["lines"], {"start": 2, "end": 4})
        self.assertEqual(issue["status"], "pending")

    def test_meta_is_computed(self):
        data, _ = self.build(self.sheet(issues=[self.item("x-01"), self.item("x-02", severity="LOW", effort="S")]))
        meta = data["meta"]
        self.assertEqual(meta["total_issues"], 2)
        self.assertEqual(meta["severity_counts"], {"HIGH": 1, "LOW": 1})
        self.assertEqual(meta["effort_counts"], {"S": 1})
        self.assertEqual(meta["schema_version"], 2)
        self.assertEqual(meta["source"], [{"file": "src/app.js", "sha256": cm.sha256_file(self.tmp / "src/app.js")}])

    def test_the_built_map_validates_including_anchors(self):
        data, _ = self.build(self.sheet())
        self.assertEqual(vt.check_map(data, str(self.tmp)).errors, [])

    def test_without_a_regex_the_first_non_blank_line_is_used(self):
        data, _ = self.build(self.sheet(issues=[self.item(anchor={"lines": [1, 4]})]))
        self.assertEqual(data["files"][0]["issues"][0]["location"]["context"], "// header")

    def test_a_range_of_blank_lines_cannot_be_anchored(self):
        data, problems = self.build(self.sheet(issues=[self.item(anchor={"lines": [5, 5]})]))
        self.assertIsNone(data)
        self.assertTrue(any("matched nothing" in p for p in problems))

    def test_problems_are_collected_not_raised(self):
        cases = [
            (self.item(anchor={"lines": [2, 4], "regex": "nomatch"}), "matched nothing"),
            (self.item(anchor={"lines": [2, 4], "regex": "("}), "bad anchor.regex"),
            (self.item(file="nope.js"), "not found"),
            (self.item(anchor={"lines": [2, 99]}), "outside"),
            (self.item(anchor={"lines": "2-4"}), "anchor.lines"),
        ]
        for issue, expected in cases:
            data, problems = self.build(self.sheet(issues=[issue]))
            self.assertIsNone(data)
            self.assertTrue(any(expected in p for p in problems), (expected, problems))
        bad = self.item()
        del bad["expected"]
        self.assertTrue(self.build(self.sheet(issues=[bad]))[1])
        self.assertTrue(self.build({"meta": {}, "issues": [self.item()]})[1])      # no guide_version
        self.assertTrue(self.build(self.sheet(issues=[]))[1])                       # no issues

    def test_extra_keys_are_copied_and_status_may_be_set(self):
        data, _ = self.build(self.sheet(issues=[self.item(effort="M", requires=["x-02"], milestone="M1",
                                                          status="done", dependencies=[{"issue_id": "x-02"}]),
                                                self.item("x-02", severity="LOW")]))
        first = data["files"][0]["issues"][0]
        self.assertEqual((first["effort"], first["requires"], first["milestone"], first["status"]),
                         ("M", ["x-02"], "M1", "done"))
        self.assertEqual(first["dependencies"], [{"issue_id": "x-02"}])

    def test_a_long_line_gives_a_truncated_context_that_is_still_a_substring(self):
        long_line = "const x = '" + "a" * 300 + "';"
        self.write("src/long.js", long_line + "\n")
        data, _ = self.build(self.sheet(issues=[self.item(file="src/long.js", anchor={"lines": [1, 1]})]))
        ctx = data["files"][0]["issues"][0]["location"]["context"]
        self.assertEqual(len(ctx), 120)
        self.assertIn(ctx, long_line)

    def test_files_are_sorted_and_output_is_deterministic(self):
        self.write("a.txt", "one\n")
        sheet = self.sheet(issues=[self.item("x-01"), self.item("x-02", file="a.txt", anchor={"lines": [1, 1]})])
        a, _ = self.build(sheet)
        b, _ = self.build(sheet)
        self.assertEqual([f["file"] for f in a["files"]], ["a.txt", "src/app.js"])
        self.assertEqual(json.dumps(a), json.dumps(b))

    def test_non_utf8_and_crlf_files_can_be_anchored(self):
        self.write("src/w.js", "var a;\r\nvar caf\u00e9 = 1;\r\n".encode("latin-1"))
        data, _ = self.build(self.sheet(issues=[self.item(file="src/w.js", anchor={"lines": [1, 2], "regex": "caf"})]))
        self.assertEqual(data["files"][0]["issues"][0]["location"]["context"], "var caf\u00e9 = 1;")
        self.assertEqual(data["files"][0]["issues"][0]["location"]["context_line"], 2)


class TestCli(Base):
    def test_out_file_and_summary(self):
        sheet = self.write_json("sheet.json", self.sheet())
        out = self.tmp / "map.json"
        res = run("taskmap_build.py", sheet, "--root", self.tmp, "--out", out)
        self.assertEqual(res.code, 0, res.out + res.err)
        self.assertIn("Built 1 issue(s) in 1 file(s)", res.out)
        self.assertEqual(vt.validate(str(out), root=str(self.tmp)), [])

    def test_stdout_when_no_out(self):
        sheet = self.write_json("sheet.json", self.sheet())
        res = run("taskmap_build.py", sheet, "--root", self.tmp)
        self.assertEqual(json.loads(res.out)["meta"]["total_issues"], 1)

    def test_sheet_root_is_relative_to_the_sheet(self):
        sheet = self.sheet()
        sheet["root"] = "."
        res = run("taskmap_build.py", self.write_json("sheet.json", sheet))
        self.assertEqual(res.code, 0, res.out + res.err)

    def test_nothing_is_written_when_building_fails(self):
        sheet = self.write_json("sheet.json", self.sheet(issues=[self.item(file="nope.js")]))
        out = self.tmp / "map.json"
        res = run("taskmap_build.py", sheet, "--root", self.tmp, "--out", out)
        self.assertEqual(res.code, 1)
        self.assertFalse(out.exists())

    def test_a_map_that_would_not_validate_is_not_written(self):
        bad = self.item()
        del bad["evidence"]                      # HIGH without evidence breaks the v2 rule
        sheet = self.write_json("sheet.json", self.sheet(issues=[bad]))
        out = self.tmp / "map.json"
        res = run("taskmap_build.py", sheet, "--root", self.tmp, "--out", out)
        self.assertEqual(res.code, 1)
        self.assertIn("needs evidence", res.out)
        self.assertFalse(out.exists())

    def test_usage_and_unreadable_sheet_exit_2(self):
        self.assertEqual(run("taskmap_build.py").code, 2)
        self.assertEqual(run("taskmap_build.py", self.write("bad.json", "{oops")).code, 2)


if __name__ == "__main__":
    unittest.main()
