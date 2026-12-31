# Session Management in AGET: preserving work across agent sessions

By AGET Framework · December 22, 2026 · updated December 30, 2026

**What you can recover.** Before you leave a project, check that your handoff was actually saved. AGET's [wind-down](https://w3id.org/aget/vocab#Termination_Protocol) normally writes a note when it detects unfinished plans. A session note modified in the past 30 minutes can cause it to skip the close entirely. [Wake-up](https://w3id.org/aget/vocab#Initialization_Protocol) points to the most recently modified matching note and lists up to ten pending items by default. Check its source against your close receipt and read the current plan before acting.

This guide follows one open plan from one wake-up to the next on the public worker template. A second, completed plan acts as a control. The example exercises scripts with simulated work. It establishes neither recovery of a vendor conversation nor an AI agent's ability to finish the work.

## Why session boundaries matter

Suppose you and an AI coding agent have spent the afternoon drafting a document. You agreed on a direction, prepared a draft and stopped before reviewing its links. The files still exist tomorrow, but the new conversation may not know which decisions were made, which checks remain, or whether you authorized it to proceed. Without a handoff, you may find yourself reconstructing the same context before any useful work begins.

An agent's conversation history is valuable, but a person's work often outlives a particular conversation. AGET provides a session lifecycle around the AI coding harness (the coding tool that runs the model) so that identity, intent, progress and unfinished work can be represented in the agent's project. This keeps the handoff inspectable by a person and available to a future agent with appropriate access to the same project.

The [AGET Session Specification, version 1.3.0](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md), defines procedures for initialization, context recovery, scope validation, finalization and handoff. Those procedures support a longer-lived human–AI collaboration. The architecture lets the project retain actionable context between sessions without requiring a particular AI vendor's transcript format to be the sole source of continuity.

## What the capability comprises

Session Management brings together several pieces of AGET. Each serves a distinct purpose during the lifecycle. The CAP-SESSION identifiers are requirement numbers in the session specification.

- **Wake-up (CAP-SESSION-001).** Establish identity, framework version and relevant project context. The shipped script can display the unfinished work found in the most recent session note.
- **[Context recovery](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md?plain=1#L192-L202) (CAP-SESSION-002).** Recover prior decisions and relevant knowledge, including handoffs and the project's knowledge base. The agent can review the appropriate source when the work requires it.
- **Scope validation (CAP-SESSION-003).** Recheck the purpose of the session when responsibilities expand, and defer execution that exceeds the approved scope.
- **Wind-down and handoff (CAP-SESSION-004–006, 012).** Inspect health, outstanding project plans and working-tree changes. Where a handoff is required, write a [session document](https://w3id.org/aget/vocab#Session_Document) naming the outstanding work and any supplied notes.
- **Session enrichment (CAP-SESSION-013).** The released close-session skill composes the wind-down procedure with triage, provenance recording and additional retrospective context. This is the richer agent-mediated close path; our demonstration below exercises its underlying canonical lifecycle scripts directly.

## Architecture: persistent identity, transient execution and project records

![Architecture diagram showing the human, AI coding harness, AGET lifecycle scripts and the persistent project's identity, plans, session history and knowledge artifacts](architecture.png)

*Figure 1. Session Management architecture. The human and harness interact through a conversation. Lifecycle scripts inspect the persistent AGET project, and the agent uses its instructions, handoff and knowledge to reconstruct relevant context.*

The Oct 8 [grounded AGET architecture views](https://github.com/aget-framework/aget/blob/v3.40.2/docs/architecture/grounded-views-2026-10-08/README.md) distinguish persistent Aget identity, working copy, runtime and collaboration session. Figure 1 is a simpler view of v3.40.2's lifecycle implementation. The source views state that their applicability to a numbered release is not established.

### Identity and instructions

An AGET-configured project contains identity and version information in `.aget/identity.json` and `.aget/version.json`. Instruction files such as `AGENTS.md` direct the harness toward the appropriate operating procedures. Configuration can affect what the initialization script displays. Together, these artifacts provide a durable description of the agent's intended role, the version of its framework and the procedures that apply to its work.

During wake-up, `scripts/wake_up.py` reads identity and version, examines project structure and gathers configured information such as Git status and pending work. The actual operating behavior depends on the released scripts, configuration, instructions and harness.

### Plans and session history

The plan carries the project's work state. A `planning/PROJECT_PLAN_*.md` file with an in-progress status represents open work. A session document describes one sitting and can contain a Notes section and the outstanding plan references. The two records are linked by those references and serve different timescales: the plan persists through multiple sessions, while each session document records the context of a particular close.

The v3.40.2 scanner looks in `planning/PROJECT_PLAN_*.md` for the first recognized status in the first 30 lines. Use the documented status field and a single unambiguous value. The script tests for text within that value. It excludes terminal terms such as Complete before testing for open terms such as In Progress, Draft, Pending or Blocked. Without a recognized status it can count a file just because `IN_PROGRESS` or `IN PROGRESS` appears anywhere in the text. Check the actual plan names returned.

A note modified within 30 minutes, including an edit to an older note, normally prevents wind-down from running. The `--force` option bypasses this guard. It does not create a note when there is no pending plan. If wind-down finds pending work it attempts to create a fresh, dated file in `sessions/`. Exclusive creation assigns a suffix such as `_2` when a name is taken. Verify the resulting file before relying on it.

The receiving wake-up script selects the most recently modified appropriately named session note and extracts its `## Pending Work` section, subject to a default item limit of ten. It reports the relative source path, items and whether the summary was truncated. The session document itself stays available for a full read. These details matter because the summary is a discovery aid; the current plan and underlying artifacts remain the sources for the present work state.

### Knowledge and runtime context

The knowledge base, including evolution records (saved lessons and decisions) and other project documentation, carries reusable learning across many sessions. At context recovery an agent can retrieve relevant precedents and decisions as needed. Its current conversation may also contain a runtime-specific context window, messages and tool results. Project-level knowledge and session history, however, are represented in files that can be inspected separately from the vendor's conversation.

This separation creates a useful recovery route even if the original transcript is unavailable. A fresh agent with the project can read a handoff, look up its plan and continue within the human's approved scope. It still has to reason about the present state: a file's presence alone cannot guarantee complete memory or accurate interpretation. The actual tool's transcript retention, conversation-resume features and context restoration are additional runtime concerns.

## Lifecycle: from start to handoff and recovery

![Sequence diagram showing a first agent session invoking wake-up, updating a project, invoking wind-down to create a handoff, then a fresh session retrieving that handoff and consulting the plan](lifecycle.png)

*Figure 2. AGET session lifecycle. The durable handoff joins two distinct sessions. The last step is the receiving agent's work: it reads the current sources and confirms its next action.*

The lifecycle has four practical stages.

1. **Start.** A human initiates work, and the agent invokes wake-up. Identity, version and the recent pending-work summary establish the starting point. The agent checks the mandate (the work you have authorized it to do) and the current plan.
2. **Work.** The agent and human take decisions, change project artifacts and update the plan. A plan reference is useful only if its contents reflect the state of the work. Important outcomes and explicit deferrals belong in durable project records.
3. **Close.** Save essential decisions and approvals in the project first. If another note changed in the last 30 minutes, wind-down can skip the close. Otherwise it checks health, plans and the working tree. Look for a new filename in the receipt and read the file. If none was written, keep your own durable record of what remains.
4. **Recover.** A later session invokes wake-up against the same persistent project. The source note and pending-work list tell the receiving agent where to look. It reads the notes and plan, inspects the actual work and decides with the human what to do next.

## End-to-end demonstration: leave work and recover it

**Checked with public downloads.** Check both the close receipt and the saved note before relying on a handoff. [See the independent verification](#independent-verification).

### What the example changes

Use a disposable environment with Git, Bash, Python 3.10 or later and access to the public worker repository. The earlier run used macOS and Python 3.14.8. The script contacts GitHub, checks the release commit and runs code from that checkout. It creates two synthetic plans, a session note and JSON receipts. Git and Python may also use user configuration and caches. Use an environment without personal project files or credentials. No AI account is needed.

Each wake-up can also use the GitHub CLI (`gh`) to request the latest AGET release using your GitHub login. The release query does not send project files. It may retry. Keep credentials out of this exercise.

In a project you manage, you can turn off this lookup. In the v3.40.2 worker’s `.aget/config.json`, set `show_release_currency` to `false` inside `wake_up`. If the file is missing, its complete contents can be `{"wake_up":{"show_release_currency":false}}`. Preserve other settings in an existing file and check that the JSON is valid. Invalid settings can restore the default. The supervisor template has a separate lookup too. There, also set `enabled` to `false` inside `release_discovery`. These settings affect the release lookups only.

### How the check works

1. Start with a new copy and confirm wake-up sees no pending items.
2. Create one open and one completed plan. Both must exist for the comparison to mean anything.
3. Close once. Check the receipt for the new note. A skipped close can return success while printing a message instead of JSON.
4. Start another wake-up process. Check its source path, the exact pending list and the saved content.

The steps belong in one Bash script. Running individual lines interactively can let a later command proceed after a failed prerequisite. Use a new disposable environment for every retry. If isolation or permission to contact GitHub is uncertain, stop. After reviewing the receipts, discard only the environment created for this example.

If `example.sh` already exists, stop and choose a fresh workspace. Save the complete block as `example.sh` in the disposable workspace. Run it with `bash example.sh`.

```bash
set -eu
demo_dir=$(mktemp -d)
case "$demo_dir" in /*) test -d "$demo_dir" ;; *) exit 1 ;; esac
printf 'Evidence directory: %s\n' "$demo_dir"
cd "$demo_dir"
git clone --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git \
  "$demo_dir/worker"
cd "$demo_dir/worker"
commit=$(git rev-parse HEAD)
test "$commit" = 1394d88672d714a200d458c70957bc4407efaa7a
python3 -B scripts/wake_up.py --json --pretty > "$demo_dir/wake-before.json"

cat > "${demo_dir:?}/worker/planning/PROJECT_PLAN_session_demo.md" <<'EOF'
# Session continuity demonstration

**Plan_Status**: In Progress

## Pending work

- Review the draft.
- Check the links.
EOF

cat > "${demo_dir:?}/worker/planning/PROJECT_PLAN_completed_demo.md" <<'EOF'
# Completed comparison item

**Plan_Status**: Complete
EOF

test -s planning/PROJECT_PLAN_session_demo.md
test -s planning/PROJECT_PLAN_completed_demo.md
python3 -B scripts/wind_down.py --json --pretty \
  --notes 'Draft prepared. Next: review the draft and check the links.' \
  > "${demo_dir:?}/wind-down.json"
python3 -B scripts/wake_up.py --json --pretty > "$demo_dir/wake-after.json"

python3 -B - "$demo_dir" <<'PY'
import json
import sys
from pathlib import Path

def require(condition, label):
    if not condition:
        raise SystemExit("FAIL: " + label)

evidence = Path(sys.argv[1])
before = json.loads((evidence / "wake-before.json").read_text())
closed = json.loads((evidence / "wind-down.json").read_text())
after = json.loads((evidence / "wake-after.json").read_text())
expected = ["PROJECT_PLAN_session_demo.md"]
complete = "PROJECT_PLAN_completed_demo.md"
plan = (Path("planning") / expected[0]).read_text()
control = (Path("planning") / complete).read_text()
require("**Plan_Status**: Complete" in control, "completed fixture missing")
require("**Plan_Status**: In Progress" in plan, "open fixture missing")
require(before["version"]["aget_version"] == "3.40.2", "unexpected version")
require(before["pending_work"]["items"] == [], "unexpected prior handoff")
require(closed["mandatory_handoff"] is True, "no mandatory handoff")
require(closed["pending_work"] == expected, "unexpected pending plans")
source = closed.get("session_file")
require(bool(source), "no new note")
require(Path(source).resolve().parent == Path("sessions").resolve(), "wrong folder")
note = Path(source).read_text()
require(after["pending_work"]["source"] == source, "wrong source note")
require(after["pending_work"]["items"] == expected, "wrong recovery list")
require("Draft prepared. Next: review the draft and check the links." in note, "notes missing")
require(complete not in note, "completed plan included")
require("Review the draft." in plan and "Check the links." in plan, "missing work")
print('PASS: pending plan recovered; completed plan excluded; notes preserved.')
PY
```

If any step fails, stop. Keep the receipts for inspection inside that environment. Running just the close again can replace a good receipt with the guard message. Start a fresh example instead.

### Reading the original result

The tag resolved to commit `1394d88672d714a200d458c70957bc4407efaa7a`. The authors observed an empty starting list. Their December 25 run reported 14 of 14 health checks passing, the synthetic plans and a lock file in the working-tree report. Inspect your own results separately. A successful recovery check does not certify overall project health.

The relevant fields in our close receipt were:

```json
{
  "pending_work": ["PROJECT_PLAN_session_demo.md"],
  "mandatory_handoff": true,
  "session_file": "sessions/session_2026-12-25_1202.md"
}
```

The exact filename varies with the run time. Open the generated session file identified by the receipt. It includes the supplied handoff notes and pending plan name:

```text
## Notes

Draft prepared. Next: review the draft and check the links.

## Pending Work

- PROJECT_PLAN_session_demo.md
```

The detailed tasks are in the project plan and the handoff note. The automatic pending-work list is a list of plan references; it does not expand every unchecked task in those plans.

Final confirmation in the original run (the revised script also prints the evidence directory):

```text
PASS: pending plan recovered; completed plan excluded; notes preserved.
```

The receiving wake-up output identifies both the source file and the exact open plan. At that point, we can read `planning/PROJECT_PLAN_session_demo.md`, which says what is left: review the draft and check the links. (In this example the draft itself is imagined.) The plan that was already complete has been left out of the handoff. This is an observable end-to-end property of the released lifecycle, independent of whether an AI tool offers conversation resumption.

## What the v3.40.2 demonstration established

At 12:02 PST on December 25, 2026, we ran wake-up, wind-down and wake-up again in separate processes on a fresh copy of the public tag. The table describes the run that produced the handoff shown above. Its record does not include the individual process exit codes.

| Check | Expected | Observed |
|---|---|---|
| Starting state | No pending handoff items | Empty list · PASS |
| In-progress status | Included in close receipt | `PROJECT_PLAN_session_demo.md` · PASS |
| Completed-status control | Excluded | Completed plan absent · PASS |
| Close with pending work | Mandatory session note exists | True; file written · PASS |
| Handoff content | Exact supplied notes preserved | Matched · PASS |
| New wake-up | Original source file and exact open plan | Both matched · PASS |

**Separate exit-code check.** At 12:28 PST that day, we ran the then-current example on the same release with a wrapper that recorded each process exit code. Wake-up returned 0, wind-down returned 0 and the second wake-up returned 0. Those codes belong to the replay. To confirm a handoff, read the saved note and check which file the next wake-up selected.

The 12:02 run included a health check, a scan for pending plans, a saved session note and its subsequent discovery. It demonstrates the capability at the AGET script and file level. The supplied notes were written by us to construct the fixture; the test did not evaluate an AI model's ability to summarize a real conversation or act on the restored context. The full model-mediated continuity trial is a distinct next experiment. The run also does not show that release v3.40.2 has been used successfully by a live agent or fleet (a group of agents managed together).

## Applying the capability in your own work

The worker template's [quick start](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/README.md#quick-start) shows how to make a new project with these scripts. For a project you already have, see [Existing Projects](https://www.aget.dev/capabilities/existing-project/). Its v3.41.1 installer provides a different wake command that reads no note. The guide shows how to use `wake_up.py` separately. For separate working copies and a shared project, see [Several Agents](https://www.aget.dev/capabilities/several-agents/).

Save essential decisions, outstanding work, supporting files, deferrals and approvals in authorized project records before closing. Check the close receipt and open the named note to verify its contents. A zero exit code alone does not establish that anything was saved. If no open plan is recognized, `--notes` can appear in JSON without being saved in the project. If the guard skips the run, check for a concurrent close and keep the handoff in an approved project record. Avoid forcing another writer to run just to get a new note.

On return, compare the wake-up source with the name you recorded. Reconcile any difference before continuing. Check the current plans, including newly opened work and anything the summary may have omitted. Read the handoff and relevant artifacts, and ask the receiving agent to state the next authorized action and uncertainties. If the note and current plan disagree, resolve the discrepancy with the responsible person.

When switching assistants, machines or execution modes, verify that the intended receiver can read the approved note, plan and underlying files. The worker template ignores `sessions/` in Git. A fresh clone alone may lack the handoff. Before any transfer confirm the recipient and scope, remove private details they do not need, and use your project's approved sharing process. If access or permission is unclear, stop and consult the owner.

The example tests file recovery in a shell. For a new CLI, desktop or headless setup, separately check instruction loading, skill discovery, required connections and whether approval and stop controls still apply. Keep the work on hold until the receiving setup has the controls it needs.

### Design trade-offs and limitations

- **Discovery vs complete context.** Wake-up extracts a bounded summary from the most recently modified session note. It can truncate a long list, and a newly modified old note may affect which source is selected. Read the full handoff and current plan when completeness matters.
- **Persistence vs correctness.** A durable file can preserve incomplete, stale or incorrect information. Context recovery requires source checks and applicable authority before executing consequential work.
- **Project continuity vs runtime continuity.** The demonstration exercised released project lifecycle commands. Vendor transcript discovery, full transcript availability, and the ability to resume that exact conversation require independent checks specific to the harness.
- **Recent-note guard and notes.** An edit to any matching session note can trigger the guard. Look for `session_file` in a JSON receipt or `Session Note` in the ordinary summary. Open that file and confirm it records this close.
- **Structural vs semantic validation.** The completed-plan control and 14/14 health checks establish the observed behavior of this fixture. They do not show that a fresh AI model can recover all the human's intent, nor that it did the remaining work correctly.

A useful follow-on trial is to give a fresh agent only the project copy and its handoff, ask it to recover the next authorized task, then compare its interpretation and work to a human-defined expected result.

## Independent verification

AGET Framework arranged this internal check. On December 30, 2026, an independent AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer.

The first wake-up listed no unfinished work. The close created a note with the supplied text and only the open plan. The next wake-up selected that exact note. The completed plan existed and stayed off the list.

Three separate checks explain why you should read the saved file. With no open plan, the close echoed the notes in JSON and saved no note. A second close immediately after a successful one returned zero, printed a skip message and left the note unchanged. Swapping the modification times of two notes changed which one wake-up read. It showed ten of twelve tasks from the longer note and marked the list as truncated. These checks did not measure the precise time boundary or test a tie.

## References and implementation

- [AGET Session Specification v1.3.0 at the v3.40.2 release](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md) — lifecycle, context recovery, scope, handoff structure and close-session composition.
- [AGET grounded architecture views](https://github.com/aget-framework/aget/blob/v3.40.2/docs/architecture/grounded-views-2026-10-08/README.md) — conceptual distinction between identity, working copy, runtime and collaboration session; see the edition and evidence boundary on the source page.
- [Worker template v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2) — the released demonstration environment.
- [Wake-up script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/wake_up.py) — initialization data and pending-work discovery.
- [Wind-down script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/wind_down.py) — health observation, plan scanning, handoff writing and a guard against overlapping runs.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md) — release context and validation scope.

## Additional acknowledgements

**Credits and verification history.** Drafted with OpenAI Codex for AGET Framework. The figures are newly drawn conceptual views of the referenced release behavior. The authors used disposable copies of the public v3.40.2 worker template. The December 25 handoff and the separate exit-code check are described above. The independent verification on December 30 covered the revised exercise. The example uses publicly released Apache-2.0 source. Before first publication, an independent AI reviewer ran the then-current example as written, and separate AI reviewers checked the text for accuracy, rights and readability. For the update of December 26, the AI agent that prepared it ran the example again, and separate AI reviewers read the changed sentences. That update added a check for a nonempty temporary path. The update of December 29 corrects what is said about `--notes` and about when a note is written, and names one more limit; for it, an AI agent ran the example again on December 26, on a local copy of the public release, and a separate AI reviewer read the changed sentences.

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

This revision was prepared with OpenAI Codex. The earlier checks cover the versions identified above. The [AGET issue tracker](https://github.com/aget-framework/aget/issues) is public. Share a correction only if authorized. Give the page, version, expected result and observed difference using a synthetic example. Leave out private notes, paths, transcripts and credentials. If unsure, stop and consult the project owner privately.
