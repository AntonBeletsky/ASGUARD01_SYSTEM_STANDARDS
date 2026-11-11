"""metrics_snapshot.py: measured before/after numbers."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from helpers import TmpCase, load, run

ms = load("metrics_snapshot")


class Base(TmpCase):
    def setUp(self):
        super().setUp()
        self.write("style.css", "/* #old note */\n#old { color: red; }\n.keep { x: 1 }\n")
        self.write("app.js", "var a = 1;\nvar b = 2;")                # no trailing newline
        self.write("img.png", b"\x89PNG\x00\x00binary")
        self.write(".git/config", "ignored")
        self.write("node_modules/m/index.js", "ignored")

    def snap(self, **kw):
        return ms.take_snapshot(str(self.tmp), **kw)


class TestSnapshot(Base):
    def test_files_totals_and_exclusions(self):
        s = self.snap()
        self.assertEqual(sorted(s["files"]), ["app.js", "img.png", "style.css"])
        self.assertEqual(s["files"]["app.js"]["lines"], 2)
        self.assertEqual(s["files"]["style.css"]["lines"], 3)
        self.assertTrue(s["files"]["img.png"]["binary"])
        self.assertEqual(s["totals"]["files"], 3)
        self.assertEqual(s["totals"]["text_files"], 2)
        self.assertEqual(s["totals"]["lines"], 5)

    def test_glob_and_extra_excludes(self):
        self.assertEqual(sorted(self.snap(globs=["*.css"])["files"]), ["style.css"])
        self.write("vendor/x.js", "v")
        self.assertNotIn("vendor/x.js", self.snap(exclude_dirs=["vendor"])["files"])

    def test_pattern_counts_ignore_comments(self):
        s = self.snap(patterns=[r"#old"])
        self.assertEqual(s["patterns"]["#old"], {"total": 1, "by_file": {"style.css": 1}})
        s2 = self.snap(patterns=[r"#old"], include_comments=True)
        self.assertEqual(s2["patterns"]["#old"]["total"], 2)

    def test_issue_counts_from_a_map(self):
        m = self.write_json("map.json", {"meta": {}, "files": [{"file": "x", "issues": [
            {"severity": "HIGH", "status": "done"}, {"severity": "HIGH", "status": "pending"}, {"severity": "LOW", "status": "pending"}]}]})
        s = self.snap(map_path=str(m))
        self.assertEqual(s["issues"], {"total": 3, "by_severity": {"HIGH": 2, "LOW": 1},
                                       "by_status": {"done": 1, "pending": 2}})

    def test_commands_are_run_in_the_root(self):
        cmd = '"%s" -c "import os; print(os.path.basename(os.getcwd()))"' % sys.executable
        s = self.snap(commands=[cmd])
        self.assertEqual(s["commands"][0]["returncode"], 0)
        self.assertEqual(s["commands"][0]["output_head"], [self.tmp.name])

    def test_snapshots_are_deterministic_apart_from_the_timestamp(self):
        a, b = self.snap(patterns=["var"]), self.snap(patterns=["var"])
        a.pop("created"), b.pop("created")
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))


class TestCompare(Base):
    def test_deltas(self):
        before = self.snap(patterns=[r"#old"])
        self.write("style.css", ".keep { x: 1 }\n")                   # #old gone
        self.write("new.txt", "hello\n")
        (self.tmp / "app.js").unlink()
        after = self.snap(patterns=[r"#old"])
        d = ms.compare(before, after)
        self.assertEqual(d["files"]["added"], ["new.txt"])
        self.assertEqual(d["files"]["removed"], ["app.js"])
        self.assertEqual(d["files"]["changed"], ["style.css"])
        self.assertEqual(d["patterns"]["#old"], {"before": 1, "after": 0, "delta": -1})
        self.assertEqual(d["lines"]["before"], 5)
        self.assertEqual(d["lines"]["after"], 2)

    def test_issue_status_and_command_changes(self):
        m = self.write_json("map.json", {"meta": {}, "files": [{"file": "x", "issues": [{"severity": "HIGH", "status": "pending"}]}]})
        cmd = '"%s" -c "print(len(open(\'app.js\').read()))"' % sys.executable
        before = self.snap(map_path=str(m), commands=[cmd])
        self.write_json("map.json", {"meta": {}, "files": [{"file": "x", "issues": [{"severity": "HIGH", "status": "done"}]}]})
        self.write("app.js", "changed content here")
        after = self.snap(map_path=str(m), commands=[cmd])
        d = ms.compare(before, after)
        self.assertEqual(d["issues"]["by_status"], {"pending": {"before": 1, "after": 0}, "done": {"before": 0, "after": 1}})
        self.assertTrue(d["commands"][0]["output_changed"])


class TestCli(Base):
    def setUp(self):
        super().setUp()
        self.out = Path(tempfile.mkdtemp(prefix="amtk-snap-"))        # snapshots live OUTSIDE the scanned root
        self.addCleanup(shutil.rmtree, str(self.out), True)

    def test_snapshot_then_compare(self):
        a, b = self.out / "before.json", self.out / "after.json"
        res = run("metrics_snapshot.py", "snapshot", self.tmp, "--out", a, "--pattern", "#old", cwd=self.tmp)
        self.assertEqual(res.code, 0, res.out + res.err)
        self.assertIn("Snapshot:", res.out)
        self.write("style.css", ".keep { x: 1 }\n")
        run("metrics_snapshot.py", "snapshot", self.tmp, "--out", b, "--pattern", "#old", cwd=self.tmp)
        out = run("metrics_snapshot.py", "compare", a, b).out
        self.assertIn("Pattern hits:", out)
        self.assertIn("Changed: style.css", out)
        data = json.loads(run("metrics_snapshot.py", "compare", a, b, "--json").out)
        self.assertEqual(data["patterns"]["#old"]["delta"], -1)

    def test_the_out_file_is_never_scanned_even_inside_the_root(self):
        a = self.tmp / "before.json"
        run("metrics_snapshot.py", "snapshot", self.tmp, "--out", a, "--pattern", "#old", cwd=self.tmp)
        run("metrics_snapshot.py", "snapshot", self.tmp, "--out", a, "--pattern", "#old", cwd=self.tmp)
        self.assertNotIn("before.json", json.loads(a.read_text())["files"])

    def test_errors_exit_2(self):
        self.assertEqual(run("metrics_snapshot.py").code, 2)
        self.assertEqual(run("metrics_snapshot.py", "compare", self.out / "a.json", self.out / "b.json").code, 2)
        self.assertEqual(run("metrics_snapshot.py", "snapshot", self.tmp, "--pattern", "(").code, 2)


if __name__ == "__main__":
    unittest.main()
