"""validate_task_map.py: v1 compatibility, anchor checks, v2 rules, CLI, robustness."""
import copy
import json
import os
import random
import unittest

from helpers import TmpCase, load, run

vt = load("validate_task_map")
cm = load("_common")


def issue(id_, **kw):
    d = {"id": id_, "category": "C", "severity": "MEDIUM", "change_type": "ADD",
         "location": {"lines": {"start": 1, "end": 2}, "context": "alpha"},
         "current": "c", "expected": "e", "status": "pending"}
    d.update(kw)
    return d


def mk(issues, file="a.py", **meta):
    m = {"total_issues": len(issues), "guide_version": "g"}
    m.update(meta)
    return {"meta": m, "files": [{"file": file, "issues": issues}]}


def v2(issues, **meta):
    meta.setdefault("schema_version", 2)
    return mk(issues, **meta)


EV = [{"id": "E1", "type": "repro", "ref": "x", "verified": True}]


class Base(TmpCase):
    def errors(self, data, root=None):
        return vt.check_map(data, root).errors

    def assertHas(self, errors, text):
        self.assertTrue(any(text in e for e in errors), "%r not in %r" % (text, errors))


class TestV1Compatibility(Base):
    def test_a_well_formed_v1_map_is_valid(self):
        self.assertEqual(self.errors(mk([issue("a-1"), issue("a-2")])), [])

    def test_extra_unknown_fields_are_ignored_in_v1(self):
        d = mk([issue("a-1", effort="gigantic", milestone=5, whatever=[1, 2])])
        self.assertEqual(self.errors(d), [])

    def test_extended_statuses_are_accepted(self):
        for st in ("blocked", "skipped", "wontfix"):
            self.assertEqual(self.errors(mk([issue("a-1", status=st)])), [])

    def test_real_maps_from_the_environment_still_validate(self):
        for path in filter(None, os.environ.get("AMTK_EXTRA_MAPS", "").split(os.pathsep)):
            self.assertEqual(vt.validate(path), [], path)

    def test_validate_api_returns_a_list_of_strings(self):
        p = self.write_json("m.json", mk([issue("a-1")]))
        self.assertEqual(vt.validate(str(p)), [])


class TestProblemsAreNamed(Base):
    def test_range_total_self_dependency_and_shape_problems(self):
        d = mk([issue("a-1", dependencies=[{"issue_id": "a-1"}])])
        d["files"][0]["issues"][0]["location"]["lines"] = {"start": 9, "end": 3}
        d["meta"]["total_issues"] = 99
        e = self.errors(d)
        self.assertHas(e, "greater than end")
        self.assertHas(e, "meta.total_issues is 99")
        self.assertHas(e, "references the issue itself")

    def test_bad_types_never_crash(self):
        self.assertHas(self.errors([1, 2]), "must be a JSON object")
        self.assertHas(self.errors({"files": []}), "'meta'")
        self.assertHas(self.errors(mk(["x"])), "not an object")
        self.assertHas(self.errors(mk([issue("a-1", location={"lines": {"start": 1, "end": 2}, "context": 5})])), "must be a string")
        self.assertHas(self.errors(mk([issue("a-1", location={"lines": {"start": "1", "end": 2}, "context": "x"})])), "integers")
        self.assertHas(self.errors(mk([issue("a-1", location="oops")])), "not an object")
        self.assertHas(self.errors(mk([issue("a-1", dependencies="x")])), "not a list")
        self.assertHas(self.errors(mk([issue("a-1", dependencies=["x"])])), "dependency is not an object")
        self.assertHas(self.errors(mk([issue("a-1", severity=["HIGH"])])), "invalid severity")

    def test_duplicates_unknown_ids_and_missing_fields(self):
        e = self.errors(mk([issue("a-1"), issue("a-1")]))
        self.assertHas(e, "duplicate id")
        e = self.errors(mk([issue("a-1", dependencies=[{"issue_id": "zzz"}])]))
        self.assertHas(e, "unknown issue_id 'zzz'")
        d = mk([issue("a-1")])
        del d["files"][0]["issues"][0]["expected"]
        self.assertHas(self.errors(d), "missing field(s) ['expected']")

    def test_context_length_limit(self):
        d = mk([issue("a-1", location={"lines": {"start": 1, "end": 1}, "context": "x" * 121})])
        self.assertHas(self.errors(d), "max is 120")

    def test_dependency_file_mismatch_is_a_warning_in_v1_and_an_error_in_v2(self):
        two = {"meta": {"total_issues": 2, "guide_version": "g"},
               "files": [{"file": "a.py", "issues": [issue("a-1", dependencies=[{"issue_id": "b-1", "file": "wrong.py"}])]},
                         {"file": "b.py", "issues": [issue("b-1")]}]}
        r = vt.check_map(two)
        self.assertEqual(r.errors, [])
        self.assertTrue(r.warnings)
        two["meta"]["schema_version"] = 2
        two["files"][0]["issues"][0]["severity"] = "LOW"
        self.assertHas(vt.check_map(two).errors, "differs from the file")


class TestAnchorsAgainstFiles(Base):
    def setUp(self):
        super().setUp()
        self.write("a.py", "alpha = 1\nbeta = 2\ngamma = 3\n")

    def anchored(self, **loc):
        base = {"lines": {"start": 1, "end": 2}, "context": "beta = 2"}
        base.update(loc)
        return mk([issue("a-1", location=base)])

    def test_matching_context_passes(self):
        self.assertEqual(self.errors(self.anchored(), root=str(self.tmp)), [])

    def test_context_must_appear_inside_the_range(self):
        self.assertHas(self.errors(self.anchored(context="gamma = 3"), root=str(self.tmp)), "not found inside lines 1-2")

    def test_range_beyond_the_end_of_the_file(self):
        self.assertHas(self.errors(self.anchored(lines={"start": 2, "end": 9}), root=str(self.tmp)), "beyond the end")

    def test_missing_file_is_reported_once(self):
        d = mk([issue("a-1"), issue("a-2")], file="nope.py")
        e = self.errors(d, root=str(self.tmp))
        self.assertEqual(sum("file not found" in x for x in e), 1)

    def test_source_hash_mismatch_means_stale_anchors(self):
        d = self.anchored()
        d["meta"]["source"] = [{"file": "a.py", "sha256": "0" * 64}]
        self.assertHas(self.errors(d, root=str(self.tmp)), "stale anchors")

    def test_matching_source_hash_passes(self):
        d = self.anchored()
        d["meta"]["source"] = [{"file": "a.py", "sha256": cm.sha256_file(self.tmp / "a.py")}]
        self.assertEqual(self.errors(d, root=str(self.tmp)), [])

    def test_malformed_source_entries_are_reported(self):
        d = self.anchored()
        d["meta"]["source"] = [{"file": "a.py", "sha256": "nothex"}]
        self.assertHas(self.errors(d), "meta.source[0]")

    def test_crlf_and_non_utf8_files_are_readable(self):
        self.write("b.py", "x = 1\r\ny = 'caf\u00e9'\r\n".encode("latin-1"))
        d = mk([issue("a-1", location={"lines": {"start": 2, "end": 2}, "context": "y = 'caf"})], file="b.py")
        self.assertEqual(self.errors(d, root=str(self.tmp)), [])


class TestV2Rules(Base):
    def test_requires_must_resolve_and_must_not_cycle(self):
        d = v2([issue("a-1", severity="LOW", requires=["zzz"])])
        self.assertHas(self.errors(d), "unknown issue id 'zzz'")
        d = v2([issue("a-1", severity="LOW", requires=["a-2"]), issue("a-2", severity="LOW", requires=["a-1"])])
        self.assertHas(self.errors(d), "requires cycle")
        d = v2([issue("a-1", severity="LOW", requires=["a-1"])])
        self.assertHas(self.errors(d), "references the issue itself")

    def test_high_and_critical_issues_need_evidence_or_unverified(self):
        self.assertHas(self.errors(v2([issue("a-1", severity="HIGH")])), "needs evidence")
        self.assertEqual(self.errors(v2([issue("a-1", severity="HIGH", evidence=EV)])), [])
        self.assertEqual(self.errors(v2([issue("a-1", severity="CRITICAL", unverified=True)])), [])
        self.assertEqual(self.errors(v2([issue("a-1", severity="MEDIUM")])), [])

    def test_v1_maps_are_not_held_to_the_evidence_rule(self):
        self.assertEqual(self.errors(mk([issue("a-1", severity="CRITICAL")])), [])

    def test_field_enums_and_types(self):
        for bad in ({"effort": "XL"}, {"confidence": "sure"}, {"unverified": "yes"}, {"milestone": ""},
                    {"requires": "a"}, {"blocked_by": 5}, {"target": {"kind": "other", "path": "x"}},
                    {"evidence": [{"id": "E", "type": "hunch"}]}, {"evidence": "x"}):
            e = self.errors(v2([issue("a-1", severity="LOW", **bad)]))
            self.assertTrue(e, bad)

    def test_milestones_cover_every_issue_exactly_once(self):
        ms = {"M1": {"order": ["a-1"]}}
        self.assertHas(self.errors(v2([issue("a-1", severity="LOW"), issue("a-2", severity="LOW")], milestones=ms)),
                       "not listed in any milestone")
        ms = {"M1": {"order": ["a-1", "a-1"]}}
        self.assertHas(self.errors(v2([issue("a-1", severity="LOW")], milestones=ms)), "more than once")
        ms = {"M1": {"order": ["ghost"]}}
        self.assertHas(self.errors(v2([issue("a-1", severity="LOW")], milestones=ms)), "unknown issue id")

    def test_milestone_field_must_agree_with_meta(self):
        d = v2([issue("a-1", severity="LOW", milestone="M2")], milestones={"M1": {"order": ["a-1"]}})
        self.assertHas(self.errors(d), "milestone field says 'M2'")

    def test_requires_may_not_point_forward(self):
        ms = {"M1": {"order": ["a-1"]}, "M2": {"order": ["a-2"]}}
        bad = v2([issue("a-1", severity="LOW", requires=["a-2"]), issue("a-2", severity="LOW")], milestones=ms)
        self.assertHas(self.errors(bad), "scheduled later")
        ok = v2([issue("a-1", severity="LOW"), issue("a-2", severity="LOW", requires=["a-1"])], milestones=ms)
        self.assertEqual(self.errors(ok), [])
        same = {"M1": {"order": ["a-2", "a-1"]}}
        self.assertHas(self.errors(v2([issue("a-1", severity="LOW"), issue("a-2", severity="LOW", requires=["a-1"])],
                                      milestones=same)), "scheduled later")

    def test_decisions_are_checked(self):
        self.assertHas(self.errors(v2([issue("a-1", severity="LOW")], decisions=[{"id": "D1"}])), "meta.decisions[0]")
        d = [{"id": "D1", "question": "q", "status": "open"}, {"id": "D1", "question": "q"}]
        self.assertHas(self.errors(v2([issue("a-1", severity="LOW")], decisions=d)), "duplicate id")

    def test_bad_schema_version(self):
        self.assertHas(self.errors(mk([issue("a-1")], schema_version=3)), "schema_version")


class TestCli(Base):
    def test_exit_codes_and_messages(self):
        good = self.write_json("good.json", mk([issue("a-1")]))
        res = run("validate_task_map.py", good)
        self.assertEqual(res.code, 0)
        self.assertIn("Task map is valid", res.out)
        self.assertIn("NOT checked against files", res.out)
        bad = self.write_json("bad.json", mk([issue("a-1")], total_issues=5))
        res = run("validate_task_map.py", bad)
        self.assertEqual(res.code, 1)
        self.assertIn("Found 1 problem(s)", res.out)
        self.assertEqual(run("validate_task_map.py").code, 2)
        self.assertEqual(run("validate_task_map.py", good, "--bogus").code, 2)
        self.assertEqual(run("validate_task_map.py", self.tmp / "missing.json").code, 1)
        self.assertEqual(run("validate_task_map.py", self.write("junk.json", "{oops")).code, 1)

    def test_root_and_json_flags(self):
        self.write("a.py", "alpha\nbeta\n")
        m = self.write_json("m.json", mk([issue("a-1")]))
        res = run("validate_task_map.py", m, "--root", self.tmp, "--json")
        data = json.loads(res.out)
        self.assertTrue(data["valid"])
        self.assertTrue(data["anchors_checked"])
        self.assertEqual(data["stats"]["issues"], 1)
        self.assertNotIn("NOT checked", run("validate_task_map.py", m, "--root", self.tmp).out)


class TestRobustness(Base):
    """Random corruption of a valid v2 map must be REPORTED, never crash."""

    def test_fuzz(self):
        self.write("a.py", "alpha\nbeta\ngamma\n")
        base = v2([issue("a-1", severity="HIGH", evidence=EV, requires=[], effort="S", milestone="M1"),
                   issue("a-2", severity="LOW", requires=["a-1"], milestone="M1", blocked_by=["x"],
                         target={"kind": "new", "path": "n.py"})],
                  milestones={"M1": {"goal": "g", "order": ["a-1", "a-2"]}},
                  decisions=[{"id": "D1", "question": "q", "options": ["a"], "status": "open"}],
                  source=[{"file": "a.py", "sha256": "0" * 64}])
        junk = [None, 0, -1, True, "", "x", [], {}, [1], {"a": 1}, 3.5, "A" * 300, ["a-1", None]]
        rng = random.Random(1234)

        def slots(node, out):
            if isinstance(node, dict):
                for k in list(node):
                    out.append((node, k))
                    slots(node[k], out)
            elif isinstance(node, list):
                for i in range(len(node)):
                    out.append((node, i))
                    slots(node[i], out)
            return out

        for _ in range(500):
            d = copy.deepcopy(base)
            for _ in range(rng.randint(1, 3)):
                targets = slots(d, [])
                container, key = rng.choice(targets)
                if rng.random() < 0.25 and isinstance(container, dict):
                    del container[key]
                else:
                    container[key] = rng.choice(junk)
            r = vt.check_map(d, root=str(self.tmp))   # must not raise
            self.assertIsInstance(r.errors, list)
        self.assertEqual(vt.check_map(base, root=str(self.tmp)).errors != [], True)  # base has a wrong hash


if __name__ == "__main__":
    unittest.main()
