# Tests for the methodology scripts

Standard library only.  From the skill root:

    python3 -m unittest discover -s tests

Optional environment variables:

* `AMTK_SCRIPTS_DIR` - run the same suite against another copy of `scripts/`.  Pointing
  it at the frozen v1 scripts shows the S1-S4 regressions failing there:
  `AMTK_SCRIPTS_DIR=/path/to/v1/scripts python3 -m unittest discover -s tests -p "test_s_regressions.py"`
* `AMTK_EXTRA_MAPS` - path-separator-separated task maps that must keep validating
  (use it for real maps from earlier work).

`test_s_regressions.py` holds the four defects found in v1 (S1 single-pass replace,
S2 file fidelity, S3 comment masking, S4 validator).  The other modules cover the
v2 behaviour of each script; `test_gates.py` checks Python 3.8 grammar, standard-library-only
imports, no network modules, exit-code documentation, ASCII-console safety and that the
JSON schema agrees with the validator.
