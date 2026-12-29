# Tests That Name Requirements in AGET: checking what a test protects

By AGET Framework · December 22, 2026 · updated December 29, 2026

You can trace a requirement to the tests that name it. You can then check that such a [verification test](https://w3id.org/aget/vocab#Verification_Test) detects a violation: break one thing the requirement asks and watch the test fail. This gives operators and maintainers of AI coding agents a concrete way to inspect that link. Two ratios could be measured: what share of requirements have a test naming them, and what share of tests name a requirement. AGET has no public tool yet that measures either. The example follows a public requirement through its test references and a deliberate break in a script.

## What you can do

Give each requirement an identifier in the [software specification](https://w3id.org/aget/vocab#Software_Specification), and have each test name the requirement it protects. Follow the link in both directions: search from the identifier to its tests, or read a test's identifier and return to the requirement.

The [AGET Testing Specification at v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_TESTING_SPEC.md) states:

- CAP-TEST-001-02: “Contract tests SHALL trace to CAP requirements”
- CAP-TEST-007-01: “The SYSTEM shall require all Contract_Tests to trace to at least one CAP requirement.”

The spec's own enforcement table lists `validate_contract_tests.py` for CAP-TEST-001-* as “Planned”. Its V-TEST-002, a verification check listed in the specification, describes checking contract-test docstrings for CAP requirement references. The implemented `pytest-cov` check measures lines of code run, not requirements named.

These two rules are about contract tests: tests that check a template follows a framework contract, such as `tests/test_wake_contract.py` in the worker template (that file does not itself name a `CAP-` identifier). The `CAP-...` identifiers are the requirement numbers used in the specifications.

The example below uses other tests. The security specification lists tests matching `tests/test_*_weak_hash_b324.py` as the automated check for CAP-SEC-009 (its V-SEC-009, a verification check listed in that specification). In the worker template the `fleet_scope` and `sync_checker` files matching that pattern name their requirement in their docstrings, the habit the testing specification asks of contract tests; the `friction_review` one is still marked `requirement-pending`. The testing specification does not require this of them, so the example shows the practice and does not show that AGET meets CAP-TEST-001-02.

## Try it

This example was tested at AGET release v3.40.2 (core `9f940004`, worker template `1394d886`; full commits are in the sources list).

You need a POSIX shell (macOS or Linux) with Git, curl, grep and cut, Python 3.10 or later (pytest 9.0.2 needs it; tested with 3.14.8), pytest 9.0.2 in a new virtual environment, and network access. These commands create the environment and a disposable copy of the public worker [agent template repository](https://w3id.org/aget/vocab#Agent_Template_Repository).

CAP-SEC-009-01 requires content-fingerprint calls to `hashlib.md5` or `hashlib.sha1` to carry `usedforsecurity=False`; CAP-SEC-009-02 requires the digest value to stay unchanged. The `grep` in the commands also finds tests for `scripts/sync_checker.py`, but the commands run only `tests/test_fleet_scope_weak_hash_b324.py`.

```bash
work=$(mktemp -d)
cd "${work:?}"
python3 -m venv "${work:?}/venv"
"${work:?}/venv/bin/python" -m pip install --quiet pytest==9.0.2
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git "${work:?}/worker"
cd "${work:?}/worker"
curl -fsSL https://raw.githubusercontent.com/aget-framework/aget/v3.40.2/specs/AGET_SECURITY_SPEC.md | grep -n "CAP-SEC-009-0[12] " | cut -c1-200
grep -n "CAP-SEC-009" tests/*.py
"${work:?}/venv/bin/python" -m pytest -q --tb=no -p no:cacheprovider \
  --basetemp="${work:?}/pytest-tmp" tests/test_fleet_scope_weak_hash_b324.py
python3 - "${work:?}/worker" <<'PY'
import sys
from pathlib import Path
p = Path(sys.argv[1]) / "scripts/fleet_scope.py"
s = p.read_text()
old = "hashlib.md5(p.read_bytes(), usedforsecurity=False)"
assert s.count(old) == 1
p.write_text(s.replace(old, "hashlib.md5(p.read_bytes())"))
PY
git --no-pager -C "${work:?}/worker" diff --stat
"${work:?}/venv/bin/python" -m pytest -q --tb=no -p no:cacheprovider \
  --basetemp="${work:?}/pytest-tmp" tests/test_fleet_scope_weak_hash_b324.py || echo "pytest exit $?"
```

### Observed output

The output is shortened to the lines that matter: pip, pytest and git print a few more lines, and the timings vary. Git prints a detached-HEAD notice and warnings such as `refs/tags/<tag> … is not a commit!` while cloning; they are harmless here.

```text
242:| CAP-SEC-009-01 | prohibited | A framework script SHALL NOT call `hashlib.md5` or `hashlib.sha1` for a content fingerprint without `usedforsecurity=False`. |
243:| CAP-SEC-009-02 | ubiquitous | The mark SHALL leave the digest value unchanged, so stored and compared fingerprints stay valid. |
tests/test_fleet_scope_weak_hash_b324.py:6:`usedforsecurity` needs Python 3.9 or later. Requirement: CAP-SEC-009 (AGET_SECURITY_SPEC, core).
tests/test_fleet_scope_weak_hash_b324.py:33:    """CAP-SEC-009-01 (V340-10, weak file hashes)"""
tests/test_fleet_scope_weak_hash_b324.py:39:    """CAP-SEC-009-01 (V340-10, weak file hashes)"""
tests/test_fleet_scope_weak_hash_b324.py:44:    """CAP-SEC-009-02 (V340-10, weak file hashes)"""
tests/test_sync_checker_weak_hash_b324.py:7:`usedforsecurity` needs Python 3.9 or later. Requirement: CAP-SEC-009 (AGET_SECURITY_SPEC, core).
tests/test_sync_checker_weak_hash_b324.py:34:    """CAP-SEC-009-01 (V340-10, weak file hashes)"""
tests/test_sync_checker_weak_hash_b324.py:40:    """CAP-SEC-009-01 (V340-10, weak file hashes)"""
tests/test_sync_checker_weak_hash_b324.py:45:    """CAP-SEC-009-02 (V340-10, weak file hashes)"""
3 passed in 0.01s
 scripts/fleet_scope.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
FAILED tests/test_fleet_scope_weak_hash_b324.py::test_template_fleet_scope_has_no_unmarked_weak_hash
1 failed, 2 passed in 0.02s
pytest exit 1
```

The commands fetch the requirement text, find tests naming CAP-SEC-009 and run the three tests in the selected file. They then remove `usedforsecurity=False` from the fingerprint call in `scripts/fleet_scope.py` and rerun those tests. The failure is evidence that `test_template_fleet_scope_has_no_unmarked_weak_hash`, which names CAP-SEC-009-01, detects this violation in that script. The other two tests still pass because they check whether the test file's own detector function flags an unmarked call and whether the fingerprint value stays unchanged. (`V340-10` in the docstrings is a label for the v3.40.0 work item the tests belong to.)

## What this shows and what it does not show

| Observation | Scope |
|---|---|
| Requirement text | CAP-SEC-009-01 and CAP-SEC-009-02 are written in the public v3.40.2 security specification. |
| Requirement references | The three tests in the selected file name CAP-SEC-009-01 or CAP-SEC-009-02 in their docstrings. |
| Initial run | All three tests in the selected file passed. |
| Deliberate break | Removing the mark made the script-checking test fail; the other two passed. |

**Not shown**

- That every requirement has a test naming it, or every test names a requirement. The example is limited to CAP-SEC-009, one script and three tests.
- That naming a requirement establishes complete coverage. The name supplies a link; the failing test checks only `scripts/fleet_scope.py`.
- Any requirement-coverage percentage for any AGET template. No check was run across all templates.
- Successful operation on a live [Aget agent](https://w3id.org/aget/vocab#Aget_Agent) or fleet. The example uses a disposable public worker-template copy.
- That every test is bound to a requirement. Some tests carry a `requirement-pending:` line instead, the template's marker for “no registered requirement binding yet”, for example the test functions in `tests/test_friction_capture_event_id.py` (its file header still mentions a `CAP-` identifier). Both states exist in the release, and some tests, such as `tests/test_wake_contract.py`, carry neither.

## Sources and further reading

- [AGET Testing Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_TESTING_SPEC.md) — traceability rules and enforcement status.
- [AGET Security Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SECURITY_SPEC.md) — the two content-fingerprint requirements.
- [Worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- Tests naming CAP-SEC-009: [`test_fleet_scope_weak_hash_b324.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/tests/test_fleet_scope_weak_hash_b324.py) (detector, script scan and unchanged-digest checks) and [`test_sync_checker_weak_hash_b324.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/tests/test_sync_checker_weak_hash_b324.py).
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md), core commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`.
- [Fleet upgrade verification companion guide](https://www.aget.dev/capabilities/fleet-upgrade-verification/) — related use of the same test file.

## Feedback and corrections

If you find an error or cannot reproduce the result, [open an issue](https://github.com/aget-framework/aget/issues) with the page URL, tag, Python version, test name and observed result.

## Additional acknowledgements

Drafted with OpenAI Codex for AGET Framework. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source and tests. Before first publication, an independent AI reviewer ran the example as written, and separate AI reviewers checked the text for accuracy, rights and readability. For the update of December 26, the AI agent that prepared it ran the example again, and separate AI reviewers read the changed sentences. The update also keeps the commands from writing into your own folder if no temporary folder can be made. The update of December 29 keeps the files of the test run in the temporary folder; for it, an AI agent ran the example again on December 26, on a local copy of the public release, and a separate AI reviewer read the changed sentences.