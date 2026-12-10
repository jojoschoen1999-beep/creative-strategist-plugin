# Creative Strategist

A Claude plugin that works like a creative strategist for any brand. It learns the brand once, then keeps everything you make on strategy and on voice.

## How it works

Everything starts from one **brand workspace**, a folder per brand in your working folder:

```
brands/
  acme-coffee/
    brand.md        what the brand is, who it's for, its story
    strategy.md     the one-page baseline strategy
    voice/          the brand's own voice skill, built from real samples
    proof.md        facts you're allowed to say, with sources
    visual.md       colours, fonts, logo, image style
    learnings.md    what worked and what didn't
```

Strategy feeds the voice, the voice feeds every post and deck, and results feed back into the strategy.

## Skills in this version (0.1.1)

| Skill | What it does | Try saying |
|---|---|---|
| `brand-intake` | Onboards a brand: reads its website, posts and documents, interviews you, fills the workspace | "Set up a new brand: Acme Coffee, here's the site" |
| `strategy-baseline` | Builds the one-page strategy: audience, insight, positioning, message house, content pillars, competitors | "Build a baseline strategy for Acme" |
| `voice-builder` | Turns 10 to 30 real samples into a full voice skill, tests it with you, and can install it | "Build our brand voice from these posts" |
| `voice-check` | Scores a draft for voice, channel fit, strategy, proof and AI tells, with line-by-line rewrites | "Does this post sound like us?" |
| `brand-workspace` | The shared rules every other skill uses to find and update the workspace | (used automatically) |

Recommended first run: `brand-intake` → `strategy-baseline` → `voice-builder` → write something → `voice-check`.

## Install

In Claude Code:

```
/plugin marketplace add <path-or-git-url-of-this-repo>
/plugin install creative-strategist@creative-strategist
```

## Coming next

See [ROADMAP.md](ROADMAP.md).
