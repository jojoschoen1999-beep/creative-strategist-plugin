---
name: voice-check
description: Check a draft against a brand's voice skill, strategy and proof points, and flag anything that sounds off-brand, generic or AI-written. Gives a score per dimension, marks the exact lines that miss, and suggests on-voice rewrites. Use when the user asks "does this sound like us?", "check this post", "is this on brand?", "review my copy", "make this sound less like AI", or after writing any copy with a brand voice skill, before showing it.
---

# Voice check

## Load

1. The brand's voice skill: `brands/<slug>/voice/SKILL.md` and its `references/` (see `brand-workspace` to find the brand). If there's no voice skill, check against `strategy.md` and the samples in `voice/samples/`, and say the check is rough until `voice-builder` has run.
2. `strategy.md` (pillars, we are / we are not) and `proof.md` (to check claims).
3. The brand's `voice/references/anti-ai.md` if it exists, otherwise `references/anti-ai.md` in this skill.
4. For the **Human** and **Fresh** scores, run the `de-slop` scanner (`../de-slop/scripts/scan.py`) with `--against brands/<slug>/voice/samples` and the brand's `voice/allow.txt`, and use its findings.

## Check

Score each dimension from 1 to 5 and quote the lines that cost points:

| Dimension | Question |
|---|---|
| **Voice** | Does it follow the patterns in the voice skill? Would a regular reader recognise the brand with the logo covered? |
| **Channel fit** | Right length, structure, formatting and emoji use for this channel? |
| **Strategy** | Does it serve a content pillar and the proposition? Does it break a "we are not"? |
| **Specificity** | Concrete names, numbers, details, or generic categories? |
| **Proof** | Is every claim in `proof.md`? Anything marked UNVERIFIED or not there at all? |
| **Human** | Does it pass the anti-AI checklist? Is a batch varied, or all the same formula? |
| **Fresh** | Is it a repeat (or near-repeat) of a recent post, an existing line, or anything in `voice/samples/off/`? Check the samples and recent content plans. |

A 5 means "publish as is". Be strict: most first drafts are 3s. Be strictest with copy written earlier in this same conversation: it's easy to grade your own work kindly. If you wrote it, say so in the verdict.

## Report

Keep the report short and usable:

1. **Verdict** in one line: publish / small fixes / rewrite.
2. **Scores** table.
3. **Line notes:** quote each problem line, say what's wrong in a few words, give a rewrite. Most important first, max 8.
4. **Claims to confirm:** any fact not in `proof.md`.
5. **Full revised version**, if the user wants it or the verdict is "rewrite". Change only what needs changing: if a line works, leave it.

## Rules

- Judge against the brand's voice, not your own taste. If the brand breaks a "rule" on purpose (fragments, lowercase, slang), that's the voice.
- When a line trips the anti-AI check, rewrite the sentence shape, don't just swap a word.
- If the user rejects a note ("no, we'd say that"), accept it and suggest adding the exception to the voice skill, so the next check knows.
