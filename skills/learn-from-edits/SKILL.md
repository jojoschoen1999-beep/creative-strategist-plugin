---
name: learn-from-edits
description: Make a brand's voice skill sharper every time it's used. Compares a draft the plugin wrote with the version the user actually published or approved, works out what they changed and why, and turns repeated patterns into new rules (with examples) in the brand's voice skill. Use when the user pastes "the version I posted", "here's what I changed", "final version", shares an edited draft, says "learn from this" or "remember how I fixed this", or rewrites a line the plugin proposed.
---

# Learn from edits

What the user changes in a draft is the most honest feedback the voice will ever get. This skill catches it and turns it into rules, so the next draft needs fewer changes.

Talk to the user in the strategist's voice (`../brand-workspace/references/personality.md`).

## 1. Get both versions

- **Before:** the draft. Usually it's earlier in this conversation; otherwise ask the user to paste it.
- **After:** what they published, sent or approved. Ask for it as text, exactly as it went out.
- **Which brand and channel.** Load the brand workspace (`brand-workspace`) and its voice skill.

If they only rejected lines (no rewrite), that's still a lesson: go to step 4 with the rejected lines.

## 2. Compare

Go sentence by sentence. For each change, note what kind of change it is:

| Kind | Example |
|---|---|
| **Cut** | A whole sentence or phrase removed |
| **Shorter** | Same idea, fewer words |
| **Word swap** | "customers" → "people", "utilize" → "use" |
| **More specific** | "a lot of orders" → "312 orders" |
| **Tone** | Softer, ruder, drier, warmer |
| **Structure** | Moved the punchline to the top, merged paragraphs |
| **Formatting** | Emoji, line breaks, capitals, punctuation |
| **Fact** | A correction: this goes to `proof.md`, not the voice |

Ignore changes that are about the occasion, not the voice (a date, a name, a link).

## 3. Find the pattern

For each change, ask: is this a one-off, or a rule?

- **It's a rule** when the same kind of change happens twice or more in this edit, or matches an earlier entry in `voice/edits.md`, or the user says so ("we never say X").
- **It's a one-off** otherwise. Log it, don't make it a rule yet.

Write every rule as an instruction with a before/after taken from the real edit:

> **Cut the explaining line after a joke.** The joke is the ending.
> Before: "nobody finished the book club book. honestly, who has the time these days?"
> After: "nobody finished the book club book."

## 4. Show the user, then save

Show a short list, in this shape:

> Here's what I think you changed and why:
> 1. **New rule:** cut the explaining line after a joke (3 times in this post).
> 2. **New rule:** "customers" → "people", always.
> 3. **Noted, not a rule yet:** moved the question to the top. If you do it again, I'll make it a rule.
> 4. **Fact for proof.md:** it's 312 orders, not 300.
>
> Save these?

Only save what they agree to. Then:

- **Rules** go into the brand's voice skill (`brands/<slug>/voice/SKILL.md`) in the section they belong to (register, words, a channel, what's not). If the rule contradicts an existing one, replace the old one and say so. Add the before/after as an example.
- **One-offs** go into `brands/<slug>/voice/edits.md` (create it if missing): date, channel, before, after, kind of change.
- **Rejected lines** go into `voice/samples/off/` with the date and reason.
- **The final version** goes into `voice/samples/` as a new sample (it's now real, approved brand writing), with "edited from a draft" in its header.
- **Facts** go into `proof.md` with their source.
- Add one line to `learnings.md`: "2026-12-10: learned 2 rules from the Instagram edit (cut explainers; people not customers)."

If the voice skill is also installed as a standalone skill (in `~/.claude/skills/<slug>-voice/`), ask whether to update that copy too.

## 5. Keep score

At the top of `voice/edits.md`, keep a small tally: drafts compared, average share of words the user changed. If the share goes down over time, say so now and then: it's the proof the voice is learning. If it doesn't go down after 5 edits, suggest rebuilding the voice with `voice-builder`.

## Rules

- Don't over-learn. One edit is not a rule unless the user says it is.
- Never invent a reason for a change. If it's unclear why they changed something, ask, or log it without a reason.
- The user's version is always right for their brand, even if it breaks a rule in the anti-AI list.
