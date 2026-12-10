---
name: de-slop
description: The final check before anything leaves the plugin. Scans copy, documents and rendered pages for signs that they were made by Claude or another AI (AI vocabulary, "it's not X, it's Y", em dashes, hedging, bold-label bullets, template layouts, the cream-and-terracotta "Claude look", Inter, tracked all-caps labels) and for sameness (repeats of past posts, rejected lines, lines any competitor could say). Shows what it found, lets the user choose what to fix, fixes it, then suggests a few human touches only the user can add. Use as the last step of every X-ray, post, brand book, deck and voice test, and whenever the user says "de-slop", "does this sound like AI", "make it less Claude", "humanise this", or "check for AI tells".
---

# De-slop

Everything this plugin makes is written by Claude. The de-slop step makes sure it doesn't read or look that way, and that it's specific enough that nobody else could have made it.

Talk to the user in the strategist's voice (`../brand-workspace/references/personality.md`).

## What it checks

1. **Mechanical tells**: words, phrases, sentence shapes, punctuation, formatting, and for pages: fonts, colours and template chrome. Step 1 counts these.
2. **Posture**: what a word count can't see. Hedging, both-sides balance when an opinion was asked for, structure for its own sake, explaining the joke, a summary that repeats itself, praise without detail.
3. **Uniqueness**: could a competitor sign this? Does it repeat a past post, a sample, a rejected line, or one of the plugin's own template phrases? Is a batch all the same shape?

The full list, with sources and caveats, is `references/tells.md`. Read it once per session before the first check.

## 1. Scan

Go through `references/tells.md` section by section against the output (the copy, or the HTML and CSS of a rendered page) and note every hit with its line. Be literal, like a script would be:

- Count, don't guess: em dashes, words from the vocabulary lists, "not X, it's Y" shapes, triplets, bold-label bullets, exclamation marks, Title Case headings, placeholders left in.
- Rhythm: are most sentences about the same length? Do paragraphs all have the same shape?
- For pages: check the fonts, colours and labels against section 5 (design tells).
- Repeats: compare the lines with `brands/<slug>/voice/samples/`, including `off/` (the rejected lines). A near-repeat of a rejected line counts as high.
- Skip anything listed in `brands/<slug>/voice/allow.txt`: words and shapes the brand uses on purpose (one per line). Create it from the voice skill the first time, e.g. bro-star's "you're not X. you're Y." call-outs, or a brand that really does say "seamless" about its zips. If the brand voice and the tells list disagree, **the brand voice wins**.

## 2. Read it like a sceptical editor

The scan is a first pass. Then read the whole piece yourself and look for:

- **Posture** (see above). The hedging and over-structuring are the most typical Claude habits, and no regex catches them well.
- **Generic lines**: any sentence without a name, number, place, date, price or concrete object that could be cut without loss.
- **Sameness**: in a batch, more than two pieces with the same opener, rhythm or ending. Against the brand's recent posts, the same hook again.
- **Competitor test**: swap in a competitor's name. If the line still works, it's not specific yet.
- **Template echo**: phrases from this plugin's own templates or examples ("Talks like a friend who…", "Three quick wins").
- **Visual sameness** (pages and decks): does it look like the brand, or like every AI page this year? See section 5 of `references/tells.md`.

Be honest about your own output: you wrote it, so assume it has tells until you've checked.

## 3. Report and let the user choose

Show a short, numbered list, most important first, max 10 items. For each: the line (quoted), what's wrong in a few words, and the proposed fix.

> **De-slop: 6 things.** It reads 80% human; these give it away:
> 1. "It's not a tool, it's a ritual." Classic AI shape. → "A ritual, with an app attached."
> 2. Em dash in the second line. → comma.
> 3. "seamless" → cut, the sentence works without it.
> 4. Three bullets that all start with a bold label. → one short paragraph.
> 5. The last line repeats the first. → end on the second post's joke instead.
> 6. (Design) tracked all-caps labels and "01–07" numbers on non-sequential sections. → sentence-case labels, no numbers.
>
> Fix all, pick numbers, or leave it?

- Let the user pick: all, some ("1, 3, 5"), or none. Never fix silently, and never fix what's on the allow list.
- For design items, fix in the template's CSS or markup, not by adding new decoration.

## 4. Fix

- Rewrite the sentence shape, not just the word. Swapping "pivotal" for "key" fixes nothing.
- Cut before you add. Most AI tells disappear when the padding goes.
- Keep the brand voice. Run `voice-check` afterwards if the fixes touched more than a third of the text.
- Scan the fixed version again and show the before/after counts in one line: "14 signs → 2 (both on the allow list)."

## 5. Add what only a human can add

The real cure isn't hiding signs; it's putting in what Claude can't invent. End every de-slop with **3 suggestions** that need the user, picked to fit the piece:

- **A real detail**: "What's one number from this week you could put in line 2? A customer count, a price, a time of day."
- **A name**: "Who said this to you? A first name or a place makes it real."
- **An opinion with a cost**: "What do you think most brands in your space get wrong? One sentence, and say it plainly."
- **An admission**: "Is there something that didn't work? One honest line beats three polished ones."
- **Something from the brand's world**: an in-joke, a product nickname, a regular customer, a supplier, the street.
- **Imperfect on purpose (if the brand allows)**: a fragment, a line break in an odd place, a lowercase start. Never fake typos.
- **For visuals**: one decision no template would make: the brand's own photo instead of a placeholder, a hand-drawn mark, the logo used big and cropped, an odd colour from the brand's world, a layout that breaks the grid once.

Ask for these as questions, not as invented content. Never make up the detail yourself: that's exactly the slop we're removing.

## 6. Log it

- Add any new brand-specific exception to `voice/allow.txt`.
- If the user keeps rejecting the same kind of fix, note it in `learnings.md` and the voice skill.
- If a new tell shows up that isn't in `references/tells.md`, suggest adding it.

## Rules

- No single sign proves AI. Talk about "signs", never "this was obviously written by AI" about the user's own writing.
- Don't overcorrect into a different kind of fake: no planted typos, no forced slang, no random weirdness.
- The goal is good, specific writing and design. Passing a detector is a side effect.
