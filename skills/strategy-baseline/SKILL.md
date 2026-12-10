---
name: strategy-baseline
description: Build or update a brand's one-page baseline strategy (problem, audience, insight, positioning, proposition, message house, content pillars, competitors and white space, we are / we are not, success metrics) and save it as strategy.md in the brand workspace. Use when the user asks for a brand strategy, positioning, a message house, content pillars, a brand platform, "what should we stand for", "who are we for", or before a first campaign, deck or content plan for a brand that has no strategy yet. Also use to review or pressure-test an existing strategy.
---

# Strategy baseline

The output is **one page** that everything else builds on: posts pick a pillar, decks follow the message house, briefs quote the insight. A long strategy nobody reads is worth less than a short one everyone uses.

## Before you start

1. Load the brand workspace (see the `brand-workspace` skill). You need at least `brand.md`. If there's no workspace, run `brand-intake` first.
2. Read `proof.md` and `learnings.md` if they exist. Every message in the strategy needs proof behind it.
3. If `strategy.md` already exists, you're updating, not starting over. Say what you'd change and why before changing it.

## How to build it

Work through the sections of `../brand-workspace/templates/strategy.md` in this order. The order matters: each step depends on the one before.

1. **Problem.** Ask what the business needs (more sign-ups, higher price, new market) and what the customer's problem is. Write both.
2. **Audience.** Push for one specific person, not "women 25–45". Ask what they're trying to do and what's in the way. If the user has real customer words (reviews, DMs, sales calls, support tickets), use them: they're worth more than any guess.
3. **Competitors.** List 3 to 5, including the "do nothing" or "do it yourself" option. For each, write what it owns in people's heads in a few words. If web search is available, look at their sites and social channels and quote what you find; say what you looked at.
4. **Insight.** Draft 3 options, then pick one with the user. Test each one:
   - Is it about the audience, not the product?
   - Would they recognise themselves in it?
   - Does it open a door the competitors left shut?
   - Bad: "People want quality coffee." Good: "People who work from home buy a fancy coffee machine and then still go out for coffee, because what they're really buying is a reason to leave the house."
5. **Positioning.** Fill the positioning sentence. The frame of reference ("the coffee subscription", "the agency") tells people what to compare you to, so pick it on purpose.
6. **Proposition.** One line, max 10 words, plain language, no slogan polish yet. It's a thought, not a tagline.
7. **Message house.** 3 pillars that hold up the proposition, each with a message and a proof point from `proof.md`. A pillar without proof is a wish: mark it and add the missing proof to open questions.
8. **Content pillars.** 3 to 5 themes the brand posts about again and again, with a mix percentage and example ideas. They come from the message house and from what the audience actually cares about, not only what the brand wants to say.
9. **We are / we are not.** 4 to 6 pairs. The "not" side matters most: it's where the brand gives something up. "We are expert, we are not academic" is useful. "We are good, we are not bad" is not.
10. **Success.** 3 to 5 measurable goals with a baseline. If no baseline exists, say so and suggest how to get one.

## Working with the user

- Ask in small batches (2 to 4 questions), not a 20-question form. Fill what you can from the workspace first and only ask about the gaps.
- Offer options with a recommendation instead of blank questions: "Your audience could be A, B or C. I'd go with B because…".
- Disagree when it matters. If the strategy tries to please everyone, has no trade-off, or the insight is really a product feature, say so plainly and suggest a sharper version.
- Mark guesses. Anything you inferred without evidence goes under open questions.

## Pressure test (run before saving)

Check the draft against these and fix what fails:

- [ ] Could a competitor put their name on this strategy without changing a word? If yes, it's too generic.
- [ ] Is there a real trade-off (an audience, a tone or a promise the brand says no to)?
- [ ] Does every pillar have proof from `proof.md`?
- [ ] Is the insight about people, not the product?
- [ ] Is the proposition understandable by someone outside the industry?
- [ ] Does it fit on one page?
- [ ] Is it written in plain words, with no strategy jargon ("leverage", "best-in-class", "omnichannel", "solutions")?

## Save and hand off

- Write `brands/<slug>/strategy.md` with today's date and status `draft`. Change the status to `agreed` only when the user says so.
- Add a dated line to `learnings.md` for any decision the user made along the way ("chose B2C over B2B for 2027").
- If the brand has no voice skill yet, suggest `voice-builder` next: the voice should follow the "we are / we are not" table.
