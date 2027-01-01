# Learning in AGET: saving a lesson so that you can find it again

By AGET Framework · First pub. 2026-Dec-29 · Updated 2027-Jan-01

You’re looking for a teammate’s lesson, “Check a backup by restoring one file.” The backup job can report success even when it copies an empty folder. The lesson is still in the index. Why can’t you find it by topic?

In AGET, you can save the lesson as a text file and search for it by topic. A separate check compares lesson numbers with the index. In this example, removing the entire `L001_` prefix from the filename puts the file outside both checks. Search misses it and the index check still passes.

**What was tested.** The exercise uses a fresh AGET v3.40.2 worker for search and the v3.40.2 core checker for the index. It tests retrieval. Whether an agent will use the lesson is a separate question.

**Changing AI tools?** Look for the lesson file and its original name first. Before recording another lesson, [check whether the assistant lists the skill](../skills-and-tools/index.md#switching-ai-tools) `/aget-record-lesson`. It can lead to a GitHub issue. Confirm where the text can be sent and who may read it first. This exercise tests the search and index scripts only.

## What you can do

Follow a lesson from the first time you write it to the day someone looks for it again.

- **Save it.** One lesson is one text file, which you or your agent can write, read and correct.
- **Find it.** Give a script a topic, and it names the lessons that match best.
- **Check its number.** A second script reports numbers it finds in eligible filenames but cannot find in the index.

The worker includes written instructions for Claude Code called `/aget-record-lesson` and `/aget-study-topic`. The recording skill can lead to an issue on GitHub. The example uses neither skill and sends no lesson to an agent or issue tracker.

First decide whom the lesson helps.

- **It is a rule for the work that would also help in a project about something else.** The worker uses `.aget/evolution/`, with a number. "Restore one file before you trust a backup" is such a lesson. The record-lesson skill calls this kind "Framework".
- **It depends on your own subject or setup,** such as the day your invoices close. The worker uses `knowledge/patterns/`, without a number. The skill calls this kind "Domain".

This page follows the first kind. For the second, the guide on [memory](../memory/index.md) explains file search. Before recording real information, ask your maintainer who can read it and whether the project shares files or issues.

## How it works

**The file.** AGET calls a lesson file a [learning document](https://w3id.org/aget/vocab#Learning_Document), or L-doc. Its name is `L`, a number of three or four digits, an underscore, a short title in lower case with underscores between the words, and `.md`: for example `L001_check_backup_by_restoring.md`. Here is the form used in the exercise. Notice the matching number in the heading and the two spaces before the summary.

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

**The list.** The worker’s `.aget/evolution/index.json` contains older records. The demo adds a top-level entry named `L001` and sets `next_id` to 2. That number is a hint. It cannot reserve a number for someone editing a shared project.

**The search.** [`study_topic.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/study_topic.py) is included in the worker [template](https://w3id.org/aget/vocab#Agent_Template_Repository). It reads the lesson files themselves, not the list. At the top level of `.aget/evolution/` it searches only Markdown files whose names start with `L`. In subfolders it also searches Markdown files without that initial letter. The index check below skips subfolders. It matches words, not meaning, so use the words that you would search for.

**The list check.** [`validate_ldoc_index.py`](https://github.com/aget-framework/aget/blob/v3.40.2/verification/validate_ldoc_index.py) looks directly in `.aget/evolution/` for Markdown filenames beginning with `L`, digits and an underscore. It compares the set of those IDs with recognized entries in the index and prints up to ten missing IDs. Exit 1 can also mean that the index itself is missing or invalid. Check the message. Exit 0 allows duplicate IDs and entries without files. The example gets this checker from the core repository.

**The agent's part.** `/aget-record-lesson` starts an [agent skill](https://w3id.org/aget/vocab#Agent_Skill), which is a [page of written steps](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-record-lesson/SKILL.md) for the agent and not a program. The steps include the entry on the list, but not its form, and nothing makes sure that the agent adds it. A new tool must be checked for skill discovery, project access, external connections and approval behavior. Sharing a file does not establish any of those.

## Try it

**Checked with public downloads.** Check whether a lesson remains searchable after its filename changes. [See the internal check](#internal-check). For zsh, set the private temporary-file prefix as shown below. The results cover the local checkout. The shared framework pattern and specification collections were unavailable to the search.

Use Git, bash or zsh, and Python 3.14.8 or 3.9.6 on macOS, as in the earlier trials. The downloads need an internet connection. Check the programs with `git --version` and `python3 --version`. The example uses AGET v3.40.2 (core `9f940004`, worker `1394d886`) without extra Python packages, API keys or AI models.

Use a fresh, disposable macOS environment with no private files, saved credentials, custom Git hooks or project settings. The example contacts GitHub and runs downloaded code. The worker search can read nearby folders. Use only the sample data. If you cannot isolate the exercise or verify the source, stop here.

Save the whole block as `example.sh` in the empty workspace. Run it with `bash example.sh` or use the zsh instructions below.

**If you use zsh**, first verify that `TMPDIR` is an absolute path to a writable, private temporary directory inside this disposable environment. If it is unset, shared or uncertain, stop. The shell can otherwise try to write outside the environment even when `TMPDIR` is set. Give zsh a private file prefix when you start it with `TMPPREFIX="${TMPDIR%/}/zsh" zsh example.sh`.

The script prints a fresh temporary path for the downloads, sample files and reports. On any unexpected error or missing confirmation, stop and abandon the environment. A failed attempt can leave an empty file. Discard the environment after inspection, including the script and temporary files. Start fresh to repeat.

The script saves one synthetic lesson, adds an index entry, then renames the file. Expect the **first** check to name L001 as missing. The helper is specific to this disposable worker. It rewrites the index, uses a fixed temporary name and can add entries for other files. Never run it on an existing project.

Allow extra disk space for downloads and temporary files. The December 30 Bash run with Python 3.14.8 used about 22.4 MB in its exercise directory at completion. Peak usage can be higher.

Git may print a tag warning ending in “is not a commit!” and a note about a “detached HEAD” while cloning. Both are harmless here. The example checks the exact commit before it goes on.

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
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "$work/core"
test "$(git -C "$work/core" rev-parse HEAD)" = 9f9400043656bdb69db707cba0bd1afbf0fb366a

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

check_lesson() {
  python3 -B "${work:?}/demo/worker/scripts/study_topic.py" \
    --topic "backup restore" > "${work:?}/search.txt"
  found=no
  if grep -Eq '^[-] [*][*](L001_)?check_backup_by_restoring[*][*]:' "$work/search.txt"; then
    found=yes
  else
    test "$?" = 1
  fi
  code=0
  python3 -B "${work:?}/core/verification/validate_ldoc_index.py" \
    "${work:?}/demo/worker" > "${work:?}/list_check.txt" || code=$?
  echo "$1 found: $found, list check: exit $code"
  if [ "$code" = 1 ]; then
    grep -F 'L-doc file not in index: L001' "$work/list_check.txt"
  else
    test "$code" = 0
    grep -Fq 'PASS: L-doc index is consistent' "$work/list_check.txt"
  fi
  results="$results$found$code "
}
results=""
check_lesson "Saved:"
test "$results" = "yes1 "
python3 -B "$work/add_to_list.py" "$work/demo/worker"
check_lesson "On the list:"
test "$results" = "yes1 yes0 "
grep -F "**L001_" "$work/search.txt"
mv "${work:?}/demo/worker/.aget/evolution/L001_check_backup_by_restoring.md" \
  "${work:?}/demo/worker/.aget/evolution/check_backup_by_restoring.md"
check_lesson "Without L001_:"
test "$results" = "yes1 yes0 no0 " && grep -Fq '| Ldocs | 0 |' "$work/search.txt" || exit 1
test -f "$work/demo/worker/.aget/evolution/check_backup_by_restoring.md"
echo 'Verified the three states. The renamed file still exists.'
)
```

### What the earlier example printed

On December 26, 2026 the author recorded this output with Python 3.14.8 on macOS, in bash and zsh. The revised block prints the temporary path and ends with a different confirmation.

```text
Saved: found: yes, list check: exit 1
    - L-doc file not in index: L001
Added to the list: L001 Check a backup by restoring one file
On the list: found: yes, list check: exit 0
- **L001_check_backup_by_restoring**: L001: Check a backup by restoring one file (8 matches)
Without L001_: found: no, list check: exit 0
PASS: found and on the list as L001, not found under the wrong name.
```

The search finds the lesson as soon as its file is there, and the list check names it until it has an entry. The third try is the trap: without `L001_` in its name the file is still in the folder, but the search does not find it, and the list check reports no problem because it looks only at numbered files. So a quiet list check is not enough: the search must also find your lesson.

## Record your own lesson

Start by drafting the rule in words. What failed, what evidence showed it, and what should someone check next time? A successful backup message is weaker evidence than a working restore. For an unconfirmed idea, the example’s observation status makes that uncertainty visible.

For a real project, give the maintainer a non-sensitive description and ask which process allocates a unique number and updates the index. The earlier authors reported trials in a worker copy and a made-up project. They did not establish safe installation into an existing repository. In particular, adding a skill can change future agent behavior. The example does not authorize a software installation, index replacement, Git operation or issue filing.

Before sharing a lesson, inspect staged files and every outgoing commit. In the v3.40.2 worker [session script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/aget_session_protocol.py), wind-down and sign-off can commit staged files. Sign-off can also push to the remote. When it detects a name such as `.env` or a file ending in `.pem` in outgoing changes, it holds the push. The local commit can remain. A `.key` suffix alone does not trigger this check. It can miss files, does not scan their contents and cannot protect a separate `git push`.

If the search stops with a permissions error, treat the result as incomplete. The original authors reported that Python 3.14 skipped a nearby folder where 3.9 and 3.13 stopped. Skipping a folder still leaves a gap.

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| A numbered lesson is found, and the list check names it while it has no entry | One lesson, directly in `.aget/evolution/` |
| With its entry the lesson passes the list check | Our short script added the entry, not an agent |
| Without `L001_` in its name the lesson is not found, and the list check does not notice | The same lesson, renamed |

**Not shown**

- That an agent notices a lesson, writes it well, or looks for lessons without being asked. The example uses no AI model, and we did not start Claude Code for it or run a skill.
- That the lesson has a unique number or a current entry. Two filenames with the same ID collapse into one number in the check, and an outdated entry can pass.
- That a lesson has the right form. The form on this page follows the specification. The `aget-record-lesson` skill gives your agent another layout, without the fields at the top; in our test the search and the list check accepted both. The release's own checkers of the form disagree: `migrate_ldoc_to_v2.py --validate` accepts the form on this page, and `validate_learning_doc.py` rejects it because it looks for the word "Insight". The checker that the specification names, `validate_ldoc.py`, is not in the release.
- That AGET's own scripts can make this list. Do not run the core repository's `generate_ldoc_index.py`, or `migrate_ldoc_to_v2.py` with `--update-index`, on it. The first can replace the index when forced or when it counts over 50 matching files and considers the index stale. The second can rewrite it even during validation. The authors reported that the checker then flagged their sample ID as missing. The list check also overlooks an entry that an agent or a person adds to the `entries` list, which this worker uses for older records.
- That a skill keeps your lesson private. A filing can be public. The project owner should confirm what is allowed before any information leaves the project.
- That older records appear in results. In this worker release, 219 top-level Markdown files lack the initial `L` and fall outside the lesson search.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer. Bash also completed with Python 3.9.6. In an earlier trial without the private prefix, zsh 5.9 stopped on both Python versions while creating a temporary file for multi-line input. Each attempt left an empty sample file in the disposable copy. The retries succeeded after the operator set the prefix. In a separate test of the revised directions, a separate operator started the printed zsh command from Bash with no inherited `TMPPREFIX`. It completed on the first attempt with both Python versions.

The lesson was searchable before it had an index entry. The first check named L001 as missing. The second accepted the new entry. After the rename, the file remained on disk and the index check passed, yet the search returned no lesson. A successful index check alone cannot prove that the lesson is discoverable.

## Sources and further reading

**Why did the lesson disappear from search?**

The sample drops the filename prefix. The index entry survives, but the topic search skips the renamed file. Git has no committed history for this example.

If both names were committed in your project, [Git’s history options](https://git-scm.com/docs/git-log) explain how to follow the rename. GM-RKB, an affiliated glossary, describes the [learning document](https://www.gabormelli.com/RKB/Learning_Document) the index points to.

**AGET sources for this example**

- [Record-lesson skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-record-lesson/SKILL.md), [study-topic skill](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/.claude/skills/aget-study-topic/SKILL.md) and [topic search script](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/scripts/study_topic.py), in the [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- [L-doc specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_LDOC_SPEC.md) (name, fields and sections: CAP-LDOC-001, 002, 004, 005 and 007) and [list check](https://github.com/aget-framework/aget/blob/v3.40.2/verification/validate_ldoc_index.py), in the [AGET core at v3.40.2](https://github.com/aget-framework/aget/tree/v3.40.2), commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`.
- [Evolution specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_EVOLUTION_SPEC.md): the other kinds of records in the same folder.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md): `git add` before wind-down and sign-off, and the fault of `--update-index`.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For a reproducible error, [open an issue](https://github.com/aget-framework/aget/issues) only if you are authorized to publish it. Include the page URL, release, Python version, failing step and a short result from the synthetic example. Omit local paths, private text, credentials and raw logs. If in doubt, keep the report private.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

The example uses publicly released Apache-2.0 source. Before the original publication, the AI agent that prepared this guide ran the earlier example in bash and zsh, with a local copy of the public release in place of the download. Separate AI reviewers compared the text with the released files and read it as newcomers.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes. Noted that Git’s tag warning is harmless here.
- **2026-Dec-30** · Added a check that the renamed lesson still exists. The example now confines index replacement to a disposable copy and directs real projects to their maintainer for a unique number.
