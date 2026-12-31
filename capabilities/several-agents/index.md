# Several Agents in AGET: one project, a working copy and notes for each

By AGET Framework · December 30, 2026

You can give two agents a branch and a working copy each, keep a hand-off note in each copy, and bring their committed work together through Git. AGET is a public set of templates and scripts for work with AI coding agents such as Claude Code or Codex CLI. This guide shows what its session scripts add to that setup. It also shows why sharing one working copy can mix two agents’ staged changes. The example uses two sets of commands as the “agents.” It does not run AI tools, test messages between agents, or show a team sending work over a network.

## What you can do

With a branch and a working copy for each agent, you can check five things:

- **See the risk in one folder.** Agent A stages a file. Agent B stages another. One wind down commits both.
- **Give each agent its own copy.** Each agent stages and commits its own file in its own folder.
- **Keep separate hand-off notes.** Each wake up prints the open item from the note in that working copy.
- **Share committed work.** After both branches reach main, agent B takes main and gets agent A’s change.
- **See a clash at merge time.** Both agents change the same line. Git stops the second merge with a conflict.

A branch and a working copy for each agent is general Git practice, not an AGET feature. A working copy is a folder where an agent reads and changes the project. Git’s `git worktree` command gives each agent its own folder and branch. You then merge their committed changes through Git.

The two scripts used here have no lock on your files, divide no work and send no messages. AGET's supervisor template has skills for handing work to agents and writing to them; we did not test whether those skills prevent collisions. Nothing in these two scripts stops two agents from doing the same work twice.

The separate notes answer part of the question about keeping tasks distinct. They hold different open items in different folders. They do not assign those items or check whether the agents have chosen the same task.

For people in a team, AGET adds nothing to what Git shares. Committed files, including knowledge kept in the project, reach other people through the usual `git push` and `git pull`. The example checks sharing between local working copies. It does not try those exchanges between people.

## How it works

The two scripts have different roles. `scripts/session_protocol.py`, a link to [`aget_session_protocol.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/aget_session_protocol.py), ends a session. Its `wind-down` action commits every staged file, whoever staged it, with the message `session: Wind down at <date time>`. Its `sign-off` action attempts to push the branch. Checks can hold a push even after a local commit.

The limit is the set of files staged with `git add`, not the identity of the agent. In one working copy, agent B’s wind down also commits a file that agent A staged. The first check below makes this visible. Separate working copies give the agents separate places to stage their changes.

[`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py) shows the `- ` lines under a “Pending Work” heading in the newest note matching `sessions/session_*.md`. It looks in the project where it runs, whoever wrote the note. It needs a folder named `.aget/`. By default it also asks GitHub for the newest AGET release. The example switches that check off.

The worker template’s [`.gitignore`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.gitignore) lists `sessions/`. Those notes are not committed. They stay in the working copy where they were written. `git worktree remove` deletes such a working copy, notes included, without asking: copy a note you still need first.

This gives the notes and committed knowledge different paths. A hand-off note stays with its working copy. Knowledge committed to the project reaches another copy when that copy takes main. It reaches other people through Git’s usual push and pull.

Before creating another working copy, commit only the scripts, instructions and settings that the owner has approved for sharing. Review the staged changes file by file. Never stage the whole `.aget/` folder. Keep private settings local. A new working copy starts with the committed files, so provide any needed local settings separately in each copy. The example commits its scripts and a sample configuration before creating either agent’s copy.

AGET's other wind-down script, `wind_down.py`, refuses to run twice at once in one folder; the `session_protocol.py` used here has no such lock. No lock protects your files. Nor do separate copies prevent every clash. When both agents change the same line, Git stops the second merge. A person or an agent then settles the conflict.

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

Check the last commit and wake-up output in each copy. Each commit should list only that agent’s code file. Each wake up should show only the open item from that copy’s note.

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
    echo "PASS: each commit held its own agent's work, and the one clash showed as a Git conflict"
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
PASS: each commit held its own agent's work, and the one clash showed as a Git conflict
```

Git may also print a tag warning and a note about a “detached HEAD” when cloning. They are harmless here.

The first combined commit explains the need for separate working copies. The next two commits show the separation. The two “Pending Work” sections show that the notes remain local. The later file lists show committed work reaching main and then agent B.

The final conflict is an expected result. Separate copies made the competing edits visible when they met in Git. The final check passes after the second merge is aborted.

Use the path printed after `Sample directory` to inspect the result. Keep the sample while following any of the optional instructions below. Discarding the environment also removes any notes left there.

### In your own project

Stop here unless the project owner approves the changes. Work in a clean, backed-up test copy on a separate branch. Inspect tracked and ignored files, instructions, hooks, remotes and the paths you would change. Stop on symbolic links at any destination or parent inside the project, including `scripts/`. Stop if `.session_state.json`, `.session_config.json` or `SESSION_NOTES/` already exists. Session commands can rewrite state, move notes or archive whole folders. Ask the owner to resolve any collision before continuing. Inventory existing files and record the changes you intend to keep. Resolve any conflicts or uncertainty before writing. Review each change before staging or committing. Never copy the demonstration’s cleanup commands into your project.

In your terminal set `work` to the absolute path printed after `Sample directory`. Check that `git -C "$work/aget" rev-parse HEAD` prints `e299172d703a107bd92b10dff4fd37df36f8f965` and that the checkout has no changes or extra files. Keep that directory intact and outside the project. Stop if any command fails or the expected files differ.

Your project needs the two scripts and a folder named `.aget/`. Use the verified worker template, go to the top folder of your project and copy them. `-n` keeps a file that you have already: if either script was there, stop and compare it first, because an older AGET `session_protocol.py` commits every file and pushes at sign off ([what the v3.40.2 release notes say for projects set up earlier](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md#if-you-set-up-a-project-with-v3401-or-earlier)). If your project has a folder `sessions/` already, look first: the new rule hides new files there. Keep existing session records separate. Never rename or move another user’s records to make this setup fit. Wind down moves notes named `session_<date>...` into dated folders, and date folders older than 30 days into `archive/` with everything in them; with the `SESSION_NOTES/` rule Git then sees only that they are gone, so your next `git commit -a` takes them out of the project.

```text
mkdir -p scripts .aget
cp -n "${work:?}/aget/scripts/session_protocol.py" "${work:?}/aget/scripts/wake_up.py" scripts/
[ -f .aget/config.json ] || printf '%s\n' '{"wake_up": {"show_release_currency": false}}' > .aget/config.json
printf '%s\n' '' '/sessions/' 'SESSION_NOTES/' '.session_state.json' '.session_config.json' >> .gitignore
```

Add the following instructions to `AGENTS.md` or, for Claude Code, `CLAUDE.md`. Review the scripts, instructions and ignore rules before committing only approved changes. Never commit private settings. Share `.aget/config.json` only if reviewed and safe to share. Otherwise have the owner provide the setting locally in each copy. Verify the release check is off in every copy before running wake-up.

Create `sessions/` in each working copy before writing the first note. Use a fresh filename for every stop. Carry forward unfinished items and read back the note before leaving. A later note can hide earlier steps.

```text
At the start of a session, run `python3 scripts/wake_up.py` and tell me the Pending Work it shows.
At the end, write sessions/session_<date>_<unique title>.md with a heading "## Pending Work" and each open step as one "- " line under it, then run
`python3 scripts/session_protocol.py wind-down`. Do not run sign off.
```

`wake_up.py` asks GitHub, with the `gh` program if it is installed, for the newest AGET release, unless `.aget/config.json` switches that off, as the lines above do in a project that had no such file. Wind down commits whatever you have staged, a password file too, runs your `tests` folder with pytest if you have one, and writes its own note, which holds the folder's full path, in `SESSION_NOTES/`; `wake_up.py` does not read that one. If pytest is not installed, no test runs, and the script prints the same warning as for failed tests. Give each agent its own branch and working copy, open each AI tool in its own copy, and merge when the work is ready. We ran the two scripts with two sets of commands, not with two AI tools in your project. [Adding AGET to a project you have](https://www.aget.dev/capabilities/existing-project/) shows how to add the rest of AGET's session commands and how to take them out again.

To undo the setup, first preserve the notes in each copy. Review and revert the dedicated setup commit if you made one. Otherwise restore only the lines you changed and remove only files you created for the setup that are still unchanged and no longer needed. Keep later work and all private settings. Keep local notes, state and private settings excluded from Git while they remain. After any revert, check the ignore rules and staged files again before committing or pushing.

## What this shows and what it does not show

| Result | What it establishes |
|---|---|
| One wind down commits both staged files in one folder | Staged files are not separated by agent identity |
| Separate copies produce separate commits | Each copy has its own staged work |
| Wake up prints different open items | Each script reads the note in the project where it runs |
| Agent B gets shipping code after taking main | Git carries committed files between the copies |
| The second shipping merge stops | Separate copies expose a clash; they do not prevent it |

The example does not show agents choosing distinct tasks or avoiding duplicate work. The two scripts divide no work and send no messages; the supervisor template's skills for that were not tried. The note contents are written by the commands; no AI tool reads or acts on them here.

It does not test a team sharing knowledge over a network. The shared files in this example are code. Committed knowledge follows the same Git route, but no separate knowledge file is added here. The ignored hand-off notes do not follow that route.

AGET’s [adoption guide](https://github.com/aget-framework/aget/blob/v3.41.1/ADOPTION_GUIDE.md#fleet-repository-strategy) suggests one repository per agent for most groups of agents, which it calls “fleets.” It suggests one shared repository for tightly coupled teams. This page examines the shared-project case with separate working copies.

A supervisor template also exists with skills for a group of agents. This guide did not try those skills or the fleet tools. The example’s results cover the two session scripts and the Git operations shown.

## Sources and further reading

- [`scripts/aget_session_protocol.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/aget_session_protocol.py), which `scripts/session_protocol.py` links to: wind-down commits staged files; sign-off attempts to push the branch.
- [`scripts/wake_up.py`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/scripts/wake_up.py): reads pending work from the newest matching session note.
- [Worker template `.gitignore`](https://github.com/aget-framework/template-worker-aget/blob/v3.41.1/.gitignore): includes `sessions/`.
- [Adoption guide: fleet repository strategy](https://github.com/aget-framework/aget/blob/v3.41.1/ADOPTION_GUIDE.md#fleet-repository-strategy): guidance on separate and shared repositories.

These source links refer to release v3.41.1. The worker template commit used here is `e299172d`.

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For an ordinary correction you are authorized to share publicly, [open an issue](https://github.com/aget-framework/aget/issues). Include the page URL, release, relevant tool versions and the difference you observed with the sample. Omit names, local paths, logs and private material.

## Additional acknowledgements

Drafted with AI for AGET Framework and revised with OpenAI Codex. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. An AI agent ran a draft of the example in bash and zsh, with a local copy of the public release in place of the download. The runs used macOS with Python 3.14.8 and 3.9.6; Linux and Windows were not tried.

AGET Framework arranged this internal check on December 30, 2026. A separate AI operator ran the printed example with fresh public downloads in Bash and zsh, each with Python 3.14.8 and 3.9.6 on one Mac. The operator used the system temporary-directory tool through a helper that put the sample in an isolated folder. These runs cover the disposable script only.
