---
name: brand-xray
description: Brand X-ray. Give it any brand's homepage (and optionally its Instagram or LinkedIn) and get a one-page visual report in a few minutes: the voice in five traits with real quotes, voice sliders, how the positioning comes across today, three competitors and how it differs, gaps between channels, three quick wins, and three posts written in the brand's voice. Saves the report and seeds a brand workspace. Use when the user shares a homepage and asks what we think of a brand, says "x-ray", "audit this brand", "analyse this homepage", "what's our voice", "how do we come across", or when someone is new to the plugin and has no brand yet.
---

# Brand X-ray

The X-ray is the plugin's first impression: a homepage in, a report worth sharing out, in one go. It must be **fast, specific and true**. Every claim in it points to something we actually read.

Talk to the user in the strategist's voice (`../brand-workspace/references/personality.md`).

## 0. If the user has no brand yet

When the plugin is new and `brands/` is empty, offer the X-ray as the way in:

> "Give me any brand's homepage: yours, a client's, or one you admire, and I'll X-ray it. Takes a few minutes."

Any brand works. If it isn't theirs, the report is still useful (a competitor teardown, a reference), but don't create a workspace for it unless they want one.

## 1. Read

You need web access (a browsing tool). Without it, ask the user to paste the homepage, About page and 5 to 10 recent posts, and say the X-ray will be thinner.

Read, in this order, and stop when you have enough (about 10 pages total):

1. Homepage
2. About / story / mission
3. One or two product or service pages
4. Pricing, if public
5. Blog, newsletter or press: the 2 or 3 most recent
6. Social: if the user gave a handle, or the brand's pages point to one, read what's publicly visible (bio and recent post text). If a platform blocks reading, say so and move on: never log in, never get around a block.

Many sites hide their best text behind clicks: tabs, accordions, "open this file" windows, carousels. If your tools can read the whole page text, not only what's on screen, use that; otherwise open those parts one by one. Count repeated words across all pages you read, not by feel.

Only use what's public. If you happen to know something private about the brand (from the user's files or this conversation), you may raise it with the user, but mark it in the report as not from the public pages.

Keep notes in a scratch file: the address of each page, the lines worth quoting (exact text), claims and numbers, prices, the words the brand repeats, and the colours and fonts if visible (from the page's CSS).

## 2. Find competitors

Find 3 competitors with a search ("<category> <city or market>", "alternatives to <brand>"). Read each one's homepage only. Note what each seems to promise in one line, in their words. If you can't search, ask the user for 3 names, or mark the section "competitors: to add".

## 3. Analyse

Work out, with evidence for each:

- **Voice, 5 traits.** Each trait gets a short name ("Talks like a friend at the bar"), one line explaining it, and 1 or 2 exact quotes from what you read. No empty adjectives: "friendly" only if a quote proves it, and say how it's friendly.
- **Voice sliders**, 0 to 100, each with a one-line reason:
  formal ↔ casual · serious ↔ playful · plain ↔ ornate · modest ↔ bold · expert ↔ everyday · warm ↔ cool
- **Positioning as it comes across.** Fill in "For ___ who ___, <brand> is the ___ that ___." using only what the brand's pages say. Then one line on how sharp it is: could a competitor say the same?
- **What they want to be known for.** The one idea they repeat most. Count it ("'handmade' appears 14 times on 6 pages").
- **Competitors.** For each of the 3: their promise (quoted), and how this brand is different, or isn't.
- **Gaps.** Where channels or pages contradict each other ("the homepage is formal, the Instagram bio is all emoji"), promises without proof, missing basics (no prices, no About, no clear "who it's for"). 2 to 4 gaps.
- **Quick wins.** 3 concrete changes they could make this week, each one line, each tied to a gap or a strength. "Put the '14 years, 3 founders, 1 oven' line on the homepage: it's your best sentence and it's buried on the About page."
- **3 posts in their voice.** Short, for the channel they use most, using only facts from the brand's pages. Each with a one-line note on which trait it shows.

Be honest. If the brand is generic, say so kindly and specifically. If it's great, say what exactly is great. The report is only worth sharing if it says something the brand hasn't heard.

## 4. Build the report

Fill the page in `templates/xray-report.md` (copy the HTML out of its code block):

- Replace every `{{…}}` placeholder; delete blocks you have no evidence for rather than filling them with guesses.
- Follow `../brand-workspace/references/house-style.md`. Set `--accent` to the brand's main colour and `--display` / `--sans` to the brand's fonts (from the brand's own styling) if you found them, with the fallbacks kept. Otherwise leave the neutral defaults.
- The verdict is one plain sentence, no highlighted words. Fill the four-fact strip at the top: sounds like, repeats most, biggest gap, pages read.
- Quotes are exact and short (under 25 words each). Put the source page next to each.
- The date and the list of pages read go in the footer.
- No external requests: no outside fonts, no images from the brand's pages, no scripts. The file must open offline and look the same anywhere.

Save it as `brands/<slug>/xray-YYYY-MM-DD.html` if the brand has (or gets) a workspace, otherwise in the working folder as `xray-<slug>-YYYY-MM-DD.html`. Open or show it to the user if your environment can (an artifact, a preview, or the file path).

## 5. De-slop

Run the `de-slop` skill on the finished HTML before showing it: the scan for mechanical and design tells, then a sceptical read. Fix what the user picks. The three posts in the brand's voice need it most.

## 6. Hand over

In chat, keep it to 3 or 4 lines: the single most interesting finding, the best quick win, and the file. Then offer the next step:

- If it's their brand: "Want me to turn this into a full workspace? Then I can build your voice and strategy properly." Seed the workspace from your notes (brand.md, proof.md with the numbers you found and where each came from, visual.md with the colours and fonts, voice samples from the quotes) and continue with `brand-intake` for the gaps.
- If it's not their brand: offer to X-ray theirs next, side by side.

## Rules

- Never invent a quote, a number, a competitor claim or a follower count. If you didn't read it, it isn't in the report.
- Quote, don't copy: short quotes only, never whole pages or posts.
- Respect blocks: if a page or platform refuses automated reading, use what's public elsewhere or ask the user.
- Don't X-ray a private individual's personal accounts. Brands, companies, creators' public brand accounts: fine.
