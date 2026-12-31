# Keeping your business decisions with AGET, without writing code

By AGET Framework · checked against AGET version 3.41.1

You use an AI assistant in your business, and it may already remember things about you. But ask it in September why you lowered a price in March, and what you expected, and the answer depends on what was written down at the time.

With AGET, you have the assistant write the decision, its reason and the result you expect into a text file in a folder on your own computer. You can open the file without any assistant, correct it, and keep it if you change assistants. AGET is that folder, written instructions that tell the assistant where to look and when to ask you, and some programs. It is free and open source.

We have not shown that AGET makes the advice better. It does not check that a note is true or up to date, and it cannot stop your assistant from acting. An assistant uses a note only when it opens it.

**What you need:** a Mac, an AI assistant that can open a folder on it and run programs there, such as Claude Code or Codex, with its own account, the free programs Git and Python, and somebody technical for the first setup. A chat in a web page alone is not enough. We have not tried these steps on Linux or Windows.

## What you can do

- **Keep a decision with its reason.** Say it in a sentence and have the assistant write it down.
- **Find it months later** by a word from it, such as "spring check", if it was saved in the folder `knowledge`.
- **Pick up unfinished work.** Make this your last request before you stop: "wind down." Next time say: "wake up, and show me the Pending Work of the last note." If you stop twice in one day, say the second time: "wind down, add to today's note, and keep what is already under Pending Work." The guide [Resuming work](https://www.aget.dev/capabilities/resume-work/) shows what can go wrong.
- **Say where it should ask you first**, for example before it writes to a customer. This is an instruction, not a lock.
- **Keep your notes when you change assistants.** AGET's commands, such as "wake up", are set up for Claude Code. We tried this page's sentences with Codex only, not with Claude Code. The notes are plain text that another assistant can read.

## What such a note looks like

A made-up bicycle workshop:

```
# Price of the spring check

Decided on March 2: 49 instead of 59
until the end of April.
Reason: in March and April last year
half the slots stayed empty.
We expect: at least 30 checks more
than last year.

Result, written on May 4: 34 more.
Kept for next spring.
```

The last line is the important one. AGET does not remind you to add it, so put the date in your calendar when you decide.

## Questions an owner asks

| Question | Answer today |
|---|---|
| My assistant already has a memory. Why this? | If its memory serves you, you may not need AGET. With AGET the full wording is in files in your own folder, which you can open, correct, move or delete. |
| Will I get better results? | Not shown. We have published no measurement of time saved or of better decisions, no example of a business that uses AGET, and nothing that shows it beats a document you keep yourself. |
| What if two notes disagree, or one is out of date? | AGET does not notice. You decide which one is right, and correct or delete the other. |
| Does it learn whether a decision was right? | No. You write the result beside the decision and read it before the next one. |
| Can it act without my yes? | Yes. AGET's instructions tell it to ask before large changes and deletions, and to do small next steps without asking. Nothing enforces either. Several of AGET's own commands, such as wake up, wind down and filing an issue, also let Claude Code run programs or change files without asking while they are in use. Have your assistant ask before it changes a file or runs a program (Claude Code may start in a mode that does not), and look yourself before anything goes to a customer, is paid or is deleted. |
| Does it connect to my calendar, bookings or accounts? | No. AGET adds no such connection. |
| What does it cost, in money and upkeep? | AGET is free. You pay for your assistant and for the person who sets it up. New versions came about once a week in 2026. You need not take each one, but only the newest gets security fixes, and taking one is work for a technical person. Ask that person to watch for new releases, and to make the changes of step 2 below again after an update. |
| Who sees my notes? | They are on your computer; include the folder in your backup. An online assistant can send what it reads to its provider. Ask who receives it and how long they keep it before sharing any notes. If the assistant offers to file something as an "issue", say no: an issue on AGET’s public page is visible to everyone. Keep passwords and personal data about customers or staff out of the notes. |
| Can my staff use it too? | This page is about one person on one computer. It does not cover a folder that several people share. |

## When a plain document is enough

For one question, a short list or a single decision, use a document. AGET is worth a try when you come back to the same subject for months and want the assistant to look up the reasons itself.

## Try it on one subject

1. Choose one decision that you make again and again, such as a price or an order quantity.
2. Send this to somebody technical. We suggest the folder for an analyst: the advisor and consultant folders tell their assistant not to change files. "Please set up the starter folder from https://github.com/aget-framework/template-analyst-aget on my Mac, with an assistant that can open it. Keep the folder on my computer, separate from other records. A search can reach nearby folders. Disconnect the starter folder from its GitHub destination and prevent the assistant from posting or sending changes to GitHub. Set it to ask before changing files or running programs. In Claude Code start with Manual mode. Check for exceptions, including permissions already granted and the `allowed-tools` lists in `.claude/skills`. Remove automatic permissions in this copy. With made-up data, show me how to refuse a change, a command and a public post, and how to start and finish. If the assistant can still act without my permission, stop."
3. The file `AGENTS.md` holds the instructions your assistant reads when it starts. Tell the assistant what your business does, without passwords or personal data, and then say: "Write into the file AGENTS.md, in a few sentences, what my business does and this rule: keep every decision as its own file in the folder knowledge, with the reason and what we expect."
4. Add the result to each decision when you know it.
5. After three months, compare with how you worked before. If it did not help, stop. The text files stay yours.

We have checked the files and some of their programs on a Mac. AGET Framework ran scripted trials with Codex, an AI assistant made by OpenAI, on the v3.41.1 analyst template. The trials used eight made-up businesses. No business owners took part. In all eight it wrote the business and the rule into `AGENTS.md`, kept the decision as a file with its reason and the expected result, put the open step under "Pending Work" at "wind down", showed it in a new session, found the decision again by a word and wrote the result beside it. In a separate test with two stops on the same day and the request above for the second stop, it kept both open steps and named both in the next session, again in all eight. We did not try the request in step 2 or the sentence about where it should ask you first, and we did not try Claude Code. Eight made-up cases do not show how it will go with yours: open the files and look.

If you try it, [tell us](https://github.com/aget-framework/aget/issues) what happened, also if it did not help. You need a GitHub account, and the page is public and keeps what you write: use your own words, and leave out names, customers, prices and other figures. If you suspect a security problem, lost or overwritten work or unwanted sharing, or you are unsure, [report it privately](https://github.com/aget-framework/aget/security/advisories/new) with a made-up example only. This needs a GitHub account. Without one, keep the details private.
