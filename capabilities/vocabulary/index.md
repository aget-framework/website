# Vocabulary in AGET: finding the agreed term and catching a link to one that does not exist

By AGET Framework · First pub. 2026-Dec-29 · Updated 2027-Jan-01

A report says it found a reference in every file it checked. One of those references points to a term that doesn’t exist. Both statements can be true.

AGET can suggest a name for an idea and check whether a recognized identifier appears in its core vocabulary. In this exercise, a missing letter breaks a link. You’ll see why the coverage number stays at 1/1 and where the checker reports the error. You still need to read the definition to decide whether the term fits.

**Which vocabulary?** The AGET v3.40.2 core scripts use a list of 36 terms. They can overlook malformed identifiers. A separate text search in a fresh worker copy finds a local term without adding it to the core list.

**Changing AI tools?** Start with a public example. Check which files and connections the tool may use, what requires approval and which list it can read. Keep sensitive text in its approved location. Ask which entry supports the answer. A project term can exist locally while the core checker reports an unknown identifier. Compare the actual definition before adopting the suggestion.

## What you can do

Suppose two teammates use different names for the same responsibility. Does “vocabulary steward” already have a definition? An entry gives you a preferred name, its definition and often other names for the same idea. You can:

- **Look up a text.** A script suggests matching names and shows the line where it found each one.
- **Read the meaning.** The list is an ordinary text file.
- **Link a word to its term.** Write the term's identifier beside the word, for example `aget:concept/HealthyFriction`. It is plain text, not something to click: the next reader searches the list for it.
- **Check the links.** A second script reports a recognized identifier missing from the core list.

- **Recognize a local term.** In the example the worker’s text search finds a file by an alternative name. Neither core script loads this local list.

## How it works

AGET has more than one list, and the two scripts read only the first of these:

| List | Terms | What a link looks like |
|---|---|---|
| [Core term file](https://github.com/aget-framework/aget/blob/v3.40.2/ontology/ONTOLOGY_personal_ai_systems_v1.0.yaml), used in the example | 36 | `aget:concept/HealthyFriction` |
| [Published vocabulary](https://w3id.org/aget/vocab), a published list in Turtle format | 28 on December 30, 2026 | `https://w3id.org/aget/vocab#Agent_Skill` |
| [Worker term file](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/ontology/ONTOLOGY_worker.yaml), in each project made from the worker [template](https://w3id.org/aget/vocab#Agent_Template_Repository) | 7 | `aget:archetype/worker/Task` |

**The core term file** holds the terms that AGET's core repository itself links to. Its header says that this is a different set from the published vocabulary, with a different kind of identifier.

**Finding a term.** [`ground_artifact.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/ground_artifact.py) compares a text, line by line, with the preferred and other names in the core term file. Capital letters do not matter. It finds whole names only, so it misses a plural, a name broken over two lines, and a name with underscores or hyphens in place of the spaces, such as `Healthy_Friction`. It also skips single words shorter than six letters, such as "User" and "Agent". It lists each term once, by its preferred name if the text has that. It shows at most 15 terms unless you add `--top` with a higher number, and leaves out terms that your text already links to. It does not change your text.

**Checking links.** [`validate_spec_binding.py`](https://github.com/aget-framework/aget/blob/v3.40.2/scripts/validate_spec_binding.py) reads the Markdown files directly in the core copy's `specs/` folder, where AGET keeps its [specifications](https://w3id.org/aget/vocab#Software_Specification). It reports the `aget:concept/` links that have no entry in the core term file. When it reports one, the option `--strict` makes it end with exit code 1, which tells another program that something is wrong; without `--strict`, the exit code is 0 even then. The name must start with an ASCII letter, followed by at least one ASCII letter, digit or underscore. Parsing stops at the first other character. A one-letter name is ignored. It skips `aget:concept/2ndCheck` and reads only the valid prefix of `aget:concept/HealthyFriction-old`. Neither triggers a warning. Keep the copy in a folder named `aget`, as in the example, because the script looks for that name.

AGET's own [automated checks](https://github.com/aget-framework/aget/blob/v3.40.2/.github/workflows/ci.yml) run the link check with `--strict`, so a link that it reports makes them fail. The worker template ships neither script.

## Try it

**Checked with public downloads.** Compare the two suggested concepts with the identifier the strict check rejects. [See the internal check](#internal-check). For zsh, set the private temporary-file prefix as shown below. The results cover the local checkout. The shared framework pattern and specification collections were unavailable to the search.

Use macOS, Git, bash or zsh, and Python 3.14.8 or 3.9.6, as in the earlier trials. The downloads require internet access. Check with `git --version` and `python3 --version`. This exercise uses AGET v3.40.2 (core `9f940004`, worker `1394d886`) without extra Python packages, API keys or AI models.

Use a fresh, disposable macOS environment with no private files, saved credentials, custom Git hooks or project settings. The example contacts GitHub and runs downloaded code. The worker search can read nearby folders. Use only the sample data. If you cannot isolate the exercise or verify the source, stop here.

Save the whole block as `example.sh` in the empty workspace. Run it with `bash example.sh` or use the zsh instructions below.

**If you use zsh**, first verify that `TMPDIR` is an absolute path to a writable, private temporary directory inside this disposable environment. If it is unset, shared or uncertain, stop. The shell can otherwise try to write outside the environment even when `TMPDIR` is set. Give zsh a private file prefix when you start it with `TMPPREFIX="${TMPDIR%/}/zsh" zsh example.sh`.

The script prints a fresh temporary path for the downloads, sample files and reports. On any unexpected error or missing confirmation, stop and abandon the environment. A failed attempt can leave an empty file. Discard the environment after inspection, including the script and temporary files. Start fresh to repeat.

Look for two suggestions in a three-line note. Compare the good and bad spellings in the two files, then look for a separate local term. Only the strict check of BAD.md should return 1. The core checkout must be named `aget` for the checker to read this copy of the files.

Allow extra disk space for downloads and temporary files. The December 30 Bash run with Python 3.14.8 used about 22.4 MB in its exercise directory at completion. Peak usage can be higher.

```bash
(
set -eu
unset AGET_STUDY_ROOT AGET_CANONICAL_ROOT
work=$(mktemp -d)
test -d "${work:?}"
printf 'Temporary folder: %s\n' "$work"
git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/aget.git "$work/aget"
test "$(git -C "$work/aget" rev-parse HEAD)" = 9f9400043656bdb69db707cba0bd1afbf0fb366a
cd "$work/aget"
cat > "${work:?}/aget/specs/NOTE.md" <<'EOF'
Ask the vocabulary steward before you add a term.
Healthy friction at this step is fine.
The glossary warden reads it too.
EOF
python3 -B scripts/ground_artifact.py --file specs/NOTE.md > "${work:?}/found.txt"
grep '^  L' "${work:?}/found.txt"
grep -Fq 'aget:concept/VocabularyGovernanceBody (C656)' "$work/found.txt"
grep -Fq 'aget:concept/HealthyFriction (C1066)' "$work/found.txt"
grep -A 5 'prefLabel: Vocabulary Governance Body' \
  ontology/ONTOLOGY_personal_ai_systems_v1.0.yaml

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
test "$good" = 0
test "$bad" = 1
grep -Fq '1/1 specs carry' "$work/good.txt"
grep -Fq 'BAD.md: VocabularyGovernanceBdy' "$work/bad.txt"

git clone --quiet --depth 1 --branch v3.40.2 \
  https://github.com/aget-framework/template-worker-aget.git "$work/demo/worker"
test "$(git -C "$work/demo/worker" rev-parse HEAD)" = 1394d88672d714a200d458c70957bc4407efaa7a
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
  grep -Fq -- '- ontology/ONTOLOGY_orders_v1.0.yaml (' "$work/search.txt"
else
  exit 1
fi
echo 'Verified the two core suggestions, the misspelling and the local file.'
)
```

### What the earlier example printed

On December 26, 2026 the author reported exit 0 on macOS with Python 3.14.8 and 3.9.6, in bash and zsh. The original PASS line combined counts and exit codes. The revised script adds the temporary path and checks for specific identifiers before a different final confirmation.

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
- `1/1` means that the script saw a link in the one file it checked. The visible `1/1` is for `GOOD.md`. Open `bad.txt` in the printed temporary folder to see the second `1/1`. Even the misspelled link counts toward coverage. Only the last two lines of each report appear above. Read the unresolved names and compare the full identifier with the definition. A "phantom ref" is a link to a term that is not in the list. `BAD.md` has one, because its identifier lacks the letter o.
- The line that begins with `- ontology/` names the file that holds your new term, found by its other name. Open that file to read the definition.

Git may also print a tag warning and a note about a "detached HEAD" while cloning. They are harmless here. The commands save the full reports in the temporary folder.

### Look up your own text

Start by comparing your sentence with the definition in the core term file. Read the entire identifier, including its last character. If the text is sensitive, keep it in its approved location. The lookup script can print paths and surrounding text. This exercise is for sample files only.

`HONEST NO-MATCH` means the lookup recognized neither an inline identifier nor a qualifying label. `Already grounded` means it recognized an identifier and has no additional suggestion. That second result returns 1 even if the identifier is valid. The **strict link checker** uses 1 for a different result, an unresolved name. Check which tool ran. If coverage is zero, the checker has seen no reference. Even positive coverage says only that it saw at least one reference.

### Keep your own terms

The worker’s sample uses `prefLabel`, `altLabel` and `definition` to store a preferred name, another name and an explanation. The [vocabulary specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_VOCABULARY_SPEC.md) requires a preferred name and definition for each term (CAP-VOC-001). The example illustrates a file search, without validating that schema. The code `C9001` and the sample URI are fictional. Ask your project’s vocabulary maintainer which identifiers it owns before proposing a real term.

The [worker quick start](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/README.md#quick-start) describes the template. The [memory guide](../memory/index.md) explains why a file may be outside the five displayed matches. Here, the search can return Markdown and `.yaml` files in `ontology/`. A `.yml` file can influence word frequency without appearing in those results.

## What this shows and what it does not show

| Result | What it covers |
|---|---|
| Two terms found, one by another name | One note of three lines and the 36 terms of the core term file |
| No suggestion for "glossary warden" | One name that is not in the list |
| Correct link seen and accepted, misspelled link reported | Two notes of one line in the core `specs/` folder, checked with `--strict` |
| Own term found in a project by its other name | One entry in a fresh copy of the worker template. The original authors report no match after removing the alternate name |

**Not shown**

- That an agent uses the agreed terms. A new tool may have the same files. Check whether it discovers the instructions, has permission to read the right list and uses the intended definition. No skill, connection or approval behavior was tested.
- That a suggestion is right. The script compares names, not the meaning of your sentence.
- That no suggestion means no such term. The script knows only its copy of the core term file, and it misses the cases listed under "How it works".
- That other kinds of link are checked. A wrong `https://w3id.org/aget/vocab#` address or a wrong `aget:archetype/` link passes the check without a message. A wrong fragment can still open the vocabulary page, so look for the term there.
- That your own entries are right. No script in the example checks an entry.
- That the two scripts know your own terms. They do not read your file, and the link check reports a recognized local identifier as missing if it is absent from core.
- That these files are free of faults. `ground_artifact.py --self-test` fails with Python assertions enabled because it expects more than 100 terms and the public file has 36. The worker template's [`ontology/README.md`](https://github.com/aget-framework/template-worker-aget/blob/v3.40.2/ontology/README.md) says that the folder is empty and calls the agent an advisor. Neither changes the results above.

## Internal check

AGET Framework arranged this internal check. On December 30, 2026, an AI operator ran this example with fresh public downloads. The environment was macOS 27.3, Bash 3.2.57 and Python 3.14.8. A separate AI reviewer checked the files the exercise produced. Both agents used the same computer. Bash also completed with Python 3.9.6. In an earlier trial without the private prefix, zsh 5.9 stopped on both Python versions while creating a temporary file for multi-line input. Each attempt left an empty sample file in the disposable copy. The retries succeeded after the operator set the prefix. In a separate test of the revised directions, a separate operator started the printed zsh command from Bash with no inherited `TMPPREFIX`. It completed on the first attempt with both Python versions.

The tool suggested two core concepts, C656 and C1066. The valid example passed. The strict check reported the misspelled identifier and returned 1. The search then found the added local vocabulary file once. Recognizing a name does not establish that it expresses the intended meaning.

## Sources and further reading

**Are these two names for the same idea?**

The [W3C guide to lexical labels](https://www.w3.org/TR/skos-reference/#labels) distinguishes preferred and alternative names. Check the concept’s identifier as well as its label. A counted mention can still point to the wrong place.

**AGET sources for this example**

- [Published AGET vocabulary](https://w3id.org/aget/vocab): the public terms, each with its own address. It can change between releases. It uses the W3C standard SKOS. One of its terms, [ontology CI gate](https://w3id.org/aget/vocab#Ontology_CI_Gate), is about running such checks on every change.
- [AGET Vocabulary Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_VOCABULARY_SPEC.md): the rules for entries, and many terms of its own.
- [AGET Friction Specification](https://github.com/aget-framework/aget/blob/v3.40.2/specs/AGET_FRICTION_SPEC.md): a released text that uses such links.
- [AGET core at v3.40.2](https://github.com/aget-framework/aget/tree/v3.40.2), commit `9f9400043656bdb69db707cba0bd1afbf0fb366a`, and [worker template at v3.40.2](https://github.com/aget-framework/template-worker-aget/tree/v3.40.2), commit `1394d88672d714a200d458c70957bc4407efaa7a`.
- [AGET v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).

## Feedback and corrections

For a new security problem or a risk of losing, overwriting or disclosing data, [report privately](https://github.com/aget-framework/aget/security/advisories/new). Use this route if unsure. It requires a GitHub account. Use test values only. Without an account, keep the details private.

For a reproducible error, [open an issue](https://github.com/aget-framework/aget/issues) only if you are authorized to publish it. Include the page URL, release, Python version, failing step and a short result from the synthetic example. Omit local paths, private text, credentials and raw logs. If in doubt, keep the report private.

## Additional acknowledgements

This guide was developed and independently reviewed by Agets (AGET agents). A separate Aget checked this revision against the cited sources and the recorded results. AGET Framework is responsible for this guide and its corrections.

The example uses publicly released Apache-2.0 source. Before the original publication, the AI agent that prepared this guide ran the earlier example in bash and zsh, with a local copy of the public release in place of the download. Separate AI reviewers checked the text for accuracy and readability.

## Selected changes

- **2027-Jan-01** · Renamed “Independent verification” to “Internal check”, which is what the section describes.
- **2026-Dec-30** · Added checks for the two suggested identifiers, the exact misspelling and the local filename. Clarified which malformed references can pass unnoticed.
