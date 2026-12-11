# Roadmap

## v0.1: foundations (done)
- [x] Brand workspace (shared folder and templates)
- [x] `brand-intake`
- [x] `strategy-baseline`
- [x] `voice-builder`
- [x] `voice-check` with the anti-AI checklist

## v0.1.1: fixes from test run 1 (bro-star, 2026-12-10) (done)
- [x] Intake asks for product/UI copy, content routines, existing voice guides, and who wrote each sample
- [x] Voice builder: interview on what gets cut, human vs. AI-drafted samples, formula caps, point of view, upgrade mode for existing voice skills, platform limits
- [x] Rejected lines are saved to `voice/samples/off/` and never proposed again
- [x] Workspace can live in the brand's own project folder
- [x] Voice check: new "fresh" dimension, stricter with its own drafts

## v0.2: the cool stuff (done)
- [x] **Brand X-ray** (`/xray`): any homepage in, one-page report out. Also the first-run experience instead of a sample brand
- [x] **Learn from edits** (`/learn`): the voice gets sharper every time it's used
- [x] **Brand book** (`/brandbook`): one page + PDF in the brand's look
- [x] **Strategy deck** (`/deck`): storyline first, deck page with PDF export
- [x] Short commands and the strategist's personality

## v0.3: de-slop (done)
- [x] Researched list of AI and Claude tells, text and design, with sources
- [x] Scan checklist: words, phrases, sentence shapes, rhythm, formatting, design chrome, repeats of past and rejected lines, brand allow list
- [ ] Bring back the Python scanner as an optional tool once the directory accepts scripts from this account (it was removed for the directory: only text and images are allowed)
- [x] `de-slop` skill and `/deslop`: scan, editor's read, user picks fixes, then 3 human touches to add
- [x] De-slop is the final step of X-ray, brand book, deck, voice check and voice builder tests
- [x] House style cleaned of its own tells (tracked caps labels, mono, middle dots, section numbers, Inter, orange default accent)

## v0.4: making things
- [ ] **More deck types**: pitch, campaign proposal, results recap (the strategy deck is done).
- [ ] **`post-writer`**: on-voice posts for each channel, picking a content pillar.
- [ ] **`repurpose`**: one idea turned into a LinkedIn post, an Instagram carousel, a reel script and a newsletter section.
- [ ] **`content-calendar`**: a 4-week plan that rotates through the pillars, with a mix check.
- [ ] **Swipe to train**: keep-or-bin lines one at a time to train the voice
- [ ] **"Spot the real one"** voice test
- [ ] **Critics panel**: creative director, target customer, sceptic, legal
- [ ] **`creative-director` agent**: a blunt reviewer that checks any output against the brief, strategy and voice, and asks "so what?". Runs in a fresh context, so it doesn't grade work from the same session kindly (seen in test run 1).

## v0.5: thinking
- [ ] **`creative-brief`**: turns a vague ask into a tight brief (problem, audience, single-minded message, reason to believe, deliverables).
- [ ] **`concepting`**: campaign ideas and hooks, each tied to the insight, checked for real variety.
- [ ] **`research`**: competitor channel audit, culture and trend scan, audience profile from real sources.
- [ ] **`naming`**: name and tagline exploration, with domain and trademark-conflict checks.
- [ ] **`retro`**: paste results, get learnings written into `learnings.md` and suggested strategy updates.

## Before selling
- [ ] Choose a licence and pricing model
- [ ] Choose a name (working title: Creative Strategist)
- [ ] Evals: test briefs per skill, to check quality doesn't drop between versions
- [ ] Short demo video and a landing page
- [ ] Decide on distribution: public git marketplace, paid private repo, or a store
