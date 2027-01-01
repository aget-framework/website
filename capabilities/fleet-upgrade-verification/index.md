# Fleet Upgrade Verification in AGET: how to tell whether an upgrade worked

By AGET Framework · First pub. 2026-Dec-22 · Updated 2027-Jan-01

Two tests failed before the update. All six passed afterward. How many members of the fleet did that verify? **None.** The tests ran on a disposable copy.

For each agent receiving an upgrade, look for two records. AGET’s release declaration lists the changes and the checks they require. The receiving agent’s own record should identify its revision and show how those checks turned out on its copy. If evidence is missing or a required check fails, pause expansion.

**What was tested.** The example applies two AGET v3.40.2 changes to a disposable v3.39.1 worker. No fleet migration took place.

## Switching AI tools

Can you run the same upgrade with a different assistant? The example below runs local tests in a shell. The kit’s authors rehearsed the [batch procedure](https://github.com/aget-framework/aget/blob/v3.40.2/sops/SOP_fleet_migration.md?plain=1#L555-L558) only with Claude Code for both the supervisor and the receiving agent. The released tools include later fixes. Its authorization check, launcher and receiver watcher depend on Claude Code transcripts and settings.

If the supervisor or the receiving agent changes tools, pause the rollout. Verify how that setup records approval, starts the receiver and reports its result. Passing the shell tests cannot answer those questions.

## What you can do with fleet upgrade verification

In the example, two failures exposed file-fingerprint calls missing an explicit non-security mark. The sample fleet-scope fingerprint and sync-checker divergence report passed both times. Their passing results alone would have missed the difference. The release’s deployment specification reports no real fleet member upgraded with this kit before release.

A persistent agent has more state than its framework version number. Its configuration, local instructions, knowledge, sessions and working artifacts can differ from those of other agents. During an upgrade, an operator may need to preserve those differences while replacing framework-managed artifacts and checking the resulting behavior. If several agents have been initialized at different times, the same release may meet different starting conditions.

The [Fleet Migration Kit](https://w3id.org/aget/vocab#Fleet_Migration_Kit) helps a supervisor coordinate versioned changes to an [agent fleet](https://w3id.org/aget/vocab#Agent_Fleet). A supervisor is the coordinating agent. The receiver is the agent being upgraded. The principal is the human who authorizes the pilot and decides whether to expand it. The kit connects declared changes to members and prepares receiver-specific instructions. The receiver supplies its own evidence.

This supports four distinguishable observations. A release can be available from the framework producer. Its files can be installed into a member checkout. A receiver can attest that its applicable installation and validation requirements were accepted. Behavior can be verified through release-specific tests and the required receiver evidence. This fourth status, behavior verified, also requires a passing rejection path (a check that the receiver refuses what it should refuse) and no defect that blocks delivery. It is possible to have one of these observations before the others. The public v3.40.2 deployment specification gives the receiver acceptance contract and the applicable pass conditions.

A version label helps identify the intended edition. A file hash establishes whether a particular payload matches its declared contents. The receiver's test results establish whether the tested behavior holds in that receiver's environment. The architecture preserves those distinct facts so the operator can make a decision with a traceable basis.

## Architecture: producer, migration kit and receiver

![Authorized release sources flow into the supervisor migration kit and receiver launch packet; receiver-owned verification returns outcome evidence to the supervisor and human](architecture.png)

*Figure 1. The upgrade procedure binds producer release declarations and tagged payloads to a receiver-specific packet. Application and acceptance occur at the receiver, and the observed outcome informs the next rollout decision.*

### The release declares the intended changes

An AGET release includes a deployment specification identifying the release and supported source versions, mandatory changes and relevant validations. For v3.40.2 the specification lists v3.39.1, v3.40.0 and v3.40.1 as supported source versions. Within each mandatory change, the release can identify affected template archetypes (kinds of agent, such as the worker), payload paths and digests, and tests that exercise the change. The deployment specification is a versioned [software specification](https://w3id.org/aget/vocab#Software_Specification) that a recipient can inspect.

Public [agent template repositories](https://w3id.org/aget/vocab#Agent_Template_Repository) provide the corresponding released framework-managed artifacts and tests. The template tag identifies which revision to read. A payload digest allows a verification procedure to compare an individual file against the release declaration, independent of a local version marker. A human can inspect the declaration for the exact changes before authorizing application.

The architecture distinguishes shared framework artifacts from instance-owned state. Updating a shared script can be appropriate across a set of archetypes. A local operational instruction or an agent's persisted knowledge may need preservation and reconciliation. A compatible starting version and the applicable template identify the relevant transformation. A correct local merge may differ in its byte digest from a tagged payload. In that case, the release-declared tests against the merged copy and review of the merged lines are needed. A migration across unsupported versions requires a separately established procedure.

### The supervisor prepares receiver-specific instructions

The migration kit consumes the release specification and the declared member inventory. A launch packet for a recipient identifies the release, source versions, relevant template and scope, the apply or hold decisions, and validation commands. AGET's migration procedure allows the operator to coordinate a batch under a common release while tracking each member at its own revision and acceptance status.

Two kit instruments, new in v3.40.0 and unchanged in v3.40.2, make the evidence contract more explicit. `release_checks_declared.py` reads the release declaration and identifies release-specific tests and other declared validation information. It preserves that declaration in structured output, allowing a runner to distinguish declared tests that were explicitly selected from those that were not. `member_scan_declared.py` inspects the recipient's applicable CI configuration and reports the scan declaration as observed or its availability status.

The second instrument is particularly instructive. A scan declaration may identify a scanner, arguments and failure policy. Its presence establishes what the CI configuration declares. Actual scan outcome needs a separate execution result. The adoption record can carry both observations so the operator knows whether a quality or security check has been defined, executed and assessed.

### The receiver applies and verifies under its own authority

The receiving [Aget agent](https://w3id.org/aget/vocab#Aget_Agent) is responsible for evaluating its local state and the proposed changes. It can examine conflicts, preserve local instance artifacts, apply authorized framework files and update the appropriate version state. Given the applicable validation requirements, it runs release-specific tests and the broader receiver verification required by the procedure.

A [verification test](https://w3id.org/aget/vocab#Verification_Test) can distinguish a behavior that existed before application from one acquired after it. For example, a new regression test against the original implementation may fail. Repeating that same test after applying the released implementation can supply evidence that the specific gap was corrected. The file digest establishes which payload was applied, while the test establishes the observable property.

The receiver writes its own [receiver receipt](https://w3id.org/aget/vocab#Receiver_Receipt): at its own source revision, tied to the release's tagged revisions, with the installation and verification evidence and exactly one final outcome: ACCEPTED; BEHAVIOUR_VERIFIED, the stronger result that also needs the rejection path and no blocking defect; REJECTED; or CANNOT-RUN. The v3.40.2 deployment contract requires a returned receiver acknowledgment together with verification at the receiver's source revision. Required release-specific checks that fail or cannot run prevent the corresponding accepted or behavior-verified result. That pattern supports an operator's decision to hold an affected member or seek missing evidence.

### The supervisor reconciles the observed fleet state

The operator can aggregate the current status of members only by reconciling the declared population and the evidence available for each recipient. A list of relayed successes needs an identifiable denominator, time and acceptance predicate. [Denominator disclosure](https://w3id.org/aget/vocab#Denominator_Disclosure) allows the reader to understand how much of the intended group those successes represent.

A member whose validation is pending or unavailable still needs evidence. If an applicable blocking check fails or cannot run, hold the pilot and halt expansion. The person responsible for the receiving agent can resolve the failure and the authorizing human can decide whether to resume with verified evidence. The next batch depends on what happened in the authorized pilot. This arrangement provides an opportunity to investigate a failure and improve deployment instructions before repeating the work elsewhere. It also gives the maintainer an evidence-based route for correcting a release artifact if a receiver exposes a new incompatibility.

## End-to-end demonstration: applying two released changes

This example covers two mandatory changes that v3.40.2 carries from v3.40.0. It compares the same tests on a disposable v3.39.1 worker before and after two substitutions. It checks revision identity and payload hashes and includes a malformed release declaration. The comparison uses local programs directly. Moving the files to another coding tool leaves its permissions, approval behavior and ability to run these checks untested.

![Workflow from release specification to declared checks, failed baseline, two hash-verified payload applications, passing identical checks, plus malformed-declaration rejection](workflow.png)

*Figure 2. The demonstration selects two release rows and tests them against the previous template implementation. The same test files measure the behavior after applying the exact declared payloads.*

### Reproduce the example

**Checked with public downloads.** Compare the same six cases before and after replacing two files on a disposable worker. [See the internal check](#internal-check).

The exercise requires a fresh disposable environment with its own home, temporary storage and Git configuration, no mounted projects, shared caches, credentials or custom hooks. Use only approved public downloads. If you cannot verify those conditions, stop. After a failure, abandon the environment and start fresh. After inspecting the results, discard it. This keeps downloads, temporary files and caches separate from your work.

The release kit requires Python 3.12 or later. The recorded example used Python 3.14.8 with assertions enabled, PyYAML 6.0.3 and pytest 9.0.2. The December 26 replay used local release copies and already installed packages. The December 30 check used fresh downloads from GitHub and the Python package index. The script needs Git and that Python version as `python3`. It creates a virtual environment, three checkouts and a fourth working copy with test reports.

Save the linked [demo.py](demo.py) in an empty directory inside that environment. Stop if the name is already taken. The Bash script below checks that file before running it. It is intended to run as one saved script from that directory. A failed check ends the script.

If `example.sh` already exists, stop and choose a fresh workspace. Save the complete block as `example.sh` in the disposable workspace beside `demo.py`. Run it with `bash example.sh`.

Allow extra disk space for downloads and temporary files. The December 30 Bash run with Python 3.14.8 used about 61 MB in its exercise directory at completion. Peak usage can be higher.

```bash
set -eu
work=$(mktemp -d)
test -n "$work" && test -d "$work" || exit 1
printf 'Exercise directory: %s\n' "$work"
python3 -B - <<'PY'
import hashlib
from pathlib import Path
if not __debug__:
    raise SystemExit("Enable Python assertions")
if hashlib.sha256(Path("demo.py").read_bytes()).hexdigest() != "0a7014039244dfb02f65a5a2bc64bb3a2745352b17904d75e22468d9fd92a557":
    raise SystemExit("Unexpected demo.py")
PY
python3 -m venv "${work:?}/venv"
"${work:?}/venv/bin/python" -m pip install PyYAML==6.0.3 pytest==9.0.2
git clone --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "${work:?}/aget"
git clone --depth 1 --branch v3.39.1 \
  https://github.com/aget-framework/template-worker-aget.git "${work:?}/old-worker"
git clone --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git "${work:?}/new-worker"
"${work:?}/venv/bin/python" -B demo.py "${work:?}/aget" "${work:?}/old-worker" \
  "${work:?}/new-worker" "${work:?}/example"
test -s "$work/example/commands.json"
```

Check the script exit status and inspect `example/commands.json` in the printed folder. A PASS line alone is insufficient because the helper writes its final log after printing it.

A detached HEAD is normal for a tag checkout, and so is a tag warning ending in “is not a commit!”. Stop on any clone error, unexpected tag or revision mismatch. The helper checks the commits and Git status of all three inputs before creating the receiver.

| Public source | Revision |
|---|---|
| AGET core v3.40.2 | `9f9400043656bdb69db707cba0bd1afbf0fb366a` |
| Worker v3.39.1 | `212090321c27044b8adebcc5eff9f1bee5174e29` |
| Worker v3.40.2 | `1394d88672d714a200d458c70957bc4407efaa7a` |

The helper creates a local clone of the old worker, removes that clone’s origin and keeps test outputs and declaration results under `example/` in the printed directory. It applies the two selected files directly to that disposable receiver. The next sections explain the helper’s actions.

### Identify what the release requires

Read the public [`DEPLOYMENT_SPEC_v3.40.2.yaml`](https://github.com/aget-framework/aget/blob/v3.40.2/DEPLOYMENT_SPEC_v3.40.2.yaml). Two of its mandatory changes are `M-3.40-1`, concerning `scripts/fleet_scope.py`, and `M-3.40-2`, concerning `scripts/sync_checker.py`. The rows identify the worker as applicable and associate the changes with release-specific tests. Both changes mark existing non-security file fingerprints with the explicit non-security intent required by the release. The corresponding tests also check that fingerprint results and file-divergence reporting retain their previous behavior.

The helper invokes `release_checks_declared.py` with those two validations. It does not run the launch-packet generator (`prepare_launch.py`); it runs the declaration readers and then the tests directly. It checks that the selected tests match the tests declared by the release rows. These are the two public worker test files:

- `tests/test_fleet_scope_weak_hash_b324.py`
- `tests/test_sync_checker_weak_hash_b324.py`

It also calls the member scan declaration reader on the v3.39.1 fixture. The output reports `scan declared`, with a Bandit invocation in the old worker's CI. The observation is recorded in `declared-scan.json`. The helper does not execute that scan; the result is the observed declaration.

### Establish the previous behavior

The helper copies the v3.40.2 test files into the old receiver, leaving its implementations in place. In the recorded run, two tests failed and four passed.

The failures are evidence produced by the actual released tests on the old template implementation. They establish a before state for this example. An unexpected failure caused by an unavailable dependency would require a different diagnosis. The helper checks both failing test identities and their assertion details: `test_template_fleet_scope_has_no_unmarked_weak_hash` reports one unmarked call (line 92 of the previous implementation), and `test_sync_checker_has_no_unmarked_weak_hash` reports two (lines 46 and 48). It expects both detector and unchanged-behavior checks to pass, for four passing cases in the baseline. It saves the complete commands, outputs and the JUnit test report. If an unexpected dependency, failure or skip appears, it stops.

### Apply the selected artifacts and repeat the observation

The helper copies only `scripts/fleet_scope.py` and `scripts/sync_checker.py` from the v3.40.2 worker. It checks each source file’s SHA-256 digest against the declaration before copying it and verifies the received bytes afterward.

The helper runs the same two test files again. Compare the class and case names in `before.xml` and `after.xml` with the two test files. All six matched in the recorded comparison and all six passed after the substitutions. The helper checks counts and expected failures. You still need to check every passing case name. See [Tests That Name Requirements](../tests-name-requirements/index.md) to identify which fingerprint test catches a one-line change.

Finally the declaration reader rejected malformed YAML with exit status 2. That checks the reader’s handling of bad input. Receiver rejection still needs its own test.

### Observed output

```text
Declared release rows: M-3.40-1, M-3.40-2
Receiver CI observation: scan declared
Before applying two release files: 2 failed, 4 passed
Expected failing cases and reasons verified: 2 of 2
After applying two release files: 6 passed
Malformed release declaration: rejected (exit 2)
PASS: both declared payload hashes matched; behavior tests passed on the disposable receiver.
```

The December 26, 2026 run completed successfully. The excerpt above shows the helper’s summary. Package installation messages are omitted. The command log and the before and after JUnit reports are the places to check individual exits and cases. See the [internal check](#internal-check) for the revised setup.

## What the v3.40.2 demonstration established

| Observation | Scope |
|---|---|
| Release-specific declaration | The helper selected two v3.40.2 mandatory-change rows and confirmed, from the released reader's output, that their declared test files match that selection. |
| Payload fidelity | Both selected receiver file hashes matched their release declarations after application. |
| Test result transition | The same six tests moved from two failures and four successes to six successes. |
| Invalid declaration | A malformed declaration was rejected with status 2. |
| Scan information | The old worker's CI scan declaration was identified. |

The execution illustrates a bounded release-declared change path in our own run on a disposable copy of the worker template. The complete migration procedure has additional mandatory rows and receiver obligations. A full migration also has receiver tests, local instruction checks, an authorized launch packet and a receiver-authored acknowledgement. The [migration instructions](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/migration_kit/prepare_launch.py#L838-L852) ask the receiver to record the declared scan and the fact that it was not run. A scan result would require separate CI evidence. Therefore the measured result concerns these two implementation changes and their six verification cases. It supplies no live fleet acceptance or adoption statistic, and it does not show that release v3.40.2 has been used successfully on a live agent or fleet. The release's own deployment specification lists as a known limitation that no real member was upgraded with this version of the migration kit before the release.

The useful comparison for a pilot is between the release declaration and a receiver’s own record. A report from the demonstration cannot fill a gap in that record.

## Apply the capability to your agents

For a rollout decision, review existing records only. Identify each intended member, its framework version, template, local adaptations and applicable release requirements. For each member, look for the receiver’s own acknowledgment, revision, tests, any required rejection result and unresolved defects. Mark missing checks as unknown and hold expansion.

A live migration needs a separate procedure owned by the receiving manager and authorized by the principal. That procedure must protect local work, define recovery and cover each applicable release requirement. Before sharing any evidence, confirm who may receive it and disclose only authorized details. Keep private files and logs with their owner.

The principal can consider expanding a pilot once the required evidence is complete and any blocking defects are resolved. Inventory changes and missing members affect the denominator for every rollout claim.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer.

The operator installed pytest 9.0.2 and PyYAML 6.0.3 in a new environment. The before and after reports contained the same six test cases. Two failed before the change. All six passed afterward. The sample fingerprint and the divergence-report tests passed both times. Both payload hashes matched the declaration. The declaration reader rejected malformed input with exit status 2. This exercise covered one disposable receiver.

## Sources and further reading

**Can the next receiver proceed?**

Match the release requirements to that receiver’s revision and test results. Pause if a required result is missing or a check fails.

- [v3.40.2 Deployment Specification](https://github.com/aget-framework/aget/blob/v3.40.2/DEPLOYMENT_SPEC_v3.40.2.yaml) — applicable changes and receiver acceptance contract.
- [Migration Kit scripts](https://github.com/aget-framework/aget/tree/v3.40.2/scripts/migration_kit) — released declaration readers and packet tooling.
- [Worker template v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2) — source files and release tests.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).
- [AGET public vocabulary](https://w3id.org/aget/vocab) — stable terminology and relationships.

**For comparison.** [Google’s canary rollout](https://sre.google/workbook/canarying-releases/#requirements-of-a-canary-process) compares a pilot with a control. This exercise used one disposable worker and no control group.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

AGET Framework handles corrections through [AGET issues](https://github.com/aget-framework/aget/issues). Issues are public. Share only approved, synthetic examples with the guide URL, public tags, Python version, test name and outcome. If permission is uncertain, keep the report private.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

**Earlier checks.** The figures illustrate the migration architecture and two changes. See the linked releases for Apache-2.0 source, tests and notices. Separate AI reviewers ran the first example and checked its text. The December 29 revision drew on a December 26 local run with pytest and PyYAML already installed and a separate reading of the changes.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes. Noted that Git’s tag warning is harmless here.
- **2026-Dec-30** · Added an isolated download and verification procedure and separated a disposable comparison from a rollout decision.
- **2026-Dec-29** · Moved the worked comparison from v3.40.0 to v3.40.2.
