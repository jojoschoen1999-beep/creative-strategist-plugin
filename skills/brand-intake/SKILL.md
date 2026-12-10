---
name: brand-intake
description: Onboard a new brand or client into the creative-strategist plugin. Interviews the user, reads whatever already exists (website, social posts, decks, brand guidelines, newsletters) and creates the brand workspace (brand.md, proof.md, visual.md, voice samples). Use when the user says "new brand", "new client", "onboard", "set up a brand", "here's my company", shares a website or brand guidelines to start from, or when any other creative-strategist skill needs a brand that has no workspace yet.
---

# Brand intake

Goal: in one sitting, go from "here's my brand" to a filled workspace that the other skills can use. Get the facts right; strategy and voice come after.

## 1. Name the brand and create the folder

- Ask for the brand name if it isn't given. Make a slug (lowercase, hyphens).
- Check `brands/` in the working folder. If the slug exists, this is an update: read what's there and only fill gaps.
- Otherwise create `brands/<slug>/` and copy the templates from `../brand-workspace/templates/` (all except `strategy.md`, which `strategy-baseline` writes). Create `voice/samples/`.

## 2. Collect what already exists

Ask the user for everything at once, in one message, and say that "none" is a fine answer:

- Website URL
- Social handles (which channels matter most)
- 10 to 30 pieces of writing the brand is proud of: posts, newsletters, emails, website copy, scripts. Real ones, not what they wish they sounded like.
- 2 to 5 pieces they think missed the mark (optional, but very useful for the voice)
- Brand guidelines, pitch deck or any strategy document
- Logo and colours, if no guidelines

Read what they give:

- **Website and public pages:** fetch them if web tools are available. Note the claims made, the products, the prices, the tone. Record the URL and date in `brand.md` under Sources.
- **Files:** read them in full before using them.
- **Writing samples:** save each one, unedited, as `voice/samples/NN-<channel>-<short-name>.md`, with a header line saying where it's from, its date and, if known, how it performed. Keep the "missed the mark" ones in `voice/samples/off/`.

## 3. Interview for the gaps

Only ask what the material didn't answer. Ask 3 or 4 questions at a time, conversationally. Cover:

- What do you sell, to whom, at what price?
- Why does the brand exist? What made the founder start it? (Ask for the real story with details, not the About-page version.)
- Who's your best customer? Describe one real person.
- Who do you lose deals or attention to?
- What do customers say about you when you're not in the room? (Reviews, DMs, sales calls.)
- What are the goals for the next 12 months?
- What can't you say? (Legal, regulated claims, sensitive topics, words the founder hates.)
- Who posts: the brand account, the founder, the team?

## 4. Fill the files

- `brand.md`: fill every section you have facts for. Leave the rest as `[to confirm]`, don't guess.
- `proof.md`: every number, award, client name, press mention and testimonial you found, with source and date. Anything from the user's memory without a source goes in as `UNVERIFIED`.
- `visual.md`: colours (hex), fonts, logo notes and image style, from the guidelines or the website. If you read colours from a website, say so.
- `learnings.md`: anything the user says worked or flopped before.

Keep it short. `brand.md` should read in two minutes.

## 5. Play it back

Show the user a summary in plain words: who the brand is, who it's for, what makes it different, what you're unsure about. Ask them to correct it. Then update the files.

## 6. Next steps

Suggest the order that works best:

1. `strategy-baseline`: the one-page strategy.
2. `voice-builder`: needs at least 10 samples. If you have fewer, say how many more you need and from which channels.

If the user wants to jump straight to a post or a deck, that's fine: use what's in the workspace and say what's missing.
