"""safe_replace.py: matching rules, file fidelity, preview, backups, exit codes."""
import json
import os
import stat
import unittest

from helpers import TmpCase, load, run

sr = load("safe_replace")


class TestMatching(unittest.TestCase):
    def test_longest_key_first(self):
        keys = [p[0] for p in sr.order_replacements([("a", "1"), ("abc", "2"), ("ab", "3")])]
        self.assertEqual(keys, ["abc", "ab", "a"])

    def test_longer_key_wins_over_its_own_prefix(self):
        out, _ = sr.apply_replacements(".msg-text .msg", [(".msg", ".messages"), (".msg-text", ".messages-text")])
        self.assertEqual(out, ".messages-text .messages")

    def test_keys_are_literal_not_regex(self):
        out, _ = sr.apply_replacements("a.b axb", [("a.b", "X")])
        self.assertEqual(out, "X axb")

    def test_zero_hit_keys_are_reported_with_count_zero(self):
        _, counts = sr.apply_replacements("abc", [("b", "B"), ("zzz", "Z")])
        self.assertEqual(counts, {"b": 1, "zzz": 0})

    def test_empty_key_is_rejected(self):
        with self.assertRaises(ValueError):
            sr.apply_replacements("abc", [("", "x")])

    def test_overlapping_candidates_prefer_the_longest_at_a_position(self):
        out, _ = sr.apply_replacements("aaa", [("aa", "X"), ("a", "Y")])
        self.assertEqual(out, "XY")

    def test_word_boundary_mode(self):
        out, c = sr.apply_replacements("msg msgs _msg msg.", [("msg", "M")], word_boundary=True)
        self.assertEqual(out, "M msgs _msg M.")
        self.assertEqual(c["msg"], 2)

    def test_non_ascii_keys(self):
        out, _ = sr.apply_replacements("Cafe\u0301 caf\u00e9", [("caf\u00e9", "tea")])
        self.assertEqual(out, "Cafe\u0301 tea")


class TestCli(TmpCase):
    def go(self, mapping, *files, flags=()):
        r = self.write_json("r.json", mapping)
        return run("safe_replace.py", *flags, r, *files, cwd=self.tmp)

    def test_output_format_and_exit_code_for_a_stale_key(self):
        f = self.write("a.txt", "x .msg y .msg\n")
        res = self.go({".msg": ".message", ".gone": ".x"}, f)
        self.assertIn("a.txt: 2 replacement(s) applied", res.out)
        self.assertIn("'.gone'", res.out)
        self.assertEqual(res.code, 1)           # .gone matched in no file
        self.assertEqual(f.read_text(), "x .message y .message\n")

    def test_exit_zero_when_every_key_matched_somewhere(self):
        a = self.write("a.txt", ".one\n")
        b = self.write("b.txt", ".two\n")
        res = self.go({".one": "1", ".two": "2"}, a, b)
        self.assertEqual(res.code, 0, res.out + res.err)

    def test_usage_error_is_exit_code_2(self):
        self.assertEqual(run("safe_replace.py", cwd=self.tmp).code, 2)

    def test_invalid_replacements_file_is_exit_code_2(self):
        f = self.write("a.txt", "x")
        bad = self.write("bad.json", "{not json")
        self.assertEqual(run("safe_replace.py", bad, f, cwd=self.tmp).code, 2)

    def test_dry_run_writes_nothing_and_prints_a_diff(self):
        f = self.write("a.txt", "x .msg y\n")
        res = self.go({".msg": ".message"}, f, flags=("--dry-run",))
        self.assertEqual(f.read_bytes(), b"x .msg y\n")
        self.assertIn("-x .msg y", res.out)
        self.assertIn("+x .message y", res.out)
        self.assertFalse((self.tmp / ".methodology-backup").exists())

    def test_backup_is_created_by_default_and_can_be_disabled(self):
        f = self.write("sub/a.txt", "x .msg\n")
        self.go({".msg": ".m"}, f)
        backups = list((self.tmp / ".methodology-backup").rglob("a.txt"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_bytes(), b"x .msg\n")
        g = self.write("b.txt", ".msg\n")
        self.go({".msg": ".m"}, g, flags=("--no-backup",))
        self.assertFalse(list((self.tmp / ".methodology-backup").rglob("b.txt")))

    def test_a_second_run_does_not_overwrite_the_first_backup(self):
        f = self.write("a.txt", "one\n")
        self.go({"one": "two"}, f)
        self.go({"two": "three"}, f)
        names = sorted(p.name for p in (self.tmp / ".methodology-backup").iterdir())
        self.assertEqual(names, ["a.txt", "a.txt.1"])
        self.assertEqual((self.tmp / ".methodology-backup" / "a.txt").read_bytes(), b"one\n")

    def test_unchanged_files_are_not_rewritten_or_backed_up(self):
        f = self.write("a.txt", "nothing here\n")
        before = os.stat(str(f)).st_mtime_ns
        self.go({"zzz": "y"}, f)
        self.assertEqual(os.stat(str(f)).st_mtime_ns, before)
        self.assertFalse((self.tmp / ".methodology-backup").exists())

    def test_binary_file_is_skipped_untouched_and_reported(self):
        f = self.write("a.bin", b"\x00\x01.msg\x00")
        res = self.go({".msg": ".m"}, f)
        self.assertEqual(f.read_bytes(), b"\x00\x01.msg\x00")
        self.assertEqual(res.code, 3)
        self.assertIn("skipped binary", res.out)

    def test_text_the_encoding_cannot_hold_leaves_the_file_untouched(self):
        original = "caf\u00e9 .msg\n".encode("latin-1")
        f = self.write("a.html", original)
        res = self.go({".msg": "\u0416"}, f)
        self.assertEqual(f.read_bytes(), original)
        self.assertEqual(res.code, 3)

    def test_utf8_bom_is_preserved(self):
        f = self.write("a.css", b"\xef\xbb\xbf.msg {}\n")
        self.go({".msg": ".m"}, f)
        self.assertEqual(f.read_bytes(), b"\xef\xbb\xbf.m {}\n")

    def test_utf16_with_bom_round_trips(self):
        f = self.write("a.txt", b"\xff\xfe" + ".msg\n".encode("utf-16-le"))
        self.go({".msg": ".m"}, f)
        self.assertEqual(f.read_bytes(), b"\xff\xfe" + ".m\n".encode("utf-16-le"))

    def test_missing_file_is_reported_with_exit_3(self):
        res = self.go({"a": "b"}, self.tmp / "nope.txt")
        self.assertEqual(res.code, 3)
        self.assertIn("could not read", res.out)

    def test_json_summary(self):
        f = self.write("a.txt", ".msg\n")
        res = self.go({".msg": ".m"}, f, flags=("--json",))
        data = json.loads(res.out)
        self.assertEqual(data["files"][0]["status"], "changed")
        self.assertEqual(data["files"][0]["total"], 1)
        self.assertEqual(data["never_matched"], [])

    @unittest.skipIf(os.name == "nt", "POSIX permission bits")
    def test_file_mode_is_preserved(self):
        f = self.write("run.sh", "echo .msg\n")
        os.chmod(str(f), 0o755)
        self.go({".msg": ".m"}, f)
        self.assertEqual(stat.S_IMODE(os.stat(str(f)).st_mode), 0o755)

    def test_replacements_file_may_have_a_bom_and_may_be_a_pair_list(self):
        f = self.write("a.txt", "one two\n")
        r = self.write("pairs.json", b"\xef\xbb\xbf" + json.dumps([["one", "1"], ["two", "2"]]).encode())
        res = run("safe_replace.py", r, f, cwd=self.tmp)
        self.assertEqual(res.code, 0, res.out + res.err)
        self.assertEqual(f.read_text(), "1 2\n")


if __name__ == "__main__":
    unittest.main()
