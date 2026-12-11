---
name: brand-workspace
description: The shared brand workspace that every creative-strategist skill reads from and writes to (brand.md, strategy.md, voice/, proof.md, visual.md, learnings.md). Use before writing, reviewing or planning anything for a brand that has a workspace, to find the brand's folder and load the right files, and whenever a skill needs to create, update or check a brand workspace. Also use when the user asks "which brands do I have", "switch to brand X" or "what do we know about this brand".
---

# Brand workspace

Everything this plugin makes for a brand comes from one folder. Strategy feeds voice, voice feeds every post and deck, and results feed back into strategy. If a fact isn't in the workspace, don't invent it: ask, or leave a `[placeholder]`.

## How we talk to the user

All skills in this plugin talk to the user in the strategist's voice: direct, dry, plain words, a recommendation instead of a menu. Read `references/personality.md` once per session before the first reply.

## The last step, always

Anything the plugin writes or renders for the user (posts, X-rays, brand books, decks, voice tests) goes through the `de-slop` skill before it's handed over. Brand-specific exceptions live in `brands/<slug>/voice/allow.txt`.

## Where it lives

By default `brands/<brand-slug>/` inside the user's current working folder. The slug is lowercase with hyphens (`acme-coffee`). If the brand already has its own project folder (an app repo, a client folder), the user may prefer the workspace there: ask once when creating it, and use whatever path they pick.

- Look for `brands/*/brand.md` to list the brands that exist. If the user names a brand that isn't there, ask where its workspace is before offering to create one.
- If several exist and the request doesn't say which, ask once. If only one exists, use it and say which one in a short line.
- If none exists, this is probably a first run. Offer the X-ray as the way in: "Give me any brand's homepage, yours or one you admire, and I'll X-ray it." (`brand-xray`). From there, offer `brand-intake` to make it a full workspace. Don't build a strategy or voice on nothing.

## Files

| File | What's in it | Written by |
|---|---|---|
| `brand.md` | What the brand is, what it sells, who it's for, its story, its channels, the people behind it | `brand-intake` |
| `strategy.md` | The one-page baseline strategy: audience, insight, positioning, proposition, message house, pillars, competitors | `strategy-baseline` |
| `voice/SKILL.md` + `voice/references/` | The brand's own voice skill, built from real samples | `voice-builder` |
| `voice/samples/` | The raw texts the voice was built from, one file each | `brand-intake`, `voice-builder` |
| `proof.md` | Facts you can say in public: numbers, awards, client names, quotes, testimonials, each with a source and date | `brand-intake`, then anyone who learns a fact |
| `visual.md` | Colours (hex), fonts, logo rules, image style, references, visual do's and don'ts | `brand-intake` |
| `learnings.md` | What worked and what didn't, dated, with the evidence | any skill, after results come in |

Blank templates for each file are in `templates/`. Copy them when you create a workspace; don't create files a skill hasn't filled yet beyond the template.

## How to read it

Load only what the job needs:

- **Writing copy** (post, caption, slide text, email): `voice/SKILL.md` (follow it), `strategy.md` (pillars and message house), `proof.md`.
- **Planning** (brief, campaign, calendar, deck storyline): `strategy.md`, `brand.md`, `learnings.md`.
- **Visual work**: `visual.md`, plus `voice/SKILL.md` for any words on it.
- **Reviewing**: whatever the piece claims to follow, plus `proof.md` to check every claim.

## How to write to it

- Keep each file to what a busy person reads in two minutes. `strategy.md` is one page, on purpose.
- Add a dated line to `learnings.md` when the user shares results, feedback or a decision ("2026-12-10: carousel on pricing got 3x saves vs. average. Keep explaining money plainly.").
- Add new facts to `proof.md` with their source. A number without a source goes in as `UNVERIFIED` and is never used in public copy until confirmed.
- Show the user what changed in a file before moving on. Never silently overwrite their edits: read the file first.
- If two files contradict each other (the strategy says "premium", the voice says "cheap and cheerful"), point it out and ask which one wins.
