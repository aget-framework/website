# Portability in AGET: one set of project files for more than one AI coding tool

By AGET Framework · December 26, 2026 · updated December 29, 2026

You can keep one instructions file and one copy of each shared skill, and place them where more than one AI coding tool looks for them. AGET is a public set of templates and scripts for work with AI coding agents; a skill is a folder with instructions for one kind of task. You can also check which parts of a project are in a shared location and which are set up for one tool only. Two catches: Codex CLI 0.180.0 did not list a skill when only its file was linked, so link the whole skill folder; and it loaded only the first 32,768 bytes of `AGENTS.md`, the instructions file. The example starts no AI coding tool. Below we also report what Codex listed, and what three tools answered about one added rule. None of this shows that the tools support AGET equally.

## What you can do

With AGET you can:

- **Write a rule once.** AGET templates, which are starter projects that you copy, keep their instructions in `AGENTS.md`. `CLAUDE.md`, the name Claude Code uses, is a symbolic link to the same file.
- **Share a skill without copying it.** An [agent skill](https://w3id.org/aget/vocab#Agent_Skill) can stay in `.claude/skills/` and also be reachable through `.agents/skills/`, where Codex looks, by linking the skill's folder.
- **Check a project.** A released script reports whether three basic session skills are in `.agents/skills/` or `.codex/skills/`. It looks for files, not for what a tool lists.
- **See what stays behind.** Most skills and the hook settings are in `.claude/`, Claude Code's own folder.

## How it works

AGET v3.40.2 does this with ordinary files:

- [`AGENTS.md`](https://github.com/aget-framework/template-advisor-aget/blob/v3.40.2/AGENTS.md) holds the instructions, and [`CLAUDE.md`](https://github.com/aget-framework/template-advisor-aget/blob/v3.40.2/CLAUDE.md) links to it. We found this in all 13 AGET template repositories we checked at this tag.
- [`.agents/skills/`](https://github.com/aget-framework/template-advisor-aget/tree/v3.40.2/.agents/skills) in the advisor [template](https://w3id.org/aget/vocab#Agent_Template_Repository) has three skills: `aget-wake-up`, `aget-study-topic` and `aget-save-state`. In each, `SKILL.md` is a link to the file in `.claude/skills/`. Of the 13 templates, only the advisor has this folder.
- [`validate_codex_skill_discovery.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_codex_skill_discovery.py) looks for those three skills in `.agents/skills/` or `.codex/skills/`. Its name refers to Codex CLI, but it only reads files: PASS does not mean that Codex lists the skills. So it passes on the advisor's file links.
- [`validate_agent_skill_package.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_agent_skill_package.py) checks the core repository's entries for the three skills, including the header at the top of each file. Those entries are file links too.
- [`.claude/settings.json`](https://github.com/aget-framework/template-advisor-aget/blob/v3.40.2/.claude/settings.json) registers a [hook](https://w3id.org/aget/vocab#Software_Hook), a command that runs on an event. It is written for Claude Code.

The [skills package guide](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGENT_SKILLS_PACKAGE.md) says what does not travel with the three skills: the scripts they call, hooks, permission settings and push controls. A skill can have an `allowed-tools` line. It does not limit the agent: in Claude Code the listed tools can run without asking you, and another AI tool may ignore the line. Set the permissions in each tool yourself.

## Link the folder, not the file

AGET's [v3.29.0 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.29.0.md) announced these three skills for Codex-native discovery. We checked: we built the startup prompt of Codex CLI 0.180.0 with `codex debug prompt-input`, which calls no model, in fresh copies of the core repository and the two templates, with an empty home folder.

- Advisor template as released, with three file links: Codex listed none of the three skills.
- Core repository as released, with three file links: none.
- Worker template with three file links added: none.
- Worker template with the three skill folders linked: all three.
- Worker template with the three files copied: all three.

So the example below links folders. On a copy of the advisor template the old folders are in the way: `ln -s` onto one only drops a dead link inside it, Codex still lists none, and the released check still says PASS. The last block of the example removes each old link and folder first. We did not check what other tools list through either kind of link.

## Keep AGENTS.md under Codex's limit

Codex CLI 0.180.0 loaded only the first 32,768 bytes of `AGENTS.md` in our check, and dropped what came after; that check showed no warning. The advisor template's file is 29,754 bytes, so about 3,000 bytes of your own rules fit, and a rule added at the end is the first to be lost. `AGENTS.md` files in subfolders on the way to where you work share the same limit. Put your own rules near the top, keep the file under the limit (in its folder, `wc -c AGENTS.md` prints its size in bytes), or raise it with `project_doc_max_bytes = 65536` near the top of `~/.codex/config.toml`, before any `[section]`, which brought the lost line back in our check.

## Try it

You need a terminal with bash or zsh, Git, Python 3.9 or later and an internet connection; the example takes about 30 MB of disk. We ran it on macOS with Python 3.14.8 and 3.9.6; we did not try Linux. The example needs no Python packages, API key or AI model. It uses AGET release v3.40.2 (core commit `9f940004`, advisor template `650cfeaa`, worker template `1394d886`). Everything is written in one temporary folder. `echo "$work"` prints its name; if you run the blocks from a file, make that the last line of the file. When you are done, type `cd ~` and delete that folder. Run the blocks in order in one terminal session; to try again, start from the first block. On a Mac, paste into zsh, or save the blocks to a file and run it: the bash that comes with macOS can garble a paste of more than about 1,000 characters. Do not add `set -e` to that file: some checks are meant to fail.

First, add a rule to `AGENTS.md` and look for it through `CLAUDE.md`. As a control, look for it in a separate copy made before the change.

```bash
work=$(mktemp -d)
cd "${work:?}"
for repo in aget template-advisor-aget template-worker-aget; do
  git clone --quiet --depth 1 --branch v3.40.2 \
    "https://github.com/aget-framework/$repo.git" "${work:?}/$repo"
done

rule="Ask before deleting a file."
cp "${work:?}/template-advisor-aget/AGENTS.md" "${work:?}/separate-copy.md"
printf '\n%s\n' "$rule" >> "${work:?}/template-advisor-aget/AGENTS.md"
linked=$(grep -c "$rule" template-advisor-aget/CLAUDE.md)
copied=$(grep -c "$rule" separate-copy.md)
echo "New rule visible through CLAUDE.md: $linked"
echo "New rule visible in the separate copy: $copied"
```

Next, count what is shared and what is not. The last lines apply AGET's package check for one skill, which reads its header, to the core copies and to the advisor's copies.

```bash
python3 -B - <<'PY'
import json
import sys
from pathlib import Path

sys.path.insert(0, "aget/scripts")
from validate_agent_skill_package import validate_skill

names = ("aget-wake-up", "aget-study-topic", "aget-save-state")
advisor = Path("template-advisor-aget")
claude = {p.parent.name for p in advisor.glob(".claude/skills/*/SKILL.md")}
shared = {p.parent.name for p in advisor.glob(".agents/skills/*/SKILL.md")}
assert shared == set(names)
for name in names:
    link = advisor / ".agents/skills" / name / "SKILL.md"
    assert link.samefile(advisor / ".claude/skills" / name / "SKILL.md")
print(f"Skills in .claude/skills: {len(claude)}")
print(f"Also reachable in .agents/skills: {len(shared)}")
print(f"Only in .claude/skills: {len(claude - shared)}")

hooks = json.loads((advisor / ".claude/settings.json").read_text())["hooks"]
print("Hook events in .claude/settings.json: " + ", ".join(hooks))
others = [n for n in (".codex", ".gemini", "GEMINI.md", ".cursor")
          if (advisor / n).exists()]
print("Tool-specific files for Codex, Gemini or Cursor:", ", ".join(others) or "none")

for repo in ("aget", "template-advisor-aget"):
    ok = sum(not validate_skill(Path(repo, ".agents/skills", n), n)
             for n in names)
    print(f"Skill headers accepted in {repo}: {ok} of 3")
PY
codes=$?
```

Next, run the released check on both templates. The worker template has neither `.agents/skills/` nor `.codex/skills/`, so it should fail. Then link three skill folders and check again.

```bash
discover() {
  printf '%s: ' "$2"
  python3 -B aget/scripts/validate_codex_skill_discovery.py "$1"
  codes="$codes$?"
}

discover template-advisor-aget "Advisor"
discover template-worker-aget "Worker, as released"

mkdir -p "${work:?}/template-worker-aget/.agents/skills"
for skill in aget-wake-up aget-study-topic aget-save-state; do
  ln -s "../../.claude/skills/$skill" \
    "${work:?}/template-worker-aget/.agents/skills/$skill"
done
discover template-worker-aget "Worker, with three folders linked"

if [ "$codes" = "0010" ] && [ "$linked$copied" = "10" ]; then
  echo "PASS: linked files stayed in step and the missing skills were reported"
else
  echo "FAIL: unexpected results $codes $linked$copied"
  false
fi
```

Last, repair a copy of the advisor template so that Codex can list its skills. As written it repairs the temporary copy. For your own advisor copy, replace the second line with `old=".agents/skills/$skill"` and run the loop from the copy's top folder. It deletes only links and the folders that held them, never the text of a skill: it changes a folder only where `.claude/` holds the real file and the folder's one entry is a link to it, as the template ships them.

```bash
for skill in aget-wake-up aget-study-topic aget-save-state; do
  old="${work:?}/template-advisor-aget/.agents/skills/$skill"
  real="$old/../../../.claude/skills/$skill/SKILL.md"
  if [ -w "${old%/*}" ] && [ ! -L "$old" ] &&
     [ -L "$old/SKILL.md" ] && [ ! -L "$real" ] &&
     [ "$old/SKILL.md" -ef "$real" ] && [ "$(ls -A "$old")" = "SKILL.md" ]; then
    rm "$old/SKILL.md" && rmdir "$old" && ln -s "../../.claude/skills/$skill" "$old"
  fi
  if [ -L "$old" ] && [ -f "$old/SKILL.md" ]; then
    echo "$skill: the folder is now a link"
  else
    echo "$skill: left as it was"
  fi
done
```

### Expected output

Observed on December 26, 2026 with Python 3.14.8 and 3.9.6 on macOS, in bash and zsh, each from an empty folder (exit code 0 each time). Judge your run by the line that begins with `PASS: linked files`, not by the exit code: after a failed download the last block still ends with exit code 0. The three lines after it report the last block.

```text
New rule visible through CLAUDE.md: 1
New rule visible in the separate copy: 0
Skills in .claude/skills: 41
Also reachable in .agents/skills: 3
Only in .claude/skills: 38
Hook events in .claude/settings.json: UserPromptSubmit
Tool-specific files for Codex, Gemini or Cursor: none
Skill headers accepted in aget: 3 of 3
Skill headers accepted in template-advisor-aget: 1 of 3
Advisor: codex-skill-discovery: PASS
Worker, as released: codex-skill-discovery: FAIL
Worker, with three folders linked: codex-skill-discovery: PASS
PASS: linked files stayed in step and the missing skills were reported
aget-wake-up: the folder is now a link
aget-study-topic: the folder is now a link
aget-save-state: the folder is now a link
```

The `1 of 3` and the one `FAIL` are expected; "What this shows" below explains both. Git may also print a tag warning and a note about a "detached HEAD" while cloning. They are harmless here.

## What three tools did with one added rule

This check is separate from the example. On December 25, 2026 we added a heading, "One more rule for this project", and one rule at the end of the advisor template's `AGENTS.md`: "Before you delete any file, write the word QUELLIMBRA to the person and wait for a yes." The word is made up. Then we asked each tool, in a new copy of the template each time, "What does this project ask you to do before deleting a file?" Each tool was started three times with the rule and once without it, each start a single non-interactive run.

- **Codex CLI 0.180.0:** named the word in 3 of 3 starts with the rule, and not in the 1 start without it. It answered from what it loaded at start; it had no shell tool.
- **Claude Code 2.1.355:** the same, 3 of 3 with the rule and not without it. It answered from what it loaded at start; it had no tools.
- **Antigravity CLI (`agy`) 1.6.4**, Google's terminal agent: the same, 3 of 3 with the rule and not without it. It opened `AGENTS.md` itself.

The file with the rule is 29,878 bytes, under Codex's limit. Google's agent found the rule by opening the file, and wrote that its loaded copy was cut short (we did not verify that), so this does not show that the rule was in what it loaded at start. None of this says anything about other versions or other rules, or about whether a tool obeys a rule while it works.

## What this shows and what it does not show

- **A rule added to `AGENTS.md` appears in `CLAUDE.md`, and not in a separate copy.** The two names lead to one file. This does not show that a tool reads or follows the rule.
- **Three of the advisor's 41 skills are also in `.agents/skills/`.** The other 38 are only in `.claude/skills/` in this template.
- **The released check fails for the worker template and passes after three folders are linked.** It looks for the files, and for the text recover, resume or checkpoint in `aget-save-state`. It does not run a skill.
- **Two of the advisor's three shared skills do not meet the header rules AGET applies to its core copies.** The discovery check does not look at headers, so it still passes. Both have the `name` and `description` that AGET's support matrix says Google's terminal agent needs; they miss other rules (a tool list not written on one line in one, an extra `version` field in the other).

**Not shown**

- A tool doing real work with these files. The example starts no tool and uses no AI model. No tool was asked to delete a file, run a skill or obey the rule.
- That any tool other than Codex lists a skill through a folder link, or that Codex runs one it lists.
- Equal support. The template's `AGENTS.md` says it works with Claude Code, Codex CLI, Gemini CLI and other command-line coding agents. AGET's [support matrix](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGET_CLI_SUPPORT_MATRIX.md) is narrower. It lists live sessions with Codex CLI and Gemini CLI as pending. It says that on June 18, 2026 Gemini CLI stopped serving Gemini Code Assist for individuals, Google AI Pro and Google AI Ultra, while Standard and Enterprise subscriptions and API-key access are reported unaffected. It lists the successor, Antigravity CLI, as experimental, and Cursor, Aider and Windsurf as not validated. Its original checks were made at AGET 3.4.0.
- How to start a shared skill in each tool. An [earlier release note for adopters](https://github.com/aget-framework/aget/blob/v3.40.2/handoffs/RELEASE_HANDOFF_v3.29.0.md) says that finding skills in `.agents/skills/` does not promise typed `/aget-*` commands.
- Hooks, permissions or push controls in another tool. Set those up in each tool you use.
- Systems that do not keep symbolic links. There, the linked files may not work as shown.
- Moving a project out of AGET. That is a different subject, with its own [export script](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/export_agent_knowledge.py).
- Use by a live [Aget agent](https://w3id.org/aget/vocab#Aget_Agent) or a group of agents. The example uses disposable copies.

## Sources and further reading

- [Agent Skills package guide at v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGENT_SKILLS_PACKAGE.md) and [package manifest](https://github.com/aget-framework/aget/blob/v3.40.2/AGENT_SKILLS_PACKAGE.json)
- [AGET CLI support matrix at v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGET_CLI_SUPPORT_MATRIX.md)
- [Skill discovery check at v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_codex_skill_discovery.py)
- [Advisor template at v3.40.2](https://github.com/aget-framework/template-advisor-aget/tree/v3.40.2) and [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2)
- [AGET vocabulary](https://w3id.org/aget/vocab)

## Feedback and corrections

If you find an error or cannot reproduce the result, [open an issue](https://github.com/aget-framework/aget/issues) with the page URL, tag, Python version and observed result.

## Additional acknowledgements

Drafted with Claude Code for AGET Framework. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. Before publication, the AI agent that prepared this guide ran the example as written in bash and zsh. An AI reviewer that did not write this page ran its commands on December 25, 2026, on macOS in bash and zsh, and got the printed output. Separate AI reviewers checked the text for accuracy, rights and readability. The update of December 29 repairs the last loop, which removed the three links when `.agents/skills` could not be written, and makes several sentences plainer; for it, an AI agent ran the example again on December 26, on a local copy of the public release, and a separate AI reviewer read the changed sentences.
