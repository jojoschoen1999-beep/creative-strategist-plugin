# creative strategist

a claude plugin that does what i do all day at work: figure out how a brand sounds, what it should say, and then make it say that. over and over. without it starting to sound like a chatbot.

i built it because i kept writing the same brand books, voice guides and strategy decks from scratch (and because at my day job i already turned our brand book into claude skills, so i figured: why not do it once, properly, for any brand). it's free. if you find any bugs, you can keep them <3

## start here

install it (see below), open claude code in any folder and type:

```
/xray https://any-brand.com
```

yours, a client's, a brand you're secretly jealous of. a few minutes later you get a one-page report: how the brand sounds (with real quotes), where it sits next to 3 competitors, where it contradicts itself, 3 quick wins and 3 posts written in its voice.

if it's your brand, the plugin can turn that report into a full brand workspace.

## what's in it

| command | what it does |
|---|---|
| `/xray <url>` | x-ray any brand from its website |
| `/brand` | set up a brand, switch between brands (`new`, `switch`, `list`) |
| `/strategy` | build the one-page strategy, or pressure-test the one you have |
| `/voice` | build the brand's own voice skill from real posts (`build`), or check a draft (`check`) |
| `/learn` | paste what you actually posted after editing the draft. the voice learns from what you changed |
| `/brandbook` | a brand book in the brand's colours & fonts, as a web page and a pdf |
| `/deck` | a strategy deck. storyline first, slides second, like it should be |
| `/deslop` | checks anything for signs of ai, lets you pick what to fix, then asks you for the details only a human would know |

you don't have to remember any of this. "does this sound like us?" or "make a brand book for the designer" works too.

## how it works

every brand gets its own folder:

```
brands/
  acme-coffee/
    brand.md        what the brand is, who it's for, its story
    strategy.md     the one-page strategy
    voice/          the brand's own voice skill, built from real samples
    proof.md        facts you're allowed to say, with sources
    visual.md       colours, fonts, logo, image style
    learnings.md    what worked & what didn't
```

the strategy feeds the voice, the voice feeds every post & deck, and what you learn goes back into the strategy. you set it up once and stop explaining your brand to claude every single time.

## the de-slop step

my biggest pet peeve with ai content is that you can smell it from 3 scrolls away. so before anything leaves the plugin it goes through a last check: a scanner that looks for the usual suspects ("delve", em dashes, "it's not x, it's y", the cream background with the orange accent that every claude-made page somehow has) plus a read for the stuff a scanner can't catch, like hedging or lines any competitor could have written.

it shows you what it found, you pick what to fix, and then it asks you for 3 things it can't make up: a real number, a name, an opinion. that last part is the point. the list of tells (with sources) is in `skills/de-slop/references/tells.md` if you want to go down that rabbit hole.

if your brand says "seamless" on purpose (fair, if you sell zips), add it to `brands/<brand>/voice/allow.txt` and it stops complaining.

the scanner also works on its own, on any text or html file:

```bash
python3 skills/de-slop/scripts/scan.py draft.md
```

## how it talks to you

like a strategist friend who has opinions: direct, a bit dry, plain words. it gives you a recommendation, not a menu of 7 options. no hype, no "let's crush it".

## what it runs & what it reads

so you know exactly what's happening on your machine:

- `/xray` and brand setup read the public pages of the brand you give it, with whatever web tools your claude already has. no logins, no getting around blocks.
- the de-slop scanner is a small python script (`skills/de-slop/scripts/scan.py`) that only reads the files you point it at. no internet, nothing to install.
- the brand book and deck can be saved as pdf with the chrome on your computer, if you have it.
- everything it makes is saved in a `brands/` folder where you're working. nothing gets sent anywhere, and there are no accounts, no tracking, no servers of mine.

## install

in claude code:

```
/plugin marketplace add jojoschoen1999-beep/creative-strategist-plugin
/plugin install creative-strategist@creative-strategist
```

the scanner needs python 3, which your mac already has.

## what's next

more deck types, a post writer, a content calendar & a few other ideas in [ROADMAP.md](ROADMAP.md). if you build something with it or it says something stupid about your brand, tell me: [@zuvielejojos](https://www.instagram.com/zuvielejojos/) on instagram.

bisous, jojo
