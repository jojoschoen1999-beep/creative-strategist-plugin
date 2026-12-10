---
name: brand-book
description: Turn a brand workspace into a polished brand book to share with a team, a client or a freelancer: one self-contained web page (and a PDF if possible) covering who the brand is, the one-page strategy, the voice with do's, don'ts and examples, the visual identity with colour swatches and type, and the proof points. Use when the user asks for a brand book, brand guidelines, a brand guide, a style guide, "something I can send to the designer/agency/new hire", or wants to share the strategy and voice with someone.
---

# Brand book

The workspace is for us; the brand book is for everyone else. It turns `brand.md`, `strategy.md`, the voice skill, `visual.md` and `proof.md` into one page a new hire, designer or client can read in ten minutes and use the same day.

Talk to the user in the strategist's voice (`../brand-workspace/references/personality.md`).

## 1. Check what's there

Load the brand workspace (`brand-workspace`). A brand book needs at least `brand.md`, `strategy.md` and a voice skill. If one is missing, say which and offer the skill that makes it. Don't fill gaps with guesses: a brand book gets treated as the truth.

If `strategy.md` is still `draft`, ask whether to publish a draft (it gets a "Draft" label on the cover) or agree the strategy first.

## 2. Ask who it's for

One question: "Who's reading this?" It changes what goes in:

- **Team or new hire:** everything.
- **Designer:** lead with visual identity, keep voice and strategy short.
- **Copywriter or agency:** lead with voice and examples, then strategy.
- **Client or investor:** strategy and story; skip internal proof notes and anything marked UNVERIFIED.

## 3. Build it

Fill the page in `templates/brand-book.md` (copy the HTML out of its code block):

- **Cover:** brand name, one-line description, date, version, "Draft" if it is one.
- **Who we are:** the one-sentence description, origin story (short), who it's for.
- **Strategy on a page:** insight, positioning, proposition, message house, content pillars, we are / we are not.
- **Voice:** the core move in one line; 5 to 8 rules each with a real example; words to use and avoid; per-channel notes (only the channels the brand uses); 3 before/after pairs from the voice skill's examples.
- **Visual identity:** colour swatches with hex (and RGB), type with the role of each font, logo rules, image style, do's and don'ts.
- **Proof points:** only lines with status OK. Never anything UNVERIFIED.
- **Contact:** who to ask (only if the user gives a name).

Style:
- Follow `../brand-workspace/references/house-style.md`: set `--accent`, `--display` and `--text` from `visual.md`, brand font first, fallback stack kept. Use `<mark>` only on the blanks of the positioning sentence.
- Keep it self-contained: no external requests, no scripts.
- Remove sections there's nothing for rather than leaving them empty.

Save it as `brands/<slug>/brand-book-YYYY-MM-DD.html`.

## 4. De-slop

Run the `de-slop` skill on the HTML before making the PDF. A brand book full of AI tells teaches everyone who reads it to write that way.

## 5. PDF

If a headless browser is available (Chrome, Chromium or Edge), print the page to PDF next to the HTML:

```bash
"<chrome path>" --headless=new --no-pdf-header-footer --print-to-pdf="<out>.pdf" "file://<path>.html"
```

On macOS Chrome is usually at `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`. If no browser is available, tell the user to open the HTML and use Print → Save as PDF; the page already has print styles.

## 6. Hand over

Tell the user where the files are and the one thing in the book most people will get wrong if they skim (usually the "we are not" column or a voice rule). Remind them the workspace is the source: change the workspace, then rebuild the book, never the other way round.
