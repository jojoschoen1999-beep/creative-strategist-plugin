---
name: strategy-deck
description: Turn a brand's strategy.md into a presentation of about 12 slides to present to a team, client, partner or investor. Writes the storyline first (one sentence per slide that carries the argument), agrees it with the user, then builds the slides in the brand's colours and fonts as a self-contained web deck with keyboard navigation and a PDF export, or hands the storyline to a PowerPoint or Google Slides skill if the user wants that format. Use when the user asks for a strategy deck, "present the strategy", "slides for the strategy", "pitch our positioning", "a deck for the client/board/team" about the brand strategy.
---

# Strategy deck

A strategy deck isn't the strategy document in slides. It's an argument: here's the problem, here's what we learned, so here's what we'll do. Each slide makes one point, and the headline **is** the point.

Talk to the user in the strategist's voice (`../brand-workspace/references/personality.md`).

## 1. Check the strategy

Load the brand workspace (`brand-workspace`). You need `strategy.md`; if it's missing, offer `strategy-baseline` first. Read `brand.md`, `proof.md` and `visual.md` too.

Ask two things, together:
- **Who's in the room, and what should they do after?** (agree the positioning, approve a budget, brief an agency)
- **Format:** web deck (default, works anywhere, exports to PDF), PowerPoint, or Google Slides.

## 2. Write the storyline first

Write one headline per slide as a full sentence that states the point. Reading only the headlines, top to bottom, should tell the whole story.

Bad headline: "Audience". Good headline: "Our best customers aren't foodies. They're busy parents who hate wasting food."

The default storyline (change it to fit the room):

1. **Cover**: brand, title, date
2. **The problem**: what the business needs and what's in the way
3. **Who it's for**: one specific person
4. **What we learned**: the insight
5. **The competition**: what each one owns, and the gap nobody fills
6. **Where we stand**: the positioning
7. **What people should remember**: the proposition, alone on the slide
8. **Why they'll believe it**: the message house with proof
9. **What we'll talk about**: the content pillars
10. **Who we are, and who we're not**
11. **How we'll know it works**: success metrics
12. **What we need from you**: the decision or next step, plus open questions

Show the storyline as a numbered list of headlines and get a yes before building. This is where the real feedback happens; changing a list is cheaper than changing slides.

## 3. Build

**Web deck (default):** fill the page in `templates/strategy-deck.md` (copy the HTML out of its code block).
- One `<section class="slide">` per slide. Use the layouts in the template (statement, split, three columns, table, big quote). Don't invent new ones per slide: consistency is what makes it look designed.
- Follow `../brand-workspace/references/house-style.md`: set `--accent`, `--display` and `--text` from `visual.md`, keep the fallbacks. Use the dark slide style for the insight, the proposition and the ask, and nowhere else. Use `<mark>` only on the proposition slide.
- Max ~40 words of body text per slide, apart from the headline. If it needs more, it's two slides or speaker notes.
- Put what you'd say out loud in `<aside class="notes">` on each slide. Notes are hidden on screen and in print, and the presenter can read them in the source.
- Numbers and claims come only from `proof.md` (status OK). Anything else is labelled "to confirm" or left out.
- Self-contained: no external requests. The small navigation script is already in the template.

Save as `brands/<slug>/strategy-deck-YYYY-MM-DD.html`. Export a PDF with a headless browser if available (same command as in `brand-book`), which prints one slide per page at 16:9.

**PowerPoint or Google Slides:** if a skill for that format is available in this session, use it with the agreed storyline, the brand's colours and fonts, and the same one-point-per-slide rule. If none is available, build the web deck and say how to import the PDF.

## 4. De-slop

Run the `de-slop` skill on the deck (headlines and speaker notes included) and fix what the user picks.

## 5. Review before handing over

- [ ] Reading only the headlines tells the full story.
- [ ] Every slide makes one point.
- [ ] Slide 7 (the proposition) has nothing else on it.
- [ ] The last slide asks for something specific.
- [ ] No jargon, no claim without proof, nothing UNVERIFIED.

Hand over with the file path and one line on which slide will get the most pushback in the room, and how to answer it.
