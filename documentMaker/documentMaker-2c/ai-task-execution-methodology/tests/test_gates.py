"""Release gates: compatibility, dependency hygiene, documentation of exit codes, schema sync."""
import ast
import json
import sys
import unittest

from helpers import SCRIPTS_DIR, SKILL_ROOT, load, run

SCRIPTS = sorted(p for p in SCRIPTS_DIR.glob("*.py"))
CLI_SCRIPTS = [p for p in SCRIPTS if not p.name.startswith("_")]
LOCAL_MODULES = {"_common", "validate_task_map"}
BANNED_IMPORTS = {"socket", "urllib", "http", "ftplib", "smtplib", "xmlrpc", "ssl", "requests", "telnetlib"}
FALLBACK_STDLIB = {"argparse", "ast", "codecs", "collections", "datetime", "difflib", "fnmatch", "hashlib", "heapq",
                   "json", "os", "re", "shutil", "subprocess", "sys", "pathlib", "__future__"}


def imported_top_level(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names.add(node.module.split(".")[0])
    return names


class TestGates(unittest.TestCase):
    def test_there_are_scripts_to_check(self):
        self.assertGreaterEqual(len(CLI_SCRIPTS), 7)

    def test_every_script_parses_with_the_python_38_grammar(self):
        for p in SCRIPTS:
            ast.parse(p.read_text(encoding="utf-8"), feature_version=(3, 8))

    def test_standard_library_only(self):
        stdlib = set(getattr(sys, "stdlib_module_names", FALLBACK_STDLIB))
        for p in SCRIPTS:
            extra = imported_top_level(p) - stdlib - LOCAL_MODULES
            self.assertEqual(extra, set(), "%s imports non-stdlib modules" % p.name)

    def test_no_network_modules(self):
        for p in SCRIPTS:
            self.assertEqual(imported_top_level(p) & BANNED_IMPORTS, set(), p.name)

    def test_every_cli_script_answers_help_with_exit_code_0(self):
        for p in CLI_SCRIPTS:
            res = run(p.name, "--help")
            self.assertEqual(res.code, 0, "%s --help -> %s %s" % (p.name, res.code, res.err))
            self.assertTrue(res.out.strip(), p.name)

    def test_an_ascii_only_console_does_not_crash_the_scripts(self):
        """Several messages contain an em dash.  On a legacy console or a redirected pipe
        (a Windows code page, for example) printing it used to be fatal.  Each scenario
        below makes a script print such a message while stdout is strictly ASCII."""
        import tempfile, shutil, pathlib
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="amtk-ascii-"))
        self.addCleanup(shutil.rmtree, str(tmp), True)
        (tmp / "a.py").write_text("x = 1\n")
        (tmp / "r.json").write_text(json.dumps({"x": "y", "nomatch": "z"}))
        good = {"meta": {"total_issues": 1, "guide_version": "guide \u2014 one"},
                "files": [{"file": "a.py", "issues": [{
                    "id": "a-1", "category": "C", "severity": "LOW", "change_type": "ADD",
                    "location": {"lines": {"start": 1, "end": 1}, "context": "x"},
                    "current": "c", "expected": "e", "status": "pending"}]}]}
        bad = json.loads(json.dumps(good))
        bad["files"][0]["issues"][0]["dependencies"] = [{"description": "no id"}]   # message contains an em dash
        (tmp / "good.json").write_text(json.dumps(good))
        (tmp / "bad.json").write_text(json.dumps(bad))
        env = {"PYTHONIOENCODING": "ascii"}
        scenarios = [
            ("find_residual_patterns.py", ["x", "--", "a.py"], 1),                  # '... found \u2014 review each one'
            ("safe_replace.py", ["--dry-run", "r.json", "a.py"], 1),                # '0 matches ... \u2014 check these'
            ("validate_task_map.py", ["bad.json"], 1),                              # 'domino \u2014 see anti-patterns.md'
            ("taskmap_plan.py", ["good.json"], 0),                                  # '# Execution checklist \u2014 guide ...'
        ]
        for script, args, expected in scenarios:
            res = run(script, *args, cwd=tmp, env=env)
            self.assertEqual(res.code, expected, "%s: %s %s" % (script, res.out, res.err))
            self.assertNotIn("Traceback", res.err, script)

    def test_every_cli_script_documents_its_exit_codes(self):
        for p in CLI_SCRIPTS:
            doc = ast.get_docstring(ast.parse(p.read_text(encoding="utf-8"))) or ""
            self.assertIn("exit code", doc.lower(), p.name)

    def test_every_cli_script_has_a_main_guard(self):
        for p in CLI_SCRIPTS:
            self.assertIn('if __name__ == "__main__":', p.read_text(encoding="utf-8"), p.name)

    def test_schema_enums_match_the_validator_constants(self):
        vt = load("validate_task_map")
        schema = json.loads((SKILL_ROOT / "assets" / "task_map.schema.json").read_text(encoding="utf-8"))
        ip = schema["properties"]["files"]["items"]["properties"]["issues"]["items"]["properties"]
        mp = schema["properties"]["meta"]["properties"]
        pairs = [(ip["status"]["enum"], vt.VALID_STATUS), (ip["severity"]["enum"], vt.VALID_SEVERITY),
                 (ip["change_type"]["enum"], vt.VALID_CHANGE_TYPE), (ip["effort"]["enum"], vt.VALID_EFFORT),
                 (ip["confidence"]["enum"], vt.VALID_CONFIDENCE),
                 (ip["evidence"]["items"]["properties"]["type"]["enum"], vt.VALID_EVIDENCE_TYPE),
                 (ip["target"]["properties"]["kind"]["enum"], vt.VALID_TARGET_KIND),
                 (mp["decisions"]["items"]["properties"]["status"]["enum"], vt.VALID_DECISION_STATUS),
                 (mp["schema_version"]["enum"], set(vt.SCHEMA_VERSIONS))]
        for enum, constant in pairs:
            self.assertEqual(set(enum), set(constant))
        self.assertEqual(ip["location"]["properties"]["context"]["maxLength"], vt.MAX_CONTEXT_LEN)
        self.assertEqual(set(schema["properties"]["files"]["items"]["properties"]["issues"]["items"]["required"]),
                         set(vt.REQUIRED_ISSUE_FIELDS))


if __name__ == "__main__":
    unittest.main()
