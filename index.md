# AGET — Pick up where you left off.

[Canonical HTML homepage](https://www.aget.dev/)

Yesterday your AI assistant added late fees to a library app. Today, can it finish the reminder letter?

AGET is a framework that helps your AI assistant save a handoff note in your project. If the next session can’t read that file, it misses the handoff. You choose which task to authorize.

[See the handoff](https://www.aget.dev/capabilities/resume-work/#optional-ai-exercise-in-the-sample) · [Try a local wake-up](https://www.aget.dev/#start)

## Library example

### Session 1 · Leave a project note

The assistant recorded what remained. Here’s a summary.

> Draft the letter. Review the fee changes.

### Session 2 · Which task did you mean?

The new session listed both tasks. Asked to “do the open step,” it chose the letter. The choice was ambiguous. Here’s a clearer instruction.

“Draft the letter only. Leave the fees alone.”

In four completed pairs of sessions on December 29, 2026, Codex CLI 0.180.0 on macOS resumed the task with the AGET v3.41.1 worker. The installer’s wake command skips handoffs. [Read the full example](https://www.aget.dev/capabilities/resume-work/)

## [Try AGET in an existing project](https://www.aget.dev/capabilities/existing-project/)

Add and remove AGET in a disposable copy. Keep shared work and staged changes out of the exercise.

## [Explore without writing code](https://www.aget.dev/for-business-owners/)

See how a business owner records a pricing decision. To run it, you’ll need a Mac, an assistant with local file access, an account and help with setup.

<a id="start"></a>

## Try a local wake-up

Run the supervisor template’s wake-up script to see which project you opened. This checks startup. The library handoff above used a worker and two assistant sessions.

Use a Mac with Git and Python 3 including pip and venv. No assistant account is needed for the script. If a tool is missing, stop and have it installed before starting over. We checked the v3.41.1 supervisor on macOS with Python 3.14.8 and pytest 9.2.0. Other environments may differ.

If you later connect an assistant, review its file access and write permissions first. A note can guide it but cannot enforce permissions. If access is unclear, stop before opening the folder. Revoke any unexpected permissions before proceeding.

### 1. Make a disposable copy

Open a terminal in an empty folder outside any project. Use a location with no credentials or private files. The commands create aget-trial and download the public supervisor template. Keep its folder name. Git may report a detached HEAD and print a tag warning ending in “is not a commit!” because this trial selects a specific version. Both are harmless here.

```
mkdir aget-trial &&
cd aget-trial &&
git clone --branch v3.41.1 --single-branch https://github.com/aget-framework/template-supervisor-aget.git &&
cd template-supervisor-aget &&
test "$(git rev-parse HEAD)" = "89c9767479e297306dbee9608cf8578e1bb74b0f" &&
echo "Revision verified"
```

Continue only if you see “Revision verified”. An existing folder, failed download or different revision means stop. Leave existing files alone and start again in a fresh location.

### 2. Check the template

Stay in the same terminal and folder. These commands check the revision again, create a local Python environment, download the declared test dependency and run the template checks. Dependency versions can vary.

```
test "${PWD##*/}" = template-supervisor-aget &&
test "$(git rev-parse HEAD)" = "89c9767479e297306dbee9608cf8578e1bb74b0f" &&
python3 -m venv .venv &&
.venv/bin/python -m pip install --no-cache-dir -r requirements.txt &&
.venv/bin/python -m pytest tests/ -q
```

Look for at least one passed test and no failures or errors. Some checks may be skipped. If the run is empty or fails, stop. Review the error, resolve the missing tool or dependency and restart in a fresh folder.

### 3. Read the wake-up report

Stay in the same disposable copy. The script reads project files and Git state. Python and Git may update local caches. If the GitHub CLI is installed, it may contact GitHub to check for a newer release. Keep the report private because it can include your local path and project details.

```
test "${PWD##*/}" = template-supervisor-aget &&
test "$(git rev-parse HEAD)" = "89c9767479e297306dbee9608cf8578e1bb74b0f" &&
.venv/bin/python scripts/wake_up.py
```

Look for template-supervisor-aget and version 3.41.1. Stop if either is missing or different. A match identifies the template. It does not demonstrate recall across sessions or create a personalized supervisor.

**After the trial.** Close the terminal when done. You can leave the trial folder unused. To restart, use another empty location. Before discarding a folder, confirm that you created it and need none of its contents. If an assistant gained unexpected access, stop, revoke the extra permissions and review its activity with the account owner.

## Explore AGET

- [Explore capabilities](https://www.aget.dev/capabilities/)
- [Read articles and posts](https://www.aget.dev/articles/)
- [Browse the framework source](https://github.com/aget-framework/aget)
- [Read the supervisor setup guide](https://github.com/aget-framework/template-supervisor-aget#quick-start)
- [Explore the vocabulary](https://w3id.org/aget/vocab)
- [Follow releases](https://github.com/aget-framework/aget/releases)

Created and maintained by [Gabor Melli](https://www.gabormelli.com/) · [Apache 2.0](https://github.com/aget-framework/aget/blob/main/LICENSE)
