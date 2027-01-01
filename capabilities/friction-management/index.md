# Friction Management in AGET: finding and addressing recurring interruptions

By AGET Framework · First pub. 2026-Dec-22 · Updated 2027-Jan-01

A weekly report puts one interruption at the top of the list. Then you notice it could read the records of only one of your two agents. Would you still act on the ranking?

AGET’s friction report tells you whose records it could read. In this exercise the leading cause changes between two complete reviews. When one member’s records become unavailable, the report names that member and marks the comparison as provisional. You’ll see how to spot the gap before spending time on the wrong fix.

**What was tested.** The capture, review and reporting scripts use AGET v3.40.2 and two simulated members. The linked sample reports illustrate v3.40.0.

**Changing AI tools?** A quiet report can mean the new tool never captured the interruptions. The worker’s prompt hook is configured for Claude Code. The example feeds sample input straight to the script. Before comparing reports, ask the owner for [evidence of capture](#capture-near-the-interruption) in the relevant tool and mode.

## What you can do with friction management

Imagine two agents sharing tools. One repeats the same setup every morning. The other waits for approval before a sensitive change. Both lose time, but removing the approval could cost you control over the change. The exercise measures neither real prompt delivery nor the value of removing a step.

The [friction reduction strategy](https://github.com/aget-framework/aget/blob/v3.40.2/ontology/ONTOLOGY_personal_ai_systems_v1.0.yaml#L813-L836) treats recurring interruptions as observations that can inform action. The framework provides a route to capture them close to their occurrence, a durable classification record, and a supervisor review that reconciles the observations with evidence coverage. The resulting report can inform the next improvement decision in an [agent fleet](https://w3id.org/aget/vocab#Agent_Fleet), a collection of agents organized and managed together.

[Friction triage](https://github.com/aget-framework/aget/blob/v3.40.2/ontology/ONTOLOGY_personal_ai_systems_v1.0.yaml#L867-L875) sorts each interruption into one of three value classes. Avoidable friction is an inconvenience that can be reduced without sacrificing a necessary control. Structural-healthy friction is a deliberately preserved control, such as a mandatory approval at an authority boundary; it is closely related to what AGET calls healthy friction, described next. Owed friction represents an unresolved improvement obligation. When the evidence cannot yet justify another classification, the protocol defaults to owed. The distinction determines which remediation is appropriate.

Consider the example of an approval at the point an agent proposes a consequential operation. The operator may find it repetitive, but [healthy friction](https://github.com/aget-framework/aget/blob/v3.40.2/ontology/ONTOLOGY_personal_ai_systems_v1.0.yaml#L839-L866) means a stop put there on purpose because nothing else enforces the control: the stop is mandatory, and the human decides whether to go on. A review can identify opportunities to improve how that approval is presented while preserving its authority function. A redundant initialization step has a different remediation path, perhaps a change to an adapter or setup script.

The released capability gives these concepts operational representations in the [AGET Friction Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md), including the captured event, review ledger, decision classes, review scope and completeness requirements. The particular interruption and its cause come from operator or agent evidence. The software provides a structured record, a review instrument and report generation.

## Architecture: from the member to the decision maker

![Architecture of member-local capture and classification, supervisor reconciliation with custody, weekly report, and principal decision](architecture.png)

*Figure 1. Friction observations originate in member checkouts. A supervisor reconciles the declared population and stores previously observed record custody separately. Reporting consumes that review result.*

AGET has a member-local and a supervisor-level path. This separation matters in practice. The agent that encounters an interruption has context about the triggering action and its consequences. A supervisor has a wider view of the same mechanism across a defined collection of agents and can compare patterns. The human can then decide how to allocate work or preserve controls.

### Capture near the interruption

In a live project, use the owner’s approved procedure. A linked Git worktree can write to the main checkout. Before recording an interruption, confirm permission to store the text and who may read it. Use only the minimum approved detail. Leave out private prompts, identities, project paths and secrets. When the audience or permission is uncertain, stop. Use synthetic examples for practice.

The public `capture_friction.py` utility records a submitted observation in `sessions/friction_captures.md`. Each completed capture receives a [capture identifier](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md?plain=1#L48), timestamp and content. The record establishes what was reported. The underlying event and cause may still require corroboration.

A [software hook](https://w3id.org/aget/vocab#Software_Hook) can supply an observation when a user submits a prompt containing a [friction marker](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md?plain=1#L40-L41) (a typed prefix such as `note friction:`). Capturing from the runtime requires the relevant integration to be installed and configured; the worker template (the public starting repository for an AGET worker agent) ships it wired for Claude Code (`.claude/settings.json`), and other runtimes need their own. The demonstration below supplies representative hook-shaped input directly to the released capture script. This makes the capture logic reproducible in a terminal independent of any particular interactive model or vendor runtime.

The marker can match inside a longer message, and the text after it can include subsequent lines. A capture failure can leave the prompt running with exit code zero. Check the capture ID against the entry before relying on it. When changing tools, the saved files can travel. The new tool’s hook, permission settings and event IDs need a separate check in each interaction mode.

An event can be delivered twice. The released capture path recognizes repeat delivery for the same event identity, session and body and recovers the original capture identifier. Independent events may have identical wording and each warrant their own record. This difference is consequential for a later ranking based on frequency. The protection depends on the client sending an event or message ID. A delivery with no usable ID is recorded every time, by design, and an integer ID is read as the same ID as its text form. The friction specification also records as an open question whether the Claude harness's per-prompt payload carries such an ID (OQ-6), so in practice a repeated delivery may be recorded twice.

### Classify and maintain traceability

The `triage` operation in `friction_review_ext.py` joins the original observation to a reviewed entry in the member’s [decision log](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md?plain=1#L49), `.aget/logs/friction_ledger.jsonl`. Triage records facts such as cause, value class, mitigation status and whether the cause is within the organization's reach. The capture identifier establishes the relationship to the original observation.

Preserving the capture and decision separately supports follow-up. A capture without triage remains visible as pending. A later decision can use new evidence about the cause or the authority boundary. A reviewer inspecting the ledger can return to the observation and see how the classification arose. In a persistent [Aget agent](https://w3id.org/aget/vocab#Aget_Agent), such records can survive across conversational sessions and be reviewed when the initial interruption has passed.

### Reconcile the expected population

At review time, a supervisor supplies an explicit [member inventory](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md?plain=1#L51) of source locations. The review routine reads captures and ledger entries from those locations, tracks previously observed records in an external [custody record](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md?plain=1#L52), checks that record against a separate checkpoint, and evaluates the available evidence. An ordinary first review reports the baseline as unavailable. Establishing one requires a separate, authorized review with `--baseline`. In this exercise that first baseline is incomplete. Until that baseline exists, the reviewer cannot infer complete observation of the fleet from the files it sees.

Completeness is particularly important when sources disappear. A review of a ledger that has become unreadable cannot infer that its member encountered zero interruptions. If it did, removal of a file could manufacture an apparent improvement. The released review surfaces unavailable members, marks a partial aggregate incomplete, and conserves the distinction between inaccessible evidence and an empty observation window. This is an example of [denominator disclosure](https://w3id.org/aget/vocab#Denominator_Disclosure): the report's coverage needs to be intelligible together with its results.

### Produce a decision-oriented report

The v3.40.2 weekly reporter, which is included in the core checkout used here, consumes the review JSON and renders a dated Markdown report with a JSON sidecar. It compares results with an earlier report, includes coverage status and the pending work queue, and provides a place to record the principal's choice (the principal is the human who decides). It protects an edited report from accidental replacement. The review process can therefore have a machine-readable receipt alongside a readable decision artifact.

The ranking uses four quantities for a cause: frequency, distinct member reach, the unmitigated share of the observations, and the share of those unmitigated ones that is within the operator's reach. Their product is the reported leverage score. A recurring cause experienced across multiple agents and with feasible remediation can rise in priority. The factor representing reach includes only the members in the available observations. An incomplete population limits how the order can be interpreted.

A score helps focus discussion. It cannot establish the cost of a correction, whether a proposal is authorized, or the value protected by a healthy checkpoint. A report that includes a high-ranking healthy control still calls for calibration or preservation of the control. The operator can choose an owned, avoidable intervention after inspecting the underlying observations.

## End-to-end demonstration: two members, successive reviews

This runnable demonstration uses synthetic agents named alpha and beta in temporary Git repositories. It copies the public v3.40.2 capture and triage scripts into the two synthetic members and runs the review and weekly-report scripts from the core checkout, each as a separate process. Dates on the reports are deliberately assigned to successive weeks for ease of comparison.

![Workflow from unavailable pre-baseline state through two complete comparative reviews and an incomplete review after missing evidence](workflow.png)

*Figure 2. The demonstration intentionally exercises both the available evidence path and the unavailable-member path. Two complete follow-up reports establish an observable change in ordering.*

### Reproduce the example

The earlier demonstration used AGET release v3.40.2.

**Checked with public downloads.** Watch the leader change, then check which member disappears from the final comparison. [See the internal check](#internal-check).

The exercise requires a fresh disposable environment with its own home, temporary storage and Git configuration, no mounted projects, shared caches, credentials or custom hooks. Use only approved public downloads. If you cannot verify those conditions, stop. After a failure, abandon the environment and start fresh. After inspecting the results, discard it. This keeps downloads, temporary files and caches separate from your work.

The December 26 replay used Python 3.14.8 and a local copy of the public release. This Bash script uses Git, GitHub and Python 3.10 or later (`python3`) with assertions enabled. It needs no extra Python packages. Optimization can skip even the repeat delivery while still allowing the helper to print PASS. The tagged framework revision is `9f9400043656bdb69db707cba0bd1afbf0fb366a`.

Save the linked [demo.py](demo.py) in an empty directory inside that environment. Stop if the name is already taken. The Bash script below checks that file before running it. It is intended to run as one saved script from that directory. A failed check ends the script. The helper makes local commits in two synthetic repositories and writes captures, decisions, a custody record, a separate checkpoint and reports. It temporarily moves one synthetic ledger.

If `example.sh` already exists, stop and choose a fresh workspace. Save the complete block as `example.sh` in the disposable workspace beside `demo.py`. Run it with `bash example.sh`.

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
if hashlib.sha256(Path("demo.py").read_bytes()).hexdigest() != "09c7f2ceb16d2ae9c6904d09fa59d844d2705d5759a39c3fda9fbd3b770646e6":
    raise SystemExit("Unexpected demo.py")
PY
git clone --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "${work:?}/aget"
test "$(git -C "$work/aget" rev-parse HEAD)" = 9f9400043656bdb69db707cba0bd1afbf0fb366a
changes=$(git -C "$work/aget" status --porcelain)
test -z "$changes"
python3 -B demo.py "$work/aget" "$work/example"
test -s "$work/example/commands.json"
```

Check the script exit status and inspect `example/commands.json` in the printed folder. A PASS line alone is insufficient because the helper writes its final log after printing it.

A detached HEAD is normal for a tag checkout, and so is a tag warning ending in “is not a commit!”. Stop on a clone or identity error. The reports belong under `example/reports/` in the printed directory. The helper saves the review JSON beside that reports folder.

The helper's first review is a normal one, without an established baseline. The instrument returns `UNAVAILABLE`. It initializes the baseline with the `--baseline` option, a step that the person who owns the review should authorize. The review it produces is `INCOMPLETE`. These two transitions prevent a newly created review from appearing to certify historic evidence that the reviewer has never observed.

Before these two reviews it had already recorded recurring setup and stall events, an approval review event and a capture awaiting classification. A duplicate delivery resolves to the same capture identifier. The first complete follow-up ranks `repeat-setup` ahead of `tool-stall`. The pending beta capture remains visible to the operator even though it has no triage decision yet.

The next follow-up triages that pending capture and records another stall, with complete evidence coverage. Now `tool-stall` has more observations and rises above `repeat-setup`. The dated report compares this change with the earlier report. Its leading rows are:

| Cause | Frequency | Reach (distinct members) | Unmitigated | Within reach | Leverage |
|---|---:|---:|---:|---:|---:|
| tool-stall | 3 | 1 | 100% | 100% | 3 |
| repeat-setup | 2 | 1 | 100% | 100% | 2 |
| approval-review | 1 | 1 | 100% | 0% | 0 |

In this fixture the approval is classified as healthy and outside remediation reach. Its leverage is zero because its share within reach is 0%. A real healthy interruption may have a different score while still requiring preservation. The output illustrates why the value class must accompany the ranking.

Finally the fixture moves beta's previously observed ledger out of reach. The subsequent reporter explicitly names beta as unavailable and marks the aggregate incomplete. Even if alpha's ledger remains readable, the operator sees that comparison of the full population is provisional.

### Observed output

```text
Before baseline: UNAVAILABLE
Baseline: INCOMPLETE
First follow-up: COMPLETE leader: repeat-setup
Second follow-up: COMPLETE leader: tool-stall
Missing member: INCOMPLETE ['beta']
PASS: repeat delivery recovered its ID; pending item visible; rank changed; missing ledger named.
```

The December 25, 2026 example exited successfully. The [complete report](example-report.md) and [incomplete report](example-incomplete-report.md) are earlier illustrations generated at v3.40.0 on December 22. Compare their coverage lines. The first reports two of two members read. The second reports one of two and names beta as unavailable. The dates on the reports are simulated. Neither file records the results of the current exercise.

## What the v3.40.2 demonstration established

| Observation | Evidence and scope |
|---|---|
| Retried capture | Repeat delivery recovered the original identifier in synthetic member state. |
| Pending record | An untriaged capture remained visible in an otherwise complete follow-up. |
| Comparative report | Two successive complete reviews produced the expected change in the highest-ranked cause. |
| Coverage failure | Withdrawal of one previously observed ledger produced a named unavailable member and incomplete report. |
| Release-specific operation | The released v3.40.2 programs produced those observations in the December 25 run. |

The producer’s run used disposable repositories. It measures neither time saved by remediation nor the quality of a triage decision. Each cause in this fixture is observed by one member, so the ranking never exercises reach above one. Live hook integration and recurring operation across an actual fleet require separate evidence. The example uses publicly released Apache-2.0 source. Report completeness refers to the declared population and custody state of the review.

The distinction is useful when beginning to deploy the capability. A weekly report file establishes that a reporting step produced an artifact. A complete review establishes coverage within its declared scope. A fall in interruptions after an approved correction requires subsequent comparable evidence. These are separate observations that can support progressively stronger claims.

## Apply the capability to your agents

Use an existing report that you are authorized to read. Check the declared inventory, coverage, pending observations and classification before choosing a cause. A high score cannot authorize removal of a mandatory approval. If records are missing, refer the gap to the review owner and pause the comparison.

Creating a real baseline, collecting prompts, changing a control or restoring custody requires a separate procedure approved by the responsible owner. A fresh baseline cannot recreate missing history. Preserve the original records and leave them in place while the owner checks recovery options.

For repeated setup, one possible experiment is a reusable [agent skill](https://w3id.org/aget/vocab#Agent_Skill). [Skills and Tools](../skills-and-tools/index.md) shows how to check an edited skill for a missing script or a reference to a missing skill. A later evaluation would need comparable observation windows, member lists and capture coverage, as well as evidence that all required initialization checks still pass.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer.

The first review was unavailable. The baseline was incomplete even with two readable members. The next two reviews were complete, with the leading cause changing from `repeat-setup` to `tool-stall`. Once one ledger was missing, the report named beta and counted only one of two members. The helper checked the repeated capture ID with assertions enabled. The command log does not separately record both ID values.

## Sources and further reading

**What could the report have missed?**

[Claude Code’s hook reference](https://code.claude.com/docs/en/hooks#userpromptsubmit) describes when UserPromptSubmit fires. Check the event and the active configuration before interpreting a quiet report. The sample supplied its own input.

**AGET sources for this example**

- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md)
- [AGET Friction Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md) — capture, triage, review and completeness contract.
- [Public concept ontology, v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/ontology/ONTOLOGY_personal_ai_systems_v1.0.yaml) — definitions of the friction strategy, healthy friction and friction triage.
- [AGET public vocabulary](https://w3id.org/aget/vocab) — stable published terminology.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

AGET Framework handles corrections through [AGET issues](https://github.com/aget-framework/aget/issues). This is public. Share only an approved synthetic example, the guide URL and version. Keep prompt text and real reports private. If authorization is uncertain, do not post.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

**Earlier checks.** The figures illustrate the architecture and simulated review. AI reviewers ran the original example and checked the text separately. The authoring agent repeated it for the December 26 update. A local December 26 replay informed the December 29 revision. Separate readers checked both revisions.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes. Noted that Git’s tag warning is harmless here.
- **2026-Dec-30** · Added checks for the downloaded helper and explained when missing records should pause a comparison.
- **2026-Dec-29** · Corrected the order of the reviews and explained how the score counts interruptions within the operator’s reach.
- **2026-Dec-26** · Moved the exercise to v3.40.2 and added a check for an empty temporary folder path.
