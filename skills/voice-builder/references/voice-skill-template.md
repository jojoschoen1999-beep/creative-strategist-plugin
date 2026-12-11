# Template for a generated voice skill

Copy this structure into `brands/<slug>/voice/SKILL.md`. Replace every `<…>`. Delete any section the samples give no evidence for rather than filling it with guesses. Every rule needs at least one real quote from the samples.

---

```markdown
---
name: <slug>-voice
description: Tone of voice for <Brand> (<one-line what the brand is>), built from <N> real samples (<channels>). Use whenever you write, rewrite, edit or review anything <Brand> publishes on <channels>: <kinds of text, e.g. posts, captions, newsletters, homepage copy, emails, slide text, ads>. Also use when asked "does this sound like <Brand>?". NOT for <other brands / the founder's personal account / internal docs>.
---

# <Brand> voice

<2–4 sentences: who is talking, to whom, and what it feels like. Write it as a person: "<Brand> talks like …".>

The core move: **<the one thing almost every piece does>.**

Read `references/examples.md` before writing anything longer than a caption.
Run `references/anti-ai.md` on every draft before showing it.

## The register

- **<Pattern name>.** <What it is, in one line.> ("<quote>" / "<quote>")
- **<Pattern name>.** <…> ("<quote>")
- <6–12 patterns: openings, rhythm, word choice, punctuation, humour, specificity, stance, endings>

## Words

**Use:** <recurring words and phrases, with quotes>
**Never use:** <words the brand avoids, from the off samples and the strategy's "we are not">

## Per channel

**<Channel 1>**
- Length: <…>
- Structure: <…>
- Emoji / formatting: <…>
- Typical shape: <opening → … → ending>

**<Channel 2>**
- <…>

## Editing drafts

- **Keep:** <the things that look like mistakes but are the voice>
- **Fix:** <what should always be cleaned up>
- **Flag:** <claims that need proof from proof.md, sensitive topics>
- Show the edited version in full, then a short list of what changed.

## Proposing new copy

- Write more options than needed and mark them as proposals.
- Max <N> lines per formula in a batch.
- Never propose anything in `voice/samples/off/`.
- Save every rejected line there, with the reason.

## Limits

<Age rating, platform rules, regulated claims, words that are fine in one channel but not another.>

## What's not <Brand>

- <What the brand always cuts, from the interview, with examples>
- <Concrete anti-patterns, each with an example of the wrong version>
- <From the off samples>
- <From the strategy's "we are not" column>
- Invented specifics. If a fact isn't in proof.md or given by the user, leave a [placeholder] and ask.
```

---

## Quality bar

Before saving, check:

- [ ] Every rule has a real quote.
- [ ] Someone who never read the brand could write a passable post from this skill alone.
- [ ] The "what's not" section is as specific as the "register" section.
- [ ] It doesn't describe the voice with empty adjectives (authentic, engaging, friendly, professional) unless each is backed by a pattern.
- [ ] The description says when NOT to use it.
