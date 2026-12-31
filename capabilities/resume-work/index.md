# Resuming Work in AGET: leaving a note and asking the next session to take it up

By AGET Framework · December 30, 2026

You can leave a note when work stops, start a new session of your AI coding tool, and ask it to take up the open step. AGET is a public set of templates and scripts for work with AI coding agents such as Claude Code or Codex CLI. This guide shows how a script reads that note, then gives a record of work across separate Codex sessions. The script example uses no AI. The session record includes an AI tool doing the work. Neither shows that your tool will name the step or act on it. Claude Code was not tried.

## What you can do

The link between sessions is a file in your project. The first session writes what happened and what remains. The next session can read it. The conversation itself need not carry over.

You can check two parts of that process:

- **Check the script.** Write a note by hand and run `wake_up.py`. With a heading containing “Pending Work”, its report lists the open step. With the heading “Next steps”, it does not.
- **Check your tool.** End one session with a request for a note. Start a new session in the same project folder, say “wake up”, and ask it to do the open step. Read its answer and inspect what it does.

These are separate checks. A report that lists the step shows what the script was given. It does not establish that an AI tool read or followed it. The tool may miss the step.

The example starts with a project made from AGET’s worker template. It also shows why the heading matters: the report lists an open step only under a “Pending Work” heading. The wind-down instructions of v3.41.1 ask for that heading; in a project made from an older release, ask for it yourself.

For the scripts run by hand, see [Session Management](https://www.aget.dev/capabilities/session-management/). Here the question is what happens when an AI coding tool stops and a new session starts.

## How it works

The worker template supplies instructions for the agent and Python scripts that those instructions name. This guide uses release v3.41.1, worker template commit `e299172d`.

The [wake-up skill file](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.claude/skills/aget-wake-up/SKILL.md) tells the agent to run [`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py). The script reads only the newest file in `sessions/` whose name starts with `session_`, in any letter case, and ends in `.md`. It lists the bullet lines, up to ten, under a heading of two number signs that contains “Pending Work”, capitalised so, such as `## Pending Work`; a heading with one or three is not seen, and of a numbered list only the first line is shown. It needs no AI to do this.

The script also asks GitHub, through `gh`, for the newest AGET release. A file `.aget/config.json` with `{"wake_up": {"show_release_currency": false}}` switches that off; the example writes it for its own check and removes it again.

The [wind-down skill file](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.claude/skills/aget-wind-down/SKILL.md) tells the agent to run [`scripts/wind_down.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wind_down.py). It also asks the agent to write a note named `sessions/SESSION_<date>_<title>.md`, with sections such as Objectives, Outcomes and Blockers. It also asks for each open step as a bullet under a heading `## Pending Work`. At the end of your session, say:

“wind down”

The script can write a short note of its own, but only while a plan file in `planning/` is open (its status reads, for example, in progress or blocked). Its “Pending Work” section lists plan file names, not your open step. Since wake-up reads only the newest note, check which note supplies the report.

The template’s [`AGENTS.md`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/AGENTS.md) has a table naming the wake-up and wind-down skills. In the recordings, Codex opened those skill files and ran the scripts when told “wake up” or “wind down”. Codex does not load these files by itself as skills. Claude Code was not recorded or tried here. See [Portability](https://www.aget.dev/capabilities/portability/) for which tools find which files.

Wind down commits nothing unless files are staged. The instructions say to commit only staged files. A session note is also local: the template’s [`.gitignore`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.gitignore) lists `sessions/`. The note does not reach another computer or a fresh clone. Deleting the folder, or cleaning ignored files with `git clean -X`, loses it.

## Try it

Use a fresh disposable macOS environment with no personal files, credentials, custom hooks or shared Git settings. These commands download and run code from GitHub and make local commits. Stop if you cannot isolate the exercise or verify the source. Use a new environment for each attempt. Keep the sample separate from any real project.

Save all the Bash blocks below in order as one new file named `example.sh`. Leave out the output and the separate advice for your own project. Run `bash example.sh` or `zsh -f example.sh` from the disposable folder. Do not paste individual commands into a working shell. Stop on any unexpected result. Inspect the sample before discarding the disposable environment.

You need a terminal with bash or zsh, Git, Python 3.9 or later, internet access for the download and a few MB of disk; `git --version` and `python3 --version` show what you have. For the session exercise you also need an AI coding tool of your own.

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

The result shows that the heading controls whether the script lists the step. It does not show an agent writing a note or doing the task. The next exercise lets you check those parts with your own tool.

### Optional AI exercise in the sample

Use the temporary `library-aget` folder inside the printed sample directory. Keep the example separate from real work. The shell test is complete. This separate exercise may require a tool account. Use only an approved AI tool with synthetic data and no project credentials. Check what it can read, send or change. Do not give it publishing access. Keep the remote disconnected. Stop if the tool cannot be limited to the sample. Opening the folder may load its instructions and skills. The release lookup may contact GitHub once the temporary setting is removed.

At the start of a session, type:

```text
wake up
```

Give the tool a harmless sample task, such as drafting a reminder to a fictional reader without sending it. Before ending, make clear which step remains open. Then type:

```text
wind down
```

Read the note it writes. Run `python3 scripts/wake_up.py` from the project folder before you end the session. Check whether the report lists your open step. This checks the note that the next wake-up will receive, including whether a newer note has taken its place.

End that tool session and start a new one in the same project folder. Say “wake up”. Check that the named step is correct and within your permission before saying “Do the open step.” Check whether its answer names the intended step and whether its work follows it. The tool’s answer is something to observe, not something this guide promises.

In a project that you already have, the "wake up" that AGET's installer adds reads no note. For this pick-up such a project needs the script `scripts/wake_up.py`, a folder named `.aget/` and instructions that tell your tool to run the script and to write such a note; [Adding AGET to a project you have](https://www.aget.dev/capabilities/existing-project/) shows that. For work involving more than one agent, see [Several agents](https://www.aget.dev/capabilities/several-agents/); the record below concerns new sessions using files in the same project.

## Two sessions with Codex

AGET Framework ran four scripted pairs of Codex sessions on a fictional library project. “You” below marks prompts supplied by the test runner. No human participant performed the exercise. The prompts and the last answer of each turn are shown as recorded. “[…]” marks a cut. Codex answers in Markdown, shown here as it renders, except that a link to a file in the project is shown as text. The record shows the first of four pairs.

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

All four pairs used codex-cli 0.180.0, model gpt-6.3-astra, with reasoning effort high. They ran on macOS on December 29, 2026, in a closed box without network access. Wake-up could not ask GitHub for the newest release.

The project was a made-up small library project built from the worker template, with a file of loans and a script. Session one added a late fee. It was told two board rules: a cap and no fee for children’s cards. It was also told that the reminder letter was the next step. Session two started new, with only the files, and received “wake up”, then “Do the open step.”

All four pairs ended the first session with just “wind down”. The table includes all four, also the three not shown in the record. A script checked the displayed record against the raw session files from December 29: every line shown stands in those files, except where a cut is marked.

In all four pairs the note also listed, beside the letter, that the fee changes were not committed yet.

## What this shows and what it does not show

The hand-written example shows the script’s rule in a fresh project. The same step is absent from its report under “Next steps” and present under “Pending Work”. The script reports lines from a file; it does not judge whether the step is right or complete.

The recordings show Codex doing work across separate sessions. In all four pairs, the second session named and did the open step. Nothing was committed in those pairs. These observations do not establish what another session, project or tool will do.

The wind-down instructions ask for the heading; that does not make a tool follow them. A later session can also write over an earlier note of the same day or take its “Pending Work” section out, and a finished step can stay listed until you wind down again; the [release notes](https://github.com/aget-framework/aget/blob/v3.41.1/release-notes/v3.41.1.md) name these faults. Checking the report gives you evidence about the note on disk at that point.

This guide does not show Claude Code following these instructions; Claude Code was not tried. It also does not show a note reaching another computer, surviving deletion or being included in Git. The local file is the link used here. If it is lost, this example provides no other copy.

## Sources and further reading

- [Wake-up script](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py) and [wake-up instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.claude/skills/aget-wake-up/SKILL.md): reading the newest session note.
- [Wind-down script](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wind_down.py) and [wind-down instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.claude/skills/aget-wind-down/SKILL.md): ending a session and asking for a note.
- [Agent instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/AGENTS.md) and [Git ignore rules](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.gitignore), from the worker template at commit `e299172d`.
- [Session Management](https://www.aget.dev/capabilities/session-management/): the session scripts run by hand.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For an ordinary correction you are authorized to share publicly, [open an issue](https://github.com/aget-framework/aget/issues). Include the page URL, release, relevant tool versions and the difference you observed with the sample. Omit names, local paths, logs and private material.

## Additional acknowledgements

Drafted with AI for AGET Framework and revised with OpenAI Codex. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. An AI agent ran a draft of the example in bash and zsh, with a local copy of the public release in place of the download. AGET Framework also ran the four scripted pairs of Codex sessions. A script checked the displayed record against their raw session files.

AGET Framework arranged this internal check on December 30, 2026. A separate AI operator ran the printed example with fresh public downloads in Bash and zsh, each with Python 3.14.8 and 3.9.6 on one Mac. The operator used the system temporary-directory tool through a helper that put the sample in an isolated folder. These runs cover the disposable script only.
