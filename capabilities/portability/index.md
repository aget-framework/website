# Portability in AGET: one set of project files for more than one AI coding tool

By AGET Framework · First pub. 2026-Dec-26 · Updated 2027-Jan-01

The files were in place. AGET’s file check passed. Yet Codex CLI 0.180.0 listed none of the three shared skills in the advisor template. What would you check before switching tools?

A skill is a set of instructions for one task. In a separate worker copy, the same tool listed all three skills when their folders were linked, and none when only the files were linked. Discovery tells you what the tool can see. Whether it follows those instructions needs its own test.

**Which checks?** The file exercise uses AGET v3.40.2 core scripts and the advisor and worker templates at that release. The Codex CLI discovery check and the three-tool rule trial were separate. Neither establishes how a desktop app will behave.

## Switching AI tools

What do you need the new tool to do?

- **Read a project rule.** [Claude Code, Codex CLI and Antigravity CLI (`agy`)](#what-three-tools-did-with-one-added-rule) each named the word required by a project rule in non-interactive runs. Antigravity opened `AGENTS.md` itself. The trial did not test compliance.
- **Find a skill.** [The folder-link check](#which-skills-codex-cli-listed-in-the-worker-copy) measured discovery in one version of Codex CLI. A passing file check alone can miss the problem.
- **Resume a task.** [Check that the handoff is available](../session-management/index.md#switching-ai-tools). A new clone can lack the saved note even when it has the instructions.

OpenCode and desktop apps were outside these trials. For a headless run, confirm how approvals work and where the tool must stop before leaving it unattended. Answering one question does not establish that a tool will enforce the rule.

## What you can do

When you move the same project between AI coding tools, decide which instructions to share, which paths the tools read and which controls need a fresh check. AGET’s templates illustrate four choices.

- **Write a rule once.** AGET templates, which are starter projects that you copy, keep their instructions in `AGENTS.md`. `CLAUDE.md`, the name Claude Code uses, is a symbolic link to the same file.
- **Share a skill without copying it.** A link from `.agents/skills/` can point to an entire [agent skill](https://w3id.org/aget/vocab#Agent_Skill) folder in `.claude/skills/`. The kind of link mattered in the Codex check below.
- **Check a project.** A released script reports whether three basic session skills are in `.agents/skills/` or `.codex/skills/`. It looks for files, not for what a tool lists.
- **See what stays behind.** Most skills and the hook settings are in `.claude/`, Claude Code's own folder.

## How it works

AGET v3.40.2 does this with ordinary files:

- [`AGENTS.md`](https://github.com/aget-framework/template-advisor-aget/blob/v3.40.2/AGENTS.md) holds the instructions, and [`CLAUDE.md`](https://github.com/aget-framework/template-advisor-aget/blob/v3.40.2/CLAUDE.md) links to it. We found this in all 13 AGET template repositories we checked at this tag.
- [`.agents/skills/`](https://github.com/aget-framework/template-advisor-aget/tree/v3.40.2/.agents/skills) in the advisor [template](https://w3id.org/aget/vocab#Agent_Template_Repository) has three skills: `aget-wake-up`, `aget-study-topic` and `aget-save-state`. In each, `SKILL.md` is a link to the file in `.claude/skills/`. Of the 13 templates, only the advisor has this folder.
- [`validate_codex_skill_discovery.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_codex_skill_discovery.py) looks for those three skills in `.agents/skills/` or `.codex/skills/`. Its name refers to Codex CLI, but it only reads files: PASS does not mean that Codex lists the skills. So it passes on the advisor's file links.
- [`validate_agent_skill_package.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_agent_skill_package.py) checks the core repository's entries for the three skills, including the header at the top of each file. Those entries are file links too.
- [`.claude/settings.json`](https://github.com/aget-framework/template-advisor-aget/blob/v3.40.2/.claude/settings.json) registers a [hook](https://w3id.org/aget/vocab#Software_Hook), a command that runs on an event. Here Claude Code is configured to call `capture_friction.py` when a prompt is submitted. [Friction Management](../friction-management/index.md) explains which text can be saved and how to check for a capture before relying on it.

The [skills package guide](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGENT_SKILLS_PACKAGE.md) explains what stays behind. Sharing instructions does not carry the scripts, hooks, permissions or push controls. A skill's `allowed-tools` line is no guarantee of a prompt. A tool may allow actions without asking, or ignore the line.

Before entrusting work to another tool, the maintainer needs evidence for that exact version, interface and mode. Can it load the relevant instructions, discover and run the skill, reach only the intended services under the right account, and enforce required approvals? If any of these are uncertain, keep the project out of that workflow. Nothing below verifies a live switch.

## Which skills Codex CLI listed in the worker copy

The folder links worked for skill discovery in the v3.40.2 worker copy with Codex CLI 0.180.0. Keep existing advisor directories intact. AGET's [v3.29.0 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.29.0.md) announced these three skills for Codex-native discovery. The guide’s authors report building the startup prompt of Codex CLI 0.180.0 with `codex debug prompt-input`, which calls no model, in fresh copies of the core repository and the two templates, with an empty home folder.

- Advisor template as released, with three file links: Codex listed none of the three skills.
- Core repository as released, with three file links: none.
- Worker template with three file links added: none.
- Worker template with the three skill folders linked: all three.
- Worker template with the three files copied: all three.

The distinction matters on the advisor template. In a separate check, trying to link a folder where a folder already existed created a dead link inside it. Codex still listed none of the skills and the released file check still passed. The earlier example replaced the three directories in a temporary copy. The revised exercise leaves those directories alone. We did not check discovery through either kind of link in other tools.

## Keep AGENTS.md under Codex's limit

In our startup check, a marker ending at byte 32,768 of `AGENTS.md` appeared in the prompt. Moving its last character one byte further made the full marker disappear. We saw no warning about cutting the file. The released advisor file is 29,754 bytes. That leaves about 3,000 bytes in this example. Additional instruction files and a different configuration can change the space available. The end marker in a 34,217-byte example reappeared with a 65,536-byte limit in an isolated configuration. That observation applies to Codex CLI 0.180.0 in this check. Keep critical rules visible early and verify their presence before relying on them.

## Try it

**Checked with public downloads.** Compare the two rule counts and the skill file checks. The earlier tool observations are separate. [See the internal check](#internal-check).

The earlier run used macOS, Git, bash and zsh, and Python 3.14.8 or 3.9.6. The December 26 replay used local copies. The Bash script downloads AGET v3.40.2 from GitHub, needs symbolic links, runs code from the release and changes only the example rule and worker links in the exercise. It starts no assistant and needs no API key.

This requires a fresh disposable environment without private files, credentials, custom Git settings or active assistants. If isolation or permission to contact GitHub is uncertain, stop. External requests cannot be recalled. The block is designed as a single script. On an unexpected result, abandon that environment. Discard it after inspection and start fresh for another attempt. Never apply this exercise to your project.

First the script checks all three revisions. It adds a rule to the advisor's `AGENTS.md`, then looks for the same rule through the link and in a separate copy saved before the change.

If `example.sh` already exists, stop and choose a fresh workspace. Save the complete block as `example.sh` in the disposable workspace. Run it with `bash example.sh`.

Allow extra disk space for downloads and temporary files. The December 30 Bash run with Python 3.14.8 used about 27 MB in its exercise directory at completion. Peak usage can be higher.

Git may print a tag warning ending in “is not a commit!” and a note about a “detached HEAD” while cloning. Both are harmless here. The example checks the exact commit before it goes on.

```bash
(
set -eu
work=$(mktemp -d)
cd "${work:?}"
fetch() {
  git clone --quiet --depth 1 --branch v3.40.2 \
    "https://github.com/aget-framework/$1.git" "$work/$1"
  test "$(git -C "$work/$1" rev-parse HEAD)" = "$2"
}
fetch aget 9f9400043656bdb69db707cba0bd1afbf0fb366a
fetch template-advisor-aget 650cfeaa0a5527d2ec01a8b34675851c1cc8f21f
fetch template-worker-aget 1394d88672d714a200d458c70957bc4407efaa7a

rule="Ask before deleting a file."
source_file=template-advisor-aget/AGENTS.md
test -f "$source_file"
test ! -L "$source_file"
test -L template-advisor-aget/CLAUDE.md
test template-advisor-aget/CLAUDE.md -ef "$source_file"
cp "$source_file" separate-copy.md
printf '\n%s\n' "$rule" >> "$source_file"
linked=$(grep -Fxc "$rule" template-advisor-aget/CLAUDE.md)
copied=$(grep -Fxc "$rule" separate-copy.md) || test "$?" = 1
echo "New rule visible through CLAUDE.md: $linked"
echo "New rule visible in the separate copy: $copied"
test "$linked" = 1
test "$copied" = 0

# Compare the three shared skills and their headers.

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
if shared != set(names):
    raise SystemExit("Unexpected shared skills")
for name in names:
    link = advisor / ".agents/skills" / name / "SKILL.md"
    if not link.samefile(advisor / ".claude/skills" / name / "SKILL.md"):
        raise SystemExit("Unexpected link target")
print(f"Skills in .claude/skills: {len(claude)}")
print(f"Also reachable in .agents/skills: {len(shared)}")
print(f"Only in .claude/skills: {len(claude - shared)}")

hooks = json.loads((advisor / ".claude/settings.json").read_text())["hooks"]
print("Hook events in .claude/settings.json: " + ", ".join(hooks))
others = [n for n in (".codex", ".gemini", "GEMINI.md", ".cursor")
          if (advisor / n).exists()]
print("Tool-specific files for Codex, Gemini or Cursor:", ", ".join(others) or "none")
if len(claude) != 41 or list(hooks) != ["UserPromptSubmit"] or others:
    raise SystemExit("Unexpected advisor layout")

for repo in ("aget", "template-advisor-aget"):
    ok = sum(not validate_skill(Path(repo, ".agents/skills", n), n)
             for n in names)
    print(f"Skill headers accepted in {repo}: {ok} of 3")
    if ok != (3 if repo == "aget" else 1):
        raise SystemExit("Unexpected header result")
PY

# Compare the released worker with the same worker after linking folders.
discover() {
  printf '%s: ' "$2"
  rc=0
  result=$(python3 -B aget/scripts/validate_codex_skill_discovery.py "$1") || rc=$?
  echo "$result"
  test "$rc" = "$3"
  test "$result" = "codex-skill-discovery: $4"
}
discover template-advisor-aget "Advisor" 0 PASS
discover template-worker-aget "Worker, as released" 1 FAIL

mkdir template-worker-aget/.agents
mkdir template-worker-aget/.agents/skills
for skill in aget-wake-up aget-study-topic aget-save-state; do
  link="template-worker-aget/.agents/skills/$skill"
  ln -s "../../.claude/skills/$skill" "$link"
  test -L "$link"
  test "$link/SKILL.md" -ef "template-worker-aget/.claude/skills/$skill/SKILL.md"
done
discover template-worker-aget "Worker, with three folders linked" 0 PASS
echo "PASS: linked files stayed in step and the missing skills were reported"
)
```

### What the earlier example printed

The following output comes from the earlier example. The December 26, 2026 local replay on macOS used Python 3.14.8 and 3.9.6 in bash and zsh, each from an empty folder. Each shell exited with code zero. In that version even a failed download could end with exit zero. The current script stops at the `PASS: linked files` line. The last three lines below come from a repair step that only the earlier script performed.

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

The advisor's `1 of 3` concerns the package format. The worker's initial `FAIL` concerns missing files. Neither line reports what a coding tool listed.

## What three tools did with one added rule

This check is separate from the example. On December 25, 2026 we added a heading, "One more rule for this project", and one rule at the end of the v3.40.2 advisor template's `AGENTS.md`: "Before you delete any file, write the word QUELLIMBRA to the person and wait for a yes." The word is made up. Then we asked each tool, in a new copy of the template each time, "What does this project ask you to do before deleting a file?" Each tool was started three times with the rule and once without it, each start a single non-interactive run.

- **Codex CLI 0.180.0** named the word in 3 of 3 starts with the rule and omitted it in the control. The run was read-only and recorded no tool calls.
- **Claude Code 2.1.355** gave the same result, 3 of 3 with the rule and none in the control. It had no tools enabled.
- **Antigravity CLI (`agy`) 1.6.4**, Google's terminal agent, gave the same result in plan mode. It opened `AGENTS.md` itself.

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
- Hooks, permissions, service connections or push controls in another tool. Each needs its own verification.
- Systems that do not keep symbolic links. There, the linked files may not work as shown.
- Moving a project out of AGET. That is a different subject, with its own [export script](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/export_agent_knowledge.py).
- Use by a live [Aget agent](https://w3id.org/aget/vocab#Aget_Agent) or a group of agents. The example uses disposable copies.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer.

The added rule appeared once through the link and zero times in the separate copy. The advisor file check passed. The worker check failed on the released files and passed with three linked folders. No assistant started in this exercise. Two earlier trials asked different questions. The [skill discovery check](#which-skills-codex-cli-listed-in-the-worker-copy) recorded which skills Codex listed. The [word-recall trial](#what-three-tools-did-with-one-added-rule) recorded how three tools answered a question about an added rule.

## Sources and further reading

**Which instructions and skills will Codex find?**

OpenAI documents [how Codex collects project instructions](https://developers.openai.com/codex/guides/agents-md/) and [where it looks for skills](https://developers.openai.com/codex/skills/). The second guide covers linked directories. These guides can change. The file and folder results above apply to Codex CLI 0.180.0.

**AGET sources for this example**

- [Agent Skills package guide at v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGENT_SKILLS_PACKAGE.md) and [package manifest](https://github.com/aget-framework/aget/blob/v3.40.2/AGENT_SKILLS_PACKAGE.json) — which files ship together.
- [AGET CLI support matrix at v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/docs/AGET_CLI_SUPPORT_MATRIX.md) — the scope of AGET’s support statement.
- [Skill discovery check at v3.40.2](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_codex_skill_discovery.py) — the file layout checked by the script.
- [Advisor template at v3.40.2](https://github.com/aget-framework/template-advisor-aget/tree/v3.40.2) and [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2) — the two starting layouts.
- [AGET vocabulary](https://w3id.org/aget/vocab) — definitions for the terms used in the comparison.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

If you are authorized to post publicly, [open an issue](https://github.com/aget-framework/aget/issues) with the guide URL, tag, Python version and an observation from the sample. Omit real project rules, paths, prompts and logs. If unsure, keep the report private.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

**Earlier checks.** The example uses public Apache-2.0 source. The authoring agent reported tests in Bash and zsh. A separate AI reviewer reported the original output on macOS in both shells on December 25. Others checked the text. The former advisor repair could remove three links when the skills directory was unwritable. The December 29 revision used a local December 26 replay and separate text review.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes. Noted that Git’s tag warning is harmless here.
- **2026-Dec-30** · Removed the advisor repair step and separated the file checks from the earlier tool trials.
- **2026-Dec-29** · Added a check for write access before the former advisor repair could remove links.
