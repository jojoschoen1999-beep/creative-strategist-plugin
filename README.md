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

## Start here

Type `/xray` and give it any brand's website: yours, a client's, or one you admire. A few minutes later you get a one-page report on its voice, positioning, competitors, gaps and quick wins, plus three posts in its voice. From there, the plugin can turn it into a full brand workspace.

## Commands

| Command | What it does |
|---|---|
| `/xray <url>` | X-ray any brand from its website |
| `/brand [new\|switch\|list]` | Set up a brand, switch between brands, see what you have |
| `/strategy` | Build or pressure-test the one-page strategy |
| `/voice [build\|check]` | Build the brand's voice skill from real samples, or check a draft |
| `/learn` | Paste what you actually posted: the voice learns from your edits |
| `/brandbook` | Turn the workspace into a brand book (web page and PDF) |
| `/deck` | Turn the strategy into a presentation: storyline first, then slides |
| `/deslop` | Check anything for signs of AI and for sameness, fix what you pick, get human touches to add |

You can also just ask in plain words ("does this sound like us?", "make a brand book for the designer").

## Skills (0.3)

| Skill | What it does |
|---|---|
| `brand-xray` | URL in, shareable one-page report out. Seeds a workspace if it's your brand |
| `brand-intake` | Onboards a brand: reads what exists, interviews you for the gaps |
| `strategy-baseline` | The one-page strategy: audience, insight, positioning, message house, pillars, competitors |
| `voice-builder` | Turns real samples into a voice skill, asks what you always cut, upgrades an existing voice |
| `voice-check` | Scores a draft for voice, channel, strategy, proof, AI tells and freshness |
| `learn-from-edits` | Compares the draft with what you posted and turns repeated changes into rules |
| `brand-book` | A brand book in the brand's colours and fonts, for whoever reads it |
| `strategy-deck` | A ~12-slide strategy presentation, web deck with PDF export, or PowerPoint / Google Slides |
| `de-slop` | The last step on everything: a scanner for AI tells (words, sentence shapes, em dashes, template design) plus an editor's read for hedging and sameness. Fixes what you pick, then asks for the details only you can add |
| `brand-workspace` | The shared rules, the house style and the strategist's personality |

## Nothing leaves looking like AI

Every post, X-ray, brand book and deck goes through `de-slop` before you see it. It checks against a researched list of AI and Claude tells (`skills/de-slop/references/tells.md`), including design tells like the cream-and-terracotta "Claude look", and against your own past posts and rejected lines. Words your brand uses on purpose go in `brands/<brand>/voice/allow.txt`.

The scanner also works on its own:

```bash
python3 skills/de-slop/scripts/scan.py draft.md --against brands/acme/voice/samples
```

## How it talks

Like a sharp strategist friend: direct, a bit dry, plain words, a recommendation instead of a menu. No hype, no jargon. See `skills/brand-workspace/references/personality.md`.

## Install

In Claude Code:

```
/plugin marketplace add <path-or-git-url-of-this-repo>
/plugin install creative-strategist@creative-strategist
```

## Coming next

See [ROADMAP.md](ROADMAP.md).
