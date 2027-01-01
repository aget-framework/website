# Skills and Tools in AGET: reading the steps an agent gets and checking them after an edit

By AGET Framework · First pub. 2026-Dec-29 · Updated 2027-Jan-01

You add “Read the result twice.” to an agent’s instructions. The file and route checks pass, but the package check fails. What did it catch?

AGET compares the skill’s text with a recorded fingerprint. Even that small edit changes the fingerprint. When you add a line that names a missing file and a missing skill, the other two checks fail too. You’ll see which problem each report can identify.

**What was tested.** The exercise edits one packaged skill in a fresh AGET v3.40.2 core checkout. All three checks run there. The worker template is a separate comparison. None of the checks shows whether an agent follows the instructions.

## What you can do

A maintainer can read the instructions and test the command separately. Start with the distinction between the two:

- **A skill**, or [agent skill](https://w3id.org/aget/vocab#Agent_Skill), gives an agent written steps for a task.
- **A tool**, in this guide, is a script. Its results can depend on the working directory, available files, settings and permissions.

AGET provides project templates, skills and scripts. They let you do the following.

- **Read the steps first.** Find the intended command and its inputs.
- **Compare the result.** In the [disposable example](#try-it), compare the script’s output with the skill’s instructions. In a real project, review the skill with the maintainer before running anything. The search can execute a local extension and read neighboring folders.
- **Find a missing file.** The file check recognizes some paths ending in `.md`, `.py`, `.yaml` and `.json`. It can miss a command written out in full.
- **Find a skill that is missing.** The route check reports a skill that sends the agent on to another skill that does not exist.
- **Notice an edit.** AGET's repository holds a fingerprint of three of its skills, and the package check tells you whether their text still matches it.

## Switching AI tools

Does the new AI assistant list the skill? None of the three checks below asks the assistant. Check its list separately, then confirm the entry points to the intended instructions and the assistant has permission to use the scripts.

In a [separate Codex CLI 0.180.0 check](../portability/index.md#which-skills-codex-cli-listed-in-the-worker-copy), linking folders instead of individual files changed which skills appeared. That result concerns one tool version in a disposable worker. Leave your project’s existing folders in place.

## How it works

**Where they are.** Each skill has its own folder with one main file. The folders are in `.claude/skills/`, inside the folder of Claude Code. Some skills also call a script:

```text
.claude/skills/aget-study-topic/SKILL.md    the steps
scripts/study_topic.py                      the script that the steps call
```

At v3.40.2, the [worker template](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2/.claude/skills) is a starter project with 39 skill files under `.claude/skills/`. The core repository, `aget-framework/aget`, holds the shared scripts and specifications and has 63 skill files there.

**How a skill is called.** Some tools offer a [slash command](https://w3id.org/aget/vocab#Slash_Command) for selecting a skill. The [skill text](https://github.com/aget-framework/aget/blob/v3.40.2/.claude/skills/aget-study-topic/SKILL.md) asks an agent to run [`scripts/study_topic.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/study_topic.py) with a topic. That script searches notes, plans and specifications. It can read nearby projects and run a project's `scripts/study_topic_ext.py` if present.

When switching tools, keep the instructions and the scripts they need. Confirm separately that the destination can find and invoke the skill, use the right files and connections, and enforce the approvals you require. Until those checks pass, stick to reviewing the text. The example uses no assistant.

**The file check.** [`validate_skill_dependencies.py`](https://github.com/aget-framework/aget/blob/v3.40.2/validation/validate_skill_dependencies.py) looks for paths such as `scripts/study_topic.py` in the skill. It checks whether each recognized path exists. See [the limits](#in-your-own-project) before interpreting a pass.

**The route check.** A skill can refer to another by name, such as `/aget-wake-up`. [`check_skill_route_contract.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/check_skill_route_contract.py) scans `.claude/skills/*/SKILL.md`. It distinguishes missing names from those marked as planned or available only in a nearby core checkout. A directory without `SKILL.md` does not count as an installed skill. If the skills directory is missing, it prints `UNREACHABLE` and exits with code zero. That leaves the routes unchecked.

**The package check.** Three core skills, `aget-wake-up`, `aget-study-topic` and `aget-save-state`, are also offered as a [package](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGENT_SKILLS_PACKAGE.md), in a format meant for other AI coding tools too. A [package manifest](https://github.com/aget-framework/aget/blob/v3.40.2/AGENT_SKILLS_PACKAGE.json) holds a SHA-256 digest of each, a fingerprint that changes when the file changes. [`validate_agent_skill_package.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_agent_skill_package.py) compares the files with the list. It also checks the few lines at the top of each file, such as name and description, and whether scripts called as `python3 scripts/...` exist. The example shows only the fingerprint part.

All three checks in this example come from the core release. A copy in a template can differ.

Will another tool find those three skills? The [portability guide](../portability/index.md) reports that the advisor template passed a separate file discovery check, yet the startup prompt for Codex CLI 0.180.0 listed none of the three. That check used no AI model.

## Try it

**Checked with public downloads.** Compare the three checks after each edit. Which one notices a change that breaks no links? [See the internal check](#internal-check). The search found specifications in the local core checkout. The separate framework checkout was unavailable to that search.

The earlier example used macOS, bash and zsh, Git and Python 3.14.8 or 3.9.6. It used a local copy of AGET v3.40.2, core commit `9f940004`. The Bash script needs internet access to GitHub. It runs code from the download, saves reports, edits one skill in a temporary copy and restores its contents. It needs no AI account or additional Python packages.

For this exercise the maintainer needs a fresh disposable environment with no personal files, credentials, other checkouts or custom Git settings. No assistant should be running there. If access to GitHub is unauthorized or isolation is uncertain, stop. A download request cannot be recalled. The block is designed to run as one Bash script. On an error or unexpected output, abandon the environment and start fresh. Discard the whole environment after inspection.

The checks compare the original with two successive edits and a restored copy. Each check saves its full report before any lines are selected for display.

If `example.sh` already exists, stop and choose a fresh workspace. Save the complete block as `example.sh` in the disposable workspace. Run it with `bash example.sh`.

Allow extra disk space for downloads and temporary files. The December 30 Bash run with Python 3.14.8 used about 18 MB in its exercise directory at completion. Peak usage can be higher.

Git may print a tag warning ending in “is not a commit!” and a note about a “detached HEAD” while cloning. Both are harmless here. The example checks the exact commit before it goes on.

```bash
(
set -eu
unset AGET_STUDY_ROOT AGET_CANONICAL_ROOT
work=$(mktemp -d)
cd "${work:?}"
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "$work/demo/aget"
cd "$work/demo/aget"
test "$(git rev-parse HEAD)" = 9f9400043656bdb69db707cba0bd1afbf0fb366a
skill=.claude/skills/aget-study-topic
file="$skill/SKILL.md"
test -f "$file"
test ! -L "$file"
echo "The skill tells the agent to run:"
grep -m 1 '^python3 scripts/' "$file"
echo "We run it ourselves with the topic release:"
python3 -B scripts/study_topic.py --topic release > "$work/study.txt"
grep '^Found' "$work/study.txt"
cp "$file" "$work/original.md"

checks() {
  report="$work/$1"
  mkdir "$report"
  files=0
  routes=0
  package=0
  python3 -B validation/validate_skill_dependencies.py --verbose --check \
    --skill "$skill" > "$report/files" || files=$?
  python3 -B scripts/check_skill_route_contract.py > "$report/routes" || routes=$?
  python3 -B scripts/validate_agent_skill_package.py > "$report/package" || package=$?
  grep -F '[' "$report/files"
  grep -E '^(PASS|FAIL|UNREACHABLE)|SKILL.md:' "$report/routes"
  cut -c 1-41 "$report/package"
  test "$files:$routes:$package" = "$2"
  grep -Fq '[EXISTS] scripts/study_topic.py' "$report/files"
  if test "$routes" = 0; then
    grep -q '^PASS' "$report/routes"
  else
    grep -Fq '/aget-brew-coffee' "$report/routes"
    grep -Fq '[MISSING] scripts/brew_coffee.py' "$report/files"
  fi
  if test "$package" = 1; then
    grep -Fq 'aget-study-topic: sha256 mismatch' "$report/package"
  fi
}

echo "--- as released"
checks original 0:0:0
echo "--- with a harmless line"
echo 'Read the result twice.' >> "$file"
checks harmless 0:0:1
echo "--- with two names that lead nowhere"
echo 'Then run /aget-brew-coffee and `scripts/brew_coffee.py`.' >> "$file"
checks broken 1:1:1
echo "--- with the original put back"
cp "$work/original.md" "$file"
cmp "$work/original.md" "$file"
checks restored 0:0:0
echo "Original skill restored and all four comparisons matched."
)
```

### What the earlier example printed

The following lines come from the earlier exercise on December 26, 2026 with Python 3.14.8 on macOS, in bash and zsh, starting empty and using a local release. The current version adds a final confirmation and uses `--check` to make a missing file return a failing status. The FAIL and MISSING lines below are expected. “Unhedged” means there is no qualifying word such as “future” or “planned”.

```text
The skill tells the agent to run:
python3 scripts/study_topic.py --topic "$ARGUMENTS"
We run it ourselves with the topic release:
Found **65** related artifacts:
--- as released
    [EXISTS] scripts/study_topic.py
PASS — every unhedged route reference resolves.
Agent Skills package: PASS (3 skills)
--- with a harmless line
    [EXISTS] scripts/study_topic.py
PASS — every unhedged route reference resolves.
Agent Skills package: FAIL (3 skills)
  FAIL: aget-study-topic: sha256 mismatch
--- with two names that lead nowhere
    [MISSING] scripts/brew_coffee.py
    [EXISTS] scripts/study_topic.py
FAIL — 1 route(s) promised without hedge and absent:
      aget-study-topic/SKILL.md:140: Then run /aget-brew-coffee and `scripts/brew_coffee.py`.
Agent Skills package: FAIL (3 skills)
  FAIL: aget-study-topic: sha256 mismatch
--- with the original put back
    [EXISTS] scripts/study_topic.py
PASS — every unhedged route reference resolves.
Agent Skills package: PASS (3 skills)
```

A failed download, a missing report or an unreachable skills folder invalidates the comparison.

The checks answer different questions. The file check and the route check let the harmless line pass and name the script and the skill that are not there. The package check notices every change in the text of the three packaged skills, also a harmless one, but not a change inside the scripts that they call. It cannot say whether a change is good.

### In your own project

Read the skill and identify the base folder for every relative path before interpreting a report. A path such as `references/guide.md` might exist relative to the skill folder and look missing from the project root. The file check uses `--base-dir` for relative references. Absolute paths and links can lead elsewhere. Keep project paths and report contents private.

A report saying `No SKILL.md found` or `No file dependencies found` can still end in PASS. Neither tells you that the script exists. The checker generally looks for a path containing a folder and a recognized extension inside backquotes. It can skip examples and paths containing `../`.

The earlier guide reported no file changes when the topic search ran in a new worker copy. Your maintainer should review any local extension, search settings and permissions before deciding whether to run it in your project. The [home page](https://www.aget.dev/#start) describes the starting templates.

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| The command in the skill runs, with our topic filled in | One skill and one topic, run as a terminal command and not by calling the skill in an AI coding tool |
| A missing script and a missing skill are reported | One added line in one skill |
| A changed skill no longer matches its fingerprint | One of the three packaged skills |

**Not shown**

- That an agent follows the steps. The example asks no AI model to do so. A skill is an instruction, not a control.
- That the file check sees every file. Besides the [limits in your own project](#in-your-own-project), it skips paths that look like examples or placeholders, and it finds some paths without backquotes, but only in folders that AGET uses, such as `specs/`. Where the text has only the full command, `python3 scripts/study_topic.py --topic release`, it sees nothing. A command between backquotes that ends with the file name, such as `python3 scripts/study_topic.py`, it reports as missing even if the script is there. In the worker template we found three skills that tell the agent to run a script that is not there, and the check reports it for none of the three: `aget-analyze-ontology` (`record_invocation.py`), `aget-close-project` (`generate_project_plan_index.py`) and `aget-propose-initiative` (`validate_initiative_proposal.py`). So read a skill before you rely on it.
- That everything the file check reports matters. For all 39 skills of a new worker copy it reports 80 of 114 references as missing. Some are examples or files that you create later, so begin with one skill and judge each line yourself.
- That the route check finds every dead name. It knows only names that begin with `aget-`, as a rule with a slash in front, such as `/aget-wake-up`. It lets a name pass if it stands only in lines that also have a word such as "future" or "planned". At this release it lists 11 such names and still says PASS.
- That a skill is safe or comes from AGET. The fingerprints lie in the same repository as the skills, so someone who can change both can make them agree. They cover three of the 63 core skills. Of the other 60, 43 have lines at the top that the package check would not accept; that is about the format of the package, not about whether they work in your AI coding tool.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer.

A direct search for release returned 65 results in this checkout. After the harmless edit, only the package check failed. After the broken references were added, the file and route checks failed too. The package check still reported a changed fingerprint. After restoration, all three passed and the skill file matched its original bytes. This was a command-line test. No assistant invoked the skill.

## Sources and further reading

**What belongs in a skill?** The [Agent Skills specification](https://agentskills.io/specification) covers the name, description and instructions in `SKILL.md`. Check the tool’s listing separately to see whether it found the skill.

**AGET sources for this example**

- [The `aget-study-topic` skill](https://github.com/aget-framework/aget/blob/v3.40.2/.claude/skills/aget-study-topic/SKILL.md) and [the study_topic.py script](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/study_topic.py)
- [File check](https://github.com/aget-framework/aget/blob/v3.40.2/validation/validate_skill_dependencies.py), [route check](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/check_skill_route_contract.py) and [package check](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_agent_skill_package.py)
- [Agent Skills package guide](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGENT_SKILLS_PACKAGE.md): what the package holds, what it does not carry, and how to copy a skill by hand
- [Skill naming specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/SKILL_NAMING_CONVENTION_SPEC.md): how skills are named, and the rule that the files a skill names are checked before it is deployed
- [AGET core at v3.40.2](https://github.com/aget-framework/aget/tree/v3.40.2), commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`, and [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

If you are authorized to post publicly, [open an issue](https://github.com/aget-framework/aget/issues) with the guide URL, tag, Python version and a short description using the sample data. Leave out project paths, logs and private instructions. If unsure, keep the report private.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

The original example used publicly released Apache-2.0 source. The original authoring agent ran it in bash and zsh with a local copy in place of the download. Separate AI reviewers checked the text for accuracy and readability. Those checks apply to the earlier version.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes. Noted that Git’s tag warning is harmless here.
- **2026-Dec-30** · Added `--check` so a missing file returns a failing status. The example now checks each result and verifies that the restored skill matches the original byte for byte.
