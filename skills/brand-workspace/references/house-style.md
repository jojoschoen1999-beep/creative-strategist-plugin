# House style for everything the plugin renders

The X-ray, the brand book and the strategy deck share one quiet base so the brand can come through. The base is deliberately plain. The brand's own fonts and colour are what make each one look made, not generated.

## The base (same for every brand)

- Near-white background, near-black ink, grey for secondary text. Thin rules to separate sections.
- A narrow column for the section name on the left, content on the right.
- Labels are small, grey and in sentence case.
- Big, tight headlines. Body at 15 to 17px.
- Automatic dark mode on screen. Print is always light.
- Everything lives in the one file: fonts from the reader's own computer, no outside images, no scripts except the deck's slide controls.

## What the base avoids on purpose

These are the most recognised signs of an AI-made page in 2026 (see `../../de-slop/references/tells.md`, section 5). The de-slop check flags them:

- Small all-caps, widely spaced labels; monospace labels; middle-dot (·) separators
- "01, 02, 03" on sections that aren't a sequence; a big number with a small label as decoration
- Inter (or Roboto, Poppins, Montserrat) as the first font
- Cream or beige backgrounds with a terracotta or orange accent; purple gradients
- Highlighted words in headlines; italic serif headlines; an arrow after every button
- Every section in a rounded card with a soft shadow; emoji as icons

A brand that really uses one of these (its colours are cream and orange, its font is Inter) keeps it: add it to `voice/allow.txt` so de-slop doesn't flag it.

## What adapts to the brand

| Variable | From | Used for |
|---|---|---|
| `--accent` | the brand's main colour (`visual.md`, or the brand's pages in an X-ray) | Fills only: the small dot, slider markers, the marker under positioning blanks, swatches. Never text, never a full background, so light and dark colours both work. Neutral grey if there's no clear colour |
| `--display` | the brand's headline font | Headlines. Brand font first, fallback stack kept |
| `--text` / `--sans` | the brand's body font | Body text. Same rule |

## Writing for these layouts

- Ledes are one sentence, ideally under 20 words.
- Delete a block rather than leave it thin.
- Numbers only when they're real and sourced.
- One brand-only decision per piece is worth more than polish: the brand's own photo, its odd colour, its in-joke as a section name. Ask the user for it (see `de-slop`, step 5).
