# Existing Projects in AGET: adding it to a project you have, and taking it out again

By AGET Framework · First pub. 2026-Dec-30 · Updated 2027-Jan-02

You want to try AGET’s session commands in a Git project. If you change your mind next week, can you take them out without losing the work you did in the meantime?

In a disposable project, we added the commands, made a shipping change and took the setup out again. The original instructions matched the first commit. Git still listed `shipping.py` as tracked and `idea.txt` as untracked. Here’s how to check what stayed behind.

Keep the exercise separate from shared work. The installed “save work” command can commit files a teammate staged. If session notes, state or configuration already exist, stop before setup, leave them in place and consult the owner.

**Which commands?** The AGET v3.41.1 worker installer’s wake command skips earlier handoffs. The example also shows a separate `wake_up.py` script reading one. It runs shell commands and makes no claim about what an AI assistant will do.

## What you can do

The [installer](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/installer/install.py) comes with AGET’s worker template. Its default `standard` setup adds the following files where those names are free. Before working on your own copy, follow the [owner and inventory checks](#in-your-own-project).

| File | Purpose |
|---|---|
| `AGENTS.md` | Instructions for the agent |
| `CLAUDE.md` | Usually a link to `AGENTS.md`. A failed link can leave a separate copy. |
| `scripts/session_protocol.py` | A regular copy of the session program |
| `scripts/health_check.py` | Health checks, with limits described below |
| `Makefile` | Shortcuts such as `make wake` |

The installer reports “Kept yours, not replaced” for existing files. If you already have instructions, check which commands they include. The example adds wake-up and wind-down to its original `AGENTS.md`.

In an approved test copy, the installer can preview changes with `--dry-run`. Review what was added and check the staging area before committing setup files together. That commit helps you identify what to undo later. The cleanup commands below apply only to the disposable exercise.

You can also take just [`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py). That script displays open items from a saved note. It is separate from the installer’s wake command. Before using that reader, follow the [owner and code checks](#in-your-own-project) for the project and its local extensions.

## Switching AI tools

Which instructions will the new tool read? The standard installer usually links `CLAUDE.md` to `AGENTS.md`. If it leaves a separate copy, later edits can diverge. Check [which files already exist](#in-your-own-project) with the owner and confirm what the tool loads before letting it change anything.

Even if the words “wake up” are familiar, check the command they select. To [recover a saved note](../session-management/index.md#switching-ai-tools), you need a reader that looks for it. The installer’s wake command skips that step.

## How it works

The [standard instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/templates/standard/AGENTS.md) map phrases to session commands. In the worker template, `scripts/session_protocol.py` links to [`aget_session_protocol.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/aget_session_protocol.py). The installer follows that link and puts a regular copy in your project.

**Wake up**, also triggered by “hey”, counts uncommitted changes and writes `.session_state.json`. It skips earlier handoff notes.

**Wind down**, also started by “save work”, commits whatever is already staged with `git add`. That includes files staged by anyone before the command runs. It does not save every file. Its commit message is “session: Wind down at &lt;date time&gt;”.

After committing, wind-down runs the project’s `tests/` folder with pytest, if that folder exists. Failing tests do not stop it. If pytest is not installed, no test runs, and the script prints the same warning as for failed tests. It then writes a note under `SESSION_NOTES/<date>/`. The note lists metadata, among it the folder’s full path, and up to ten lines of Git status from wake-up. It says nothing about what you did or what you plan to do.

**Sign off**, also triggered by “all done” or “sync up”, tries to commit staged files and push the branch to `origin`. This can send earlier unsent commits too. When the script detects a name such as `.env` or a file ending in `.pem` in outgoing changes, it holds the push. The commit can still exist locally. Detection can miss files and does not check contents. Inspect every outgoing commit yourself. The added `Makefile` also offers `make sign-off` and `make so`. The example does not run sign-off.

**If `SESSION_NOTES/` predates setup, stop before running either wake-up or wind-down.** Leave existing records in place and consult the owner. Both commands can move a file such as `session_20261227_0930.md` into a dated folder and move an entire date folder older than 30 days into `SESSION_NOTES/archive/`. That includes unrelated files inside it. If a tracked file moves into an ignored location, `git commit -a` can record the loss of the original path.

The installer leaves `.gitignore` unchanged. The example excludes `.session_state.json`, `SESSION_NOTES/` and `.session_config.json`, which can appear after a successful push at sign-off. Ignore rules leave already tracked files in Git.

**An ignore rule can also hide the notes from a search of the whole project.** [ripgrep](https://github.com/BurntSushi/ripgrep/blob/14.1.1/GUIDE.md#automatic-filtering), the search program behind Claude Code’s Grep tool, skips what `.gitignore` names. The example therefore adds `!/SESSION_NOTES/` to a file named `.ignore`. ripgrep reads that file and Git does not, so `rg` and the Grep tool find the notes while Git still ignores them. The installer writes no `.ignore` file.

The line does not reach every search. In our check on macOS, a default Claude Code 2.1.358 session had no Grep tool, and `grep -r` in its shell still skipped the notes. So did `git grep`. Ask Claude Code to use `rg`, or to name the notes folder, as in `grep -r shipping SESSION_NOTES/`. We did not check other AI tools.

**Check both instruction files before staging.**

- The installer keeps an existing `CLAUDE.md`. If it cannot create a link, it can copy the minimal `AGENTS.md` before replacing that file with the standard version. The two files can then give different instructions. Check both for the generated project name, full local path and sign-off commands.
- The standard “Housekeeping Commands” section names four `scripts/health_check.py` commands that fail in v3.41.1. The first reports “unrecognized arguments”. Running the script without arguments in a project missing `.aget/` reports “Could not find .aget/ directory”.

With PyYAML installed and the name free, the installer also writes `.cli-agent.yaml`. This lists copied files and can omit `CLAUDE.md` even when it exists. The example uses an environment without PyYAML, so the installer skips the file.

## Try it

Use a fresh disposable macOS environment with no personal files, credentials, custom hooks or shared Git settings. These commands download and run code from GitHub and make local commits. Stop if you cannot isolate the exercise or verify the source. Use a new environment for each attempt. Keep the sample separate from any real project.

Save all the Bash blocks below in order as one new file named `example.sh`. Leave out the output and the separate advice for your own project. Run `bash example.sh` or `zsh -f example.sh` from the disposable folder. Do not paste individual commands into a working shell. Stop on any unexpected result. Inspect the sample before discarding the disposable environment.

You need a terminal with bash or zsh, Git, Python 3.9 or later and an internet connection; `git --version` and `python3 --version` show what you have. No AI model or API key is needed. The example uses about 5 MB of disk, plus about 15 MB for the Python environment it makes. The first draft ran on macOS with Python 3.14.8 and 3.9.6. The source is release v3.41.1, worker template commit `e299172d`.

First, get the template and make a project with history and its own `AGENTS.md`.

```bash
set -eu
set -o pipefail
work=$(mktemp -d)
case "$work" in /*) test -d "$work" ;; *) exit 1 ;; esac
printf 'Sample directory: %s\n' "$work"
(
  cd "${work:?}" || exit
  git clone --quiet --depth 1 --branch v3.41.1 \
    https://github.com/aget-framework/template-worker-aget.git aget
  test "$(git -C aget rev-parse HEAD)" = e299172d703a107bd92b10dff4fd37df36f8f965
  python3 -m venv venv

  git init -q shop
  cd shop || exit
  git config user.name "Demo" && git config user.email demo@example.com
  printf '%s\n' '# Rules for this project' '' '- Ask before you delete data.' > AGENTS.md
  printf '%s\n' 'def total(lines):' '    return sum(q * p for q, p in lines)' > orders.py
  printf '%s\n' '# shop' '' 'Order totals for a small shop.' > README.md
  git add AGENTS.md orders.py README.md
  git commit -qm "Order totals"
  git log --format=%s
)
```

List the proposed changes. The dry run should leave the status report empty.

```bash
(
  cd "${work:?}/shop" || exit
  ../venv/bin/python -B ../aget/installer/install.py . --dry-run |
    grep -E '^  (Would|Kept)'
  git status --short
)
```

Install, compare the tracked files with HEAD and list the untracked files Git reports.

```bash
(
  cd "${work:?}/shop" || exit
  ../venv/bin/python -B ../aget/installer/install.py . |
    grep -E '^  (Copying|Creating|Merging|Kept)'
  git diff --quiet HEAD
  echo "Tracked files match HEAD."
  git status --short --untracked-files=all
)
```

This block removes the sample health script, adds wake-up and wind-down instructions to `AGENTS.md`, sets ignore rules and commits the changes. It assumes `CLAUDE.md` links to `AGENTS.md`. The filtered log can hide a failed link. If the two commands are missing from the `CLAUDE.md` output, stop before adapting the example. Check the actual files in your own project before staging anything.

```bash
(
  cd "${work:?}/shop" || exit
  rm scripts/health_check.py
  awk '/^## /{keep = ($0 == "## Session Management Commands")} /^### End Session/{keep = 0} keep' \
    ../aget/templates/standard/AGENTS.md >> AGENTS.md
  printf '%s\n' '.session_state.json' '.session_config.json' 'SESSION_NOTES/' >> .gitignore
  printf '%s\n' '' '!/SESSION_NOTES/' >> .ignore
  git add .gitignore .ignore AGENTS.md CLAUDE.md Makefile scripts/session_protocol.py
  git commit -qm "Add AGET session commands"
  grep -E '^(## |### |- Run)' CLAUDE.md
)
```

Now stage `shipping.py` and leave `idea.txt` unstaged. Wake up, then wind down. The resulting commit should contain only `shipping.py`. The idea stays uncommitted.

```bash
(
  cd "${work:?}/shop" || exit
  plain() { sed "s/$(printf '\033')\[[0-9;]*m//g"; }
  printf '%s\n' 'def shipping(amount):' '    return 0 if amount > 50 else 5' > shipping.py
  git add shipping.py
  printf '%s\n' 'Ask about free shipping.' > idea.txt
  python3 -B scripts/session_protocol.py wake | plain | grep -E 'uncommitted|Ready'
  python3 -B scripts/session_protocol.py wind-down | plain | grep -E 'Committed|Not committed'
  git show --name-only --format=%s HEAD | grep -E '\S' | sed 's/ at [0-9-]* [0-9:]*$//'
  git status --short
)
```

In the disposable `shop` only, reverse the setup commit and remove the sample state and note. Keep notes and state in any real project.

**Check the later work separately.** Read the log and inspect `shipping.py` and `idea.txt`. The final check compares the three original files between commits, the tracked paths and Git status. Ignored files can escape this check.

```bash
(
  cd "${work:?}/shop" || exit
  added=$(git log --format=%h --grep='^Add AGET session commands$')
  git revert --no-edit "$added" > /dev/null
  rm -r SESSION_NOTES .session_state.json
  git log --format=%s | sed 's/ at [0-9-]* [0-9:]*$//'
  git status --short --untracked-files=all

  first=$(git log --format=%h --grep='^Order totals$')
  if git diff --quiet "$first" HEAD -- AGENTS.md orders.py README.md &&
     [ "$(git ls-files | tr '\n' ' ')" = "AGENTS.md README.md orders.py shipping.py " ] &&
     [ "$(git status --porcelain)" = "?? idea.txt" ]; then
    echo "PASS: original files match between commits. Tracked paths and Git status match the sample."
  else
    echo "FAIL: check the original files, tracked paths and Git status"
    false
  fi
)
```

Finally, try the separate note reader in another small project. It needs `.aget/`. This example switches off its release lookup and gives it a note with one open item.

```bash
(
  cd "${work:?}" || exit
  git init -q notes
  cd notes || exit
  mkdir scripts sessions .aget
  cp ../aget/scripts/wake_up.py scripts/
  printf '%s\n' '{"wake_up": {"show_release_currency": false}}' > .aget/config.json
  printf '%s\n' '# Session note' '' '## Pending Work' '' '- Write the reminder letter.' > sessions/session_2026-12-27.md
  python3 -B scripts/wake_up.py | grep -A1 '^Pending Work'
)
```

### Expected output

The revised script first prints the path of the temporary sample. The example below omits that path and Git diagnostics.

The blocks show selected lines from the reports. Git may also print a tag warning and a note about a “detached HEAD” during cloning. They are harmless here.

```text
Order totals
  Kept yours, not replaced: shop/AGENTS.md
  Would create symlink: CLAUDE.md -> AGENTS.md
  Would create directory: shop/scripts
  Would copy: session_protocol.py -> shop/scripts/session_protocol.py
  Would copy: Makefile -> shop/Makefile
  Would copy: health_check.py -> shop/scripts/health_check.py
  Would copy: Makefile -> shop/Makefile
  Kept yours, not replaced: shop/AGENTS.md
  Kept yours, not replaced: shop/AGENTS.md
  Creating symlink: CLAUDE.md -> AGENTS.md
  Creating directory: shop/scripts
  Copying: session_protocol.py -> shop/scripts/session_protocol.py
  Copying: Makefile -> shop/Makefile
  Copying: health_check.py -> shop/scripts/health_check.py
  Merging: Makefile -> shop/Makefile
  Kept yours, not replaced: shop/AGENTS.md
Tracked files match HEAD.
?? CLAUDE.md
?? Makefile
?? scripts/health_check.py
?? scripts/session_protocol.py
## Session Management Commands
### Start Session (Wake Up)
- Run: `python3 scripts/session_protocol.py wake`
### Save Work (Wind Down)
- Run: `python3 scripts/session_protocol.py wind-down`
🔄 2 uncommitted changes
✅ Ready for tasks.
✓ Committed: shipping.py
⚠ Not committed, only on this disk: idea.txt
session: Wind down
shipping.py
?? idea.txt
Revert "Add AGET session commands"
session: Wind down
Add AGET session commands
Order totals
?? idea.txt
PASS: original files match between commits. Tracked paths and Git status match the sample.
Pending Work (from sessions/session_2026-12-27.md):
  - Write the reminder letter.
```

After the revert, the check compares `AGENTS.md`, `README.md` and `orders.py` with the first commit. It expects those three paths plus `shipping.py` in the tracked list and only `?? idea.txt` in Git status. The log shows a wind-down commit by subject. The check leaves its identity and the contents of the two later files for you to verify.

Use the path printed after `Sample directory` to inspect the result. Keep the sample while following any of the optional instructions below. Discarding the environment also removes any notes left there.

### In your own project

Stop here unless the project owner approves the changes. Work on a separate branch in a clean, backed-up test copy. Inventory tracked, untracked and ignored files. Review the instructions, hooks, remotes and paths you intend to change. Stop on a symbolic link at any destination or parent inside the project, including `scripts/`.

**Stop before setup if `SESSION_NOTES/`, `.session_state.json` or `.session_config.json` already exists.** Leave records in place and ask the owner to resolve the collision. Session commands can rewrite state, move notes or archive entire folders. Review each change before staging it. The cleanup commands in the disposable example apply only there.

In your terminal set `work` to the absolute path printed after `Sample directory`. Check that `git -C "$work/aget" rev-parse HEAD` prints `e299172d703a107bd92b10dff4fd37df36f8f965` and that the checkout has no changes or extra files. Keep that directory intact and outside the project. Stop if any command fails or the expected files differ.

Keep existing session records separate. Never rename or move another user’s records to make this setup fit.

**Before the preview**, confirm the owner approves reading the files in this isolated copy. Even a dry run scans Python files and can follow a file link outside the project. Stop if a linked file or any other scan path could lead outside the approved scope, or if you cannot verify the boundary. Keep the output private because it can include full paths. From your project root, preview the changes with the verified installer.

```text
"${work:?}/venv/bin/python" "${work:?}/aget/installer/install.py" . --dry-run
```

Review the complete list before installing. Resolve every warning. Inspect any script flagged for staging all files. Older versions can commit private files and send them at sign-off. Follow the [v3.40.2 guidance for earlier projects](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md#if-you-set-up-a-project-with-v3401-or-earlier) with the owner before continuing.

For this standard setup, run the same command without `--dry-run` only after that review. Save its output. Compare the files with your inventory. The sample environment lacks PyYAML, so the installer skips `.cli-agent.yaml` even though the preview lists it. If your environment creates it, inspect it separately. Keep it out of the commit below. In one check, the installer kept a pre-existing `Makefile`. In an empty project, “Merging” referred to a Makefile just created by the same run. The log alone cannot identify a file safe to remove.

**Check whether `AGENTS.md` and `CLAUDE.md` resolve to the same file.** Verify any new link points to the intended project file. Stop on an unexpected target. If the files are separate, inspect and reconcile both with the owner. Editing one leaves the other unchanged. Preserve existing instructions. The commands below append only wake-up and wind-down to a pre-existing `AGENTS.md`. Use them once, only if both commands are missing and the owner approves.

```text
printf '\n' >> AGENTS.md
awk '/^## /{keep = ($0 == "## Session Management Commands")} /^### End Session/{keep = 0} keep' \
  "${work:?}/aget/templates/standard/AGENTS.md" >> AGENTS.md
```

Before staging either file, read both again. Apply the agreed instructions to any separate copy and check what each tool will load. Remove private paths and unwanted push commands from newly generated text in both files, including triggers such as “all done”. Remove the generated “Housekeeping Commands” and later references to them. Inspect the `Makefile` for `sign-off` and `so`. Remove new push targets unless approved. Stop and consult the owner about conflicts with earlier instructions or targets.

Add only missing ignore rules. The example below assumes the project needed all three `.gitignore` rules and the `.ignore` line, every named path is approved and the staging area is empty. Check these conditions against your inventory first. Adapt both commands with the owner before running them. Keep personal settings out.

```text
printf '%s\n' '' '.session_state.json' '.session_config.json' 'SESSION_NOTES/' >> .gitignore
printf '%s\n' '' '!/SESSION_NOTES/' >> .ignore
```

Confirm the session files are ignored and untracked. Inspect the paths and file contents before staging. Stop if any file is unexpected. The next command stages every file it names, `.ignore` among them. If you did not add the `.ignore` line, take `.ignore` out of the command. If `.ignore` existed before setup, check with the owner that all of it belongs in Git.

```text
git add .gitignore .ignore AGENTS.md CLAUDE.md Makefile scripts/health_check.py scripts/session_protocol.py
```

**Stop before committing.** Inspect the complete staged diff, including each path and any link targets. Confirm the hooks and staged changes have the owner’s approval. If anything differs, keep the test copy separate and resolve it with the owner. Commit only the reviewed set.

```text
git commit -m "Add AGET session commands"
```

Before each wind-down, review the staged files and the tests with the owner. Stop if any change or test execution is unapproved. It can commit any of them, including a password file staged by someone else. It then runs code under `tests/` with pytest when available. Missing pytest produces the same warning as failed tests.

**Undo the setup.** Compare the current files with your inventory and backup. Save later work and notes in a private backup first. Keep local notes, configuration and state excluded from Git while they remain. A revert can remove the very rules that hide those files. Before reverting, arrange equivalent local exclusions with the owner, for example in the repository’s Git exclude file. Verify that the records are still untracked and ignored immediately after the revert. Check exclusions and staged files again before committing or pushing. If the setup has its own commit, review its changes before applying `git revert <that commit>` on the test branch. Stop on a conflict or any unexpected change. A revert deletes every file the setup commit was the first to track; restore from your backup any you had before. The revert takes out the `!/SESSION_NOTES/` line too, so `rg` will skip the notes you keep. If the setup commit was the first to track `.ignore`, the revert deletes the whole file. Restore any lines you had there before from your backup, or `rg` may search what they hid. Add the `!/SESSION_NOTES/` line back only if the owner wants the notes searched. Verify the result against your backup and any later work.

Without a setup commit, remove only files you have confirmed were absent before installation, created by this run and no longer needed. Never delete a file based on “Copying”, “Creating” or “Merging”. For a file you had before, remove only the added lines, including any added push targets, and restore any lines you replaced. In `.ignore`, take out only the line you added. Delete the file only if setup created it and it holds nothing else. Preserve unrelated changes. Leave session state, configuration, folders and notes alone unless you can verify each item separately. If in doubt, keep it.

**If you only need a handoff**, use [`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py) separately. It reads the most recently modified matching note under `sessions/`. This folder is separate from the installer’s `SESSION_NOTES/`. Check existing notes, tracking and ignore rules before adding anything. The commands below keep an existing reader and settings file. The new rule can hide other untracked files in `sessions/`.

**Before wake-up in each working copy**, confirm the project root and its own `.aget/` directory. Without that directory the script can select a parent project. Inspect the reader and these local files at the selected root, even with release checks off.

- If `scripts/wake_up_ext.py` exists, wake-up runs its code when loading it and calls `post_wake` if defined.
- If both `.aget/skill_reliance_manifest.yaml` and `scripts/check_skill_reliance_manifest.py` exist, wake-up runs that Python program.

Have the project owner approve the code, the data it can access and any connections it can make before the first run. Repeat the checks when the copy or its contents change. If you cannot establish trust or permission, stop and read only the approved note directly.

```text
mkdir -p scripts sessions .aget
cp -n "${work:?}/aget/scripts/wake_up.py" scripts/
[ -f .aget/config.json ] || printf '%s\n' '{"wake_up": {"show_release_currency": false}}' > .aget/config.json
printf '%s\n' '' '/sessions/' >> .gitignore
```

Compare any existing reader with the verified version before use. The default release lookup can contact GitHub through `gh`. The example switches it off only when creating a new configuration. Preserve any existing settings and verify that `show_release_currency` is `false` inside `wake_up`. That setting controls only the release lookup. For a separate example of finding a decision with [`scripts/study_topic.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/study_topic.py), see [Memory](../memory/index.md) on v3.40.2.

The `/sessions/` rule also hides the notes from `rg` and Claude Code’s Grep tool when they search the whole project. The next line lets them read the notes while Git still ignores them. **Do not run it if the `sessions/` folder at the top of your project holds anything other than session notes**, such as a web app’s session files. Search could then show their contents, which may include sign-in data. The line does not change what `grep -r` in Claude Code’s shell or `git grep` find, as [How it works](#how-it-works) explains. A committed `.ignore` applies in every copy of the project. Commit it only if `sessions/` holds nothing but session notes in all of them.

```text
printf '%s\n' '' '!/sessions/' >> .ignore
```

Check which instructions and approvals your tool uses. With the owner, replace the installer’s wake-up instructions in each applicable file with the following directions. Resolve any conflicting close instructions before use.

The reader only displays work. The writer must protect the notes. If `session_2026-12-30_orders.md` already exists, leave it untouched. Resolve the collision with the owner and agree on a fresh name, such as `session_2026-12-30_orders_2.md`. Use a creation method that fails if the path is taken. If both “Check totals” and “Review shipping” remain open, include both. Check the saved file and the source chosen by wake-up. Its summary normally shows at most ten items, so compare the full note with the plan before leaving.

```text
At the start, confirm the approved project root, local programs and data access.
If anything is uncertain, stop and ask the owner. Read only an approved note directly.
After approval, run `python3 scripts/wake_up.py` and report the source and pending work.
At every close, create a fresh sessions/session_<date>_<unique title>.md without replacing any file.
Stop for a name collision, a symbolic link or an uncertain writer. Ask the owner before proceeding.
Preserve earlier notes. Carry forward every unfinished step under "## Pending Work", one "- " line per step.
Read the saved file back. Check the wake-up source and compare all open steps with the notes and current plan.
```

To undo this option, use your backup to restore only the instructions you changed. Keep the notes. Keep untracked notes excluded and verify the rule still works. Leave the `!/sessions/` line while the owner wants those notes searched. To remove it, take out only that line, and delete `.ignore` only if you created it and it holds nothing else. Remove the reader or settings file only if you created it here and it has no other use or later changes.

## What this shows and what it does not show

The installer added files to a project that already had instructions and history. The wind-down commit lists only the staged file, `shipping.py`. After the revert, the three original files matched their first committed versions and `idea.txt` still appeared as untracked. The separate note reader displayed one open item.

The example runs no AI agent. The installer’s wake command skips handoffs. Its wind-down note records metadata and up to ten Git status lines from wake-up. You supply the account of what happened and what remains.

For this handoff, keep `scripts/wake_up.py`, a folder named `.aget/` and instructions to run the script and write a `## Pending Work` note. [Resuming Work](../resume-work/index.md) shows what Codex CLI did with that heading in four pairs of sessions on a v3.41.1 worker. [Session Management](../session-management/index.md) shows how to check which note the v3.40.2 worker scripts saved and read.

## Sources and further reading

**What would the next commit contain?**

[Git’s staged comparison](https://git-scm.com/docs/git-diff#Documentation/git-diff.txt-gitdiff--cached) explains how the cached view compares staged content with the last commit, including changes staged earlier. It cannot tell you who approved those changes.

[Git’s ignore rules](https://git-scm.com/docs/gitignore) leave already tracked files alone. Check the inventory even after adding an exclusion.

**AGET sources for this example**

These files are from the worker template at release v3.41.1, commit `e299172d`:

- [Installer](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/installer/install.py) — how the setup handles existing files.
- [Standard instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/templates/standard/AGENTS.md) — which commands an assistant may see.
- [Session protocol](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/aget_session_protocol.py), the template link target copied by the installer.
- [Health check](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/health_check.py) — what the installed check inspects.
- [Note reader](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py) — how the separate reader selects a handoff.
- [Topic search](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/study_topic.py) — which records the search examines.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For an ordinary correction you are authorized to share publicly, [open an issue](https://github.com/aget-framework/aget/issues). Include the page URL, release, relevant tool versions and the difference you observed with the sample. Omit names, local paths, logs and private material.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked the December 30 revision against the cited sources and the recorded results. On January 1, 2027, an AI agent ran the example with its new `.ignore` line in Bash and zsh on one Mac, with Python 3.14.8 and 3.9.6 and fresh downloads of the public release. It also checked the search behaviour described above in a scratch project. AGET Framework is responsible for this guide and its corrections.

The example uses publicly released Apache-2.0 source. An AI agent ran a draft of the example in bash and zsh, with a local copy of the public release in place of the download. The blocks were also tried with Python 3.14.8 and 3.9.6 on macOS.

AGET Framework arranged this internal check on December 30, 2026. A separate AI operator ran the earlier example with fresh public downloads in Bash and zsh, each with Python 3.14.8 and 3.9.6 on one Mac. The operator used the system temporary-directory tool through a helper that put the sample in an isolated folder. These runs cover the disposable script only.

## Selected changes

- **2027-Jan-02** · Added a `.ignore` line to both setups, so that `rg` and Claude Code’s Grep tool can search session notes that Git ignores. Noted that `grep -r` in Claude Code’s shell and `git grep` still skip them. Made the staging and undo steps cover the new line. Warned that a revert deletes every file the setup commit was the first to track.
