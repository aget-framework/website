# Learning in AGET: saving a lesson so that you can find it again

By AGET Framework · December 29, 2026

You can save one lesson from your work in a small numbered file, find it again later by typing its topic, and run a check that tells you if such a file is missing from the project's list of lessons. AGET is a public set of starter projects and scripts for work with AI coding agents; it provides the folder, the form, the search and the check. The example saves one lesson that we wrote by hand and uses no AI model, so it does not show that an agent notices a lesson by itself or uses it later.

## What you can do

A step that always fails, a report that cannot be trusted: such a lesson is often said once in a conversation with an AI coding agent, and the next conversation may start without it. With AGET you can:

- **Save it.** One lesson is one text file, which you or your agent can write, read and correct.
- **Find it.** Give a script a topic, and it names the lessons that match best.
- **Check the list.** Another script compares the numbered lesson files with the project's list of lessons and names those that are not on it.
- **Ask your agent.** AGET has two skills for this in Claude Code: `/aget-record-lesson` and a sentence about the lesson ask the agent to save it, and `/aget-study-topic` and a topic ask it to search before it starts to work. We did not run them for this page. Everything else here works from the terminal, without Claude Code.

Your project does not have to come from AGET. "Record your own lesson" below shows how to copy the few files that it needs.

First decide whom the lesson helps:

- **It is a rule for the work that would also help in a project about something else.** Save it in the project's folder `.aget/evolution/`, with a number. "Restore one file before you trust a backup" is such a lesson. The record-lesson skill calls this kind "Framework".
- **It depends on your own subject or setup,** such as the day your invoices close. Save it in `knowledge/patterns/`, without a number. The skill calls this kind "Domain".

Either way the file stays in this project until you copy it to another one. This guide follows the first kind. The second kind is simpler: it needs no number and no list, and the guide on [memory](https://www.aget.dev/capabilities/memory/) shows how to save and find it.

## How it works

**The file.** AGET calls a lesson file a [learning document](https://w3id.org/aget/vocab#Learning_Document), or L-doc. Its name is `L`, a number of three or four digits, an underscore, a short title in lower case with underscores between the words, and `.md`: for example `L001_check_backup_by_restoring.md`. Copy this form and put in your own number, title, date, summary and text. Keep the quotation marks around the title and the two spaces before the summary. For a first lesson, leave the other lines as they are:

```markdown
---
id: L001
title: "Check a backup by restoring one file"
format_version: "2.0"
created: 2026-12-26
summary: |
  A backup job can report success and still save nothing useful.
category: process
applicability:
  scope: universal
enforcement:
  status: observation
---

# L001: Check a backup by restoring one file

## Context

What happened, in two or three sentences.

## Learning

What you know now and did not know before.

## Application

What to do next time, and when.

## Evidence

What you saw: a message, a file, a date.

## Related

Other lessons or links, or "None".
```

The form follows the [L-doc specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_LDOC_SPEC.md). `scope: universal` says that the lesson holds beyond AGET, and `status: observation` that it was noticed and is not confirmed yet. The specification lists the other values, also for `category`.

**The list.** The file `.aget/evolution/index.json` is the project's list of lessons. Each numbered lesson should have an entry there, and `next_id` holds the number for the next one. No starter project comes with `next_id`; a short script in the example adds it for you.

**The search.** [`study_topic.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/study_topic.py) is in every AGET [template](https://w3id.org/aget/vocab#Agent_Template_Repository), as AGET calls its starter projects. It reads the lesson files themselves, not the list. Directly in `.aget/evolution/` it reads only files whose names start with `L`. It matches words, not meaning, so use the words that you would search for.

**The list check.** [`validate_ldoc_index.py`](https://github.com/aget-framework/aget/blob/v3.40.2/verification/validate_ldoc_index.py) names the numbered lessons that have no entry, ten at most. It then ends with exit code 1, the usual sign of a script that found a problem; 0 means that it found no such lesson. No template has this script. It is in a second download, AGET's core repository, which the example fetches too.

**The agent's part.** `/aget-record-lesson` starts an [agent skill](https://w3id.org/aget/vocab#Agent_Skill), which is a [page of written steps](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-record-lesson/SKILL.md) for the agent and not a program. The steps include the entry on the list, but not its form, and nothing makes sure that the agent adds it. So afterwards run the short script from the example and then the list check, as in step 5 below.

## Try it

You need a terminal with bash or zsh, Git, Python 3.9 or later and an internet connection. The example downloads two public repositories from GitHub, together about 22 MB on disk. `git --version` and `python3 --version` show what you have; a missing program comes from git-scm.com or python.org. We ran it on macOS with Python 3.14.8 and 3.9.6; we did not try Linux or Windows. It needs no Python packages, API key or AI model. It uses AGET release v3.40.2 (core commit `9f940004`, worker template `1394d886`).

The commands write only in one temporary folder and leave your terminal where it is. `echo "$work"` prints its name, and you can delete it when you are done with this page. Paste the four blocks unchanged and in order into one terminal window. On a Mac, type `zsh` and press Enter first: the bash that comes with macOS can garble a paste of more than about 1,000 characters.

The first block downloads a fresh project, the worker template, and the core repository with the list check.

```bash
work=$(mktemp -d)
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git "${work:?}/demo/worker"
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "${work:?}/core"
```

The second block saves the lesson as `L001`.

```bash
cat > "${work:?}/demo/worker/.aget/evolution/L001_check_backup_by_restoring.md" <<'EOF'
---
id: L001
title: "Check a backup by restoring one file"
format_version: "2.0"
created: 2026-12-26
summary: |
  A backup job can report success and still save nothing useful.
category: process
applicability:
  scope: universal
enforcement:
  status: observation
---

# L001: Check a backup by restoring one file

## Context

A nightly backup job reported success. The folder it copied was empty.

## Learning

A success message shows that the job ran, not that the data is there.

## Application

After any change to a backup job, restore one file and open it.

## Evidence

Sample lesson written for this example.

## Related

None.
EOF
```

The third block saves a short script that we wrote for this page, because no script of this AGET release writes an entry that the list check can read. It adds an entry at the top level of the list for each numbered lesson that has none there, sets `next_id` and keeps the rest of the list.

```bash
cat > "${work:?}/add_to_list.py" <<'EOF'
import json
import re
import sys
from pathlib import Path

folder = Path(sys.argv[1], ".aget/evolution")
path = folder / "index.json"
index = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
highest = 0
for lesson in sorted(folder.glob("L*.md")):
    number = re.match(r"L(\d+)_", lesson.name)
    if not number:
        continue
    highest = max(highest, int(number[1]))
    key = "L" + number[1]
    if key in index:
        continue
    text = lesson.read_text(encoding="utf-8")

    def field(pattern, otherwise):
        found = re.search(pattern, text, re.M)
        return found[1].strip() if found else otherwise

    index[key] = {
        "title": field(r"^# (?:L\d+: )?(.+)$", lesson.stem),
        "date": field(r"^(?:created|\*\*Date\*\*):(.+)$", "unknown"),
        "category": field(r"^category:(.+)$", "observation"),
        "status": "active",
    }
    print("Added to the list:", key, index[key]["title"])
index["next_id"] = max(highest + 1, index.get("next_id", 1))
new = folder / "index.json.new"
new.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
new.replace(path)
EOF
```

The fourth block searches for the topic "backup restore" and runs the list check three times: with the saved lesson, after it is added to the list, and after its file gets a name without `L001_`, which is the mistake to avoid.

```bash
check_lesson() {
  python3 -B "${work:?}/demo/worker/scripts/study_topic.py" \
    --topic "backup restore" > "${work:?}/search.txt"
  found=no
  if grep -q check_backup_by_restoring "${work:?}/search.txt"; then found=yes; fi
  code=0
  python3 -B "${work:?}/core/verification/validate_ldoc_index.py" \
    "${work:?}/demo/worker" > "${work:?}/list_check.txt" || code=$?
  echo "$1 found: $found, list check: exit $code"
  grep "not in index" "${work:?}/list_check.txt" || true
  results="$results$found$code "
}

results=""
check_lesson "Saved:"

python3 -B "${work:?}/add_to_list.py" "${work:?}/demo/worker"
check_lesson "On the list:"
grep -F "**L001_" "${work:?}/search.txt" || true

mv "${work:?}/demo/worker/.aget/evolution/L001_check_backup_by_restoring.md" \
  "${work:?}/demo/worker/.aget/evolution/check_backup_by_restoring.md"
check_lesson "Without L001_:"

if [ "$results" = "yes1 yes0 no0 " ]; then
  echo "PASS: found and on the list as L001, not found under the wrong name."
else
  echo "FAIL: unexpected results: $results"
  false
fi
```

### Expected output

Observed on December 26, 2026 with Python 3.14.8 on macOS, in bash and zsh, each from an empty folder.

```text
Saved: found: yes, list check: exit 1
    - L-doc file not in index: L001
Added to the list: L001 Check a backup by restoring one file
On the list: found: yes, list check: exit 0
- **L001_check_backup_by_restoring**: L001: Check a backup by restoring one file (8 matches)
Without L001_: found: no, list check: exit 0
PASS: found and on the list as L001, not found under the wrong name.
```

Git may also print a tag warning and a note about a "detached HEAD" while downloading. They are harmless here. If the last line is not `PASS`, look at the first error message above it. After a failed download, start again with the first block.

The search finds the lesson as soon as its file is there, and the list check names it until it has an entry. The third try is the trap: without `L001_` in its name the file is still in the folder, but the search does not find it, and the list check reports no problem because it looks only at numbered files. So a quiet list check is not enough: the search must also find your lesson.

## Record your own lesson

This works in a project made from an AGET template, and in a project of your own that has nothing from AGET yet. We tried the steps on a copy of the worker template and on a made-up project.

1. In the terminal window of the example, type `cd` and a space, drag your project's folder from the Finder into the window (or type its path), and press Enter. Then type `pwd`: it must print your project's folder before you go on. If you skipped the example or closed the window, first run the first and the third block.
2. Copy the three scripts into your project, once. These lines replace no file that you have. If a script of your own already has one of the three names, stop here, because step 5 would run yours.

   ```text
   mkdir -p .aget/evolution scripts
   cp -n "${work:?}/demo/worker/scripts/study_topic.py" scripts/
   cp -n "${work:?}/core/verification/validate_ldoc_index.py" scripts/
   cp -n "${work:?}/add_to_list.py" scripts/
   ```

   If you use Claude Code, also copy the two skills. The first may offer to file a lesson as an issue on GitHub, which can be public. Say no if the lesson is private.

   ```text
   mkdir -p .claude/skills
   cp -Rn "${work:?}/demo/worker/.claude/skills/aget-record-lesson" .claude/skills/
   cp -Rn "${work:?}/demo/worker/.claude/skills/aget-study-topic" .claude/skills/
   ```

3. Find your number. `ls .aget/evolution | grep '^L'` shows the lessons that are there; some templates come with one or two. After `L007` comes `L008`, and if nothing shows, yours is `L001`. After your first lesson, `grep next_id .aget/evolution/index.json` shows the next number too: `"next_id": 2` means `L002`. If the two differ, take the higher one.
4. In a text editor, fill in the form from "How it works" and save it in `.aget/evolution/` under a name like `L001_check_backup_by_restoring.md`, with your number and title. Use the same number in `id` and in the heading. On a Mac, Command-Shift-period shows folders like `.aget` in the save window, and in TextEdit first choose Format > Make Plain Text.
5. Add the lesson to the list, run the list check and search for it, with your own topic in place of `backup restore`:

   ```text
   python3 scripts/add_to_list.py .
   python3 scripts/validate_ldoc_index.py .
   python3 scripts/study_topic.py --topic "backup restore"
   ```

   - The first line must say "Added to the list" with your lesson. (It can also add lessons that came with your template; a second run adds nothing.) If your lesson does not show, check the file name: `L`, the number, an underscore, the title, `.md`.
   - The second should end with "PASS: L-doc index is consistent".
   - The third prints a long report. Your lesson should stand under "Related L-docs", which shows the five best matches. If it does not, try one word exactly as it stands in the lesson; the guide on [memory](https://www.aget.dev/capabilities/memory/) names more reasons.

6. If your project uses Git, record both files. Take out passwords and private matters first: a later `git push` sends the files to your project's shared copy, if it has one. Put in your own file name (twice) and number:

   ```text
   git add .aget/evolution/index.json .aget/evolution/L001_check_backup_by_restoring.md
   git commit -m "Record lesson L001" .aget/evolution/index.json .aget/evolution/L001_check_backup_by_restoring.md
   ```

   Add and commit the copied scripts and skills in the same way. AGET's commands for the end of a session, wind-down and sign-off, commit only files that you added with `git add` (since release v3.40.2). Sign-off can also run `git push`, which sends your commits to the project's shared copy; wind-down does not.

The search also looks into the folders beside your project and one level up, but only for a copy of AGET's main repository. If it stops with `PermissionError`, a folder there is closed to you; the last line of the error shows which. Python 3.14 skipped such a folder in our test, and 3.9 and 3.13 stopped. If you cannot use Python 3.14, move your project two folders deeper.

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| A numbered lesson is found, and the list check names it while it has no entry | One lesson, directly in `.aget/evolution/` |
| With its entry the lesson passes the list check | Our short script added the entry, not an agent |
| Without `L001_` in its name the lesson is not found, and the list check does not notice | The same lesson, renamed |

**Not shown**

- That an agent notices a lesson, writes it well, or looks for lessons without being asked. The example uses no AI model, and we did not start Claude Code for it or run a skill.
- That a "PASS" of the list check means more than this: every numbered lesson file has an entry. An entry whose file is gone passes, and so do two lessons with the same number, which can happen when two people save at the same time. In a project from a template, `python3 scripts/health_check.py` warns of a double number.
- That a lesson has the right form. The form on this page follows the specification. The `aget-record-lesson` skill gives your agent another layout, without the fields at the top; in our test the search and the list check accepted both. The release's own checkers of the form disagree: `migrate_ldoc_to_v2.py --validate` accepts the form on this page, and `validate_learning_doc.py` rejects it because it looks for the word "Insight". The checker that the specification names, `validate_ldoc.py`, is not in the release.
- That AGET's own scripts can make this list. Do not run the core repository's `generate_ldoc_index.py`, or `migrate_ldoc_to_v2.py` with `--update-index`, on it. The first replaces the whole file with `--force` or once you have more than 50 lessons, the second also together with `--validate`. They keep no backup, and in our test the list check then named our lesson as missing. The list check also overlooks an entry that an agent or a person adds to the `entries` list, which most templates bring for older records.
- That your agent asks you which kind of lesson it is. The skill lets it decide clear cases itself. To decide yourself, add the word "Framework" or "Domain" to your sentence.
- That a lesson stays private when an agent records it. For some lessons the skill tells the agent to offer an issue on GitHub. Before you say yes, read the text and ask where it goes: in this release it can end up in AGET's public repository.
- That older records are found. The advisor, consultant and worker templates each come with 219 older files in `.aget/evolution/` that the search skips, because their names do not start with `L`.

## Sources and further reading

- [Record-lesson skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-record-lesson/SKILL.md), [study-topic skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-study-topic/SKILL.md) and [topic search script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/study_topic.py), in the [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- [L-doc specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_LDOC_SPEC.md) (name, fields and sections: CAP-LDOC-001, 002, 004, 005 and 007) and [list check](https://github.com/aget-framework/aget/blob/v3.40.2/verification/validate_ldoc_index.py), in the [AGET core at v3.40.2](https://github.com/aget-framework/aget/tree/v3.40.2), commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`.
- [Evolution specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_EVOLUTION_SPEC.md): the other kinds of records in the same folder.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md): `git add` before wind-down and sign-off, and the fault of `--update-index`.

## Feedback and corrections

If you find an error or cannot reproduce the result, [open an issue](https://github.com/aget-framework/aget/issues) with the page URL, tag, Python version and observed result.

## Additional acknowledgements

Drafted with Claude Code for AGET Framework. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. Before publication, the AI agent that prepared this guide ran the example as written in bash and zsh, with a local copy of the public release in place of the download. Separate AI reviewers compared the text with the released files and read it as newcomers.
