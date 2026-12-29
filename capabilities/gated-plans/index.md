# Gated Plans in AGET: checking a plan before it starts and before it closes

By AGET Framework · December 26, 2026 · updated December 29, 2026

You can write a plan in which each step has its own test and its own decision point. AGET is a public set of templates and scripts for work with AI coding agents; two of its scripts check such a plan. One reports a step with no written test, the other a plan that is not ready to close because a step is still marked open. Both checks miss some ways of writing a step, so write each step as shown under "How it works". The example checks three small plans, two of which should be refused at some point. It does not show that an AI agent obeys a plan, or that a person really gave the approval a plan records.

## What you can do

An AI coding agent can do a lot of work between two messages from you. Two questions then matter: what was it allowed to do, and where should it have stopped? AGET keeps the answers in project files:

- **Scope.** State what the agent may decide alone and what needs approval.
- **Gates.** Split larger work into gates. Each gate has an objective, deliverables, tests and a decision point, where a person is meant to say GO or NOGO.
- **Checks.** Run a script on the plan before work starts, and another before the plan is marked complete.

The scope part is written guidance. The plan part has scripts behind it. The example runs the plan check and the closing check.

## How it works

**Scope files.** The worker template, a starter project that you copy, has a [charter](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/governance/CHARTER.md) and a [scope boundaries file](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/governance/SCOPE_BOUNDARIES.md). The second one has a table of decisions. For example, task execution is "Autonomous", while external communication "Requires approval". The [create-project skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-create-project/SKILL.md) tells the agent to read this file before it starts a plan, and to warn if the topic does not fit. We searched the Python and shell files of the core and of the 13 templates. Those that name the file check that it exists or write one; we found none that compares actual work with it.

**Plan format.** The [project plan specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_PROJECT_PLAN_SPEC.md) says what a plan and a gate contain. It requires every gate to have [verification tests](https://w3id.org/aget/vocab#Verification_Test) and a decision point. Write the tests under a bold `**Verification Tests**` line: the plan check does not see the heading form that the specification shows (see below).

**Plan check.** [`validate_project_plan.py`](https://github.com/aget-framework/aget/blob/v3.40.2/verification/validate_project_plan.py) reads a plan and reports missing parts. With `--strict`, a gate without tests is an error. Without `--strict`, it is a warning. A missing decision point is a warning in both cases. This script is in the core repository, `aget-framework/aget`. None of the 13 templates ships it; all 13 ship the closing check below.

**Closing check.** [`close_gate_check.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/close_gate_check.py) looks for signs that a plan is unfinished, such as a gate that is still pending. The script reports and returns an exit code; it does not lock the plan. The template's [close-project skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-close-project/SKILL.md) tells the agent to run it before changing the plan's status.

**How to write a step.** Keep the headings and bold labels of this form exactly and put in your own words and test; a step written another way can pass unchecked. This is a whole small plan with one step; write the next step in the same form, as `## Gate 2: ...`:

````markdown
# PROJECT_PLAN: Write the guide

**Plan_Status**: In Progress

## Executive Summary

Draft the guide.

## Gate 1: Draft the guide

**Objective**: Draft the guide
**Status**: Pending

Deliverables:

1. The draft in guide.md

**Verification Tests**

```
test -s guide.md
# Expected: exit code 0
```

**Decision Point**: GO or NOGO from the owner
````

The test in this step, `test -s guide.md`, succeeds when the file exists and is not empty. When the step is done, change `Pending` to `Complete`. Keep the three parts above the step: without the title or the summary the plan check reports an error, and without the `**Plan_Status**` line the closing check refuses the plan even when every step is complete. The plan check also names recommended parts that this small plan leaves out, such as an owner and a rollback; those are only warnings.

Keep the colon after the bold marks; `**Gate_Status**: Pending` works too. In our runs the closing check let an open step pass when its status read `**Status:** Pending` (the form the specification writes) or `Planned`, stood in a list item or below a sub-heading, or was missing, and when the heading read `## Gate 2 Publish`. The plan check did not see a gate headed `## Gate 2 - Publish`, `## Gate 2 Publish` or `### Gate 2: Publish`: with no test, each passed `--strict`.

**Gate log.** The core repository also has [`run_gate.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/run_gate.py), which records finished gates and can refuse a gate when the earlier one you name has no pass on record. We read this script but did not use it in the example.

## Try it

You need a terminal with bash or zsh, Git, Python 3.9 or later and an internet connection; the example takes about 20 MB of disk. We ran it on macOS with Python 3.14.8 and 3.9.6; we did not try Linux. The example needs no Python packages, API key or AI model. It uses AGET release v3.40.2 (core commit `9f940004`). The example writes its files in one temporary folder. `echo "$work"` prints its name; if you run the blocks from a file, make that the last line of the file. When you are done, type `cd ~` and delete that folder. Apple's `/usr/bin/python3` also caches compiled files in `~/Library/Caches`.

The first block clones the core repository and writes three versions of the same plan. The plan has two gates: draft a guide, then publish it.

- `waiting`: the draft is complete and publishing is pending.
- `untested`: the same, but the publishing gate has no test.
- `finished`: both gates are marked complete.

Run both blocks in order in one terminal session. On a Mac, paste into zsh, or save the blocks to a file and run it: the bash that comes with macOS can garble a paste of more than about 1,000 characters. Do not add `set -e` to that file: two of the checks are meant to fail.

```bash
work=$(mktemp -d)
cd "${work:?}"
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "${work:?}/aget"
cd "${work:?}/aget"

python3 - "${work:?}" <<'PY'
import sys
from pathlib import Path

fence = "`" * 3

def gate(number, title, status, tested):
    tests = (f"**Verification Tests**\n\n{fence}bash\ntest -s guide.md\n"
             f"# Expected: exit code 0\n{fence}\n\n") if tested else ""
    return (f"## Gate {number}: {title}\n\n"
            f"**Objective**: {title}\n**Status**: {status}\n\n"
            f"Deliverables:\n\n1. {title}\n\n{tests}"
            "**Decision Point**: GO or NOGO from the project owner\n\n")

def plan(second_status, tested=True):
    return ("# PROJECT_PLAN: Publish the user guide\n\n"
            "**Version**: 1.0.0\n**Date**: 2026-12-23\n**Owner**: guide-owner\n"
            "**Plan_Status**: In Progress\n\n"
            "## Executive Summary\n\n"
            "Draft the guide, then publish it when the owner says GO.\n\n"
            "## Success Criteria\n\nThe guide is published.\n\n"
            "## Risk Assessment\n\nRollback: take the page down.\n\n"
            + gate(1, "Draft the guide", "Complete", True)
            + gate(2, "Publish the guide", second_status, tested))

plans = {
    "waiting": plan("Pending"),
    "untested": plan("Pending", tested=False),
    "finished": plan("Complete"),
}
for folder, text in plans.items():
    target = Path(sys.argv[1]) / folder
    target.mkdir()
    (target / "PROJECT_PLAN_guide.md").write_text(text)
PY
```

The second block runs the plan check on the first two plans. It then asks the closing check whether the `waiting` and `finished` plans may start closing as complete. This is the first of two closing checks (`--phase entry`); the second (`--phase exit`) runs after you have written a closing record. This page does not show it; the close-project skill named above does.

```bash
python3 -B verification/validate_project_plan.py --strict \
  "$work/waiting/PROJECT_PLAN_guide.md" > "${work:?}/accepted.txt"; accepted=$?
python3 -B verification/validate_project_plan.py --strict \
  "$work/untested/PROJECT_PLAN_guide.md" > "${work:?}/rejected.txt"; rejected=$?
python3 -B scripts/close_gate_check.py --phase entry --disposition Complete \
  "$work/waiting/PROJECT_PLAN_guide.md" > "${work:?}/early.txt"; early=$?
python3 -B scripts/close_gate_check.py --phase entry --disposition Complete \
  "$work/finished/PROJECT_PLAN_guide.md" > "${work:?}/ready.txt"; ready=$?

grep -o 'Gates missing.*' "$work/rejected.txt"
grep -ohE 'close-gate: (PASS|BLOCK)' "$work/early.txt" "$work/ready.txt"
echo "exit codes: $accepted $rejected $early $ready"

if [ "$accepted $rejected $early $ready" = "0 1 2 0" ]; then
  echo "PASS: plan with tests accepted; gate without a test rejected; early close blocked; finished plan cleared."
else
  echo "FAIL: unexpected exit codes"
  false
fi
```

### Expected output

Observed on December 26, 2026 with Python 3.14.8 and 3.9.6 on macOS, in bash and zsh, each from an empty folder (exit code 0 each time).

```text
Gates missing Verification Tests: ## Gate 2: Publish t
close-gate: BLOCK
close-gate: PASS
exit codes: 0 1 2 0
PASS: plan with tests accepted; gate without a test rejected; early close blocked; finished plan cleared.
```

Git may also print a tag warning and a note about a "detached HEAD" while cloning. They are harmless here.

The scripts print more than this. The commands save the full output in the temporary folder and show only the lines that matter. The plan check shortens the gate title itself.

The two refusals are the point of the example. The plan check returned 1 because the publishing gate had no test. The closing check returned 2 because publishing was still pending. The same closing check returned 0 once both gates said `Complete`.

For your own plan, run the same two commands with the full path of your file, in the folder of the `aget` copy. Pasted blocks leave you there; after a run from a file, first type `cd "NAME/aget"`, with the printed folder for `NAME`.

```text
python3 -B verification/validate_project_plan.py --strict "/path/to/your/plan.md"
python3 -B scripts/close_gate_check.py --phase entry --disposition Complete "/path/to/your/plan.md"
```

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| Plan with tests accepted | The strict plan check reported no error for one small plan. It also warned, wrongly, that the plan is marked complete; ignore that here ("That every warning is right" below says why). |
| Plan with a gate that has no written test rejected | Removing one gate's tests changed the exit code from 0 to 1. |
| Early close blocked | One pending gate was enough for the closing check to return 2. |
| Finished plan cleared | With both gates marked complete, the closing check let closing start (0). |

**Not shown**

- That the checks see every gate and every open step. The forms listed under "How it works" passed in our runs, among them the specification's own `**Status:** Pending`.
- That the sample plan meets the specification. It holds what these two scripts require; the specification also asks for things such as a checklist in each gate.
- That the work was done. The scripts read the plan's text. They do not run the tests written in it. Changing the word `Pending` to `Complete` is all that separates the `waiting` plan from the `finished` one.
- That a person said GO. The scripts do not check who made a decision.
- That an agent is forced to use these scripts. The template's close-project skill tells it to run the closing check; no template skill names the plan check. The worker template's [settings file](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/settings.json) registers one hook, which is for something else, so nothing there stops a direct edit of a plan.
- That a plan written exactly as the specification shows will pass. The specification writes `### Verification Tests` as a heading. The plan check looks for the bold text `**Verification Tests**`, so a plan in the specification's form fails with `--strict`. All three plan templates in the core repository also fail the strict check as shipped: [one](https://github.com/aget-framework/aget/blob/v3.40.2/templates/PROJECT_PLAN_TEMPLATE.md), [two](https://github.com/aget-framework/aget/blob/v3.40.2/templates/TEMPLATE_PROJECT_PLAN.md) and the [research plan](https://github.com/aget-framework/aget/blob/v3.40.2/templates/poc/RESEARCH_PROJECT_PLAN.template.md).
- What closing itself needs. The closing check has a second phase, for after the closing record is written; the example does not run it.
- That every warning is right. The plan check uses the first `**Status**:` line it finds. In this example that line belongs to the first gate, so the saved output wrongly warns that the plan is marked complete.
- How to add AGET to a project you already have. The two commands for your own plan work without that.
- Use by a live [Aget agent](https://w3id.org/aget/vocab#Aget_Agent) or a group of agents. The example uses sample plans in a disposable folder.

## Sources and further reading

- [Project plan specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_PROJECT_PLAN_SPEC.md). Its own enforcement table still lists the plan check as "Planned" for the format and gate rules, although the script is in the release.
- [Plan check](https://github.com/aget-framework/aget/blob/v3.40.2/verification/validate_project_plan.py), [closing check](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/close_gate_check.py) and [gate log script](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/run_gate.py).
- [Worker scope boundaries](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/governance/SCOPE_BOUNDARIES.md) and [charter](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/governance/CHARTER.md).
- [AGET core at v3.40.2](https://github.com/aget-framework/aget/tree/v3.40.2), commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`, and [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).

## Feedback and corrections

If you find an error or cannot reproduce the result, [open an issue](https://github.com/aget-framework/aget/issues) with the page URL, tag, Python version and observed result.

## Additional acknowledgements

Drafted with Claude Code for AGET Framework. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. Before publication, the AI agent that prepared this guide ran the example as written in bash and zsh. An AI reviewer that did not write this page ran its commands on December 25, 2026, on macOS in bash and zsh, and got the printed output. Separate AI reviewers checked the text for accuracy, rights and readability. The update of December 29 adds a step to copy and the commands for your own plan, and makes several sentences plainer; for it, an AI agent ran the example again on December 26, on a local copy of the public release, and a separate AI reviewer read the changed sentences.
