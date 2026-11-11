"""taskmap_reanchor.py: relocating anchors after the file changed."""
import json
import unittest

from helpers import TmpCase, load, run

ra = load("taskmap_reanchor")
tb = load("taskmap_build")
vt = load("validate_task_map")

SRC = "".join("line %02d content\n" % i for i in range(1, 31))


class Base(TmpCase):
    def setUp(self):
        super().setUp()
        self.f = self.write("f.txt", SRC)

    def make_map(self, anchors):
        """anchors: [(id, start, end, regex)] -> map written to self.tmp/map.json"""
        issues = [{"id": i, "category": "C", "severity": "LOW", "change_type": "ADD", "file": "f.txt",
                   "anchor": {"lines": [s, e], "regex": rx}, "current": "c", "expected": "e"}
                  for i, s, e, rx in anchors]
        problems = []
        data = tb.build({"meta": {"guide_version": "g"}, "issues": issues}, str(self.tmp), problems)
        self.assertEqual(problems, [])
        self.map_path = self.write_json("map.json", data)
        return data

    def edit(self, text):
        self.f.write_bytes(text.encode("utf-8"))

    def reload(self):
        return json.loads(self.map_path.read_text())

    def starts(self):
        return [i["location"]["lines"]["start"] for e in self.reload()["files"] for i in e["issues"]]


class TestReanchor(Base):
    ANCHORS = [("r-1", 3, 5, "line 03"), ("r-2", 10, 12, "line 10"), ("r-3", 20, 22, "line 21")]

    def test_nothing_changed_means_everything_is_ok(self):
        self.make_map(self.ANCHORS)
        res = run("taskmap_reanchor.py", self.map_path, "--root", self.tmp)
        self.assertEqual(res.code, 0)
        self.assertIn("3 ok", res.out)

    def test_lines_inserted_above_shift_every_anchor(self):
        self.make_map(self.ANCHORS)
        self.edit("new a\nnew b\nnew c\n" + SRC)
        res = run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--write")
        self.assertEqual(res.code, 0, res.out)
        self.assertEqual(self.starts(), [6, 13, 23])
        data = self.reload()
        self.assertEqual(data["files"][0]["issues"][0]["location"]["lines"], {"start": 6, "end": 8})
        self.assertEqual(vt.validate(str(self.map_path), root=str(self.tmp)), [])     # hashes refreshed too
        again = run("taskmap_reanchor.py", self.map_path, "--root", self.tmp)
        self.assertIn("3 ok", again.out)

    def test_lines_removed_above_shift_anchors_up(self):
        self.make_map(self.ANCHORS)
        self.edit("".join(SRC.splitlines(True)[2:]))
        run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--write")
        self.assertEqual(self.starts(), [1, 8, 18])

    def test_dry_run_changes_nothing(self):
        self.make_map(self.ANCHORS)
        self.edit("x\n" + SRC)
        before = self.map_path.read_bytes()
        res = run("taskmap_reanchor.py", self.map_path, "--root", self.tmp)
        self.assertEqual(res.code, 0)
        self.assertIn("dry run", res.out)
        self.assertEqual(self.map_path.read_bytes(), before)

    def test_a_deleted_context_is_missing_and_blocks_the_hash_refresh(self):
        self.make_map(self.ANCHORS)
        old_hash = self.reload()["meta"]["source"][0]["sha256"]
        self.edit("x\n" + SRC.replace("line 10 content\n", ""))
        res = run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--write")
        self.assertEqual(res.code, 1)
        self.assertIn("missing", res.out)
        self.assertEqual(self.reload()["meta"]["source"][0]["sha256"], old_hash)       # not refreshed
        self.assertEqual(self.starts()[0], 4)                                           # moved ones still written

    def test_equally_near_duplicates_are_reported_not_guessed(self):
        lines = ["filler %02d\n" % i for i in range(1, 31)]
        lines[9] = "dup\n"
        lines[19] = "dup\n"
        self.edit("".join(lines))
        data = {"meta": {"guide_version": "g", "schema_version": 2},
                "files": [{"file": "f.txt", "issues": [{
                    "id": "d-1", "category": "C", "severity": "LOW", "change_type": "ADD",
                    "location": {"lines": {"start": 15, "end": 15}, "context": "dup", "context_line": 15},
                    "current": "c", "expected": "e", "status": "pending"}]}]}
        rows, resolved = ra.reanchor(data, str(self.tmp))
        self.assertFalse(resolved)
        self.assertEqual(rows[0]["status"], "ambiguous")
        self.assertEqual(rows[0]["candidates"], [10, 20])
        self.assertEqual(data["files"][0]["issues"][0]["location"]["lines"]["start"], 15)

    def test_the_nearest_unique_candidate_wins(self):
        lines = ["filler %02d\n" % i for i in range(1, 41)]
        lines[9] = "dup\n"
        lines[24] = "dup\n"
        self.edit("".join(lines))
        data = {"meta": {"guide_version": "g"}, "files": [{"file": "f.txt", "issues": [{
            "id": "d-1", "category": "C", "severity": "LOW", "change_type": "ADD",
            "location": {"lines": {"start": 12, "end": 14}, "context": "dup", "context_line": 12},
            "current": "c", "expected": "e", "status": "pending"}]}]}
        rows, resolved = ra.reanchor(data, str(self.tmp))
        self.assertTrue(resolved)
        self.assertEqual((rows[0]["status"], rows[0]["new"], rows[0]["delta"]), ("moved", [10, 12], -2))

    def test_maps_without_context_line_are_treated_cautiously(self):
        self.make_map([("r-1", 10, 12, "line 11")])           # context sits in the MIDDLE of the range
        data = self.reload()
        del data["files"][0]["issues"][0]["location"]["context_line"]
        self.map_path.write_text(json.dumps(data))
        run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--write")
        self.assertEqual(self.starts(), [10])                 # untouched file: still ok, never shifted
        self.edit("a\nb\nc\nd\ne\n" + SRC)               # 5 lines inserted: context now at 16, outside 10-12
        res = run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--json")
        self.assertTrue(json.loads(res.out)["issues"][0]["approximate"])      # flagged, not silently trusted
        run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--write")
        self.assertEqual(self.starts(), [16])                 # start assumed to be the old context line (true shift was +5)
        self.assertEqual(self.reload()["files"][0]["issues"][0]["location"]["context_line"], 16)   # exact from now on

    def test_a_small_shift_inside_the_old_range_is_still_corrected_when_context_line_is_known(self):
        self.make_map([("r-1", 10, 14, "line 10")])
        self.edit("x\n" + SRC)                                # context moves 10 -> 11, still inside 10-14
        run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--write")
        self.assertEqual(self.starts(), [11])

    def test_a_missing_file_is_reported(self):
        self.make_map(self.ANCHORS)
        self.f.unlink()
        res = run("taskmap_reanchor.py", self.map_path, "--root", self.tmp)
        self.assertEqual(res.code, 1)
        self.assertIn("file-missing", res.out)

    def test_the_range_is_clamped_when_the_file_shrinks(self):
        self.make_map([("r-1", 20, 30, "line 21")])
        self.edit("".join(SRC.splitlines(True)[:22]))
        run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--write")
        loc = self.reload()["files"][0]["issues"][0]["location"]["lines"]
        self.assertLessEqual(loc["end"], 22)

    def test_json_output_and_usage(self):
        self.make_map(self.ANCHORS)
        res = run("taskmap_reanchor.py", self.map_path, "--root", self.tmp, "--json")
        data = json.loads(res.out)
        self.assertTrue(data["resolved"])
        self.assertEqual(data["counts"], {"ok": 3})
        self.assertEqual(run("taskmap_reanchor.py", self.map_path).code, 2)       # --root is required
        self.assertEqual(run("taskmap_reanchor.py", self.write("x.json", "[]"), "--root", self.tmp).code, 2)


if __name__ == "__main__":
    unittest.main()
