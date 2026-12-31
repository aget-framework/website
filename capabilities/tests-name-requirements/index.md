# Tests That Name Requirements in AGET: checking what a test protects

By AGET Framework · December 22, 2026 · updated December 30, 2026

A requirement number helps you find a test. Does the test catch the mistake you care about? If you maintain an AI coding project, follow one public requirement to three tests in a disposable copy of AGET's worker template. In the recorded run, all three passed at first. Only one [verification test](https://w3id.org/aget/vocab#Verification_Test) failed after a single edit. The exercise shows how to read that result. It measures neither the share of requirements named by tests nor the share of tests naming a requirement.

## What you can do

Start with a requirement identifier in the [software specification](https://w3id.org/aget/vocab#Software_Specification). Find it in the tests, then read the assertion in each matching test. A file header can mention a requirement even when the individual tests do not.

The [AGET Testing Specification at v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_TESTING_SPEC.md) states:

- CAP-TEST-001-02: “Contract tests SHALL trace to CAP requirements”
- CAP-TEST-007-01: “The SYSTEM shall require all Contract_Tests to trace to at least one CAP requirement.”

The spec's own enforcement table lists `validate_contract_tests.py` for CAP-TEST-001-* as “Planned”. Its V-TEST-002, a verification check listed in the specification, describes checking contract-test docstrings for CAP requirement references. The implemented `pytest-cov` check measures lines of code run, not requirements named.

These two rules are about contract tests: tests that check a template follows a framework contract, such as `tests/test_wake_contract.py` in the worker template (that file does not itself name a `CAP-` identifier). The `CAP-...` identifiers are the requirement numbers used in the specifications.

The example below uses other tests. The security specification lists tests matching `tests/test_*_weak_hash_b324.py` as the automated check for CAP-SEC-009 (its V-SEC-009, a verification check listed in that specification). In the worker template the `fleet_scope` and `sync_checker` files matching that pattern name their requirement in their docstrings, the habit the testing specification asks of contract tests; the `friction_review` one is still marked `requirement-pending`. The testing specification does not require this of them, so the example shows the practice and does not show that AGET meets CAP-TEST-001-02.

## Try it

**Start by reading the recorded output below.** Find the two tests that name `CAP-SEC-009-01` in the [worker test definitions](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/tests/test_fleet_scope_weak_hash_b324.py#L32-L45). Predict which one checks the actual script. You can do this without installing anything or changing a file.

**Checked with public downloads.** Identify the one test that should fail after the edit. A different failure does not count. [See the independent verification](#independent-verification).

The earlier example used AGET v3.40.2 (core `9f940004`, worker `1394d886`), Python 3.14.8 and pytest 9.0.2. The December 26 replay used a local release, an existing pytest installation and a local specification.

This replay needs a clean, disposable environment with no personal files, credentials or shared folders. It uses Bash, Git, curl, standard text tools and Python 3.10 or later with venv. It contacts GitHub and the Python package index, installs pytest and dependencies, runs downloaded code and changes one file in the public worker [agent template repository](https://w3id.org/aget/vocab#Agent_Template_Repository) copy. Use only an environment where those requests are allowed. The exercise cannot undo external requests. If a prerequisite fails or any result differs, stop. Discard that environment and start fresh. Never substitute an existing project.

CAP-SEC-009-01 requires content-fingerprint calls to `hashlib.md5` or `hashlib.sha1` to carry `usedforsecurity=False`; CAP-SEC-009-02 requires the digest value to stay unchanged. The `grep` in the commands also finds tests for `scripts/sync_checker.py`, but the commands run only `tests/test_fleet_scope_weak_hash_b324.py`.

The Bash block runs as one unit. It stops before the edit unless the release, both clauses and a clean three-test baseline are present.

If `example.sh` already exists, stop and choose a fresh workspace. Save the complete block as `example.sh` in the disposable workspace. Run it with `bash example.sh`.

Allow extra disk space for downloads and temporary files. The December 30 Bash run with Python 3.14.8 used about 34 MB in its exercise directory at completion. Peak usage can be higher.

```bash
(
set -eu
work=$(mktemp -d)
cd "${work:?}"
export TMPDIR="$work"
python3 -m venv "$work/venv"
py="$work/venv/bin/python"
"$py" -m pip --isolated install --no-cache-dir --quiet pytest==9.0.2
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git "$work/worker"
cd "$work/worker"
test "$(git rev-parse HEAD)" = 1394d88672d714a200d458c70957bc4407efaa7a
curl -fsSL https://raw.githubusercontent.com/aget-framework/aget/9f9400043656bdb69db707cba0bd1afbf0fb366a/specs/AGET_SECURITY_SPEC.md \
  -o "$work/spec.md"
grep -nF 'CAP-SEC-009-01 |' "$work/spec.md"
grep -nF 'CAP-SEC-009-02 |' "$work/spec.md"
grep -n "CAP-SEC-009" tests/*.py
suite=tests/test_fleet_scope_weak_hash_b324.py
run_tests() {
  "$py" -B -m pytest -q --color=no --tb=no -p no:cacheprovider \
    --basetemp="$work/pytest-tmp" "$suite"
}
run_tests > "$work/before"
cat "$work/before"
grep -Eq '^3 passed in ' "$work/before"
git diff --exit-code HEAD
"$py" -B - "$work/worker" <<'PY'
import sys
from pathlib import Path
p = Path(sys.argv[1]) / "scripts/fleet_scope.py"
if p.is_symlink() or p.resolve() != Path.cwd() / "scripts/fleet_scope.py":
    raise SystemExit("Unexpected target")
s = p.read_text()
old = "hashlib.md5(p.read_bytes(), usedforsecurity=False)"
if s.count(old) != 1:
    raise SystemExit("Expected exactly one marked call")
p.write_text(s.replace(old, "hashlib.md5(p.read_bytes())"))
PY
test "$(git diff --name-only HEAD)" = scripts/fleet_scope.py
git --no-pager diff --stat
rc=0
run_tests > "$work/after" || rc=$?
cat "$work/after"
echo "pytest exit $rc"
test "$rc" = 1
grep -Eq '^FAILED tests/test_fleet_scope_weak_hash_b324[.]py::test_template_fleet_scope_has_no_unmarked_weak_hash( - .*)?$' "$work/after"
grep -Eq '^1 failed, 2 passed in ' "$work/after"
echo "The script check detected the change."
)
```

### Observed output

This excerpt belongs to the earlier example. It omits some lines from pip, pytest and Git. Timings vary. The revised block prints an extra confirmation only if the failure matches the named test, the counts and pytest exit 1. A download error or a different failed test is an unsuccessful replay.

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

The decisive line is the failure of `test_template_fleet_scope_has_no_unmarked_weak_hash`. It reads the source of `scripts/fleet_scope.py` and checks for unmarked calls. Removing `usedforsecurity=False` from that one call triggered it. The first test still passed because it checks the detector on small examples. The third still passed because it checks the fingerprint value. `V340-10` in the docstrings names the v3.40.0 work item.

## What this shows and what it does not show

| Observation | Scope |
|---|---|
| Requirement text | CAP-SEC-009-01 and CAP-SEC-009-02 are written in the public v3.40.2 security specification. |
| Requirement references | The three tests in the selected file name CAP-SEC-009-01 or CAP-SEC-009-02 in their docstrings. |
| Initial run | All three tests in the selected file passed. |
| Deliberate break | Removing the mark made the script-checking test fail. The other two passed. |

**Not shown**

- That every requirement has a test naming it, or every test names a requirement. The example is limited to CAP-SEC-009, one script and three tests.
- That naming a requirement establishes complete coverage. The name supplies a link; the failing test checks only `scripts/fleet_scope.py`.
- Any requirement-coverage percentage for any AGET template. No check was run across all templates.
- Successful operation on a live [Aget agent](https://w3id.org/aget/vocab#Aget_Agent) or fleet. This was a terminal test in a disposable worker copy. It says nothing about whether a coding assistant follows the requirement.
- That every test is bound to a requirement. Some tests carry a `requirement-pending:` line instead, the template's marker for “no registered requirement binding yet”, for example the test functions in `tests/test_friction_capture_event_id.py` (its file header still mentions a `CAP-` identifier). Both states exist in the release, and some tests, such as `tests/test_wake_contract.py`, carry neither.

## Independent verification

AGET Framework arranged this internal check. On December 30, 2026, an independent AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer.

The operator installed pytest 9.0.2 in a new environment and downloaded the pinned specification. All three tests passed at the start. After the single edit, only `test_template_fleet_scope_has_no_unmarked_weak_hash` failed. The two other cases passed. The reviewer reversed the edit in memory and matched the original file. This evidence covers the selected suite.

## Sources and further reading

- [AGET Testing Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_TESTING_SPEC.md) — traceability rules and enforcement status.
- [AGET Security Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SECURITY_SPEC.md) — the two content-fingerprint requirements.
- [Worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- Tests naming CAP-SEC-009: [`test_fleet_scope_weak_hash_b324.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/tests/test_fleet_scope_weak_hash_b324.py) (detector, script scan and unchanged-digest checks) and [`test_sync_checker_weak_hash_b324.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/tests/test_sync_checker_weak_hash_b324.py).
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md), core commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`.
- [Fleet upgrade verification companion guide](https://www.aget.dev/capabilities/fleet-upgrade-verification/) — related use of the same test file.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

If you are authorized to share a public report, [open an issue](https://github.com/aget-framework/aget/issues) with the guide URL, tag, Python version, test name and a short description of the result. Leave out local paths, private code and logs. If unsure, keep the report private.

## Additional acknowledgements

AGET Framework owns this guide and corrections. The original guide was drafted with OpenAI Codex using public Apache-2.0 source and tests. Before first publication, an independent AI reviewer reportedly ran that version as written. Separate AI reviewers checked accuracy, rights and readability. For the December 26 update, the preparing AI agent repeated the example and reviewers read the changes concerning temporary folder creation. The December 29 update changed where test files were written. Its review included a local December 26 replay and a separate reading of the changes. Those checks concern earlier instructions.

This revision was prepared with OpenAI Codex.
