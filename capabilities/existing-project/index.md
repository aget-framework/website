# Existing Projects in AGET: adding it to a project you have, and taking it out again

By AGET Framework · December 30, 2026

You can add AGET’s session commands to a project you already have, keep its existing instructions, and later remove the additions. AGET is a public set of templates and scripts for work with AI coding agents such as Claude Code or Codex CLI. This guide tries the install and removal on a small project with Git history and its own instructions file. It also shows one script used on its own to display open work from a note. It uses no AI model, so it does not show an agent following the instructions.

## What you can do

The [installer](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/installer/install.py) runs from a copy of AGET’s worker template. You give it your project folder. Its default, standard install adds these files only where the project has no file of that name:

| File | Purpose |
|---|---|
| `AGENTS.md` | Instructions for the agent |
| `CLAUDE.md` | A symbolic link to `AGENTS.md` |
| `scripts/session_protocol.py` | Session commands |
| `scripts/health_check.py` | Health checks, with limits described below |
| `Makefile` | Shortcuts such as `make wake` |

For a file you already have, it reports “Kept yours, not replaced”. Keeping your instructions also means that the installer has not put the session commands into them. The example copies the wake-up and wind-down instructions into the existing `AGENTS.md`.

You can first ask the installer to list its changes with `--dry-run`. After installing, you can inspect the added files, commit the additions together, and use that commit to remove them later.

You can also take just [`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py). That script displays open items from a saved note. It is separate from the installer’s wake command.

## How it works

The [standard instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/templates/standard/AGENTS.md) contain a “Session Management Commands” section. It tells the agent what to do when you say “wake up” or “hey”, “wind down” or “save work”, and “sign off”, “all done” or “sync up”. The commands run `scripts/session_protocol.py`, a link to [`aget_session_protocol.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/aget_session_protocol.py).

**Wake up** counts uncommitted changes and writes `.session_state.json`. It reads no note about earlier work. It does not take up unfinished work from a previous session.

**Wind down**, also started by “save work”, commits whatever is already staged with `git add`. That includes files staged by anyone before the command runs. It does not save every file. Its commit message is “session: Wind down at &lt;date time&gt;”.

After committing, wind-down runs the project’s `tests/` folder with pytest, if that folder exists. Failing tests do not stop it. If pytest is not installed, no test runs, and the script prints the same warning as for failed tests. It then writes a note under `SESSION_NOTES/<date>/`. The note lists metadata, among it the folder's full path, and the changes seen when you woke up. It says nothing about what you did or what you plan to do.

**Sign off**, also triggered by “all done” or “sync up”, tries to commit staged files and push the branch to `origin`. This can send earlier unsent commits too. When the script detects a name such as `.env` or a file ending in `.pem` in outgoing changes, it holds the push. The commit can still exist locally. Detection can miss files and does not check contents. Inspect every outgoing commit yourself. The added `Makefile` also offers `make sign-off` and `make so`. The example does not run sign-off.

Wake up and wind down also tidy `SESSION_NOTES/`: a file named like `session_20261227_0930.md` at its top moves into a folder for its date, and date folders older than 30 days move into `SESSION_NOTES/archive/`. Files you keep there under such names move too, and so do date folders older than 30 days, with everything in them. If Git tracks such files and you ignore `SESSION_NOTES/`, Git then sees only that they are gone, and your next `git commit -a` takes them out of the project: move the whole folder first, or leave that rule out.

The installer changes no `.gitignore`. Until you add ignore rules, `.session_state.json` and `SESSION_NOTES/` show as new files, and `.session_config.json` after a sign off that pushed. The example adds those rules.

There are two other details to inspect before using an install:

- If the installer writes `AGENTS.md`, that file contains the project’s name and full path. Under your home folder, that path includes your computer account name. Read it before committing it to a public repository.
- The generated instructions have a “Housekeeping Commands” section with four commands using `scripts/health_check.py`. Those commands fail in v3.41.1; the first stops with “unrecognized arguments”. Delete that section and the later lines naming those commands if the installer wrote your `AGENTS.md`. Running the health script without an argument in a project without `.aget/` stops with “Could not find .aget/ directory”.

With PyYAML installed, the installer also writes `.cli-agent.yaml`, a record of the files it copied (the link `CLAUDE.md` is not in it). Without PyYAML, it says it skipped that file. The example uses a Python environment without PyYAML, so the file does not appear.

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

List the proposed changes. The dry run only lists; the status check should print nothing.

```bash
(
  cd "${work:?}/shop" || exit
  ../venv/bin/python -B ../aget/installer/install.py . --dry-run |
    grep -E '^  (Would|Kept)'
  git status --short
)
```

Install, check that no tracked file changed, and list every added file.

```bash
(
  cd "${work:?}/shop" || exit
  ../venv/bin/python -B ../aget/installer/install.py . |
    grep -E '^  (Copying|Creating|Merging|Kept)'
  git diff --quiet HEAD
  echo "No file you had was changed."
  git status --short --untracked-files=all
)
```

Keep only the session commands needed here. This removes the health script, appends the wake-up and wind-down instructions, adds ignore rules, and commits the additions together. `CLAUDE.md` links to the same instructions.

```bash
(
  cd "${work:?}/shop" || exit
  rm scripts/health_check.py
  awk '/^## /{keep = ($0 == "## Session Management Commands")} /^### End Session/{keep = 0} keep' \
    ../aget/templates/standard/AGENTS.md >> AGENTS.md
  printf '%s\n' '.session_state.json' '.session_config.json' 'SESSION_NOTES/' >> .gitignore
  git add .gitignore AGENTS.md CLAUDE.md Makefile scripts/session_protocol.py
  git commit -qm "Add AGET session commands"
  grep -E '^(## |### |- Run)' CLAUDE.md
)
```

Now stage `shipping.py` and leave `idea.txt` unstaged. Wake up, then wind down. The resulting commit should contain only `shipping.py`; the idea stays uncommitted.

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

Revert the install commit and delete its session note and state. The checks compare the original project files, the tracked file list and the remaining unstaged file. The wind-down commit stays in history.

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
    echo "PASS: AGET is out, your files are as they were, your own commit stays"
  else
    echo "FAIL: something of the project differs from before"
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
No file you had was changed.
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
PASS: AGET is out, your files are as they were, your own commit stays
Pending Work (from sessions/session_2026-12-27.md):
  - Write the reminder letter.
```

The first check establishes that installation left the project’s tracked files alone. The final check establishes that removal restored those files and left no added AGET file in that project. `shipping.py` and its commit remain, as does the uncommitted `idea.txt`.

Use the path printed after `Sample directory` to inspect the result. Keep the sample while following any of the optional instructions below. Discarding the environment also removes any notes left there.

### In your own project

Stop here unless the project owner approves the changes. Work in a clean, backed-up test copy on a separate branch. Inspect tracked and ignored files, instructions, hooks, remotes and the paths you would change. Stop on symbolic links at any destination or parent inside the project, including `scripts/`. Stop if `.session_state.json`, `.session_config.json` or `SESSION_NOTES/` already exists. Session commands can rewrite state, move notes or archive whole folders. Ask the owner to resolve any collision before continuing. Inventory existing files and record the changes you intend to keep. Resolve any conflicts or uncertainty before writing. Review each change before staging or committing. Never copy the demonstration’s cleanup commands into your project.

In your terminal set `work` to the absolute path printed after `Sample directory`. Check that `git -C "$work/aget" rev-parse HEAD` prints `e299172d703a107bd92b10dff4fd37df36f8f965` and that the checkout has no changes or extra files. Keep that directory intact and outside the project. Stop if any command fails or the expected files differ.

Keep existing session records separate. Never rename or move another user’s records to make this setup fit.

Go to the top folder of your project and list what the installer would add:

```text
"${work:?}/venv/bin/python" "${work:?}/aget/installer/install.py" . --dry-run
```

Check the complete proposed file list and resolve every warning first. Only then run the same command without `--dry-run` to add the files, and keep what it prints: compare it with your inventory and the actual changes. The v3.41.1 standard installer kept an existing `Makefile` in our check. In an empty project it reported “Merging” for a Makefile it had just created. A log label alone cannot tell you what is safe to delete. Read any line that says a file of yours differs from the release, and any warning that a script still uses `git add` for every file. The installer finds that by its text alone, so look at the script: if it is an older AGET session script, it commits and sends every file, private ones too, so replace it first, as the [v3.40.2 release notes say for projects set up earlier](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md#if-you-set-up-a-project-with-v3401-or-earlier). If your `scripts` folder is a link to another folder, the files are written there. `--template minimal` or `--template advanced` add less or more; we tried only the default, `standard`.

If your project has an `AGENTS.md`, the installer keeps it, and the commands are not in it yet. This appends the wake-up and wind-down instructions, and not sign off; the first line keeps them apart from your last line:

```text
printf '\n' >> AGENTS.md
awk '/^## /{keep = ($0 == "## Session Management Commands")} /^### End Session/{keep = 0} keep' \
  "${work:?}/aget/templates/standard/AGENTS.md" >> AGENTS.md
```

If you keep your instructions in `CLAUDE.md` instead, append the same lines to it. If the installer wrote `AGENTS.md` for you, open it before you commit: it holds your project's full path, and you should delete its "Housekeeping Commands" section, the later lines that name those commands, and, unless you want pushes, its sign-off section. Inspect any `Makefile` for `sign-off` and `so` targets. Unless pushes are intended, remove newly added push targets. Stop and consult the owner about any pre-existing ones. The appended lines tell your tool to read `AGENTS.md` too, so what stands there counts also when you use `CLAUDE.md`: delete its sign-off section unless "all done" may push.

Add the session files to your `.gitignore` (the empty first item starts a new line). Then commit the additions on their own, naming each file that the run added and each one you changed; in a project that had none of these files, that is the second line below. Leave out any that does not exist:

```text
printf '%s\n' '' '.session_state.json' '.session_config.json' 'SESSION_NOTES/' >> .gitignore
git add .gitignore AGENTS.md CLAUDE.md Makefile scripts/health_check.py scripts/session_protocol.py
git commit -m "Add AGET session commands"
```

Before you use wind down, look at what is staged: it commits those files, whoever staged them, a password file among them. If your project has a `tests/` folder, wind down then runs it with pytest, with whatever your tests do. If pytest is not installed, no test runs, and the script prints the same warning as for failed tests.

**Undo the setup.** Compare the current files with your inventory and backup. Save later work and notes in a private backup first. Keep local notes, configuration and state excluded from Git while they remain. A revert can also remove ignore rules. Check exclusions and staged files again before committing or pushing. If the setup has its own commit, review its changes before applying `git revert <that commit>` on the test branch. Stop on a conflict or any unexpected change. Verify the result against your backup and any later work.

Without a setup commit, remove only files you have confirmed were absent before installation, created by this run and no longer needed. Never delete a file based on “Copying”, “Creating” or “Merging”. For a file you had before, remove only the added lines, including any added push targets, and restore any lines you replaced. Preserve unrelated changes. Leave session state, configuration, folders and notes alone unless you can verify each item separately. If in doubt, keep it.

**Only one part.** [`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py) alone shows the `- ` lines under a `## Pending Work` heading of the newest `sessions/session_*.md`. These lines copy the script only if absent and append an ignore rule. Check for existing or tracked notes and conflicting rules before continuing. Git still tracks files already in its index.

```text
mkdir -p scripts sessions .aget
cp -n "${work:?}/aget/scripts/wake_up.py" scripts/
[ -f .aget/config.json ] || printf '%s\n' '{"wake_up": {"show_release_currency": false}}' > .aget/config.json
printf '%s\n' '' '/sessions/' >> .gitignore
```

If `scripts/wake_up.py` was there already, it was kept: compare it before you run it. The rule `/sessions/` hides new files of a folder `sessions` that you have already at the top of your project. By default the script also asks GitHub for the newest AGET release, with the `gh` program if it is installed; the setting above switches that off only if the file is new. If it exists, preserve your settings and check that `show_release_currency` is false inside `wake_up` before running the script. These notes in `sessions/` are not the installer's `SESSION_NOTES/`. [`scripts/study_topic.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/study_topic.py), which finds a note by its topic, is another single part; [the memory guide](https://www.aget.dev/capabilities/memory/) shows it.

For a new session of your AI tool to take up the last one's open step, add these lines to your instructions file (`AGENTS.md`, or `CLAUDE.md` for Claude Code). If AGET's installer wrote wake-up lines there, these replace them: the installer's wake up reads no note.

```text
At the start of a session, run `python3 scripts/wake_up.py` and tell me the Pending Work it shows.
At the end, write sessions/session_<date>_<title>.md with a heading "## Pending Work" and the open step as a "- " line under it.
```

The ignore rule covers new untracked notes in `sessions/`. To undo this option, use your backup to restore only the instructions you changed. Keep the ignore rule for any remaining untracked notes and confirm they are still excluded. Remove the script or settings file only if you created it here and it has no other use or later changes. Keep the notes. A date or location cannot tell you who wrote them. Remove a note only with the owner’s permission after verifying its origin and saving any work you need.

## What this shows and what it does not show

The example shows an install into a project that already has instructions and history. It checks the added files, a commit containing only staged work, and removal that preserves the project’s own commit. It also shows the separate note reader displaying an open item.

It does not show an agent understanding or acting on instructions. It does not show the installer’s wake command reading a hand-off note. Its wind-down note is a record of metadata and the changes seen at wake-up, not an account of completed or planned work.

A new session of an AI tool that picks up from the last session's note needs `scripts/wake_up.py`, a folder `.aget/` and instructions that tell your tool to run it and to write a `## Pending Work` note: see [Resuming work](https://www.aget.dev/capabilities/resume-work/). See [Session Management](https://www.aget.dev/capabilities/session-management/) for the session scripts of such a project.

## Sources and further reading

These files are from the worker template at release v3.41.1, commit `e299172d`:

- [Installer](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/installer/install.py).
- [Standard instructions](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/templates/standard/AGENTS.md).
- [Session protocol](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/aget_session_protocol.py), which `scripts/session_protocol.py` links to.
- [Health check](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/health_check.py).
- [Note reader](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py).
- [Topic search](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/study_topic.py).

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For an ordinary correction you are authorized to share publicly, [open an issue](https://github.com/aget-framework/aget/issues). Include the page URL, release, relevant tool versions and the difference you observed with the sample. Omit names, local paths, logs and private material.

## Additional acknowledgements

Drafted with AI for AGET Framework and revised with OpenAI Codex. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. An AI agent ran a draft of the example in bash and zsh, with a local copy of the public release in place of the download. The blocks were also tried with Python 3.14.8 and 3.9.6 on macOS.

AGET Framework arranged this internal check on December 30, 2026. A separate AI operator ran the printed example with fresh public downloads in Bash and zsh, each with Python 3.14.8 and 3.9.6 on one Mac. The operator used the system temporary-directory tool through a helper that put the sample in an isolated folder. These runs cover the disposable script only.
