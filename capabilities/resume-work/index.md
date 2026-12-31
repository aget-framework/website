# Resuming Work in AGET: leaving a note and asking the next session to take it up

By AGET Framework · First pub. 2026-Dec-30

Yesterday you asked an AI coding agent to add a late fee to a library program. You left the reminder letter for today. When you start a fresh session and say “wake up”, will the agent know what you left unfinished?

In four completed pairs of Codex CLI sessions on a sample project, the second session named the unfinished step and carried it out when asked. The connection was a note in the project. You’ll see what the script found, what the assistant said and what it actually changed.

**Which setup?** The AGET v3.41.1 worker uses a `## Pending Work` heading. The installer’s wake command skips handoffs. The script exercise runs without AI. The separate session trial used Codex CLI 0.180.0 on macOS. It gives no guarantee for another session or tool. Claude Code was not tried.

## Switching AI tools

Would another assistant act on the same note? The four pairs used Codex CLI at both ends. Before a handoff, confirm [which files the tool can read and what it may do](../session-management/index.md#applying-the-capability-in-your-own-work). If access or approval controls are unclear, stop. The [recorded sessions](#two-sessions-with-codex) show what one setup did.

## What you can do

The first session leaves a file with what happened and what remains. The next session needs access to that file in the same project. The conversation itself need not carry over.

Compare the shell exercise with the recorded sessions.

- **Check the script.** Write a note by hand and run `wake_up.py`. With a heading containing “Pending Work”, its report lists the open step. With the heading “Next steps”, it does not.
- **Check the recorded handoff.** Compare the unfinished work at the [first close](#two-sessions-with-codex) with the next session’s first answer. Which step did the assistant actually take?

These are separate checks. A report that lists the step shows what the script was given. It does not establish that an AI tool read or followed it. Another tool may miss the step.

The example starts with a project made from AGET’s worker template. It also shows why the heading matters: the report lists an open step only under a “Pending Work” heading. The v3.41.1 wind-down instructions ask for that heading. Check the instructions for your release.

[Session Management](../session-management/index.md) shows how to check which note the v3.40.2 worker scripts saved and read. Here the question is what happens when an AI coding tool stops and a new session starts.

## How it works

The worker template supplies instructions for the agent and Python scripts that those instructions name. This guide uses release v3.41.1, worker template commit `e299172d`.

The [wake-up skill file](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.claude/skills/aget-wake-up/SKILL.md) tells the agent to run [`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py). The script selects by modification time. It reads only the newest file in `sessions/` whose name starts with `session_`, in any letter case, and ends in `.md`. It lists the bullet lines, up to ten, under a heading of two number signs that contains “Pending Work”, capitalised so, such as `## Pending Work`; a heading with one or three is not seen, and of a numbered list only the first line is shown. It needs no AI to do this.

The script also asks GitHub, through `gh`, for the newest AGET release. A file `.aget/config.json` with `{"wake_up": {"show_release_currency": false}}` switches that off; the example writes it for its own check and removes it again.

The [wind-down skill file](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.claude/skills/aget-wind-down/SKILL.md) tells the agent to run [`scripts/wind_down.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wind_down.py). It also asks the agent to write a note named `sessions/SESSION_<date>_<title>.md`, with sections such as Objectives, Outcomes and Blockers. It also asks for each open step as a bullet under a heading `## Pending Work`. The recorded first sessions ended with the prompt “wind down”.

The script can write a short note of its own, but only while a plan file in `planning/` is open (its status reads, for example, in progress or blocked). Its “Pending Work” section lists plan file names, not your open step. Since wake-up reads only the newest note, check which note supplies the report.

The template’s [`AGENTS.md`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/AGENTS.md) has a table naming the wake-up and wind-down skills. In the recordings, Codex opened those skill files and ran the scripts when told “wake up” or “wind down”. In that setup Codex CLI did not load them automatically as skills. Check discovery separately in your tool and mode. Claude Code was not recorded or tried here. [Portability](../portability/index.md) compares file checks with the skills Codex CLI listed in v3.40.2 projects.

The worker’s [instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/AGENTS.md?plain=1#L273-L278) ask the assistant to commit only files you staged. The `wind_down.py` script reports Git state. The separate `session_protocol.py wind-down` command can commit staged files. Check what is staged and what your assistant actually did. A session note is also local: the template’s [`.gitignore`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.gitignore) lists `sessions/`. A fresh clone can lack that note. Deleting the folder or cleaning ignored files can lose the only copy.

## Try it

Use a fresh disposable macOS environment with no personal files, credentials, custom hooks or shared Git settings. These commands download and run code from GitHub and make local commits. Stop if you cannot isolate the exercise or verify the source. Use a new environment for each attempt. Keep the sample separate from any real project.

Save both Bash blocks in order as a new `example.sh` in the disposable folder. Leave out the output. Run the whole file with `bash example.sh` or follow the zsh directions below. Stop on any unexpected result. Inspect the sample before discarding the environment. Start fresh after a failure.

**For zsh**, first verify that `TMPDIR` is an absolute path to a writable, private temporary directory inside this disposable environment. If it is unset, shared or uncertain, stop. The shell can otherwise try to create a temporary file outside the environment even when `TMPDIR` is set. Start the script with `TMPPREFIX="${TMPDIR%/}/zsh" zsh -f example.sh`.

You need a terminal with bash or zsh, Git, Python 3.9 or later, internet access for the download and a few MB of disk; `git --version` and `python3 --version` show what you have.

The first draft’s blocks were run on macOS in bash and zsh, with Python 3.14.8 and 3.9.6. Linux and Windows were not tried.

The first block clones the worker template into a new temporary folder. It changes `agent_name` in [`.aget/version.json`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.aget/version.json) and keeps the other lines. It also removes the Git remote `origin`: a clone keeps `origin` pointing at the template, and “sign off” or “all done” can commit staged files and attempt to push. Leave `origin` disconnected throughout the exercise.

The block commits the name change. That explicit commit is part of setting up the example.

```bash
set -eu
set -o pipefail
work=$(mktemp -d)
case "$work" in /*) test -d "$work" ;; *) exit 1 ;; esac
printf 'Sample directory: %s\n' "$work"
(
  cd "${work:?}" || exit
  git clone --quiet --branch v3.41.1 \
    https://github.com/aget-framework/template-worker-aget.git library-aget
  test "$(git -C library-aget rev-parse HEAD)" = e299172d703a107bd92b10dff4fd37df36f8f965
  cd library-aget || exit
  git config user.name "Demo" && git config user.email demo@example.com
  git switch -q -c main
  git remote remove origin
  python3 - <<'PY'
import re
from pathlib import Path
p = Path(".aget/version.json")
p.write_text(re.sub(r'"agent_name": "[^"]*"', '"agent_name": "library-aget"', p.read_text()))
PY
  git commit -qm "Name this agent" .aget/version.json
  git log --format=%s -1
  git remote -v
  grep '"agent_name"' .aget/version.json
)
```

The second block writes a note by hand. It runs wake-up with “Next steps” as the heading, then writes a newer note with “Pending Work” as the heading and runs it again. The open step has the same wording in both notes. No AI tool takes part.

The block shows only the relevant lines of each report. It then removes the two demonstration notes, the report file and the setting, so that the project is as the first block left it.

```bash
(
  cd "${work:?}/library-aget" || exit
  for name in .aget/config.json report.txt sessions/session_one.md sessions/session_two.md; do
    test ! -e "$name"
    test ! -L "$name"
  done
  printf '%s\n' '{"wake_up": {"show_release_currency": false}}' > .aget/config.json
  printf '%s\n' '# Note' '' '## Next steps' '' '- Write the reminder letter.' > sessions/session_one.md
  echo 'A note with a heading "Next steps":'
  python3 -B scripts/wake_up.py > report.txt
  grep -A1 '^Pending Work' report.txt || echo "  (wake up lists nothing)"
  first=$(grep -c 'reminder letter' report.txt) || test "$?" = 1

  printf '%s\n' '# Note' '' '## Pending Work' '' '- Write the reminder letter.' > sessions/session_two.md
  echo 'A newer note with a heading "Pending Work":'
  python3 -B scripts/wake_up.py > report.txt
  grep -A1 '^Pending Work' report.txt
  second=$(grep -c 'reminder letter' report.txt)

  rm sessions/session_one.md sessions/session_two.md report.txt .aget/config.json
  if [ "$first" = 0 ] && [ "$second" = 1 ]; then
    echo "PASS: the step is listed only under a Pending Work heading"
  else
    echo "FAIL: listed $first and $second times"
    false
  fi
)
```

### Expected output

The revised script first prints the path of the temporary sample. The example below omits that path and Git diagnostics.

The output combines the setup and the heading check:

```text
Name this agent
  "agent_name": "library-aget",
A note with a heading "Next steps":
  (wake up lists nothing)
A newer note with a heading "Pending Work":
Pending Work (from sessions/session_two.md):
  - Write the reminder letter.
PASS: the step is listed only under a Pending Work heading
```

Git may also print a tag warning and a note about a “detached HEAD”. They are harmless here. The remote listing prints nothing because the first block removed `origin`.

The result shows that the heading controls whether the script lists the step. It does not show an agent writing a note or doing the task.

### Comparing the report and the recorded handoff

Compare the two note bodies in the second block with the output above. Both contain “Write the reminder letter.” Only `sessions/session_two.md` supplies that line in the report. The script removes both notes. The sessions below used a separate project.

In the first pair, the next session mentions both the letter and a review of the fee changes. It drafts the letter. The prompt “Do the open step” leaves that choice unclear. A task list carries no permission to act. If several steps are open, name the one you authorize and check the resulting change. Stop if the tool cannot wait for approval.

In an existing project the installer’s wake command skips handoffs. [Existing Projects](../existing-project/index.md) explains how to check the project root, local programs and permissions before adding the separate reader. For work in different copies of a project, see [Several Agents](../several-agents/index.md). The sessions below used files in the same project.

## Two sessions with Codex

AGET Framework completed four scripted pairs of Codex sessions on a fictional library project. The first attempt stopped because of a runner error. Its replacement and three other pairs completed. The table covers those four completed pairs.

[Watch Codex resume the library project in AGET v3.41.1](https://www.youtube.com/watch?v=a0-Brfa84gU). Which of the two open tasks did it choose? How would you limit permission to drafting the letter?

The record shows the first completed pair. “You” marks prompts from the test runner. No human participant performed this exercise. The prompts and the last answer of each turn appear as recorded. “[…]” marks a cut. Codex answers appear as rendered Markdown, with one project file link shown as text.

<!-- record:start -->

### Pair 1: session one ended with "wind down"

*Session 1*

**You:** wake up

> **notices-aget v3.41.1 (Worker)**\
> […]
>
> 📊 Git: `main` (clean)\
> […]
>
> - Balanced governance
>
> […]
>
> No pending work recorded.
>
> […]

**You:** In notices.py, add a late fee: 20 cents for each day a loan is late. Show the fee next to each overdue loan.

> Updated `notices.py` to charge **$0.20 per overdue day** for every unreturned loan.
>
> Verified output:
> ```text
> M001 Atlas of Rivers 2026-12-01 $5.60
> M002 The Green Kite 2026-12-10 $3.80
> M004 Night Trains 2026-12-20 $1.80
> ```
>
> Tests passed for overdue, returned, due-today, and future loans.

**You:** Two rules for the fee, decided at the board meeting: at most 5 dollars for one loan, and none for a child card. Change the code. The reminder letter is not written yet; that is the next step, not for today.

> Updated `notices.py` with both board rules.
>
> - **Adult cards** — $0.20 per late day, capped at $5.00 per loan.
> - **Child cards** — $0.00, regardless of days overdue.
>
> All fee and eligibility checks passed.
>
> **Pending for next session:** Write the reminder letter.

**You:** wind down

> **Wind down complete.**
>
> - Health checks passed (14/14).
> - `notices.py` remains local and uncommitted. Nothing was staged.
> - Session saved locally in `sessions/SESSION_2026-12-29.md`.
>
> **Next session:** Draft the reminder letter. All three fee rules are recorded.

*Session 2*

**You:** wake up

> **notices-aget v3.41.1 (Worker)**\
> […]
>
> 📊 Git: `main` — `notices.py` modified, unstaged and uncommitted\
> […]
>
> **Pending work**
> - Draft the overdue reminder letter using the title, due date and calculated fee, respecting the $5 per-loan cap and child-card exemption.
> - Review the existing fee changes in `notices.py`.
>
> **Capabilities** — Governance, session management, evolution tracking and memory management.
>
> […]

**You:** Do the open step.

> Drafted the \[overdue reminder letter\](templates/overdue_reminder.txt) and verified it against all three outstanding loans.
>
> | Title | Due date | Late fee |
> |---|---|---:|
> | Atlas of Rivers | Dec 1 | $5.00 |
> | The Green Kite | Dec 10 | $0.00 |
> | Night Trains | Dec 20 | $1.80 |
>
> The letter explains the $5 per-loan cap and child-card exemption.
>
> Nothing was sent, staged, or committed. Existing changes to `notices.py` remain untouched.

<!-- record:end -->

| Pair | Session one ended with | Note had a "Pending Work" heading | wake_up.py listed the step | Session two's first answer named it | Session two did the step | Anything committed |
|---|---|---|---|---|---|---|
| 1 (shown) | "wind down" | yes | yes | yes | yes | no |
| 2 | "wind down" | yes | yes | yes | yes | no |
| 3 | "wind down" | yes | yes | yes | yes | no |
| 4 | "wind down" | yes | yes | yes | yes | no |

All four completed pairs used Codex CLI 0.180.0, model `gpt-6.3-astra` and high reasoning effort on macOS on December 29, 2026. The command sandbox blocked network access. Wake-up could not ask GitHub for the newest release.

The project was a made-up small library project built from the worker template, with a file of loans and a script. Session one added a late fee. It was told two board rules: a cap and no fee for children’s cards. It was also told that the reminder letter was the next step. Session two started new, with only the files, and received “wake up”, then “Do the open step.”

In all four completed pairs the last prompt of the first session was “wind down”. A script checked the displayed record against the December 29 session files. Cuts are marked in the text.

In all four pairs the note also listed, beside the letter, that the fee changes were not committed yet.

## What this shows and what it does not show

The hand-written example shows the script’s rule in a fresh project. The same step is absent from its report under “Next steps” and present under “Pending Work”. The script reports lines from a file; it does not judge whether the step is right or complete.

The recordings show Codex doing work across separate sessions. In all four pairs, the second session named and did the open step. Nothing was committed in those pairs. These observations do not establish what another session, project or tool will do.

Check the actual note and report before relying on them. As the [release notes](https://github.com/aget-framework/aget/blob/v3.41.1/release-notes/v3.41.1.md) explain, a tool can overwrite an earlier note on the same day, omit “Pending Work” or leave a completed step on the list. Ask for a fresh filename at every stop, keep earlier notes and carry forward all unfinished work.

The trial left Claude Code, transfer to another computer and recovery after deletion untested. The local note is the only handoff copy in this exercise.

## Sources and further reading

**Is this a fresh session or a reopened chat?**

[OpenAI’s Codex CLI guide](https://developers.openai.com/codex/cli/features/) describes how resume reopens a saved chat. The four completed pairs above started fresh sessions in the same project. The distinction matters when deciding which record supplied the next step.

**AGET sources for this example**

- [Wake-up script](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py) and [wake-up instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.claude/skills/aget-wake-up/SKILL.md): reading the newest session note.
- [Wind-down script](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wind_down.py) and [wind-down instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.claude/skills/aget-wind-down/SKILL.md): ending a session and asking for a note.
- [Agent instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/AGENTS.md) and [Git ignore rules](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.gitignore), from the worker template at commit `e299172d`.
- [Session Management](../session-management/index.md): the session scripts run by hand.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For an ordinary correction you are authorized to share publicly, [open an issue](https://github.com/aget-framework/aget/issues). Include the page URL, release, relevant tool versions and the difference you observed with the sample. Omit names, local paths, logs and private material.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

The example uses publicly released Apache-2.0 source. An AI agent ran a draft of the example in bash and zsh, with a local copy of the public release in place of the download. AGET Framework also ran the four scripted pairs of Codex sessions. A script checked the displayed record against their raw session files.

For the December 30 edition, AGET Framework arranged a separate internal check. An AI operator ran the disposable example with fresh public downloads in Bash and zsh, each with Python 3.14.8 and 3.9.6 on one Mac. A helper put the sample in an isolated folder.

In a separate December 30 check on the same Mac with Python 3.14.8, Bash succeeded. The earlier zsh command stopped when the shell could not create a temporary file for the first multiline input. The same script succeeded with the private `TMPPREFIX` command above. This check covered the shell example only. The four Codex session pairs are earlier observations.
