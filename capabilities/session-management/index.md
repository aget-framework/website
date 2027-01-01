# Session Management in AGET: preserving work across agent sessions

By AGET Framework · First pub. 2026-Dec-22 · Updated 2027-Jan-01

You reopen yesterday’s draft in a fresh chat. Was checking the links the last thing you did or the next thing you meant to do?

With AGET’s worker scripts, you can leave the answer in the project. In this example you write “Draft prepared. Next: review the draft and check the links.” The next wake-up points to the saved note and the unfinished plan.

A close can report success without writing a new note. Check the close receipt for a new file, read it and compare its name with the one wake-up selects when you return.

**Which wake-up?** This example uses the AGET v3.40.2 worker scripts. The [Existing Projects installer](../existing-project/index.md) in v3.41.1 supplies a different wake command that skips saved notes.

## Switching AI tools

Can you pick up the link check in a different tool? Start with the saved note and the current plan. The worker ignores `sessions/` in Git, so a fresh clone may have the draft but no handoff. [Check access before sharing anything](#applying-the-capability-in-your-own-work).

This guide checks file recovery in a shell. [Resuming Work](../resume-work/index.md) followed four pairs of Codex CLI sessions. Neither exercise tested a handoff between different tools.

In a [separate rule check](../portability/index.md#what-three-tools-did-with-one-added-rule), Claude Code, Codex CLI and Antigravity CLI (`agy`) each named the word required by a project rule. These non-interactive runs left approval behavior untested. Before a headless handoff, check where the tool must stop. OpenCode and desktop apps were outside these trials.

## Why session boundaries matter

The note records what you meant to do. The plan tells you whether that work is still open. Someone might have checked the links since you wrote the note. Read both before deciding where to pick up.

**Before either command**, confirm the project root has its own `.aget/` folder. Have the owner review the scripts, extensions, health checks and manifest checker there. They can run local code. Wake-up can also query GitHub through `gh` with your login. If access or approval is unclear, stop and read only the records you have permission to see.

**Before you leave**, run [wind-down](https://w3id.org/aget/vocab#Termination_Protocol) from the project root with no other writer closing the session. A matching file in `sessions/session_*.md` modified in the last 30 minutes can cause a skip. Look for a new filename in the close receipt and read that file. If there is no new file, preserve the next step in an approved project record before leaving. Avoid `--force`. It bypasses the writer lock as well as the recent-note check.

**When you return**, run [wake-up](https://w3id.org/aget/vocab#Initialization_Protocol) from the project root. It selects the most recently modified matching note, so editing an older file can put it first. Compare the source filename with your receipt. Resolve any mismatch before proceeding. The summary lists up to ten items by default and can omit work. Check the current plan and your authority to continue.

The [AGET Session Specification, version 1.3.0](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md), defines procedures for initialization, context recovery, scope validation, finalization and handoff. Those procedures support a longer-lived human–AI collaboration. The architecture lets the project retain actionable context between sessions without requiring a particular AI vendor's transcript format to be the sole source of continuity.

## What the capability comprises

Session Management brings together several pieces of AGET. Each serves a distinct purpose during the lifecycle. The CAP-SESSION identifiers are requirement numbers in the session specification.

- **Wake-up.** Establish identity, framework version and relevant project context. The shipped script can display the unfinished work found in the most recent session note. [CAP-SESSION-001](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md?plain=1#L160-L171).
- **Context recovery.** Recover prior decisions and relevant knowledge, including handoffs and the project's knowledge base. The agent can review the appropriate source when the work requires it. [CAP-SESSION-002](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md?plain=1#L192-L202).
- **Scope validation.** Recheck the purpose of the session when responsibilities expand, and defer execution that exceeds the approved scope. [CAP-SESSION-003](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md?plain=1#L226-L236).
- **Wind-down and handoff.** Inspect health, outstanding project plans and working-tree changes. Where a handoff is required, write a [session document](https://w3id.org/aget/vocab#Session_Document) naming the outstanding work and any supplied notes. [CAP-SESSION-004–006](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md?plain=1#L257-L332) and [CAP-SESSION-012](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md?plain=1#L421-L434).
- **Session enrichment.** The released close-session skill composes the wind-down procedure with triage, provenance recording and additional retrospective context. The [v3.40.2 close-session instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-close-session/SKILL.md?plain=1#L51-L73) use `--force` and can lead to a Git commit. The example below runs the scripts directly and leaves `--force` off. [CAP-SESSION-013](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md?plain=1#L436-L452).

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

**Check the [local code and access requirements](#why-session-boundaries-matter) first.** Run wind-down from the project root. Its first check looks for `sessions/session_*.md` under the current working folder, even if you specify a different project with `--dir`. Running from a child folder can miss a recent note at the root. Use lowercase `session_` and `.md`. Wake-up accepts an uppercase prefix that the close check can miss. Even editing an older matching note can trigger a 30-minute skip with exit code 0.

**Avoid `--force`.** It bypasses both the recent-note check and the lock that normally prevents two writers from closing at once. If another writer holds the lock, stop and coordinate with that writer. Forcing a close cannot make the script save notes without a pending plan. With an open plan, the script attempts to create a fresh file and adds a suffix such as `_2` if the name is taken. Read the resulting file.

Wake-up reads `## Pending Work` from the most recently modified matching note. Use one dash bullet per step. In a check with twelve bullets it returned ten and flagged truncation. With two numbered steps it showed only the first and gave no warning. An empty section can leave the ordinary display blank even when `pending_work.source` in JSON names the file. Open the selected note and compare it with the current plans.

### Knowledge and runtime context

The knowledge base, including evolution records (saved lessons and decisions) and other project documentation, carries reusable learning across many sessions. At context recovery an agent can retrieve relevant precedents and decisions as needed. Its current conversation may also contain a runtime-specific context window, messages and tool results. Project-level knowledge and session history, however, are represented in files that can be inspected separately from the vendor's conversation.

This separation creates a useful recovery route even if the original transcript is unavailable. A fresh agent with the project can read a handoff, look up its plan and continue within the human's approved scope. It still has to reason about the present state: a file's presence alone cannot guarantee complete memory or accurate interpretation. The actual tool's transcript retention, conversation-resume features and context restoration are additional runtime concerns.

## Lifecycle: from start to handoff and recovery

![Sequence diagram showing a first agent session invoking wake-up, updating a project, invoking wind-down to create a handoff, then a fresh session retrieving that handoff and consulting the plan](lifecycle.png)

*Figure 2. AGET session lifecycle. The durable handoff joins two distinct sessions. The last step is the receiving agent's work: it reads the current sources and confirms its next action.*

The lifecycle has four practical stages.

1. **Start.** A human initiates work, and the agent invokes wake-up. Identity, version and the recent pending-work summary establish the starting point. The agent checks the mandate (the work you have authorized it to do) and the current plan.
2. **Work.** The agent and human take decisions, change project artifacts and update the plan. A plan reference is useful only if its contents reflect the state of the work. Important outcomes and explicit deferrals belong in durable project records.
3. **Close.** Save decisions and approvals in the project first. A recent matching note can cause a skip. Check for another writer before closing from the root. Look for a new filename in the receipt and read that file. If none was written, keep a durable record of what remains.
4. **Recover.** A later session invokes wake-up against the same persistent project. The source note and pending-work list tell the receiving agent where to look. It reads the notes and plan, inspects the actual work and decides with the human what to do next.

## End-to-end demonstration: leave work and recover it

This exercise runs the v3.40.2 worker scripts in a simulated project. It checks whether the open plan appears, the completed plan stays off the list and the text you supplied survives. Recovering a chat or asking an assistant to carry out the work are separate questions. [Resuming Work](../resume-work/index.md) describes an assistant trial.

[Watch the v3.40.2 worker scripts save and reopen a note](https://www.youtube.com/watch?v=1LHiadiU1aw). Pause at 0:59. Do both file paths match?

**Checked with public downloads.** Check both the close receipt and the saved note before relying on a handoff. [See the internal check](#internal-check).

### What the example changes

Use a disposable environment with Git, Bash, Python 3.10 or later and access to the public worker repository. The earlier run used macOS and Python 3.14.8. The script contacts GitHub, checks the release commit and runs code from that checkout. It creates two synthetic plans, a session note and JSON receipts. Git and Python may also use user configuration and caches. Use an environment without personal project files or credentials. No AI account is needed.

Each wake-up can also use the GitHub CLI (`gh`) to request the latest AGET release using your GitHub login. The release query does not send project files. It may retry. Keep credentials out of this exercise.

To change this lookup in a project you manage, get approval and save the original configuration first. Record whether each file existed. Restore those settings after the check. If you created a file, remove it only after verifying it still contains just your change. Stop and ask the owner if anything else has changed. In the v3.40.2 worker’s `.aget/config.json`, set `show_release_currency` to `false` inside `wake_up`. If the file is missing, its complete contents can be `{"wake_up":{"show_release_currency":false}}`. Preserve other settings. Use the JSON value `false` without quotes. Invalid JSON or the string `"false"` can leave the lookup active. In the v3.40.2 supervisor template, also set `enabled` to `false` in the top-level `release_discovery` object in the same file. These settings affect only the release lookups. Local programs can still run. Read any warnings even when the command exits successfully.

### How the check works

Before running the v3.40.2 worker example, review [what the example changes](#what-the-example-changes). Use a disposable environment without credentials. The scripts contact GitHub and can use an existing GitHub CLI login.

1. Start with a new copy and confirm wake-up sees no pending items.
2. Create one open and one completed plan. Both must exist for the comparison to mean anything.
3. Close once. Check the receipt for the new note. A skipped close can return success while printing a message instead of JSON.
4. Start another wake-up process. Check its source path, the exact pending list and the saved content.

The steps belong in one Bash script. Running individual lines interactively can let a later command proceed after a failed prerequisite. Use a new disposable environment for every retry. If isolation or permission to contact GitHub is uncertain, stop. After reviewing the receipts, discard only the environment created for this example.

If `example.sh` already exists, stop and choose a fresh workspace. Save the complete block as `example.sh` in the disposable workspace. Run it with `bash example.sh`.

Git may print a tag warning ending in “is not a commit!” and a note about a “detached HEAD” while cloning. Both are harmless here. The example checks the exact commit before it goes on.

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

The 12:02 run included a health check, a scan for pending plans, a saved session note and its subsequent discovery. It demonstrates the capability at the AGET script and file level. The supplied notes were written by us to construct the fixture; the test did not evaluate an AI model's ability to summarize a real conversation or act on the restored context. [Resuming Work](../resume-work/index.md) describes four separate pairs of Codex CLI 0.180.0 sessions on v3.41.1. In each pair the second session named and did the open step in a simulated project. Claude Code was not tried in those pairs. The run also does not show that release v3.40.2 has been used successfully by a live agent or fleet (a group of agents managed together).

## Applying the capability in your own work

The worker template's [quick start](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/README.md#quick-start) clones the default branch. For the v3.40.2 example, use the [pinned download and revision check](#how-the-check-works) instead. For separate working copies and a shared project, see [Several Agents](../several-agents/index.md).

**Before running either script**, confirm the root has its own `.aget/` folder. Ask the owner to check the [local code and GitHub access](#why-session-boundaries-matter), including extensions, health checks and the manifest checker. Stop if you cannot confirm that access is approved.

For the v3.40.2 worker, review [the 30-minute guard and the ten-item summary](#plans-and-session-history). Save decisions, supporting files, deferrals, approvals and outstanding work in authorized project records before closing. Start at the root and check for other writers. Read the close receipt and open the named note. With no recognized open plan, `--notes` can appear in JSON without a saved file. If the guard skips a close or the lock is held, preserve the handoff in an approved record and resolve the cause with the owner. Leave `--force` off.

On return, compare the wake-up source with the name you recorded. Reconcile any difference before continuing. Check the current plans, including newly opened work and anything the summary may have omitted. Read the handoff and relevant artifacts, and ask the receiving agent to state the next authorized action and uncertainties. If the note and current plan disagree, resolve the discrepancy with the responsible person.

When switching assistants, machines or execution modes, verify that the intended receiver can read the approved note, plan and underlying files. The worker template ignores `sessions/` in Git. A fresh clone alone may lack the handoff. Before any transfer confirm the recipient and scope, remove private details they do not need, and use your project's approved sharing process. If access or permission is unclear, stop and consult the owner.

For a new CLI, desktop or headless setup, [check the limits of the tool trials](#switching-ai-tools). Verify instruction loading, skill discovery, required connections and whether approval and stop controls still apply. Keep the work on hold until the receiving setup has the controls it needs.

### Design trade-offs and limitations

- **Discovery vs complete context.** Wake-up extracts a bounded summary from the most recently modified session note. It can truncate a long list, and a newly modified old note may affect which source is selected. Read the full handoff and current plan when completeness matters.
- **Persistence vs correctness.** A durable file can preserve incomplete, stale or incorrect information. Context recovery requires source checks and applicable authority before executing consequential work.
- **Project continuity vs runtime continuity.** The demonstration exercised released project lifecycle commands. Vendor transcript discovery, full transcript availability, and the ability to resume that exact conversation require independent checks specific to the harness.
- **Recent notes and concurrent writers.** Run from the root. A recent `sessions/session_*.md` can trigger a successful skip. Check `session_file` in JSON or `Session Note` in the ordinary summary. Open it and confirm that it records this close.
- **Structural vs semantic validation.** The completed-plan control and 14/14 health checks establish the observed behavior of this fixture. They do not show that a fresh AI model can recover all the human's intent, nor that it did the remaining work correctly.

For a stronger test, compare the receiving agent’s interpretation and completed work with a human-defined expected result across different tools.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer.

The first wake-up listed no unfinished work. The close created a note with the supplied text and only the open plan. The next wake-up selected that exact note. The completed plan existed and stayed off the list.

Three separate checks explain why you should read the saved file. With no open plan, the close echoed the notes in JSON and saved no note. A second close immediately after a successful one returned zero, printed a skip message and left the note unchanged. Swapping the modification times of two notes changed which one wake-up read. It showed ten of twelve tasks from the longer note and marked the list as truncated. These checks did not measure the precise time boundary or test a tie.

## References and implementation

**Why might a handoff be missing?**

Start with the close receipt. Does it name a new file? Open that file and compare its name with the one wake-up selected.

- **No new file.** The [wind-down script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/wind_down.py#L855-L862) can skip a save when a matching note changed in the last 30 minutes.
- **Different file or missing item.** The [wake-up script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/wake_up.py#L280-L338) picks the most recently modified matching note and lists up to ten items by default.
- **Missing in a fresh clone.** Check whether the note ever entered Git. [Git’s ignore checker](https://git-scm.com/docs/git-check-ignore) can show which rule matches that path.

**Which version?** See the [v3.40.2 worker](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), [Session Specification v1.3.0](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md) and [release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).

**What carries over?** The [session document](https://w3id.org/aget/vocab#Session_Document) records the handoff. GM-RKB, an affiliated knowledge base, distinguishes a [software session](https://www.gabormelli.com/RKB/Software_Session) from the [protocol](https://www.gabormelli.com/RKB/Session_Protocol) governing its start and end. [AGET’s architecture views](https://github.com/aget-framework/aget/blob/v3.40.2/docs/architecture/grounded-views-2026-10-08/README.md) distinguish the working copy from the runtime.

**Related work.** [Parnin and Rugaber (2011)](https://chrisparnin.me/pdf/parnin-sqj11.pdf) studied how programmers resume interrupted work. [Anthropic (2025)](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) describes a coding agent using a progress file and Git history. Neither evaluated these worker scripts.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

**Earlier checks.** The figures illustrate the release behavior. The example uses public Apache-2.0 source. A separate AI operator ran the original example and reviewers checked the text. The authoring agent repeated the exercise for December 26. The December 29 revision used a December 26 local replay and separate text review. The December 25 handoff, exit-code replay and December 30 check are described above.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

The [AGET issue tracker](https://github.com/aget-framework/aget/issues) is public. Share a correction only if authorized. Give the page, version, expected result and observed difference using a synthetic example. Leave out private notes, paths, transcripts and credentials. If unsure, stop and consult the project owner privately.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes. Noted that Git’s tag warning is harmless here.
- **2026-Dec-30** · Added an explicit check that the saved note is in `sessions/` and showed how a skipped close can return success.
- **2026-Dec-29** · Clarified when wind-down saves the supplied notes.
- **2026-Dec-26** · Switched the worker exercise from v3.40.0 to v3.40.2 and checked that the temporary path is nonempty.
- **2026-Dec-24** · Moved into the temporary folder before downloading. A failed download could previously leave later commands running in your starting folder.
