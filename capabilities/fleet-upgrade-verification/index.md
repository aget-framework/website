# Fleet Upgrade Verification in AGET: how to tell whether an upgrade worked

By AGET Framework · December 22, 2026 · updated December 29, 2026

“I installed an agent upgrade. Which checks tell me it worked?” In our own demonstration on a disposable copy of a worker template, two of six verification tests failed before we applied two updated release files. All six passed afterward. The two failures flag file-fingerprint calls that lack the release's explicit non-security mark; the fingerprint values do not change. This technical guide is for operators and maintainers of persistent AI coding agents. It explains how AGET packages release-specific changes, how to repeat the comparison, and what evidence a receiver must supply before an operator expands a rollout. The example runs on a throwaway copy; the release's own deployment specification lists as a known limitation that no real member was upgraded with this version of the migration kit before the release.

## What you can do with fleet upgrade verification

A persistent agent has more state than its framework version number. Its configuration, local instructions, knowledge, sessions and working artifacts can differ from those of other agents. During an upgrade, an operator may need to preserve those differences while replacing framework-managed artifacts and checking the resulting behavior. If several agents have been initialized at different times, the same release may meet different starting conditions.

The [Fleet Migration Kit](https://w3id.org/aget/vocab#Fleet_Migration_Kit) is AGET's supervisor-side mechanism for coordinating versioned changes to an [agent fleet](https://w3id.org/aget/vocab#Agent_Fleet). It connects a release's declared contents to relevant members, generates receiver-specific instructions for running the tests declared by the release, and carries the evidence necessary to decide whether an individual upgrade is accepted. The human can authorize an initial group, inspect the resulting evidence and decide whether to expand the rollout. In this guide a receiver is an agent being upgraded, a supervisor is the agent that coordinates the upgrade, and the principal is the human who authorizes it.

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

The demonstration below exercises the release-declaration and receiver validation path for two mandatory changes that v3.40.2 carries from v3.40.0. It starts at the public worker template v3.39.1, obtains the corresponding v3.40.2 tests and files, and operates on a separate disposable local checkout. It checks the identity of the input revisions, compares behavior before and after application, and verifies the declared payload hashes. It also exercises a malformed release declaration.

![Workflow from release specification to declared checks, failed baseline, two hash-verified payload applications, passing identical checks, plus malformed-declaration rejection](workflow.png)

*Figure 2. The demonstration selects two release rows and tests them against the previous template implementation. The same test files measure the behavior after applying the exact declared payloads.*

### Reproduce the example

This example was tested at AGET release v3.40.2, on a disposable copy of the worker template.

Use Git, Python 3.12 or later with normal assertions enabled, and network access. The commands call `python3`, so check `python3 --version` first and, if it is older, put a newer Python first on your `PATH`. The producer observation used Python 3.14.8, PyYAML 6.0.3 and pytest 9.0.2. Save the companion [demo.py](demo.py) in your current directory. You can use a new Python virtual environment to reproduce the tested dependencies.

```bash
work=$(mktemp -d)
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
```

Git prints a detached-HEAD notice and warnings such as `refs/tags/<tag> … is not a commit!` while cloning; they are harmless here. The helper checks that all three input checkouts have clean working trees and verifies these exact commit identifiers before continuing:

| Public source | Revision |
|---|---|
| AGET core v3.40.2 | `9f9400043656bdb69db707cba0bd1afbf0fb366a` |
| Worker v3.39.1 | `212090321c27044b8adebcc5eff9f1bee5174e29` |
| Worker v3.40.2 | `1394d88672d714a200d458c70957bc4407efaa7a` |

The helper creates a local clone of the old worker, removes that clone's origin, and keeps test outputs and declaration results in the new example directory (`$work/example`; run `echo "$work/example"` in the same shell to print it). Your initial tagged checkouts remain intact. The code uses the released migration-kit declaration readers and released tests. It applies the two selected files in the disposable receiver directly for clarity.

### Identify what the release requires

Read the public [`DEPLOYMENT_SPEC_v3.40.2.yaml`](https://github.com/aget-framework/aget/blob/v3.40.2/DEPLOYMENT_SPEC_v3.40.2.yaml). Two of its mandatory changes are `M-3.40-1`, concerning `scripts/fleet_scope.py`, and `M-3.40-2`, concerning `scripts/sync_checker.py`. The rows identify the worker as applicable and associate the changes with release-specific tests. Both changes mark existing non-security file fingerprints with the explicit non-security intent required by the release. The corresponding tests also check that fingerprint results and file-divergence reporting retain their previous behavior.

The helper invokes `release_checks_declared.py` with those two validations. It does not run the launch-packet generator (`prepare_launch.py`); it runs the declaration readers and then the tests directly. It checks that the selected tests match the tests declared by the release rows. These are the two public worker test files:

- `tests/test_fleet_scope_weak_hash_b324.py`
- `tests/test_sync_checker_weak_hash_b324.py`

It also calls the member scan declaration reader on the v3.39.1 fixture. The output reports `scan declared`, with a Bandit invocation in the old worker's CI. The observation is recorded in `declared-scan.json`. The helper does not execute that scan; the result is the observed declaration.

### Establish the previous behavior

Copy the v3.40.2 files containing the two tests into the disposable old receiver, leaving the earlier implementations under test. Run the two test files together. This exposes the change-sensitive baseline: two tests fail and four pass. The passing cases provide additional context about behavior already supported by the original implementation.

The failures are evidence produced by the actual released tests on the old template implementation. They establish a before state for this example. An unexpected failure caused by an unavailable dependency would require a different diagnosis. The helper checks both failing test identities and their assertion details: `test_template_fleet_scope_has_no_unmarked_weak_hash` reports one unmarked call (line 92 of the previous implementation), and `test_sync_checker_has_no_unmarked_weak_hash` reports two (lines 46 and 48). It expects both detector and unchanged-behavior checks to pass, for four passing cases in the baseline. It saves the complete commands, outputs and the JUnit test report. If an unexpected dependency, failure or skip appears, it stops.

### Apply the selected artifacts and repeat the observation

Next copy only `scripts/fleet_scope.py` and `scripts/sync_checker.py` from the v3.40.2 worker source. The helper compares the SHA-256 digest of each source file with the corresponding payload declaration before copying it and verifies the received bytes afterward.

Run the exact same two test files in the disposable receiver. This time all six tests pass. The observed transition is attributable to a precisely scoped source substitution, with the release-declared tests held constant. An operator examining the record can see where the files came from, how the payload was identified, and which behaviors were exercised.

Finally pass an invalid YAML release declaration to the declaration reader. It exits with status 2 and rejects the malformed input. A consumer has a machine-observable failure signal instead of an apparently valid list of changes. The same review can therefore inspect both the positive path and a rejection path. The rejection here is the declaration reader refusing malformed input; it is not a receiver's exercised rejection path.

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

Our run completed successfully on December 26, 2026. The helper retains the command results, declaration JSON and before/after JUnit reports in the example directory. The positive and negative results supply evidence for the named path at the named release.

## What the v3.40.2 demonstration established

| Observation | Scope |
|---|---|
| Release-specific declaration | The helper selected two v3.40.2 mandatory-change rows and confirmed, from the released reader's output, that their declared test files match that selection. |
| Payload fidelity | Both selected receiver file hashes matched their release declarations after application. |
| Test result transition | The same six tests moved from two failures and four successes to six successes. |
| Invalid declaration | A malformed declaration was rejected with status 2. |
| Scan information | The old worker's CI scan declaration was identified. |

The execution illustrates a bounded release-declared change path in our own run on a disposable copy of the worker template. The complete migration procedure has additional mandatory rows and receiver obligations. The full receiver test suite, actual security scanner outcome, local instruction reconciliation, a live authorized launch packet and receiver-authored acknowledgment remain separate evidence requirements. Therefore the measured result concerns these two implementation changes and their six verification cases. It supplies no live fleet acceptance or adoption statistic, and it does not show that release v3.40.2 has been used successfully on a live agent or fleet. The release's own deployment specification lists as a known limitation that no real member was upgraded with this version of the migration kit before the release.

This evidence can be valuable when preparing a pilot. The operator learns that a targeted change can be tested before and after substitution and obtains an exact release declaration to compare against its own receiver. An independent receiver can reproduce the bounded example before moving to its full applicable upgrade procedure.

## Apply the capability to your agents

Begin by identifying each intended member, its current framework version, template archetype and relevant local adaptations. Inspect the version-pinned deployment specification for the supported source version and applicable changes. Select a small authorized pilot with an available receiver and a way to restore its prior state. Establish the success tests, required evidence and how to respond to an inconclusive result before modifying the operational checkout.

Prepare the receiver-specific migration materials from the released sources. Review the proposed substitutions against local artifacts. A receiver that undertakes the upgrade can retain its precise starting point, record the applied changes, run its required checks and record the resulting revision and acceptance decision. Where evidence is unavailable, record the affected requirement and use it in the decision about proceeding. The operator can then compare observations across members using the same acceptance criteria.

After the initial group is assessed, the principal can expand the upgrade scope with the knowledge of which checks passed, what needs follow-up and which local conditions require adaptation. Continued validation on actual members establishes whether the release's improvement is operating where it is needed. Over repeated releases, artifacts from this process can preserve a record of the distribution of observed versions and tested behaviors.

## Sources and further reading

- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).
- [v3.40.2 Deployment Specification](https://github.com/aget-framework/aget/blob/v3.40.2/DEPLOYMENT_SPEC_v3.40.2.yaml) — applicable changes and receiver acceptance contract.
- [Migration Kit scripts](https://github.com/aget-framework/aget/tree/v3.40.2/scripts/migration_kit) — released declaration readers and packet tooling.
- [Worker template v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2) — source files and release tests.
- [AGET public vocabulary](https://w3id.org/aget/vocab) — stable terminology and relationships.

## Feedback and corrections

If you encounter an inconsistency, [open an AGET issue](https://github.com/aget-framework/aget/issues) with the guide URL, framework and template tag, Python version, the relevant test name and the observed result. Share a minimal disposable example without private agent data.

## Additional acknowledgements

Drafted with OpenAI Codex for AGET Framework. The figures depict the released migration architecture and the measured two-change demonstration. AGET Framework owns the guide and its correction process. The example uses the publicly released Apache-2.0 source and tests; see the linked release repositories for their license and notices. Before publication, an independent AI reviewer ran the example as written, and separate AI reviewers checked the text for accuracy, rights and readability. The update of December 29 moves the example from v3.40.0 to v3.40.2; for it, an AI agent ran the example again on December 26, on a local copy of the public release, and a separate AI reviewer read the changed sentences. In that run pytest and PyYAML were already installed, so their download was not tried again.
