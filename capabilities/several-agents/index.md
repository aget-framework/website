# Several Agents in AGET: one project, a working copy and notes for each

By AGET Framework · First pub. 2026-Dec-30

Two agents work in the same folder. Each stages a different file. When one runs AGET’s `session_protocol.py wind-down`, both files land in the same commit. Who meant to include the second file?

Git can give each agent a separate branch and working folder. In this exercise you write a handoff in each copy. AGET’s wake-up script reads the one in that folder. You’ll see the changes come together in Git and what happens when both contributors edit the same line.

**What was tested.** Two sets of shell commands stand in for the agents in one local Git repository using AGET v3.41.1 worker scripts. The exercise tests neither AI collaboration nor messages or network transfers between agents.

## What you can do

Check the staged files before either agent saves work. Use only the disposable setup in this guide for the comparison. Follow five observations:

- **See the risk in one folder.** Agent A stages a file. Agent B stages another. One wind down commits both.
- **Give each agent its own copy.** Each agent stages and commits its own file in its own folder.
- **Keep separate hand-off notes.** Each wake up prints the open item from the note in that working copy.
- **Share committed work.** After both branches reach main, agent B takes main and gets agent A’s change.
- **See a clash at merge time.** Both agents change the same line. Git stops the second merge with a conflict.

A branch and a working copy for each agent is general Git practice, not an AGET feature. A working copy is a folder where an agent reads and changes the project. Git’s `git worktree` command gives each agent its own folder and branch. You then merge their committed changes through Git.

The two scripts used here have no lock on your files, divide no work and send no messages. AGET's supervisor template has skills for handing work to agents and writing to them; we did not test whether those skills prevent collisions. Nothing in these two scripts stops two agents from doing the same work twice.

The separate notes answer part of the question about keeping tasks distinct. They hold different open items in different folders. They do not assign those items or check whether the agents have chosen the same task.

For people in a team, AGET adds nothing to what Git shares. Committed files, including knowledge kept in the project, reach other people through the usual `git push` and `git pull`. The example checks sharing between local working copies. It does not try those exchanges between people.

## Switching AI tools

Which folder is the next assistant actually using? A second window can still point to the first agent’s working copy. Check the folder, branch and staged files before either tool can save work. A shared staging area can put both agents’ edits in one commit.

For each copy, verify the instructions the tool reads and [which handoff it can see](../session-management/index.md#switching-ai-tools). A merge alone will not carry an ignored, untracked note to another working copy.

## How it works

In the worker template, `scripts/session_protocol.py` links to [`aget_session_protocol.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/aget_session_protocol.py). The example copies the program into the project as a regular file. Its `wind-down` action commits every staged file, whoever staged it, with the message `session: Wind down at <date time>`. Its `sign-off` action attempts to push the branch. Checks can hold a push even after a local commit.

The limit is the set of files staged with `git add`, not the identity of the agent. In one working copy, agent B’s wind down also commits a file that agent A staged. The first check below makes this visible. Separate working copies give the agents separate places to stage their changes.

[`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py) displays up to ten pending items by default. It selects the most recently modified matching note under `sessions/`, whoever wrote it. Use a lowercase `session_` prefix, a `.md` extension and one dash bullet per step under `## Pending Work`. The script looks for a project with an `.aget/` folder. The example disables its GitHub release lookup.

The worker template’s [`.gitignore`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.gitignore) lists `sessions/`. New, untracked notes are ignored and stay in their working copy. An ignore rule does not stop Git tracking a file it already tracks. `git worktree remove` deletes such a working copy, notes included, without asking: copy a note you still need first.

This gives the notes and committed knowledge different paths. A hand-off note stays with its working copy. Knowledge committed to the project reaches another copy when that copy takes main. It reaches other people through Git’s usual push and pull.

Before creating another working copy, commit only the scripts, instructions and settings that the owner has approved for sharing. Review the staged changes file by file. Never stage the whole `.aget/` folder. Keep private settings local. A new working copy starts with the committed files, so provide any needed local settings separately in each copy. The example commits its scripts and a sample configuration before creating either agent’s copy.

The separate `wind_down.py` normally checks for a concurrent close. Its `--force` option bypasses that check. The `session_protocol.py` command used here has no such lock. Neither protects project files from competing edits. If two agents change the same line differently, Git can stop the second merge for someone to resolve.

## Try it

Use a fresh disposable macOS environment with no personal files, credentials, custom hooks or shared Git settings. These commands download and run code from GitHub and make local commits. Stop if you cannot isolate the exercise or verify the source. Use a new environment for each attempt. Keep the sample separate from any real project.

Save all the Bash blocks below in order as one new file named `example.sh`. Leave out the output and the separate advice for your own project. Run `bash example.sh` or `zsh -f example.sh` from the disposable folder. Do not paste individual commands into a working shell. Stop on any unexpected result. Inspect the sample before discarding the disposable environment.

You need a terminal with bash or zsh, Git, Python 3.9 or later, an internet connection and a few MB of disk. `git --version` and `python3 --version` show what you have; we ran it with Git 2.50.1 and did not try older ones. You need no AI model and no API key.

The first draft’s example was run on macOS in bash and zsh, with Python 3.14.8 and 3.9.6. Linux and Windows were not tried. It uses AGET release v3.41.1, worker template commit `e299172d`.

The first block downloads the template and makes a small project named `shop`. It copies the two scripts, turns off the release check, and commits the starting files. The `plain` helper removes colour codes from the script’s output.

```bash
set -eu
set -o pipefail
work=$(mktemp -d)
case "$work" in /*) test -d "$work" ;; *) exit 1 ;; esac
printf 'Sample directory: %s\n' "$work"
plain() { sed "s/$(printf '\033')\[[0-9;]*m//g"; }
(
  cd "${work:?}" || exit
  git clone --quiet --depth 1 --branch v3.41.1 \
    https://github.com/aget-framework/template-worker-aget.git aget
  test "$(git -C aget rev-parse HEAD)" = e299172d703a107bd92b10dff4fd37df36f8f965

  git init -q shop
  git -C shop symbolic-ref HEAD refs/heads/main
  cd shop || exit
  git config user.name "Demo" && git config user.email demo@example.com
  mkdir scripts .aget
  cp ../aget/scripts/session_protocol.py ../aget/scripts/wake_up.py scripts/
  printf '%s\n' '{"wake_up": {"show_release_currency": false}}' > .aget/config.json
  printf '%s\n' 'sessions/' 'SESSION_NOTES/' '.session_state.json' '.session_config.json' > .gitignore
  printf '%s\n' 'Order totals for a small shop.' > README.md
  git add .gitignore .aget/config.json scripts README.md
  git commit -qm "A shop with two AGET scripts"
  git ls-files
)
```

Next, act as two agents in one folder. The first stages shipping code; the second stages tax code. One wind down commits both files. The block prints the commit’s file list, then resets this temporary project to its starting commit.

```bash
(
  cd "${work:?}/shop" || exit
  printf '%s\n' 'def shipping(amount):' '    return 0 if amount > 50 else 5' > shipping.py
  git add shipping.py
  printf '%s\n' 'def tax(amount):' '    return amount * 0.08' > tax.py
  git add tax.py
  python3 -B scripts/session_protocol.py wind-down | plain | grep -E 'Committed'
  echo 'The commit of the wind down holds:'
  git show --name-only --format= HEAD
  test "$(git diff --name-only HEAD~1 HEAD)" = "$(printf 'shipping.py\ntax.py')"
  git reset -q --hard HEAD~1
)
```

Now make a branch and working copy for each agent. Each gets a hand-off note with a different open item. Each stages its own code and runs wind down from its own folder.

```bash
(
  cd "${work:?}/shop" || exit
  git worktree add -q -b agent-a ../shop-a
  git worktree add -q -b agent-b ../shop-b

  cd ../shop-a || exit
  mkdir sessions
  printf '%s\n' '# Note of agent A' '' '## Pending Work' '' '- Test shipping for an order of 50.' > sessions/session_a.md
  printf '%s\n' 'def shipping(amount):' '    return 0 if amount > 50 else 5' > shipping.py
  git add shipping.py
  python3 -B scripts/session_protocol.py wind-down | plain | grep -E 'Committed'

  cd ../shop-b || exit
  mkdir sessions
  printf '%s\n' '# Note of agent B' '' '## Pending Work' '' '- Ask which tax rate to use.' > sessions/session_b.md
  printf '%s\n' 'def tax(amount):' '    return amount * 0.08' > tax.py
  git add tax.py
  python3 -B scripts/session_protocol.py wind-down | plain | grep -E 'Committed'
)
```

Inspect the printed file lists and wake-up output yourself. Expect only `shipping.py` in A’s commit and only `tax.py` in B’s. Compare each open item with the note in its own copy. The final automated check covers the conflict and the state after aborting the merge.

```bash
(
  for copy in shop-a shop-b; do
    cd "${work:?}/$copy" || exit
    echo "In $copy:"
    git log --format= --name-only -1
    python3 -B scripts/wake_up.py | grep -E -A1 '^Pending Work'
  done
)
```

Bring both branches into main. Then let agent B’s copy take main. Its file list should now include agent A’s shipping code as well as its own tax code.

```bash
(
  cd "${work:?}/shop" || exit
  git merge -q --no-edit agent-a
  git merge -q --no-edit agent-b
  echo 'Python files in main:'
  git ls-files '*.py' ':!scripts'
  git -C ../shop-b merge -q --no-edit main
  echo "Python files in agent B's copy, after it took main:"
  (cd ../shop-b && ls *.py)
)
```

Finally, have both agents change the shipping rule on the same line. Git accepts the first merge and stops the second with a conflict. This block aborts that second merge and checks the state left in main. It does not settle the two shipping rules.

```bash
(
  cd "${work:?}/shop-a" || exit
  printf '%s\n' 'def shipping(amount):' '    return 0 if amount >= 50 else 5' > shipping.py
  git commit -q -am "Free shipping from 50"
  cd ../shop-b || exit
  printf '%s\n' 'def shipping(amount):' '    return 0 if amount > 75 else 5' > shipping.py
  git commit -q -am "Free shipping above 75"
  cd ../shop || exit
  git merge -q --no-edit agent-a
  if git merge -q --no-edit agent-b > /dev/null 2>&1; then
    echo "FAIL: expected a conflict"
    exit 1
  fi
  test "$(git diff --name-only --diff-filter=U)" = shipping.py
  echo "Git stopped the second merge: conflict in shipping.py"
  git merge --abort
  git status --short

  if [ "$(git show main:shipping.py | tail -1)" = "    return 0 if amount >= 50 else 5" ] &&
     [ -z "$(git status --porcelain)" ] && [ -f tax.py ]; then
    echo "PASS: shipping.py conflicted and the post-abort checks passed"
  else
    echo "FAIL: unexpected state"
    false
  fi
)
```

### Expected output

The revised script first prints the path of the temporary sample. The example below omits that path and Git diagnostics.

The output below brings together the checks from the blocks.

```text
.aget/config.json
.gitignore
README.md
scripts/session_protocol.py
scripts/wake_up.py
✓ Committed: shipping.py, tax.py
The commit of the wind down holds:
shipping.py
tax.py
✓ Committed: shipping.py
✓ Committed: tax.py
In shop-a:
shipping.py
Pending Work (from sessions/session_a.md):
  - Test shipping for an order of 50.
In shop-b:
tax.py
Pending Work (from sessions/session_b.md):
  - Ask which tax rate to use.
Python files in main:
shipping.py
tax.py
Python files in agent B's copy, after it took main:
shipping.py
tax.py
Git stopped the second merge: conflict in shipping.py
PASS: shipping.py conflicted and the post-abort checks passed
```

Git may also print a tag warning and a note about a “detached HEAD” when cloning. They are harmless here.

In the shared folder, one commit lists both files. With separate copies, A’s commit lists only `shipping.py` and B’s lists only `tax.py`. Compare each “Pending Work” item with its local note. The later file lists show both files in main and then in B’s copy.

The second merge stops at `shipping.py`. After aborting it, the script checks the last line of that file on main, looks for `tax.py` and expects an empty Git status report. Use the earlier commit listings to check which files went into each commit.

Use the path printed after `Sample directory` to inspect the result. Keep the sample while following any of the optional instructions below. Discarding the environment also removes any notes left there.

### In your own project

Stop here unless the project owner approves the changes. Work on a separate branch in a clean, backed-up test copy. Inventory tracked, untracked and ignored files. Review the instructions, hooks, remotes and paths you intend to change. Stop on a symbolic link at any destination or parent inside the project, including `scripts/`.

**Stop before setup if `SESSION_NOTES/`, `.session_state.json` or `.session_config.json` already exists.** Leave records in place and ask the owner to resolve the collision. Session commands can rewrite state, move notes or archive entire folders. Review each change before staging it. The cleanup commands in the disposable example apply only there.

In your terminal set `work` to the absolute path printed after `Sample directory`. Check that `git -C "$work/aget" rev-parse HEAD` prints `e299172d703a107bd92b10dff4fd37df36f8f965` and that the checkout has no changes or extra files. Keep that directory intact and outside the project. Stop if any command fails or the expected files differ.

Use a separate branch and working copy for each agent. From the project root, check for existing scripts before copying. The `-n` option keeps any files already there. Stop and compare them with the verified release. Older session scripts can commit every file and push at sign-off. See the [guidance for earlier installations](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md#if-you-set-up-a-project-with-v3401-or-earlier).

Keep the wake-up handoffs in `sessions/`. Inspect any existing folder before adding ignore rules that might hide new files. Leave earlier records in place. Wind-down organizes the separate `SESSION_NOTES/` folder. It can move a file like `session_20261227_0930.md` into a dated folder and archive entire date folders older than 30 days. Moving tracked files into ignored paths can cause `git commit -a` to record their removal.

```text
mkdir -p scripts .aget
cp -n "${work:?}/aget/scripts/session_protocol.py" "${work:?}/aget/scripts/wake_up.py" scripts/
[ -f .aget/config.json ] || printf '%s\n' '{"wake_up": {"show_release_currency": false}}' > .aget/config.json
printf '%s\n' '' '/sessions/' 'SESSION_NOTES/' '.session_state.json' '.session_config.json' >> .gitignore
```

Review each tool’s folder, branch, instructions, connections and approval settings. Inspect the scripts and ignore rules before committing only the changes approved for sharing. Keep private settings local. In each copy, check `.aget/config.json`. Preserve existing settings and confirm `show_release_currency` is `false` inside `wake_up`. The commands above only create a missing file. This setting controls only the GitHub release lookup.

**Before wake-up in each working copy**, confirm the project root and its own `.aget/` directory. Without that directory the script can select a parent project. Inspect the reader and these local files at the selected root, even with release checks off.

- If `scripts/wake_up_ext.py` exists, wake-up runs its code when loading it and calls `post_wake` if defined.
- If both `.aget/skill_reliance_manifest.yaml` and `scripts/check_skill_reliance_manifest.py` exist, wake-up runs that Python program.

Have the project owner approve the code, the data it can access and any connections it can make before the first run. Repeat the checks when the copy or its contents change. If you cannot establish trust or permission, stop and read only the approved note directly.

Create `sessions/` in each copy if missing. Use a fresh name for each handoff. An older note can fall out of view as soon as another is saved. Agree on these instructions with the owner and reconcile every file your tool reads, including `AGENTS.md` and `CLAUDE.md` if present.

```text
At the start, confirm the approved project root, local programs and data access.
If anything is uncertain, stop and ask the owner. Read only an approved note directly.
After approval, run `python3 scripts/wake_up.py` and report the source and pending work.
At every close, create a fresh sessions/session_<date>_<unique title>.md without replacing any file.
Stop for a name collision, a symbolic link or an uncertain writer. Ask the owner before proceeding.
Preserve earlier notes. Carry forward every unfinished step under "## Pending Work", one "- " line per step.
Read the saved file back. Check the wake-up source and compare all open steps with the notes and current plan.
Before wind-down, confirm the staged files and tests are approved in this copy.
Only then run `python3 scripts/session_protocol.py wind-down`. Do not run sign-off.
```

Wind-down commits staged files before running the project’s tests with pytest. Inspect what is staged, even in a dedicated copy. A password file could be included. Review what the tests can do. Missing pytest produces the same warning as failed tests. The command writes the full project path to a note in `SESSION_NOTES/`. Wake-up reads the separate handoff in `sessions/`.

Review the commits before merging. This example uses two sets of shell commands. Check the behavior of your own tools separately. [Existing Projects](../existing-project/index.md) shows how to add and remove other session commands.

To undo the setup, first preserve the notes in each copy. Review and revert the dedicated setup commit if you made one. Otherwise restore only the lines you changed and remove only files you created for the setup that are still unchanged and no longer needed. Keep later work and all private settings. Keep local notes, state and private settings excluded from Git while they remain. After any revert, check the ignore rules and staged files again before committing or pushing.

## What this shows and what it does not show

| Result | What it establishes |
|---|---|
| One wind down commits both staged files in one folder | Staged files are not separated by agent identity |
| A’s commit lists only `shipping.py` and B’s only `tax.py` | Separate working copies kept these staged changes apart |
| Wake up prints different open items | Each script reads the note in the project where it runs |
| Agent B gets shipping code after taking main | Git carries committed files between the copies |
| The second shipping merge stops | Separate copies expose a clash; they do not prevent it |

The example does not show agents choosing distinct tasks or avoiding duplicate work. The two scripts divide no work and send no messages; the supervisor template's skills for that were not tried. The note contents are written by the commands; no AI tool reads or acts on them here.

It does not test a team sharing knowledge over a network. The shared files in this example are code. Committed knowledge follows the same Git route, but no separate knowledge file is added here. The ignored hand-off notes do not follow that route.

AGET’s [adoption guide](https://github.com/aget-framework/aget/blob/v3.41.1/ADOPTION_GUIDE.md#fleet-repository-strategy) suggests one repository per agent for most groups of agents, which it calls “fleets.” It suggests one shared repository for tightly coupled teams. This page examines the shared-project case with separate working copies.

A supervisor template also exists with skills for a group of agents. This guide did not try those skills or the fleet tools. The example’s results cover the two session scripts and the Git operations shown.

## Sources and further reading

**What does each working copy stage separately?**

[Git’s worktree manual](https://git-scm.com/docs/git-worktree#_commands) explains which parts of a repository are shared. Under “add,” look for HEAD and index. Each linked working tree has its own staging area. Two people can still edit the same line.

**AGET sources for this example**

- [`scripts/aget_session_protocol.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/aget_session_protocol.py) is the template link target copied into the sample. Wind-down commits staged files. Sign-off attempts to push the branch.
- [`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py): reads pending work from the newest matching session note.
- [Worker template `.gitignore`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.gitignore): includes `sessions/`.
- [Adoption guide: fleet repository strategy](https://github.com/aget-framework/aget/blob/v3.41.1/ADOPTION_GUIDE.md#fleet-repository-strategy): guidance on separate and shared repositories.

These source links refer to release v3.41.1. The worker template commit used here is `e299172d`.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For an ordinary correction you are authorized to share publicly, [open an issue](https://github.com/aget-framework/aget/issues). Include the page URL, release, relevant tool versions and the difference you observed with the sample. Omit names, local paths, logs and private material.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. The revised example also ran in Bash and zsh on one Mac with Python 3.14.8 and fresh downloads of the public release. AGET Framework is responsible for this guide and its corrections.

The example uses publicly released Apache-2.0 source. An AI agent ran a draft of the example in bash and zsh, with a local copy of the public release in place of the download. The runs used macOS with Python 3.14.8 and 3.9.6; Linux and Windows were not tried.

AGET Framework arranged this internal check on December 30, 2026. A separate AI operator ran the earlier example with fresh public downloads in Bash and zsh, each with Python 3.14.8 and 3.9.6 on one Mac. The operator used the system temporary-directory tool through a helper that put the sample in an isolated folder. These runs cover the disposable script only.
