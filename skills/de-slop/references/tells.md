# Signs that something was made by Claude (or another AI)

Researched December 2026. Most of these are general AI tells; the ones reported as typical of Claude are marked **(Claude)**. Tells change every few months as models and taste change, so update this list when new ones show up.

**Read this first.** No single sign proves anything: people write like this too, and models learned from people. Detectors have real error rates. Look for clusters. And don't just hide the signs: the signs point at the real problem (generic, safe, padded writing). Fix that, and the signs go with it.

## 1. Words

Overused AI vocabulary. Use only if the brand's own voice uses the word, and never more than once.

- **General:** delve, tapestry, testament, realm, landscape (figurative), intricate, pivotal, crucial, vital, paramount, multifaceted, nuanced, seamless, robust, comprehensive, holistic, leverage, harness, unlock, unleash, elevate, empower, foster, cultivate, navigate (figurative), journey (figurative), embark, beacon, cornerstone, vibrant, bustling, captivating, showcase, underscore, highlight (as "shows"), resonate, align with, meticulous, invaluable, transformative, game-changer, cutting-edge, ever-evolving, dynamic, synergy, actionable, insights, impactful, enduring, interplay, myriad, plethora, moreover, furthermore, additionally, notably, ultimately, essentially, arguably.
- **(Claude)** Words reported as Claude favourites: shape (as in "what shapes X"), lives ("where the value lives"), hold / carry (figurative), substrate, the engine, load-bearing, quietly ("quietly brilliant"), genuinely, real (as intensifier: "the real work"), honest / honestly as a frame ("the honest answer is").
- **Copula avoidance:** "serves as", "stands as", "features", "boasts", "offers", "represents" where "is" or "has" would do.

## 2. Phrases

- **Openers:** "In today's fast-paced world", "Great question", restating the question before answering, "Let's dive in / break it down / unpack this", "Picture this", "Imagine a world where", "We're thrilled to announce".
- **(Claude) Framing and reflection:** "It's worth noting that", "That said,", "I should mention", "worth sitting with", "sit with", "the question I keep coming back to", "the one that surprised me most", "the whole game", "that's the tell", "the point is", "here's the thing", "what's interesting is", "at its core".
- **Significance padding:** "plays a vital/pivotal role", "stands as a testament", "marks a significant shift", "setting the stage for", "leaves an indelible mark", "a reminder that".
- **Vague attribution:** "experts say", "many believe", "studies show" with no source.
- **Closers:** "In conclusion", "At the end of the day", "Let that sink in", "The future is bright", "Agree?", "What do you think? 👇", "I hope this helps", a one-line closer that restates the thesis.
- **Chatbot leftovers:** "Certainly!", "Would you like me to…", "Below is a detailed overview", "As an AI".
- **Placeholders left in:** `{{…}}`, `[Brand Name]`, `[Insert …]`, `2026-XX-XX`, "Lorem ipsum".

## 3. Sentence shapes (the strongest signs)

- **Negative parallelism:** "It's not X, it's Y." / "This isn't about X. It's about Y." / "X isn't just A, it's B." / "Not only… but also…" / "No X. No Y. Just Z."
- **Rule of three, abstract:** "faster, smarter, and more efficient". Three abstract nouns in a row.
- **Participle tails:** ", highlighting its importance", ", ensuring that…", ", making it a…", ", fostering…".
- **Fake suspense:** "The result?" / "The kicker?" / "Spoiler:" on a line of its own.
- **Stacked short sentences:** four or more very short sentences in a row, as a rhythm trick.
- **(Claude) Hedging posture:** a steady drip of qualifiers, "while X, it's also true that Y", and both-sides balance even when an opinion was asked for.
- **(Claude) Announcing the structure:** "I'll cover three things", "Here are the key points", then the points.
- **Synonym cycling:** calling the same thing three different names to avoid repeating a word.
- **Uniform rhythm:** every paragraph the same length, each starting with a topic sentence and ending with a mini-conclusion.

## 4. Punctuation and formatting

- **Em dashes (—).** Reported as one of the clearest Claude signs in 2026: Claude uses more em dashes than professional writers. Use a comma, colon, brackets or a new sentence.
- **(Claude) Bold label bullets:** "**Label:** explanation" on every line.
- **(Claude) Structure by default:** headers, numbered steps, bold lead-ins and a summary on a short piece that needed none.
- Emoji as bullets or section markers (🚀 ✅ 💡 👉).
- Title Case Headings. Bold phrases inside body text. Horizontal-rule dividers between every section.
- Hashtag blocks. "Key takeaways" boxes.
- Lists of exactly 3 or 5, every time.

## 5. Visual tells (pages, decks, documents)

- **(Claude) The "Claude look":** cream or beige background, terracotta / rusty orange accent, large serif headline (often italic, with one highlighted word).
- **(Claude) Template chrome:** a small all-caps, widely letter-spaced label above every heading; monospace small labels; middle-dot (·) separators; "01, 02, 03" on content that isn't a sequence; a big number with a small label as the opener; an arrow after every link or button; slightly tinted black.
- **(Claude) Newspaper layout:** hairline rules everywhere, square corners, dense columns. Also near-black background with one acid-green or vermilion accent.
- **General AI web look:** purple or blue-to-purple gradients on white; Inter (or Roboto, Poppins, Montserrat, Open Sans) as the only font; big centred headline with two buttons and a logo row; three identical cards; every section in a rounded card with the same soft shadow; cards inside cards; emoji as icons; glow and frosted glass; fade-in on every section; hover effect on every card; stock photos of people at laptops.
- The deeper problem: these are the *average* answer. "The neater it got, the more it looked like AI" (a designer's note). Designs that look made have one odd, specific, brand-only decision in them.

## 6. Uniqueness (not a tell list, but the cure)

Signs that text could belong to anyone:
- A competitor could put their name on it without changing a word.
- No proper nouns, numbers, places, dates, prices or names.
- No opinion, no trade-off, no admission.
- The same shape as the last five pieces (same opener, same three-part body, same closer).
- It repeats a line the brand already used, or a rejected line in `voice/samples/off/`.
- It sounds like the plugin's own templates ("Talks like a friend who…").

## Sources

- Wikipedia: [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup), including its caveat not to treat the signs alone as the problem.
- [Claudisms](https://claudisms.ai/), a living banlist of AI-writing tells, with Claude-specific entries.
- Plagly: [How to tell if text was written by Claude](https://plagly.ai/blog/how-to-tell-if-text-was-written-by-claude) (hedging, balance, structure posture).
- Falia: [How to spot an AI-built website](https://falia.co/en/insights/web-design/spot-ai-built-website/) (design and template-chrome tells; cites an Economist analysis on Claude's em dashes).
- Wright Mode: [Everything Claude Design makes looks the same](https://wrightmode.substack.com/p/everything-claude-design-makes-looks) (design ban list and fixes).
- Pixel Envy: [The Claude Aesthetic](https://pxlnv.com/linklog/claude-aesthetic/), quoting Kyle Chayka in The New Yorker.
- [ProofAI](https://proofai.in/blog/how-to-tell-if-claude-wrote-a-text) and [Cherryleaf](https://www.cherryleaf.com/2026/02/indicators-that-suggest-something-was-written-by-ai/) on limits of style-based detection.
