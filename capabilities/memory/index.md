# Memory in AGET: finding a decision after its conversation has ended

By AGET Framework · December 29, 2026

You can write a decision into your project as a short note, end the conversation in which you made it, and later find the note again by its topic. AGET is a public set of templates and scripts for work with AI coding agents such as Claude Code or Codex CLI. One of its scripts does the search and prints the list of places it looks in. You need a terminal, Git and Python, but no AI agent. The script compares words, not meaning, so search with a word that stands in the note. The example saves three small notes and searches before and after. It uses no AI model, so it does not show that an agent looks for a note, understands it or acts on it.

## What you can do

A conversation with an AI coding agent ends, or grows too long to keep, and what you decided in it is easily lost. AGET keeps such things as plain text files in your project. You can read them, and an agent can read them too, if it is told to look.

- **Save a decision.** Write a few lines in a text file whose name ends in `.md`, and put it in the folder `knowledge/`. Any such name works there; some of the other folders below ask for certain names.
- **Find it by topic.** One command lists the files that match your word best, at most five of each kind.
- **Judge an empty result.** The report prints the list of places the script looks in. That list is mostly fixed: it also names places that your project does not have, and it does not name other folders of yours, such as `decisions/`. Before you trust an empty result, check that your note lies in one of the listed places.

You can do this in a project you already have, with one file from AGET ([see below](#in-your-own-project)). AGET's worker [template](https://w3id.org/aget/vocab#Agent_Template_Repository), a starter project that you copy, has a folder for each kind of note:

| Folder | What belongs there | What the search can find there (`*` stands for any text) |
|---|---|---|
| `knowledge/` | Facts and decisions about your own work | `*.md` and `*.yaml` |
| `.aget/evolution/` | Lessons that would help other projects too | `L*.md`, and every `*.md` in subfolders |
| `planning/` | Project plans | `PROJECT_PLAN*.md` |
| `governance/` | What the agent is for and what it may decide | `*.md` |
| `sops/` | Written procedures | `SOP_*.md` |
| `sessions/` | Notes from one sitting (the template keeps them out of Git) | Nothing, unless you ask |

The template's guide to `planning/` also suggests files named `DECISION_POINT_*.md` for decisions. This search does not find them, so keep a decision in `knowledge/`. For a lesson, the template's [knowledge guide](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/knowledge/README.md) asks whether it would still be useful in another company or field. If yes, use `.aget/evolution/`; if no, use `knowledge/`.

Two other guides are close to this one. [Session Management](https://www.aget.dev/capabilities/session-management/) is about taking up unfinished work where it stopped. [Learning](https://www.aget.dev/capabilities/learning/) is about recording a lesson that others can use. This guide is about finding what was decided.

## How it works

**The search.** [`scripts/study_topic.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/study_topic.py) takes a topic and compares its words with the text and the name of each file. Start with one uncommon word that stands in the note. With more words, a file needs about half of them, and a common word can push a rare one aside ([see below](#when-your-note-is-not-in-the-list)). Words such as "the" are left out. The script reads files, changes none, sends nothing over the network, and needs nothing but Python. (If your project has a file `scripts/study_topic_ext.py`, the script runs that too; the template has none.)

**The report.** It gives the names of the files and the number of matches, for a lesson also its heading, but not the text, so open the file to read the decision. The [session specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md) requires the report to name the places it searched and those it left out. The report does not name everything: `AGENTS.md` and `CLAUDE.md`, for example, are not searched and not mentioned, so a decision that stands only there is not found.

**What else is searched.** The search reads a few more places, among them the specifications, patterns and vocabulary in your project, initiatives and their proposals below `planning/`, and notes in `inbox/` that changed in the last 14 days. The script also looks into the folders beside your project and one level up, but only for a copy of AGET's main repository. If it finds one, it searches the specifications and patterns there too, and the report names their path.

**Your agent.** The template has an [agent skill](https://w3id.org/aget/vocab#Agent_Skill), a written instruction for the agent, named [`aget-study-topic`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-study-topic/SKILL.md). It tells the agent to run this search before it proposes a change. In a project without the skill, you can write it into your agent's instructions file, `AGENTS.md` or, for Claude Code, `CLAUDE.md`: "Before you propose a change, run `python3 scripts/study_topic.py --topic` with one word of the subject, and read the notes it lists." This guide does not test whether an agent follows either.

## Try it

You need a terminal with bash or zsh, Git, Python 3.9 or later, an internet connection and about 5 MB of disk. `git --version` and `python3 --version` show whether you have the two programs; Python comes from python.org. You need no API key, Python package or AI model. We ran the example on macOS with Python 3.14.8 and 3.9.6; we did not try Linux. It uses AGET release v3.40.2 (worker template commit `1394d886`).

Run the three blocks in order in one terminal window. They write only in a new temporary folder, and your terminal stays in the folder where it is now. To repeat the example, start again with the first block.

The first block gets a copy of the template and searches for a topic before any note about it exists. `find_topic` is a small helper: it runs the search and shows only the lines that matter here.

```bash
work=$(mktemp -d)
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git \
  "${work:?}/demo/worker"

counts=""
find_topic() {
  python3 -B "${work:?}/demo/worker/scripts/study_topic.py" \
    --topic "billing cutoff" "$@" > "${work:?}/report.txt"
  grep -E '^(Found|- )' "${work:?}/report.txt"
  counts="$counts $(grep '^Found' "${work:?}/report.txt" | tr -dc 0-9)"
}

echo "Before the notes:"
find_topic
```

The second block saves a decision, an open plan and a note from a meeting.

```bash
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
```

The third block searches twice more, the second time with the session notes, and checks the three counts.

```bash
echo "After the notes:"
find_topic
echo "With session notes:"
find_topic --include-sessions

if [ "$counts" = " 0 2 3" ]; then
  echo "PASS: nothing before; the decision and the plan after; the meeting only on request."
else
  echo "FAIL: expected 0, 2 and 3 files, got:$counts"
  false
fi
```

### Expected output

Observed on December 26, 2026 on macOS, in bash and in zsh, with Python 3.14.8 and with 3.9.6 (exit code 0 each time).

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

Git may also print a tag warning and a note about a "detached HEAD". They are harmless here.

The first search is the control: the same words find nothing until the notes exist. The example shows only a few lines of each report; `cat "$work/report.txt"` prints the last one in full, with the lists of searched and unsearched folders. `echo "$work"` prints the temporary folder. You can delete it after the next step, which takes one file from it.

### In your own project

The search is one file that also works without the rest of AGET. First run at least the first block of the example, and stay in that terminal window, because the file comes from its temporary folder. Then go to the top folder of your project: type `cd "/path/to/your project"` with the full path of that folder, and copy the file. If your project has `scripts/study_topic.py` already, as one made from an AGET template does, skip the copy.

```text
ls "${work:?}/demo/worker/scripts/study_topic.py" &&
  mkdir -p scripts knowledge &&
  cp -n "${work:?}/demo/worker/scripts/study_topic.py" scripts/
```

Save your decision as a new file, here `knowledge/billing_cutoff.md`, with your own topic in the file name and the text:

```markdown
# Billing cutoff at month end

Decided on December 23, 2026: orders that arrive after 17:00
on the last working day are billed in the next month.
Reason: the finance team closes the books that evening.
```

Then search for it and commit it. Search with the one word of your note that few other files contain, and put in your own file name (twice) and message. If you skipped the copy, leave out `scripts/study_topic.py` in both Git commands:

```text
python3 scripts/study_topic.py --topic "cutoff"
git add scripts/study_topic.py knowledge/billing_cutoff.md
git commit -m "Record the billing cutoff" scripts/study_topic.py knowledge/billing_cutoff.md
```

The report is long; look for your note under "Related Knowledge/Ontology" (an ontology is a list of agreed terms). The two Git commands are for a project that uses Git. Run them also in an AGET project: from v3.40.2 on, the scripts that end a session, wind-down and sign-off, commit only files that you added with `git add`. Sign-off can also run `git push`, which sends your commits to the project's shared copy; wind-down does not. (In a project made with an older AGET release, those scripts can still commit and send every file that Git does not ignore: see the [release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).) Your colleagues have the note after your next `git push` and their next `git pull`. Everyone who has the project can read it, so leave out passwords and private matters.

### When your note is not in the list

| Possible reason | What to do |
|---|---|
| The note uses another word or form: `cutoffs` does not find `cutoff`, and `deadline` does not find it either | Search for one word exactly as it stands in the note |
| You added a general word. In our check `billing` found the note, but `billing agent` listed 31 other files and not the note: when one word is rare in the project and the other common, the script asks only for the common one | Leave the general word out |
| The match is weak, for example a single match in a plan or a procedure. The report says how many it hid | Add `--no-floor` |
| More than five files of that kind match. The report lists five; its table counts all | Add `--json` for the complete, more technical list |
| It is a note from one sitting, in `sessions/` | Add `--include-sessions`. It takes notes without a date in their name, and dated ones from the last 90 days |
| Its ending, name or place does not fit the table of folders, as with `knowledge/note.txt`, `sops/refund.md`, `docs/note.md` or `planning/old/PROJECT_PLAN_x.md` | Give it the name and place that the table asks for, or save it in `knowledge/` as a `.md` file |
| The script stopped with `PermissionError`: a folder near your project is closed to you, and the last line of the error shows which. In our test Python 3.9.6 and 3.13.15 stopped there, and Python 3.14.8 skipped the folder | Use Python 3.14. Only if you cannot, move your project two folders deeper |

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| The decision and the plan are found only once they exist | One topic, in a fresh copy of the worker template |
| Every search is a new process | Nothing passes from one search to the next except files on disk |
| The plan is marked `[ACTIVE]` | So is every plan, unless its status line (without one, the file itself) begins with a word such as Complete, Closed or Abandoned |
| The meeting note appears only on request | Notes in `sessions/` are left out unless you ask |

**Not shown**

- That an agent searches before it acts, or uses what it finds. The example uses no AI model and no coding tool.
- That a note is right or still valid. The script compares words and judges nothing.
- That a search finds everything. The table above lists the reasons we know.
- That notes from one sitting reach your colleagues. The template's [`.gitignore`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.gitignore) lists `sessions/`, so Git leaves new notes there out. Your own project does that only if you add the line `sessions/` to its `.gitignore`. Move what should last to `knowledge/`.
- That the script follows its specification in every point. It should rank a file higher when the topic is in the file's name (CAP-SESSION-007-10), but works out this bonus and then drops it. `--quiet` prints the full report.

## Sources and further reading

- [Topic search script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/study_topic.py) in the [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- [AGET Session Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_SESSION_SPEC.md): topic search (CAP-SESSION-007).
- [AGET Memory Surface Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_MEMORY_SURFACE_SPEC.md), marked as a draft: what belongs in the project, and what in the memory that Claude Code keeps for itself.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md): what wind-down and sign-off commit.

## Feedback and corrections

If you find an error or cannot reproduce the result, [open an issue](https://github.com/aget-framework/aget/issues) with the page URL, tag, Python version, the topic you searched for and the observed result.

## Additional acknowledgements

Drafted with Claude Code for AGET Framework. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. Before publication, the AI agent that prepared this guide ran the example in bash and zsh, with a local copy of the public release in place of the download. Separate AI reviewers compared the statements with the released files and read the page as newcomers.
