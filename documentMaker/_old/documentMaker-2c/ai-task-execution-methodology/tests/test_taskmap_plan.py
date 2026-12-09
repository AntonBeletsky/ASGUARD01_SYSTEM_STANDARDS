"""taskmap_plan.py: ordering, checklist, status table, stop package, status updates."""
import json
import unittest

from helpers import TmpCase, load, run

tp = load("taskmap_plan")


def issue(id_, severity="MEDIUM", **kw):
    d = {"id": id_, "category": "C", "severity": severity, "change_type": "ADD",
         "location": {"lines": {"start": 1, "end": 1}, "context": "x"},
         "current": "current text", "expected": "expected text for " + id_, "status": "pending"}
    d.update(kw)
    return d


def mk(issues, file="a.py", **meta):
    m = {"total_issues": len(issues), "guide_version": "guide-1", "schema_version": 2}
    m.update(meta)
    return {"meta": m, "files": [{"file": file, "issues": issues}]}


class TestOrder(unittest.TestCase):
    def order(self, data):
        groups, problems, _ = tp.build_order(data)
        return [x for _, _, ids in groups for x in ids], problems

    def test_prerequisites_come_first_even_against_severity(self):
        ids, problems = self.order(mk([issue("a", "HIGH", requires=["b"]), issue("b", "LOW")]))
        self.assertEqual(ids, ["b", "a"])
        self.assertEqual(problems, [])

    def test_severity_then_domino_weight_then_id(self):
        data = mk([issue("d", "LOW"), issue("c", "CRITICAL"),
                   issue("h1", "HIGH"), issue("h2", "HIGH", dependencies=[{"issue_id": "d"}, {"issue_id": "c"}])])
        ids, _ = self.order(data)
        self.assertEqual(ids, ["c", "h2", "h1", "d"])

    def test_a_requires_cycle_is_reported(self):
        ids, problems = self.order(mk([issue("a", requires=["b"]), issue("b", requires=["a"])]))
        self.assertTrue(any("cycle" in p for p in problems))
        self.assertEqual(sorted(ids), ["a", "b"])          # nothing is dropped

    def test_milestones_use_their_declared_order_and_unscheduled_issues_follow(self):
        data = mk([issue("a"), issue("b"), issue("c")],
                  milestones={"M1": {"goal": "first", "order": ["b", "a"]}})
        groups, problems, _ = tp.build_order(data)
        self.assertEqual([(m, o) for m, _, o in groups], [("M1", ["b", "a"]), (None, ["c"])])
        self.assertEqual(problems, [])

    def test_requires_pointing_to_a_later_milestone_is_a_problem(self):
        data = mk([issue("a", requires=["b"]), issue("b")],
                  milestones={"M1": {"order": ["a"]}, "M2": {"order": ["b"]}})
        _, problems = self.order(data)
        self.assertTrue(any("scheduled later" in p for p in problems))


class TestCli(TmpCase):
    def data(self):
        return mk([issue("a-1", "HIGH", requires=["a-2"], effort="M"),
                   issue("a-2", "LOW", status="done"),
                   issue("a-3", "CRITICAL", status="in-progress"),
                   issue("a-4", "LOW", status="blocked", blocked_by="your sample of the comment format")],
                  milestones={"M1": {"goal": "first pass", "order": ["a-2", "a-1"]},
                              "M2": {"goal": "second pass", "order": ["a-3", "a-4"]}},
                  decisions=[{"id": "D1", "question": "Single file or package?", "recommendation": "single file", "status": "open"},
                             {"id": "D2", "question": "settled", "status": "decided"}])

    def map(self):
        return self.write_json("map.json", self.data())

    def test_checklist_shape(self):
        res = run("taskmap_plan.py", self.map())
        self.assertEqual(res.code, 0, res.out)
        for fragment in ("# Execution checklist — guide-1", "## M1 — first pass  (2 issue(s))", "### a.py",
                         "- [x] `a-2` LOW ADD", "- [ ] `a-1` HIGH ADD (M)", "after: a-2 (done)",
                         "- [~] `a-3` CRITICAL", "- [!] `a-4`", "blocked by: your sample of the comment format"):
            self.assertIn(fragment, res.out)
        self.assertLess(res.out.index("`a-2`"), res.out.index("`a-1`"))

    def test_status_table(self):
        res = run("taskmap_plan.py", self.map(), "--status")
        self.assertIn("M1         1/2 done, 1 pending", res.out)
        self.assertIn("M2         0/2 done, 1 blocked, 1 in-progress", res.out)
        self.assertIn("Overall: 1/4 done (25%)", res.out)
        data = json.loads(run("taskmap_plan.py", self.map(), "--status", "--json").out)
        self.assertEqual(data["status"]["overall"]["total"], 4)
        self.assertEqual(data["order"][0]["issues"], ["a-2", "a-1"])

    def test_stop_package_of_a_fresh_plan(self):
        data = self.data()
        for i in data["files"][0]["issues"]:
            i["status"] = "pending"                        # nothing started yet
        res = run("taskmap_plan.py", self.write_json("fresh.json", data), "--stop-package")
        for fragment in ("PLAN READY", "Issues: 4", "Milestones: M1 (2); M2 (2)", "D1  Single file or package?  [single file]",
                         "Waiting on you:", "a-4: your sample of the comment format", "go all", "go M1", "go M2", "go M1-M2",
                         "no file in the project is touched"):
            self.assertIn(fragment, res.out)
        self.assertNotIn("settled", res.out)             # decided questions are not asked again

    def test_checkpoint_mode_after_some_work_is_done(self):
        data = self.data()
        for i in data["files"][0]["issues"]:
            if i["id"] in ("a-1", "a-2"):
                i["status"] = "done"                       # milestone M1 is now finished
        res = run("taskmap_plan.py", self.write_json("cp.json", data), "--stop-package")
        self.assertIn("CHECKPOINT — 2 of 4 issue(s) done.", res.out)
        self.assertIn("M1 (2, finished)", res.out)
        self.assertNotIn("PLAN READY", res.out)
        self.assertNotIn("  go M1", res.out)                # finished milestones are not offered again
        self.assertIn("  go M2", res.out)
        self.assertIn("Until you reply, no further file", res.out)

    def test_set_updates_the_file(self):
        m = self.map()
        res = run("taskmap_plan.py", m, "--set", "a-1=done", "--set", "a-4=skipped")
        self.assertEqual(res.code, 0, res.out)
        self.assertIn("a-1: pending -> done", res.out)
        stored = {i["id"]: i["status"] for i in json.loads(m.read_text())["files"][0]["issues"]}
        self.assertEqual((stored["a-1"], stored["a-4"]), ("done", "skipped"))

    def test_invalid_set_changes_nothing(self):
        m = self.map()
        before = m.read_bytes()
        for bad in ("zzz=done", "a-1=finished", "a-1"):
            self.assertEqual(run("taskmap_plan.py", m, "--set", bad).code, 2, bad)
        self.assertEqual(m.read_bytes(), before)

    def test_output_is_deterministic(self):
        m = self.map()
        self.assertEqual(run("taskmap_plan.py", m).out, run("taskmap_plan.py", m).out)

    def test_problems_give_exit_code_1_and_unreadable_maps_exit_code_2(self):
        bad = self.write_json("bad.json", mk([issue("a", requires=["b"]), issue("b", requires=["a"])]))
        res = run("taskmap_plan.py", bad)
        self.assertEqual(res.code, 1)
        self.assertIn("Ordering problems", res.out)
        self.assertEqual(run("taskmap_plan.py", self.write("x.json", "[]")).code, 2)
        self.assertEqual(run("taskmap_plan.py").code, 2)


if __name__ == "__main__":
    unittest.main()
