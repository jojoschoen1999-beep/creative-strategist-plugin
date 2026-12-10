---
name: voice-builder
description: Build a custom brand voice skill from real writing samples, so any future post, caption, email or slide sounds like the brand. Analyses 10 to 30 samples, writes a full voice skill (persona, core move, patterns with real quotes, per-channel rules, editing rules, what's not the brand, examples, anti-AI check) into the brand workspace, and can install it as a standalone skill. Use when the user asks to "build a brand voice", "make a voice skill", "capture our tone of voice", "write like us", "write like me", or to update a voice after new samples.
---

# Voice builder

A voice skill only works if it's built from **evidence**: real sentences the brand wrote, quoted, with the patterns named. Adjectives like "friendly, bold, authentic" do nothing. "Opens with a confession in the first line, e.g. '…'" does.

## 1. Gather samples

- Load the brand workspace (`brand-workspace` skill). Samples live in `brands/<slug>/voice/samples/`.
- You need **at least 10**, ideally 20 to 30, across the channels the brand uses. If you have fewer, say how many more and from which channels, then stop or continue with a clear warning that the voice will be thin.
- Samples must be the brand's real writing. Don't use AI-written copy as a sample unless the user says it's approved and representative.
- "Off" samples (`voice/samples/off/`) are pieces the user thinks missed. They're gold for the "what's not us" section.
- If one person writes as themselves (a founder voice), that's a different voice from the brand account. Build two skills if both exist.
- **Check who wrote what.** If many samples were AI-drafted and approved, they will be neater and more formulaic than the human ones, and they'll outnumber them. Treat human-written lines as the voice and approved AI lines as "allowed". Never let the approved-AI layer set the core move.

## 1b. Ask what gets cut

Samples only show what the brand kept. The most important rules are often about what it throws away, and rejected drafts are usually deleted. Before analysing, ask the user (skip what the off samples already answer):

- "When you reject a line or a draft, what's usually wrong with it?" Ask for 3 real examples if they remember any.
- "Which kinds of jokes, words or structures do you always cut?"
- "Any limits from the platform or audience?" (age rating, regulated claims, what a store or social network allows, words that are fine in one channel but not another)

Write the answers into the "What's not" section with their examples. If the user can't answer now, say that the voice will be weaker on what to avoid, and mark it in the skill.

## 1c. If a voice guide or skill already exists

Don't read it before you analyse. Build from the samples first, then compare with the existing one and show the user a short table: what both have, what only the old one has, what only the new one has, and where they contradict. Propose a merged version; the existing rules win on contradictions unless the user says otherwise. Building blind first is what makes the comparison useful: it shows which rules the samples support and which live only in someone's head.

## 2. Analyse

Read every sample in full. Take notes in a scratch file, not in chat. For each dimension below, write the pattern **and 2 to 3 verbatim quotes** that prove it. If you can't quote it, it isn't a pattern.

- **Who's talking.** Age, attitude, relationship to the reader (big sister, expert friend, calm doctor, hype man).
- **The core move.** The one thing almost every piece does. Usually a combination: "a serious point made through a specific, funny detail", "the numbers first, then the human".
- **Openings.** How the first line works. List the actual first lines.
- **Endings.** Callback, question, CTA, sign-off. Quote them.
- **Sentence rhythm.** Length, fragments, run-ons, one-line paragraphs.
- **Word choice.** Recurring words and phrases, slang, jargon (used or avoided), invented words, languages mixed in.
- **Punctuation and formatting.** Brackets, dashes, emoji (which ones, where, how many), capitals, lists, bold, hashtags.
- **Humour.** Type (self-roast, dry, absurd, puns, none) and how often.
- **Specificity.** Do they name things (brands, places, numbers) or stay general?
- **Stance.** Do they take sides? What do they make fun of? What do they never joke about?
- **Per channel and per format.** How LinkedIn differs from Instagram, newsletter, website, email, and for product brands how a notification differs from a button, a hint or a store page. Length, structure, emoji, formality.
- **Formulas.** Sentence shapes that repeat ("X is not a personality", "we get it, you…"). Count them. A few formulas are part of a voice; a batch made only of them reads as a machine. Write a cap into the skill.
- **Point of view.** Who or what the brand makes fun of, admires or argues against. Patterns describe the surface; the point of view explains why a line is in or out.
- **Off samples.** What exactly makes them feel wrong.

Then compare with `strategy.md` (if it exists), especially "we are / we are not". If the samples contradict the strategy, tell the user and ask which one leads.

## 3. Write the voice skill

Use `references/voice-skill-template.md` as the structure. Write to `brands/<slug>/voice/`:

- `SKILL.md`: the voice itself. Under ~250 lines. Every rule has a quoted example.
- `references/examples.md`: 5 to 10 of the best samples in full, each with a one-line note on why it works. Plus 2 or 3 before/after rewrites (a generic draft, then the on-voice version).
- `references/anti-ai.md`: copy `../voice-check/references/anti-ai.md`, then adjust it to this brand: remove any rule the brand itself breaks on purpose (and say why), add brand-specific banned words.

The skill's `name` is `<slug>-voice`. Its `description` must say **when** to use it in concrete terms (which channels and kinds of text, which account) and when **not** to (other brands, the founder's personal voice), so it triggers at the right moments.

## 4. Test it before handing over

1. Pick 3 briefs the brand would actually get (one per main channel).
2. Write each one using only the new voice skill.
3. Run `voice-check` on each, then `de-slop`. If the de-slop scan keeps finding the same tell, add a rule against it to the voice skill.
4. Show the user the 3 drafts next to one real sample. Ask: "Which lines sound like you, which don't?"
5. Fix the skill (not just the drafts) based on their answer. Repeat once if needed.

## 5. Install

The voice lives in the workspace either way. Offer to also install it as a standalone skill so it triggers anywhere, by copying `brands/<slug>/voice/` to `~/.claude/skills/<slug>-voice/`. Ask first; don't overwrite an existing skill with the same name without showing the difference.

## Updating a voice

When new samples come in or the user corrects a draft ("we'd never say that"), add the lesson to the voice skill as a rule with the example, and a dated line to `learnings.md`. Corrections from the user are the best training data you'll get: never let one go unrecorded.

Every line or draft the user rejects goes into `voice/samples/off/` with the date and the reason if they gave one. Never propose a rejected line again. The generated skill should say this too.
