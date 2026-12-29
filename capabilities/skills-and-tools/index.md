# Skills and Tools in AGET: reading the steps an agent gets and checking them after an edit

By AGET Framework · December 29, 2026

You can read the steps that an AI coding agent gets for a task, because they are a plain text file, and you can run the script they name yourself. After an edit, you can check whether the text still points to things that exist. AGET is a public set of templates and scripts for work with AI coding agents; it calls such a text file a skill. The example takes one command out of a skill, runs it, and then breaks the skill on purpose to see what three of AGET's checks report. It uses no AI model, so it does not show that an agent follows the steps.

## What you can do

Two things are easy to confuse:

- **A skill**, or [agent skill](https://w3id.org/aget/vocab#Agent_Skill), is text: steps for an agent, which reads them and decides what to do.
- **A tool**, in this guide, is a script. It works the same way whether an agent or a person starts it.

Because the one is text and the other an ordinary program, you can:

- **Read the steps first.** See what the agent will be told before you let it start.
- **Run the script yourself.** Look at the result without an agent in between.
- **Find a file that is missing.** The file check looks up `.md`, `.py`, `.yaml` and `.json` files that a skill names and reports those that are not there. It works on your own project too.
- **Find a skill that is missing.** The route check reports a skill that sends the agent on to another skill that does not exist.
- **Notice an edit.** AGET's repository holds a fingerprint of three of its skills, and the package check tells you whether their text still matches it.

## How it works

**Where they are.** Each skill has its own folder with one main file. The folders are in `.claude/skills/`, inside the folder of Claude Code. Some skills also call a script:

```text
.claude/skills/aget-study-topic/SKILL.md    the steps
scripts/study_topic.py                      the script that the steps call
```

AGET has 13 templates, which are starter projects that you copy. The [worker template](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2/.claude/skills) has 39 skills. The core repository, `aget-framework/aget`, holds the shared scripts and specifications and has 63 skills.

**How a skill is called.** In an AI coding tool that supports it, you type the skill's name as a [slash command](https://w3id.org/aget/vocab#Slash_Command), such as `/aget-study-topic release`. The [skill text](https://github.com/aget-framework/aget/blob/v3.40.2/.claude/skills/aget-study-topic/SKILL.md) tells the agent to run [`scripts/study_topic.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/study_topic.py) with your topic. That script searches the project's notes, plans and specifications for it.

**The file check.** [`validate_skill_dependencies.py`](https://github.com/aget-framework/aget/blob/v3.40.2/validation/validate_skill_dependencies.py) looks in a skill for paths of files, such as `scripts/study_topic.py`, and says which of these files are missing. You can point it at any project; [what it sees and what it does not](#in-your-own-project) is below.

**The route check.** Skills often send the agent on to another skill by its name, such as `/aget-wake-up`. AGET calls such a name a route. [`check_skill_route_contract.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/check_skill_route_contract.py) reads all skills of the repository it lies in. When a name has no skill folder, it fails and quotes the line, unless the line itself says that the skill is only planned or the like (see the limits below).

**The package check.** Three core skills, `aget-wake-up`, `aget-study-topic` and `aget-save-state`, are also offered as a [package](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGENT_SKILLS_PACKAGE.md), in a format meant for other AI coding tools too. A [list](https://github.com/aget-framework/aget/blob/v3.40.2/AGENT_SKILLS_PACKAGE.json) holds a SHA-256 digest of each, a fingerprint that changes when the file changes. [`validate_agent_skill_package.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_agent_skill_package.py) compares the files with the list. It also checks the few lines at the top of each file, such as name and description, and whether scripts called as `python3 scripts/...` exist. The example shows only the fingerprint part.

All three checks are in the core repository. No template has the route check or the package check, and the worker template has only an older copy of the file check.

The [portability guide](https://www.aget.dev/capabilities/portability/) uses the same three packaged skills. It is about where an AI coding tool looks for a skill; this guide is about what the skill says.

## Try it

You need a terminal with bash or zsh, Git, Python 3.9 or later and an internet connection; the example takes about 20 MB of disk. `git --version` and `python3 --version` show what you have. We ran it on macOS with Python 3.14.8 and 3.9.6; we did not try Linux. The example needs no Python packages, API key or AI model. It uses AGET release v3.40.2 (core commit `9f940004`).

Everything is written in one new temporary folder. `echo "$work"` prints where it is; keep it until you are done with this page. In the commands, `${work:?}` stands for that folder and stops the command if there is none, and `-B` keeps Python from writing cache files. Paste one block at a time, in order, into the same terminal window, and wait until each has finished.

First, get a copy of the core repository and look up the command in the skill. This runs nothing from the copy yet.

```bash
work=$(mktemp -d)
cd "${work:?}"
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "${work:?}/demo/aget"
cd "${work:?}/demo/aget"

echo "The skill tells the agent to run:"
grep -m 1 '^python3 scripts/' .claude/skills/aget-study-topic/SKILL.md
```

Now you can read both files before anything runs: `cat .claude/skills/aget-study-topic/SKILL.md` prints the whole skill, and `cat scripts/study_topic.py` prints the script. Then run the command yourself. The script's whole answer goes into `study.txt` in the temporary folder; the last line shows how many files it found.

```bash
echo "We run it ourselves with the topic release:"
python3 -B scripts/study_topic.py --topic "release" > "${work:?}/study.txt"
grep '^Found' "${work:?}/study.txt"
```

Next, keep a copy of the skill and run the three checks on the release as it is. At the end of the lines, `grep` picks the lines that matter, and `cut` leaves off two long fingerprints.

```bash
cp .claude/skills/aget-study-topic/SKILL.md "${work:?}/original.md"
echo "--- as released"
python3 -B validation/validate_skill_dependencies.py --verbose \
  --skill .claude/skills/aget-study-topic | grep -F '['
python3 -B scripts/check_skill_route_contract.py | grep -E '^(PASS|FAIL)|SKILL.md:'
python3 -B scripts/validate_agent_skill_package.py | cut -c 1-41
```

Add a harmless line to the skill in the temporary folder and run the same checks:

```bash
echo "--- with a harmless line"
echo 'Read the result twice.' \
  >> "${work:?}/demo/aget/.claude/skills/aget-study-topic/SKILL.md"
python3 -B validation/validate_skill_dependencies.py --verbose \
  --skill .claude/skills/aget-study-topic | grep -F '['
python3 -B scripts/check_skill_route_contract.py | grep -E '^(PASS|FAIL)|SKILL.md:'
python3 -B scripts/validate_agent_skill_package.py | cut -c 1-41
```

Add a line that names a skill and a script that do not exist:

```bash
echo "--- with two names that lead nowhere"
echo 'Then run /aget-brew-coffee and `scripts/brew_coffee.py`.' \
  >> "${work:?}/demo/aget/.claude/skills/aget-study-topic/SKILL.md"
python3 -B validation/validate_skill_dependencies.py --verbose \
  --skill .claude/skills/aget-study-topic | grep -F '['
python3 -B scripts/check_skill_route_contract.py | grep -E '^(PASS|FAIL)|SKILL.md:'
python3 -B scripts/validate_agent_skill_package.py | cut -c 1-41
```

Put the original back and check once more:

```bash
echo "--- with the original put back"
cp "${work:?}/original.md" \
  "${work:?}/demo/aget/.claude/skills/aget-study-topic/SKILL.md"
python3 -B validation/validate_skill_dependencies.py --verbose \
  --skill .claude/skills/aget-study-topic | grep -F '['
python3 -B scripts/check_skill_route_contract.py | grep -E '^(PASS|FAIL)|SKILL.md:'
python3 -B scripts/validate_agent_skill_package.py | cut -c 1-41
```

### Expected output

Observed on December 26, 2026 with Python 3.14.8 on macOS, in bash and zsh, each from an empty folder, with a local copy of the public release in place of the download. The FAIL and MISSING lines belong there: they are the point of the example. "Unhedged" means that the line has no word such as "future" or "planned"; see the limits below.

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

Git may also print a tag warning and a note about a "detached HEAD" while cloning. They are harmless here. A line that begins with `fatal:` is not: then the download failed, and you start again with the first block.

The checks answer different questions. The file check and the route check let the harmless line pass and name the script and the skill that are not there. The package check notices every change in the text of the three packaged skills, also a harmless one, but not a change inside the scripts that they call. It cannot say whether a change is good.

### In your own project

**Any project with skills in `.claude/skills/`.** They need not come from AGET. First see which skills there are, with your own folder instead of `~/my-project`:

```text
ls ~/my-project/.claude/skills
```

If there is no such folder, your skills may be in another one, such as `.agents/skills`: then use that name in the commands below too. Now run the file check from the temporary copy, in the same terminal window as the example; the first block of the example is enough. Write your own folder in both places instead of `~/my-project`, and one of the listed names instead of `my-skill`. The check only reads.

```text
cd "${work:?}/demo/aget"
python3 -B validation/validate_skill_dependencies.py --verbose \
  --base-dir ~/my-project --skill ~/my-project/.claude/skills/my-skill
```

For each path that it finds it prints a line with `[EXISTS]` or `[MISSING]`. It sees paths that stand alone between backquotes, contain a folder and end in `.md`, `.py`, `.yaml` or `.json`. As a rule it says nothing about shell or JavaScript files, `.yml` files, names without a folder, or paths with `../`.

It looks up the paths from the folder after `--base-dir`. If a skill names files from its own folder, such as `references/guide.md`, they are shown as `[MISSING]` although they are there. Then run the check a second time with the skill's folder after `--base-dir`, and look closer at the paths that are missing both times:

```text
python3 -B validation/validate_skill_dependencies.py --verbose \
  --base-dir ~/my-project/.claude/skills/my-skill \
  --skill ~/my-project/.claude/skills/my-skill
```

If the check says `No SKILL.md found`, look at the folder and the name again. If it says `No file dependencies found`, it saw no path. In both cases the PASS at the end means nothing.

The file check is a single script that needs nothing else from AGET, so you can copy it to a folder of your own and keep it.

**A project made from an AGET template.** Read a skill, then run the command it names, again with your own folder instead of `~/my-project`, and with your own topic:

```text
cd ~/my-project && cat .claude/skills/aget-study-topic/SKILL.md
cd ~/my-project && python3 scripts/study_topic.py --topic "release"
```

All 13 templates have this skill and its script. In our run on a new copy of the worker template, these commands changed no file. If you have no such project yet, [the home page](https://www.aget.dev/#start) shows how to get one.

When you are done with this page, type `echo "$work"` to see the name of the temporary folder, then `cd ~`, and delete that folder.

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| The command in the skill runs, with our topic filled in | One skill and one topic, run as a terminal command and not by calling the skill in an AI coding tool |
| A missing script and a missing skill are reported | One added line in one skill |
| A changed skill no longer matches its fingerprint | One of the three packaged skills |

**Not shown**

- That an agent follows the steps. The example asks no AI model to do so. A skill is an instruction, not a control.
- That the file check sees every file. Besides the limits named [above](#in-your-own-project), it skips paths that look like examples or placeholders, and it finds some paths without backquotes, but only in folders that AGET uses, such as `specs/`. Where the text has only the full command, `python3 scripts/study_topic.py --topic release`, it sees nothing. A command between backquotes that ends with the file name, such as `python3 scripts/study_topic.py`, it reports as missing even if the script is there. In the worker template we found three skills that tell the agent to run a script that is not there, and the check reports it for none of the three: `aget-analyze-ontology` (`record_invocation.py`), `aget-close-project` (`generate_project_plan_index.py`) and `aget-propose-initiative` (`validate_initiative_proposal.py`). So read a skill before you rely on it.
- That everything the file check reports matters. For all 39 skills of a new worker copy it reports 80 of 114 references as missing. Some are examples or files that you create later, so begin with one skill and judge each line yourself.
- That the route check finds every dead name. It knows only names that begin with `aget-`, as a rule with a slash in front, such as `/aget-wake-up`. It lets a name pass if it stands only in lines that also have a word such as "future" or "planned". At this release it lists 11 such names and still says PASS.
- That a skill is safe or comes from AGET. The fingerprints lie in the same repository as the skills, so someone who can change both can make them agree. They cover three of the 63 core skills. Of the other 60, 43 have lines at the top that the package check would not accept; that is about the format of the package, not about whether they work in your AI coding tool.

## Sources and further reading

- [The `aget-study-topic` skill](https://github.com/aget-framework/aget/blob/v3.40.2/.claude/skills/aget-study-topic/SKILL.md) and [its script](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/study_topic.py)
- [File check](https://github.com/aget-framework/aget/blob/v3.40.2/validation/validate_skill_dependencies.py), [route check](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/check_skill_route_contract.py) and [package check](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_agent_skill_package.py)
- [Agent Skills package guide](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGENT_SKILLS_PACKAGE.md): what the package holds, what it does not carry, and how to copy a skill by hand
- [Skill naming specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/SKILL_NAMING_CONVENTION_SPEC.md): how skills are named, and the rule that the files a skill names are checked before it is deployed
- [Agent Skills specification](https://agentskills.io/specification): the external format that the package check follows
- [AGET core at v3.40.2](https://github.com/aget-framework/aget/tree/v3.40.2), commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`, and [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`

## Feedback and corrections

If you find an error or cannot reproduce the result, [open an issue](https://github.com/aget-framework/aget/issues) with the page URL, tag, Python version and observed result.

## Additional acknowledgements

Drafted with Claude Code for AGET Framework. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. Before publication, the AI agent that prepared this guide ran the example in bash and zsh, with a local copy of the public release in place of the download. Separate AI reviewers checked the text for accuracy and readability.
