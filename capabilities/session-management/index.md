# Session Management in AGET: preserving work across agent sessions

By AGET Framework · December 22, 2026 · updated December 29, 2026

**The promise:** AGET's session scripts save a handoff into a project's files when a plan is still open; at the next wake-up they list the unfinished plans and point to the handoff note, so a fresh coding session can find the unfinished work. In this guide we run [wake-up](https://w3id.org/aget/vocab#Initialization_Protocol), [wind-down](https://w3id.org/aget/vocab#Termination_Protocol) and wake-up again as scripts on the public worker template, with the work between them simulated by two sample plan files. The example uses no AI model, so the guide does not show that an agent understands or completes the recovered work. We also examine the architecture behind the continuity and the boundaries of the capability.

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

In the v3.40.2 wind-down implementation, the pending-plan scanner examines the top-level plan status. It recognizes several open statuses (including in progress, draft, pending and blocked), and excludes terminal statuses such as Complete. A plan with no status line in its first 30 lines is counted as pending if its text contains `IN_PROGRESS` or `IN PROGRESS` anywhere. When it finds pending work, the canonical script automatically invokes its session-document writer. Unless `--force` is given, wind-down skips entirely, writing no note, if any `session_*.md` file in `sessions/` was modified in the last 30 minutes. The writer creates a date-and-time-based filename under `sessions/`, recording agent/version metadata, handoff notes and the pending plan names. When the writer does run twice in the same minute (for example with `--force`), exclusive file creation prevents the second record from overwriting the first: it takes the next free suffix (`_2`, `_3` and so on).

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
3. **Close.** At wind-down the canonical program checks health, scans plans and inspects the working tree. If pending work exists and no session note was changed in the last 30 minutes, it writes one. The ordinary procedure also returns a summary of the close, which identifies warnings and incomplete work.
4. **Recover.** A later session invokes wake-up against the same persistent project. The source note and pending-work list tell the receiving agent where to look. It reads the notes and plan, inspects the actual work and decides with the human what to do next.

## End-to-end demonstration: leave work and recover it

This example was tested at AGET release v3.40.2. Run the blocks in order in one terminal session, because they share variables and the current directory; to try again, start from the first block.

The following walkthrough uses the released worker template rather than an isolated helper function. It runs the real wake-up and wind-down commands as separate processes. We create two simple synthetic project plans to test whether the lifecycle identifies incomplete work and excludes a completed item. You can run it without an AI API key or changing an existing agent's files. Requirements: Git, Python 3.10 or later, and network access to clone the public release. The commands below assume a POSIX shell on macOS or Linux.

### 1. Start from the released template

```bash
demo_dir=$(mktemp -d)
cd "${demo_dir:?}"
git clone --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git \
  "${demo_dir:?}/worker"
cd "${demo_dir:?}/worker"
git rev-parse HEAD
python3 -B scripts/wake_up.py --json --pretty > "${demo_dir:?}/wake-before.json"
```

The tag resolves to commit `1394d88672d714a200d458c70957bc4407efaa7a`. Git prints a detached-HEAD notice and warnings such as `refs/tags/<tag> … is not a commit!` while cloning; they are harmless here. The first wake-up reports version `3.40.2` and an empty `pending_work.items` list because this fresh checkout has no prior session note. The released template is our starting environment; no script has been modified.

### 2. Leave one plan in progress and one complete

Imagine that the synthetic draft has been prepared and its review is still owed. Represent that state with an open plan. Add a completed plan as a deliberate control: the subsequent handoff should include only the open one.

```bash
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
```

These are minimal fixture files for testing status discovery. An ordinary governed AGET project plan includes its own requirements, verification and decision gates.

### 3. Close through the actual wind-down entry point

```bash
python3 -B scripts/wind_down.py --json --pretty \
  --notes 'Draft prepared. Next: review the draft and check the links.' \
  > "${demo_dir:?}/wind-down.json"
```

The real program runs the health check and inspects the Git working tree. It detects the open project plan, triggers the mandatory handoff and writes the session document. In our run on December 25, 2026, the health check reported 14 of 14 checks passed and the command exited 0. It also reported uncommitted changes from the synthetic plans and the wind-down script's own lock file (`.aget/.wind_down.lock`). You should inspect your own reported health and working-tree status rather than assume they match these observed values.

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

### 4. Start a fresh wake-up process and verify recovery

After the previous process exits, run the normal wake-up entry point again. It reads the saved state from the project directory rather than receiving data in memory from the wind-down process.

```bash
python3 -B scripts/wake_up.py --json --pretty > "${demo_dir:?}/wake-after.json"

python3 -B - "$demo_dir" <<'PY'
import json
import sys
from pathlib import Path

evidence = Path(sys.argv[1])
before = json.loads((evidence / 'wake-before.json').read_text())
closed = json.loads((evidence / 'wind-down.json').read_text())
after = json.loads((evidence / 'wake-after.json').read_text())
expected = ['PROJECT_PLAN_session_demo.md']
note = Path(closed['session_file']).read_text()
plan = (Path('planning') / expected[0]).read_text()

assert before['version']['aget_version'] == '3.40.2'
assert before['pending_work']['items'] == []
assert closed['mandatory_handoff'] is True
assert closed['pending_work'] == expected
assert after['pending_work']['source'] == closed['session_file']
assert after['pending_work']['items'] == expected
assert 'Draft prepared. Next: review the draft and check the links.' in note
assert 'PROJECT_PLAN_completed_demo.md' not in note
assert 'Review the draft.' in plan and 'Check the links.' in plan
print('PASS: pending plan recovered; completed plan excluded; notes preserved.')
PY
```

Expected outcome:

```text
PASS: pending plan recovered; completed plan excluded; notes preserved.
```

The receiving wake-up output identifies both the source file and the exact open plan. At that point, we can read `planning/PROJECT_PLAN_session_demo.md`, which says what is left: review the draft and check the links. (In this example the draft itself is imagined.) The plan that was already complete has been left out of the handoff. This is an observable end-to-end property of the released lifecycle, independent of whether an AI tool offers conversation resumption.

## What the v3.40.2 demonstration established

On December 25, 2026, we cloned the public tag and ran the three canonical lifecycle runs (wake-up, wind-down, wake-up) in separate processes using Python 3.14.8. The following are observations from the actual synthetic project, with the expected results fixed before checking the output.

| Check | Expected | Observed |
|---|---|---|
| Starting state | No pending handoff items | Empty list · PASS |
| In-progress status | Included in close receipt | `PROJECT_PLAN_session_demo.md` · PASS |
| Completed-status control | Excluded | Completed plan absent · PASS |
| Close with pending work | Mandatory session note exists | True; file written · PASS |
| Handoff content | Exact supplied notes preserved | Matched · PASS |
| New wake-up | Original source file and exact open plan | Both matched · PASS |
| Process exit codes | Successful on this configured fixture | 0, 0, 0 · PASS (our run; the commands above do not print them) |

This was a concrete miniature project workflow, including an ordinary health check, pending-plan scan, disk-backed session creation and subsequent discovery. It demonstrates the capability at the AGET script and file level. The supplied notes were written by us to construct the fixture; the test did not evaluate an AI model's ability to summarize a real conversation or act on the restored context. The full model-mediated continuity trial is a distinct next experiment. The run also does not show that release v3.40.2 has been used successfully by a live agent or fleet (a group of agents managed together).

## Applying the capability in your own work

The worker template's [quick start](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/README.md#quick-start) shows how to make a new project with these scripts; adding them to a project you already have is not covered here.

Ask your agent to capture the work's intent, decisions, supporting artifacts, outstanding items and next authorized action. Record any deferrals or outstanding approvals explicitly.

When you return, start with wake-up, then have the receiving agent read the referenced session document and project plan. Ask it to state the outstanding work and identify any uncertainty before continuing. Inspect the current artifact or run the appropriate verification when its state could have changed. An old note may say a test is pending even though a different session has already performed it. The current evidence resolves that question.

The same files could support a change of harness or machine if the intended project files and necessary configuration are accessible there. We did not test this. AGET's session record is a durable project artifact. You remain responsible for appropriate storage, transfer, authority and access to the project's contents. In particular, files ignored by Git or never committed do not automatically appear in a fresh clone. The worker template lists `sessions/` in its `.gitignore`, so the session document this example writes is not committed unless you change that. Make sure the receiving environment actually has the handoff that you expect it to recover.

### Design trade-offs and limitations

- **Discovery vs complete context.** Wake-up extracts a bounded summary from the most recently modified session note. It can truncate a long list, and a newly modified old note may affect which source is selected. Read the full handoff and current plan when completeness matters.
- **Persistence vs correctness.** A durable file can preserve incomplete, stale or incorrect information. Context recovery requires source checks and applicable authority before executing consequential work.
- **Project continuity vs runtime continuity.** The demonstration exercised released project lifecycle commands. Vendor transcript discovery, full transcript availability, and the ability to resume that exact conversation require independent checks specific to the harness.
- **Recent-note guard and notes.** Wind-down defers to a session note written in the last 30 minutes and exits without writing a new one unless `--force` is given, so run the demonstration in a new temporary directory, as the commands do. Wind-down writes the text of `--notes` into the project only when it finds open plans. With no open plan the text appears only in the `--json` output; when the guard applies, it is not recorded at all. To see whether your notes were saved, look for a file name after `session_file` (with `--json`) or `Session Note` (without).
- **Structural vs semantic validation.** The completed-plan control and 14/14 health checks establish the observed behavior of this fixture. They do not show that a fresh AI model can recover all the human's intent, nor that it did the remaining work correctly.

A useful follow-on trial is to give a fresh agent only the project copy and its handoff, ask it to recover the next authorized task, then compare its interpretation and work to a human-defined expected result.

## References and implementation

- [AGET Session Specification v1.3.0 at the v3.40.2 release](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md) — lifecycle, context recovery, scope, handoff structure and close-session composition.
- [AGET grounded architecture views](https://github.com/aget-framework/aget/blob/v3.40.2/docs/architecture/grounded-views-2026-10-08/README.md) — conceptual distinction between identity, working copy, runtime and collaboration session; see the edition and evidence boundary on the source page.
- [Worker template v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2) — the released demonstration environment.
- [Wake-up script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/wake_up.py) — initialization data and pending-work discovery.
- [Wind-down script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/wind_down.py) — health observation, plan scanning, handoff writing and a guard against overlapping runs.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md) — release context and validation scope.

## Additional acknowledgements

Drafted with OpenAI Codex for AGET Framework. The figures are newly drawn conceptual views of the referenced release behavior. The example was executed on a disposable checkout of the public v3.40.2 worker template; the verification statements above report that run by the authors. The example uses publicly released Apache-2.0 source. Before first publication, an independent AI reviewer ran the example as written, and separate AI reviewers checked the text for accuracy, rights and readability. For the update of December 26, the AI agent that prepared it ran the example again, and separate AI reviewers read the changed sentences. The update also keeps the commands from writing into your own folder if no temporary folder can be made. The update of December 29 corrects what is said about `--notes` and about when a note is written, and names one more limit; for it, an AI agent ran the example again on December 26, on a local copy of the public release, and a separate AI reviewer read the changed sentences.
