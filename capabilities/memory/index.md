# Memory in AGET: finding a decision after its conversation has ended

By AGET Framework · First pub. 2026-Dec-29 · Updated 2027-Jan-01

An order arrived at 17:05 on the last working day of the month. Which bill should it go on? A proposal, a meeting note and a dated decision all mention the cutoff.

In this fictional billing example, only the decision settles the question. AGET’s topic search can help you find the file after the conversation is gone. You’ll see why the meeting appears only when you ask for session notes and how to tell where the search actually looked.

**What was tested.** The AGET v3.40.2 worker searches sample notes in a fresh copy. No AI agent is involved. The report cannot establish that every file was read or that a decision is current.

**Changing AI tools?** First check that the new tool is allowed to read the decision file and can see the same project folder. Session notes are normally absent from a fresh Git clone. Asking for a wider search cannot find a file that is missing from the copy.

## What you can do

Words in a filename or a note can bring it into the results. Open the decision to check its date, rule and reason. Check for a later decision before applying a rule to real work.

- **Save a decision.** A Markdown note in `knowledge/` can hold the date, rule and reason. The exercise uses a fictional billing example.
- **Find it by topic.** The text report shows up to five matches per category. Files in `knowledge/` and `ontology/` share those five places, so a matching decision can fall below the visible list. Open the named file to confirm its content.
- **Judge an empty result.** A listed folder may be missing or unreadable. A folder such as `decisions/` may be outside the search entirely. Check the folder, filename and access before drawing a conclusion.

Use the search instructions only in the disposable example. In [your own project](#in-your-own-project), read an approved note directly or ask the maintainer where to find it. AGET's worker [template](https://w3id.org/aget/vocab#Agent_Template_Repository), a starter project that you copy, has a folder for each kind of note:

| Folder | What belongs there | What the search can find there (`*` stands for any text) |
|---|---|---|
| `knowledge/` | Facts and decisions about your own work | `*.md` and `*.yaml` |
| `.aget/evolution/` | Lessons that would help other projects too | `L*.md`, and every `*.md` in subfolders |
| `planning/` | Project plans | `PROJECT_PLAN*.md` |
| `governance/` | What the agent is for and what it may decide | `*.md` |
| `sops/` | Written procedures | `SOP_*.md` |
| `sessions/` | Notes from one sitting (the template keeps them out of Git) | Nothing, unless you ask |

The template’s guide to `planning/` suggests files named `DECISION_POINT_*.md`. These are outside the plan results, which is why the example stores the decision in `knowledge/`. For a lesson, the template's [knowledge guide](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/knowledge/README.md) asks whether it would still be useful in another company or field. The template puts reusable lessons in `.aget/evolution/` and project specifics in `knowledge/`.

[Session Management](../session-management/index.md) is about taking up unfinished work where it stopped. [Learning](../learning/index.md) is about recording a lesson that others can use. If two notes use the same word differently, [Vocabulary](../vocabulary/index.md) shows how to look up the agreed meaning.

## How it works

**The search.** [`scripts/study_topic.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/study_topic.py) takes a topic and compares its words with the text and the name of each file. In the disposable example, start with one uncommon word from the note. With more words, a file needs about half of them, and a common word can push a rare one aside ([why a note may be missing](#when-your-note-is-not-in-the-list)). Common words such as “the” can be filtered out of longer queries. The stock search runs locally. A project with `scripts/study_topic_ext.py` also runs that file as code, with its own possible effects.

**The report.** It gives the names of the files and the number of matches, for a lesson also its heading, but not the text, so open the file to read the decision. The [session specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md) requires the report to name the places it searched and those it left out. The report does not name everything: `AGENTS.md` and `CLAUDE.md`, for example, are not searched and not mentioned, so a decision that stands only there is not found.

**What else is searched.** The search reads a few more places, among them the specifications, patterns and vocabulary in your project, initiatives and their proposals below `planning/`, and notes in `inbox/` that changed in the last 14 days. The script can also read specifications and patterns outside the project, through `AGET_CANONICAL_ROOT`, the project’s `canonical_root` setting or nearby checkouts. For multiword topics, it may read additional files to estimate how common the words are. A file can influence the search without appearing as a result.

**Your agent.** The template has an [agent skill](https://w3id.org/aget/vocab#Agent_Skill), a written instruction for the agent, named [`aget-study-topic`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-study-topic/SKILL.md). It tells the agent to run this search before it proposes a change. This exercise does not invoke a skill. Project notes can travel with the files. On a different tool, check instruction and skill discovery, file access, connections and approvals separately before relying on an agent.

## Try it

**Checked with public downloads.** Read the decision itself and check when the meeting appears in the results. [See the internal check](#internal-check). For zsh, set the private temporary-file prefix as shown below. The results cover the local checkout. The shared framework pattern and specification collections were unavailable to the search.

The December example used macOS, Git, bash or zsh, and Python 3.14.8 or 3.9.6. The download needs internet access. Check with `git --version` and `python3 --version`. The source is AGET v3.40.2, worker commit `1394d886`. No AI model, API key or extra Python package is needed.

Use a fresh, disposable macOS environment with no private files, saved credentials, custom Git hooks or project settings. The example contacts GitHub and runs downloaded code. The worker search can read nearby folders. Use only the sample data. If you cannot isolate the exercise or verify the source, stop here.

Save the whole block as `example.sh` in the empty workspace. Run it with `bash example.sh` or use the zsh instructions below.

**If you use zsh**, first verify that `TMPDIR` is an absolute path to a writable, private temporary directory inside this disposable environment. If it is unset, shared or uncertain, stop. The shell can otherwise try to write outside the environment even when `TMPDIR` is set. Give zsh a private file prefix when you start it with `TMPPREFIX="${TMPDIR%/}/zsh" zsh example.sh`.

The script prints a fresh temporary path for the downloads, sample files and reports. On any unexpected error or missing confirmation, stop and abandon the environment. A failed attempt can leave an empty file. Discard the environment after inspection, including the script and temporary files. Start fresh to repeat.

First search before any sample exists. Then save three records. Search again with session notes excluded and included. The final checks compare the names as well as the counts.

Allow extra disk space for downloads and temporary files. The December 30 Bash run with Python 3.14.8 used about 4.5 MB in its exercise directory at completion. Peak usage can be higher.

```bash
(
set -eu
unset AGET_STUDY_ROOT AGET_CANONICAL_ROOT
work=$(mktemp -d)
test -d "${work:?}"
printf 'Temporary folder: %s\n' "$work"
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git "$work/demo/worker"
test "$(git -C "$work/demo/worker" rev-parse HEAD)" = 1394d88672d714a200d458c70957bc4407efaa7a
find_topic() {
  python3 -B "${work:?}/demo/worker/scripts/study_topic.py" \
    --topic "billing cutoff" "$@" > "${work:?}/report.txt"
  grep -E '^(Found|- )' "$work/report.txt"
  cp "$work/report.txt" "$work/$stage.txt"
}

stage=before
echo "Before the notes:"
find_topic
cat > "${work:?}/demo/worker/knowledge/billing_cutoff.md" <<'EOF'
# Billing cutoff at month end

Decided on December 23, 2026: orders that arrive after 17:00
on the last working day are billed in the next month.
Reason: the finance team closes the books that evening.
EOF

cat > "${work:?}/demo/worker/planning/PROJECT_PLAN_billing_cutoff.md" <<'EOF'
# Move the billing cutoff

**Plan_Status**: In Progress

- Ask the finance team about an earlier billing cutoff.
EOF

cat > "${work:?}/demo/worker/sessions/billing_meeting.md" <<'EOF'
# Notes from the billing meeting

We agreed on the billing cutoff and will ask the finance team.
EOF

stage=after
echo "After the notes:"
find_topic
stage=with_sessions
echo "With session notes:"
find_topic --include-sessions

grep -Fq 'Found **0**' "$work/before.txt"
grep -Fq 'Found **2**' "$work/after.txt"
grep -Fq 'Found **3**' "$work/with_sessions.txt"
for report in "$work/after.txt" "$work/with_sessions.txt"; do
  grep -Fq -- '- PROJECT_PLAN_billing_cutoff.md ' "$report"
  grep -Fq -- '- knowledge/billing_cutoff.md ' "$report"
done
grep -q '^- billing_meeting ' "$work/with_sessions.txt"
cat "$work/demo/worker/knowledge/billing_cutoff.md"
echo 'Verified the three reports. Read the decision above.'
)
```

### What the earlier example printed

On December 26, 2026, the author reported exit 0 on macOS in bash and zsh with Python 3.14.8 and 3.9.6. The original PASS line tested counts only. The revised block prints the temporary path, the decision and a different final line.

```text
Before the notes:
Found **0** related artifacts:
After the notes:
Found **2** related artifacts:
- PROJECT_PLAN_billing_cutoff.md [ACTIVE] (8 matches)
- knowledge/billing_cutoff.md (6 matches)
With session notes:
Found **3** related artifacts:
- PROJECT_PLAN_billing_cutoff.md [ACTIVE] (8 matches)
- knowledge/billing_cutoff.md (6 matches)
- billing_meeting (5 matches)
PASS: nothing before; the decision and the plan after; the meeting only on request.
```

Git may also print a tag warning and a note about a "detached HEAD". Check the commit before continuing.

Read the decision. Orders arriving **after 17:00 on the last working day** move to next month’s bill. The proposal to move that time has no authority to change it. The meeting appears only with `--include-sessions`. Check the full reports in `before.txt`, `after.txt` and `with_sessions.txt` in the printed folder if any match is unexpected.

### In your own project

Open the original decision directly if you know its location and have permission to read it. Otherwise, stop and ask the maintainer. Reading one note does not authorize a project search. The script can run a local extension and read other folders, even outside the project. If your team needs a new record, ask its maintainer where decisions belong and who can see them. A useful note names the date, decision, reason and any later correction. Leave out private details. This example covers the isolated worker only. It does not install code or authorize a commit in an existing project.

Before anyone shares a note, check which files are staged and which commits could be sent. In the v3.40.2 worker’s `session_protocol.py`, wind-down and sign-off can commit staged files. Sign-off can also push commits to the remote. The [release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md) describe changes to wind-down and sign-off, including older installations that could commit unintended files.

### When your note is not in the list

**Retry only in the [disposable example](#try-it), using its sample data.** If isolation is uncertain or a command failed, stop and discard the example environment. Start fresh before trying again.

In a real project, do not run the search or try these options. Read only a note you are authorized to open directly. If you are unsure about the note, an extension or the folders the script could read, stop and ask the maintainer.

| Possible reason | What to check in the disposable example |
|---|---|
| The note uses another word or form: `cutoffs` does not find `cutoff`, and `deadline` does not find it either | Search for one word exactly as it stands in the note |
| You added a general word. In the sample, `billing` found the decision. For `billing agent`, the JSON report contained 31 other matches and omitted the decision. The shorter text report displayed only some of those matches | Leave the general word out |
| The match is weak, for example a single match in a plan or a procedure. The report says how many it hid | The `--no-floor` option removes that filter |
| More than five files of that kind match. The report lists five and counts all retained matches | The `--json` report includes all retained matches. It still applies the relevance filter unless `--no-floor` is used |
| It is a note from one sitting, in `sessions/` | The example uses `--include-sessions`. It includes top-level Markdown notes without a date in their name, and dated ones from the last 90 days |
| The folder or filename falls outside the table, for example `knowledge/note.txt` or `planning/old/PROJECT_PLAN_x.md` | Check the original location directly if authorized |
| The search stops with `PermissionError` | Stop. A failed read leaves coverage unknown. The author reported a nearby folder stopping Python 3.9.6 and 3.13.15 while 3.14.8 skipped it. Skipping a folder still leaves a gap |

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| The decision and the plan are found only once they exist | One topic, in a fresh copy of the worker template |
| Every search is a new process | Nothing passes from one search to the next except files on disk |
| The plan is marked `[ACTIVE]` | So is every plan, unless its status line (without one, the file itself) begins with a word such as Complete, Closed or Abandoned |
| The meeting note appears only on request | Notes in `sessions/` are left out unless you ask |

**Not shown**

- That an agent searches before it acts, or uses what it finds. The example uses no AI model and no coding tool.
- That a note is right or still valid. The script compares words and judges nothing. The worker’s [aget-check-kb skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-check-kb/SKILL.md) asks the agent to count Markdown files in `knowledge/` using two age thresholds, 90 and 180 days. Those counts give no filenames. They use file modification times, which a fresh checkout resets. Age alone cannot tell you whether a decision still holds.
- That a search finds everything. The table above lists the reasons we know.

- That notes from one sitting reach your colleagues. The template's [`.gitignore`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.gitignore) lists `sessions/`, so Git leaves new notes there out.

- That the script follows its specification in every point. For knowledge notes, it should rank a file higher when the topic is in the file's name (CAP-SESSION-007-10), but works out this bonus and then drops it. At this release, `--quiet` still prints the full report.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer. Bash also completed with Python 3.9.6. In an earlier trial without the private prefix, zsh 5.9 stopped on both Python versions while creating a temporary file for multi-line input. Each attempt left an empty sample file in the disposable copy. The retries succeeded after the operator set the prefix. In a separate test of the revised directions, a separate operator started the printed zsh command from Bash with no inherited `TMPPREFIX`. It completed on the first attempt with both Python versions.

The three reports showed zero results, then the plan and decision, then those two plus the meeting. The saved decision puts orders received after 17:00 on the last working day into the next billing month. The meeting required an explicit request to include sessions.

## Sources and further reading

**What if a later decision replaces this one?**

[Michael Nygard’s decision records](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) keep the earlier decision and mark it as superseded. When search finds two answers, trace which one replaced the other.

**AGET sources for this example**

- [Topic search script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/study_topic.py) in the [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- [AGET Session Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md): topic search (CAP-SESSION-007).
- [AGET Memory Surface Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_MEMORY_SURFACE_SPEC.md), marked as a draft: what belongs in the project, and what in the memory that Claude Code keeps for itself.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md): what wind-down and sign-off commit.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For a reproducible error, [open an issue](https://github.com/aget-framework/aget/issues) only if you are authorized to publish it. Include the page URL, release, Python version, failing step and a short result from the synthetic example. Omit local paths, private text, credentials and raw logs. If in doubt, keep the report private.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

The example uses publicly released Apache-2.0 source. Before the original publication, the AI agent that prepared this guide ran the earlier example in bash and zsh, with a local copy of the public release in place of the download. Separate AI reviewers compared the statements with the released files and read the page as newcomers.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes.
- **2026-Dec-30** · The example now checks file names as well as counts. In a real project, open an approved decision directly or ask the maintainer where it is.
