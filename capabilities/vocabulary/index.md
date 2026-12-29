# Vocabulary in AGET: finding the agreed term and catching a link to one that does not exist

By AGET Framework · December 29, 2026

You can give a script a text and see which of its words already have an agreed meaning. You can read that meaning, link the word to it, and run a check that reports a link to a term that does not exist. AGET is a public set of templates and scripts for work with AI coding agents. Two of its scripts do this for one list of 36 terms, most of them about vocabularies and about describing things. Your own terms are not in that list, and these two scripts do not read them. The last block of the example shows how to keep a term of your own in a project, where AGET's search finds it. The example uses no AI model, so it does not show that an agent picks the right term or keeps to it.

## What you can do

Two people, or two AI agents, can use different words for the same thing, or one word for different things. A list of agreed terms helps. Each entry has one preferred name and a definition, and often other names that people use for the same thing. With it you can:

- **Look up a text.** A script lists the names in your text that belong to a listed term, with the line number.
- **Read the meaning.** The list is an ordinary text file.
- **Link a word to its term.** Write the term's identifier beside the word, for example `aget:concept/HealthyFriction`. It is plain text, not something to click: the next reader searches the list for it.
- **Check the links.** A second script reports an identifier that is not in the list, for example one with a letter missing.
- **Keep your own terms.** Write them in a small file in your project. AGET's search finds that file by a term's name or other name. The two scripts above do not read it.

## How it works

AGET has more than one list, and the two scripts read only the first of these:

| List | Terms | What a link looks like |
|---|---|---|
| [Core term file](https://github.com/aget-framework/aget/blob/v3.40.2/ontology/ONTOLOGY_personal_ai_systems_v1.0.yaml), used in the example | 36 | `aget:concept/HealthyFriction` |
| [Published vocabulary](https://w3id.org/aget/vocab), a web page for anyone | 28 on December 26, 2026 | `https://w3id.org/aget/vocab#Agent_Skill` |
| [Worker term file](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/ontology/ONTOLOGY_worker.yaml), in each project made from the worker [template](https://w3id.org/aget/vocab#Agent_Template_Repository) | 7 | `aget:archetype/worker/Task` |

**The core term file** holds the terms that AGET's core repository itself links to. Its header says that this is a different set from the published vocabulary, with a different kind of identifier.

**Finding a term.** [`ground_artifact.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/ground_artifact.py) compares a text, line by line, with the preferred and other names in the core term file. Capital letters do not matter. It finds whole names only, so it misses a plural, a name broken over two lines, and a name with underscores or hyphens in place of the spaces, such as `Healthy_Friction`. It also skips single words shorter than six letters, such as "User" and "Agent". It lists each term once, by its preferred name if the text has that. It shows at most 15 terms unless you add `--top` with a higher number, and leaves out terms that your text already links to. It does not change your text.

**Checking links.** [`validate_spec_binding.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_spec_binding.py) reads the Markdown files directly in the core copy's `specs/` folder, where AGET keeps its [specifications](https://w3id.org/aget/vocab#Software_Specification). It reports the `aget:concept/` links that have no entry in the core term file. When it reports one, the option `--strict` makes it end with exit code 1, which tells another program that something is wrong; without `--strict`, the exit code is 0 even then. It reads a name only if it begins with a letter from A to Z, and stops at the first sign that is not such a letter, a digit or an underscore. So `aget:concept/2ndCheck` and `aget:concept/HealthyFriction-old` pass without a message. Keep the copy in a folder named `aget`, as in the example, because the script looks for that name.

AGET's own [automated checks](https://github.com/aget-framework/aget/blob/v3.40.2/.github/workflows/ci.yml) run the link check with `--strict`, so a link that it reports makes them fail. The worker template ships neither script.

## Try it

You need a terminal with bash or zsh, Git, Python 3.9 or later and an internet connection; `git --version` and `python3 --version` show what you have. The example takes about 25 MB of disk. We ran it on macOS with Python 3.14.8 and 3.9.6; we did not try Linux. It needs no Python packages, API key or AI model. It uses AGET release v3.40.2 (core commit `9f940004`, worker template commit `1394d886`).

Everything is written in one temporary folder; after the first block, `echo "$work"` prints where it is. Run the four blocks in order in one terminal session, and keep the folder for the steps after the example.

First, download the core repository, write a note of three lines and look it up:

```bash
work=$(mktemp -d)
cd "${work:?}"
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "${work:?}/aget"
cd "${work:?}/aget"

cat > "${work:?}/aget/specs/NOTE.md" <<'EOF'
Ask the vocabulary steward before you add a term.
Healthy friction at this step is fine.
The glossary warden reads it too.
EOF
python3 -B scripts/ground_artifact.py --file specs/NOTE.md > "${work:?}/found.txt"
grep '^  L' "${work:?}/found.txt"
```

Next, read what the first term means. The list's wording is formal; a plain version stands under the output.

```bash
grep -A 5 'prefLabel: Vocabulary Governance Body' \
  ontology/ONTOLOGY_personal_ai_systems_v1.0.yaml
```

Then link the word to its term in two files, once correctly and once with a letter missing, and check both:

```bash
cat > "${work:?}/aget/specs/GOOD.md" <<'EOF'
Ask the vocabulary steward (`aget:concept/VocabularyGovernanceBody`).
EOF
cat > "${work:?}/aget/specs/BAD.md" <<'EOF'
Ask the vocabulary steward (`aget:concept/VocabularyGovernanceBdy`).
EOF

good=0; bad=0
python3 -B scripts/validate_spec_binding.py --strict --spec GOOD.md \
  > "${work:?}/good.txt" || good=$?
python3 -B scripts/validate_spec_binding.py --strict --spec BAD.md \
  > "${work:?}/bad.txt" || bad=$?
tail -n 2 "${work:?}/good.txt"
tail -n 2 "${work:?}/bad.txt"
```

Now a term of your own. A project made from the worker template keeps its terms in the folder `ontology/`. Get a copy of the template, write a term there, and search for it by its other name:

```bash
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git "${work:?}/demo/worker"
cat > "${work:?}/demo/worker/ontology/ONTOLOGY_orders_v1.0.yaml" <<'EOF'
concepts:
  - id: C9001
    uri: aget:concept/MonthEndCutoff
    prefLabel: "Month End Cutoff"
    altLabel:
      - "Invoicing Deadline"
    definition: "The time after which an order counts for the next month."
EOF
python3 -B "${work:?}/demo/worker/scripts/study_topic.py" \
  --topic "invoicing deadline" > "${work:?}/search.txt"
grep -o '^- ontology/[^ ]*' "${work:?}/search.txt"

found=$(grep -c '^  L' "${work:?}/found.txt")
kept=$(grep -c '^- ontology/ONTOLOGY_orders' "${work:?}/search.txt")
if [ "$found $good $bad $kept" = "2 0 1 1" ]; then
  echo "PASS: terms found, wrong link reported, own term kept and found."
else
  echo "FAIL: unexpected results $found $good $bad $kept"
  false
fi
```

### Expected output

Observed on December 26, 2026 with Python 3.14.8 and 3.9.6 on macOS, in bash and in zsh, each time from an empty folder (exit code 0).

```text
  L   1  "Vocabulary Steward"  →  aget:concept/VocabularyGovernanceBody (C656)
  L   2  "Healthy Friction"  →  aget:concept/HealthyFriction (C1066)
    prefLabel: Vocabulary Governance Body
    altLabel:
      - "Vocabulary Steward"
      - "Ontology Owner"
    definition: |
      A Vocabulary_Governance_Body is a named entity, such as an organization, role, or agent, that is accountable for an ontology’s content, lifecycle decisions, and URI persistence.
Binding coverage (R-SPEC-BIND-001): 1/1 specs carry ≥1 inline aget:concept/X (100.0%)
Phantom refs (R-SPEC-BIND-002):     0
Phantom refs (R-SPEC-BIND-002):     1  — UNRESOLVED:
  BAD.md: VocabularyGovernanceBdy
- ontology/ONTOLOGY_orders_v1.0.yaml
PASS: terms found, wrong link reported, own term kept and found.
```

- `L   1` is line 1 of the note. "Vocabulary steward" is another name for the term Vocabulary Governance Body: in short, whoever answers for a term list. An "ontology" is such a list.
- Line 3 is a control. "Glossary warden" is not in the list, so the script suggests nothing for it.
- `1/1` means that the script saw a link in `GOOD.md`. A "phantom ref" is a link to a term that is not in the list. `BAD.md` has one, because its identifier lacks the letter o. To see the right identifier again, type `python3 -B scripts/ground_artifact.py --file specs/BAD.md`.
- The line that begins with `- ontology/` names the file that holds your new term, found by its other name. Open that file to read the definition.

Git may also print a tag warning and a note about a "detached HEAD" while cloning. They are harmless here. The scripts print more than this; the commands save the rest in the temporary folder.

### Look up your own text

In the same terminal, put the path of your own file in place of the one shown. The file must be plain text in UTF-8, such as `.md` or `.txt`, not a Word file. Write the whole path from the first `/`, not with `~`, because the script looks for any other path in the core copy.

```text
cd "${work:?}/aget"
python3 -B scripts/ground_artifact.py --file "/full/path/to/my-text.md"
```

The answer `HONEST NO-MATCH` means that it found nothing by the rules under "How it works". Expect it often, because the list is short. `Already grounded` means only that your text has a link and that the script found no further listed name. It does not mean that the link is right; the link check tells you that.

The link check does not read your own folders, so put a copy of your file into `specs/`. After each correction in your file, copy it again.

```text
cp "/full/path/to/my-text.md" "${work:?}/aget/specs/MY_TEXT.md"
python3 -B scripts/validate_spec_binding.py --strict --spec MY_TEXT.md
```

### Keep your own terms

In your project, save the lines between the two `EOF` marks of the fourth block as a new file in the folder `ontology/` (make it if there is none). Give it a name that ends in `.yaml`, for example `ONTOLOGY_orders_v1.0.yaml`; AGET's search does not open a `.yml` or `.txt` file. Keep the line `concepts:`, the words before the colons and the indentation, and change the rest to yours:

- `prefLabel` is the preferred name, `altLabel` lists other names, and `definition` says what the term means. The [vocabulary specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_VOCABULARY_SPEC.md) requires a preferred name and a definition for every term (CAP-VOC-001).
- `uri` is the identifier to write beside the word in your texts: keep `aget:concept/` and add a name of letters from A to Z, digits or underscores that begins with a letter.
- `id` is a short code for the entry, such as `C9001`.

**Find them in your project.** Search from its top folder, with a name of your term:

```text
python3 scripts/study_topic.py --topic "invoicing deadline"
```

The report lists your file under "Related Knowledge/Ontology" if it is among the five best matches there. A project made from the worker template has this search; the template's [quick start](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/README.md#quick-start) shows how to make one. The [memory guide](https://www.aget.dev/capabilities/memory/) says more about the search and shows how to copy it into a project that you already have. Add and commit your file with Git, or it stays outside the project's history.

When you have finished with the temporary folder, type `cd ~` and delete it. Everything the example made goes with it, the new term too.

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| Two terms found, one by another name | One note of three lines and the 36 terms of the core term file |
| No suggestion for "glossary warden" | One name that is not in the list |
| Correct link seen and accepted, misspelled link reported | Two notes of one line in the core `specs/` folder, checked with `--strict` |
| Own term found in a project by its other name | One entry in a fresh copy of the worker template. We also ran the search without the other name in the entry: it found nothing |

**Not shown**

- That an agent uses the agreed terms. The example uses no AI model. You can ask for it in your project's instructions file, `AGENTS.md`, for example "Use the preferred names in `ontology/`"; we did not test what that changes.
- That a suggestion is right. The script compares names, not the meaning of your sentence.
- That no suggestion means no such term. The script knows only its copy of the core term file, and it misses the cases listed under "How it works".
- That other kinds of link are checked. A wrong `https://w3id.org/aget/vocab#` address or a wrong `aget:archetype/` link passes the check without a message. A wrong address of the vocabulary still opens its page, so look for the term there.
- That your own entries are right. No script in the example checks an entry.
- That the two scripts know your own terms. They do not read your file, and the link check reports a link to your own term as missing.
- That these files are free of faults. `ground_artifact.py --self-test` stops with an error, because it expects more than 100 terms and the public file has 36. The worker template's [`ontology/README.md`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/ontology/README.md) says that the folder is empty and calls the agent an advisor. Neither changes the results above.

## Sources and further reading

- [Published AGET vocabulary](https://w3id.org/aget/vocab): the public terms, each with its own address. It can change between releases. It is written in [SKOS](https://www.w3.org/TR/skos-reference/), a W3C standard for lists of this kind. One of its terms, [ontology CI gate](https://w3id.org/aget/vocab#Ontology_CI_Gate), is about running such checks on every change.
- [AGET Vocabulary Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_VOCABULARY_SPEC.md): the rules for entries, and many terms of its own.
- [AGET Friction Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md): a released text that uses such links.
- [AGET core at v3.40.2](https://github.com/aget-framework/aget/tree/v3.40.2), commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`, and [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).

## Feedback and corrections

If you find an error or cannot reproduce the result, [open an issue](https://github.com/aget-framework/aget/issues) with the page URL, tag, Python version, the step that differed and the observed result.

## Additional acknowledgements

Drafted with Claude Code for AGET Framework. AGET Framework owns this guide and its corrections; the example uses publicly released Apache-2.0 source. Before publication, the AI agent that prepared this guide ran the example in bash and zsh, with a local copy of the public release in place of the download. Separate AI reviewers checked the text for accuracy and readability.
