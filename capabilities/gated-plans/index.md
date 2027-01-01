# Gated Plans in AGET: checking a plan before it starts and before it closes

By AGET Framework · First pub. 2026-Dec-26 · Updated 2027-Jan-01

An agent says the project is finished. The plan still shows one step waiting for a decision. Who gets to call the work complete?

An AGET plan puts a test and a decision point beside each stage of work. In this exercise one check spots a missing test section. Another reports `BLOCK` for a sample plan with an open stage. Both scripts read the plan’s text. You still need to see the work, the test results and the owner’s decision.

**What was tested.** Two AGET v3.40.2 core scripts check three sample plans. The v3.40.2 worker template supplies the scope and closure instructions.

## What you can do

An agent can do a lot between two messages from you. Agree in advance where it should stop and who can authorize the next step. Record three things in the project:

- **Scope.** State what the agent may decide alone and what needs approval.
- **Gates.** Split larger work into gates. Each gate has an objective, deliverables, tests and a decision point, where a person is meant to say GO or NOGO.
- **Checks.** Use the owner’s approved checks before starting work and again before marking the plan complete.

The scope part is written guidance. The plan part has scripts behind it. The example runs the plan check and the closing check.

## Switching AI tools

Will the next assistant stop at the same gate? A written plan gives it the decision point. The two scripts below only report what they find in the plan. Neither can stop a tool from making a change.

Before a desktop or headless run, confirm who can approve the next step and how the tool pauses for that approval. If you cannot verify the stop, leave the step pending. [Reading a project rule](../portability/index.md#what-three-tools-did-with-one-added-rule) is a separate test.

## How it works

**Scope files.** The worker template, a starter project that you copy, has a [charter](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/governance/CHARTER.md) and a [scope boundaries file](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/governance/SCOPE_BOUNDARIES.md). The second one has a table of decisions. For example, task execution is "Autonomous", while external communication "Requires approval". The [create-project skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-create-project/SKILL.md) tells the agent to read this file before it starts a plan, and to warn if the topic does not fit. The original authors report searching the Python and shell files of the core and 13 templates. They found checks for the presence of the file and code to write it. Their search found no comparison of actual work with those boundaries.

**Plan format.** The [project plan specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_PROJECT_PLAN_SPEC.md) says what a plan and a gate contain. It requires every gate to have [verification tests](https://w3id.org/aget/vocab#Verification_Test) and a decision point. Write the tests under a bold `**Verification Tests**` line: the plan check does not see the heading form that the specification shows (see below).

**Plan check.** [`validate_project_plan.py`](https://github.com/aget-framework/aget/blob/v3.40.2/verification/validate_project_plan.py) looks for a bold test label and a recognized fenced block somewhere in each gate it detects. It can accept an unrelated block. Missing either part is an error with `--strict` and a warning otherwise. A missing decision point is a warning in both modes. The example uses the core repository for both checks.

**Closing check.** [`close_gate_check.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/close_gate_check.py) looks for signs that a plan is unfinished, such as a gate that is still pending. The script reports and returns an exit code; it does not lock the plan. The template's [close-project skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-close-project/SKILL.md) tells the agent to run it before changing the plan's status.

**How to write a step.** This is a minimal illustration of the format the scripts recognize. It omits parts required for a real plan, including a checklist. Keep the headings and bold labels in this form. The next step would begin with `## Gate 2: ...`.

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

The sample test, `test -s guide.md`, checks for a path of nonzero size. You still need evidence that it is the intended file and that its contents meet the objective. For real work, the owner should check the results and decision record before accepting a change of status. The example uses a title, an executive summary and a separate `**Plan_Status**` line. The plan check treats a missing owner or rollback as a warning.

Keep the colon after the bold marks; `**Gate_Status**: Pending` works too. In our runs the closing check let an open step pass when its status read `**Status:** Pending` (the form the specification writes) or `Planned`, stood in a list item or below a sub-heading, or was missing, and when the heading read `## Gate 2 Publish`. The plan check did not see a gate headed `## Gate 2 - Publish`, `## Gate 2 Publish` or `### Gate 2: Publish`: with no test, each passed `--strict`.

**Gate log.** The core repository also has [`run_gate.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/run_gate.py), which records finished gates and can refuse a gate when the earlier one you name has no pass on record. We read this script but did not use it in the example.

## Try it

**Checked with public downloads.** Read each diagnostic alongside its exit code. Two reports include a misleading completion warning. [See the internal check](#internal-check).

The exercise requires a fresh disposable environment with its own home, temporary storage and Git configuration, no mounted projects, shared caches, credentials or custom hooks. Use only approved public downloads. If you cannot verify those conditions, stop. After a failure, abandon the environment and start fresh. After inspecting the results, discard it. This keeps downloads, temporary files and caches separate from your work.

The earlier example used macOS, Python 3.14.8 and 3.9.6, bash and zsh. Linux was untested. The script uses Bash, Git, Python 3.14.8 and GitHub access. It requires no additional Python packages, API key or AI model. Allow space for a checkout, three plans, caches and four output files.

The script clones AGET core v3.40.2 and checks its revision. It then creates three versions of a two-gate plan to draft a guide and publish it. No guide is published.

- `waiting`: the draft is complete and publishing is pending.
- `untested`: the same, but the publishing gate has no test.
- `finished`: both gates are marked complete.

This is one script to save and run as a file in the empty environment. The setup stops on error. The checks handle the two expected refusals explicitly. The last two commands test entry to closure. The [close-project skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-close-project/SKILL.md) describes a later exit check after a closing record exists.

If `example.sh` already exists, stop and choose a fresh workspace. Save the complete block as `example.sh` in the disposable workspace. Run it with `bash example.sh`.

```bash
set -eu
work=$(mktemp -d)
test -n "$work" && test -d "$work" || exit 1
printf 'Exercise directory: %s\n' "$work"
cd "${work:?}"
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "${work:?}/aget"
test "$(git -C "$work/aget" rev-parse HEAD)" = 9f9400043656bdb69db707cba0bd1afbf0fb366a
changes=$(git -C "$work/aget" status --porcelain)
test -z "$changes"
cd "$work/aget"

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

plan_check() {
  python3 -B verification/validate_project_plan.py --strict "$work/$1/PROJECT_PLAN_guide.md"
}
close_check() {
  python3 -B scripts/close_gate_check.py --phase entry --disposition Complete \
    "$work/$1/PROJECT_PLAN_guide.md"
}
plan_check waiting > "$work/accepted.txt"
accepted=$?
rejected=0
plan_check untested > "$work/rejected.txt" || rejected=$?
test "$rejected" = 1
grep -F 'Gates missing Verification Tests: ## Gate 2: Publish' "$work/rejected.txt" >/dev/null
early=0
close_check waiting > "$work/early.txt" || early=$?
test "$early" = 2
grep -F 'close-gate: BLOCK' "$work/early.txt" >/dev/null
grep -F 'Gate 2: Publish the guide -> Pending' "$work/early.txt" >/dev/null
close_check finished > "$work/ready.txt"
ready=$?
grep -F 'close-gate: PASS' "$work/ready.txt" >/dev/null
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

### Output of the earlier example

On December 26, 2026 the earlier example returned 0 on macOS with Python 3.14.8 and 3.9.6 in bash and zsh. That replay used local copies. Its output follows. The revised script adds the exercise directory and checks individual diagnostics. The [internal check](#internal-check) covers the newer script.

```text
Gates missing Verification Tests: ## Gate 2: Publish t
close-gate: BLOCK
close-gate: PASS
exit codes: 0 1 2 0
PASS: plan with tests accepted; gate without a test rejected; early close blocked; finished plan cleared.
```

A detached HEAD is normal for a tag checkout, and so is a tag warning ending in “is not a commit!”. Stop if Git fails or the revision differs.

Read all four output files before interpreting the result. The plan check shortens the gate title. Confirm that the refusal in `early.txt` identifies the pending publishing gate. If the reason is missing or differs, treat the result as inconclusive even if the script prints PASS.

The two refusals are the point of the example. The plan check returned 1 because the publishing gate had no test. The closing check returned 2 because publishing was still pending. The same closing check returned 0 once both gates said `Complete`.

For your own plan, compare the written gate labels, tests, deliverables and approvals with the example. Keep private project files out of the exercise. Ask the project owner for the approved local checking and closure procedure. When switching AI tools, the plan text travels. [Portability](../portability/index.md) shows how a file check passed while Codex CLI 0.180.0 listed none of the three skills checked. Check skill discovery, permissions and actual stops again in the intended mode before relying on them.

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
- That an agent is forced to use these scripts. The template's close-project skill calls for the closing check. The [worker settings file](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/settings.json) registers a prompt capture hook. This supplies no evidence that an unattended process will stop before editing a plan.
- That a plan written exactly as the specification shows will pass. The specification writes `### Verification Tests` as a heading. The plan check looks for the bold text `**Verification Tests**`, so a plan in the specification's form fails with `--strict`. The authors also reported strict-check failures for the three shipped core templates, [PROJECT_PLAN_TEMPLATE.md](https://github.com/aget-framework/aget/blob/v3.40.2/templates/PROJECT_PLAN_TEMPLATE.md), [TEMPLATE_PROJECT_PLAN.md](https://github.com/aget-framework/aget/blob/v3.40.2/templates/TEMPLATE_PROJECT_PLAN.md) and the [research plan](https://github.com/aget-framework/aget/blob/v3.40.2/templates/poc/RESEARCH_PROJECT_PLAN.template.md).
- What closing itself needs. The closing check has a second phase, for after the closing record is written; the example does not run it.
- That every warning is right. The plan check uses the first `**Status**:` line it finds. In this example that line belongs to the first gate, so the saved output wrongly warns that the plan is marked complete.
- How to install AGET or validate a live project with its own policies.
- Use by a live [Aget agent](https://w3id.org/aget/vocab#Aget_Agent) or a group of agents. The example uses sample plans in a disposable folder.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer.

The four checks returned 0, 1, 2 and 0 in order. The second identified the missing test in Gate 2. The third reported `BLOCK` and returned 2 because publishing was still pending. That check did not lock the plan or change its status. Both strict reports also warned that the plan was marked complete even though it was in progress. Read the specific diagnostic before deciding what needs to change.

## Sources and further reading

**Who can stop the next step?**

[GitHub’s required reviewers](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#required-reviewers) can hold a deployment job that uses a protected environment until a reviewer approves it. Availability depends on the plan and repository. The AGET example reads a plan without controlling a deployment.

**AGET sources for this example**

- [Project plan specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_PROJECT_PLAN_SPEC.md). Its own enforcement table still lists the plan check as "Planned" for the format and gate rules, although the script is in the release.
- [Plan check](https://github.com/aget-framework/aget/blob/v3.40.2/verification/validate_project_plan.py), [closing check](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/close_gate_check.py) and [gate log script](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/run_gate.py).
- [Worker scope boundaries](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/governance/SCOPE_BOUNDARIES.md) and [charter](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/governance/CHARTER.md).
- [AGET core at v3.40.2](https://github.com/aget-framework/aget/tree/v3.40.2), commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`, and [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

AGET Framework handles corrections through [AGET issues](https://github.com/aget-framework/aget/issues). Issues are public. Share only approved synthetic results, the guide URL, tag and Python version. Keep plans, logs and private paths out of the report. If permission is unclear, do not post.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

**Earlier checks.** The example uses public Apache-2.0 source. The authoring agent ran it in Bash and zsh. A separate AI reviewer obtained the original output on macOS in both shells on December 25. Other reviewers checked accuracy, rights and readability. A local December 26 replay and a separate reading informed the December 29 version.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes. Noted that Git’s tag warning is harmless here.
- **2026-Dec-30** · Added checks for the reasons behind both refusals and replaced the commands for private plans with advice to follow the owner’s procedure.
- **2026-Dec-29** · Added a sample gate showing the headings and labels the scripts recognize.
