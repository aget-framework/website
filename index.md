# AGET — Persistent knowledge. Governed collaboration.

Canonical address: https://www.aget.dev/ . This file is a markdown rendition of the home page text; the HTML page is the canonical version.

> AGET is a repository-based framework for AI agents with persistent knowledge, shared memory, fleet coordination, and human supervision.

Created and maintained by [Gabor Melli](https://www.gabormelli.com/).

## Agents that remember. Work you can govern.

Knowledge that carries forward.

AGET brings persistent knowledge, shared memory, and human supervision to repository-based AI agents. Keep context across sessions, coordinate a fleet, and build on the coding assistants you already use.

- [Try a first session](https://www.aget.dev/#start)
- [Explore the framework](https://github.com/aget-framework/aget)

## From one session to the next

1. Wake up: Recover identity, knowledge, and the work in progress.
2. Work with context: Plan, act, and verify, with people in the loop.
3. Carry it forward: Record lessons and hand off what comes next.

## Start with one local trial.

Your first session. See how AGET carries context before setting up a fleet. You’ll need Git, Python 3 with pip and venv, and a working coding assistant that can open a local repository. A repository is a project folder whose history Git keeps; cloning AGET’s public templates needs no GitHub account.

### 1. Make a local copy

In a macOS or Linux terminal, run the commands below. Use a new folder and keep the default folder name for this trial. We ran the step 2 tests on macOS with v3.41.1 and pytest already installed. The template is set to run its tests on Linux on GitHub. We have not tried Windows.

```
git clone https://github.com/aget-framework/template-supervisor-aget.git
cd template-supervisor-aget
```

### 2. Check the template

From that folder, create an isolated Python environment, install the declared test dependency, and run the checks. If nothing runs, step 1 did not finish: repeat it first.

```
test "${PWD##*/}" = template-supervisor-aget &&
python3 -m venv .venv &&
. .venv/bin/activate &&
python -m pip install -r requirements.txt &&
python -m pytest tests/ -q
```

Ready to continue: the test summary shows no failures. Some checks may be skipped. If a check fails or a tool is missing, pause and ask your coding assistant to explain the error before continuing.

### 3. Open your first session

Use an isolated copy with no private files or credentials. A request to leave files unchanged cannot prevent writes. Check your assistant’s permissions before opening the folder. Then send this message.

```
Read AGENTS.md, then wake up.
Explain what this template remembers between sessions.
Do not change files.
```

What to look for: the wake-up report names template-supervisor-aget and shows its version. This trial keeps the template’s identity; it is not yet your personalized supervisor.

Your assistant’s installation and account access are separate. [Read the template setup guide](https://github.com/aget-framework/template-supervisor-aget#quick-start)

Explore AGET

## Start small. Build on what lasts.

- [Start with a supervisor](https://github.com/aget-framework/template-supervisor-aget#quick-start): Set up your first Aget and a foundation for your fleet.
- [Explore the vocabulary](https://w3id.org/aget/vocab): Shared concepts for describing agents and their work.
- [Follow the releases](https://github.com/aget-framework/aget/releases): See what changed and how the framework evolves.
- [Articles & Posts](https://www.aget.dev/articles/): Writing and perspectives on AGET and related practices.
- [Capabilities](https://www.aget.dev/capabilities/): Practical guides with architecture, reproducible examples, and what each example shows.
- [Add AGET to your project](https://www.aget.dev/capabilities/existing-project/): Keep your own instructions, and take it out again.
- [Without writing code](https://www.aget.dev/for-business-owners/): For business owners: keeping decisions with AGET, and what it does not do.

[Open source · Apache 2.0](https://github.com/aget-framework/aget/blob/main/LICENSE)
