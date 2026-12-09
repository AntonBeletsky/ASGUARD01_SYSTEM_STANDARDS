"""Shared helpers for the test suite (standard library only).

By default the scripts under test are the ones in ../scripts.  Set
AMTK_SCRIPTS_DIR to point the same suite at another copy, for example the frozen
v1 snapshot: that is how the S1-S4 regressions are shown to FAIL on v1 and PASS on v2.
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import namedtuple
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(os.environ.get("AMTK_SCRIPTS_DIR", str(SKILL_ROOT / "scripts"))).resolve()

Result = namedtuple("Result", "code out err")
_cache = {}


def load(name):
    """Import scripts/<name>.py as a module.  The scripts directory is put on
    sys.path so a script's own `import _common` works exactly as it does when the
    script is run from the command line."""
    key = (str(SCRIPTS_DIR), name)
    if key not in _cache:
        if str(SCRIPTS_DIR) not in sys.path:
            sys.path.insert(0, str(SCRIPTS_DIR))
        spec = importlib.util.spec_from_file_location("amtk_" + name, SCRIPTS_DIR / (name + ".py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _cache[key] = mod
    return _cache[key]


def run(script, *args, cwd=None, env=None):
    """Run scripts/<script> as a subprocess; returns Result(code, out, err).  `env` entries
    are added to the inherited environment."""
    full_env = dict(os.environ)
    full_env.update(env or {})
    p = subprocess.run([sys.executable, str(SCRIPTS_DIR / script)] + [str(a) for a in args],
                       capture_output=True, cwd=cwd, env=full_env)
    return Result(p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace"))


class TmpCase(unittest.TestCase):
    """A test case with a private temporary directory (self.tmp)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="amtk-test-"))
        self.addCleanup(shutil.rmtree, str(self.tmp), True)

    def write(self, rel, data):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
        return p

    def write_json(self, rel, obj):
        return self.write(rel, json.dumps(obj, indent=2, ensure_ascii=False))
