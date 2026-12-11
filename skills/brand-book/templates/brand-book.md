# Template: the brand book

The page to fill for the brand book. Copy everything inside the code block below into a new `.html` file, replace each `{{placeholder}}`, and save it where the skill says. It's one self-contained page: no external requests, light and dark mode, print styles.

````html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{{BRAND}} brand book</title>
<style>
  /* Creative Strategist house style, dressed in the brand: set --accent, --display and --text from visual.md.
     Keep the fallback stacks. --accent is only used as a FILL (dots, markers, swatches), so any colour works.
     Self-contained: no external requests. */
  :root {
    --accent: #8A877D; /* brand main colour; neutral if none */
    --bg: #FBFBFA;
    --ink: #0E0E0C;
    --ink-2: #57564F;
    --ink-3: #9A988F;
    --line: #E7E6E1;
    --panel: #F2F1EE;
    --display: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif; /* brand headline font first */
    --text: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif;       /* brand body font first */
    
  }
  @media (prefers-color-scheme: dark) {
    :root { --bg: #0F0F0E; --ink: #F3F2EE; --ink-2: #B4B2AA; --ink-3: #6F6D66; --line: #262623; --panel: #181816; }
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--ink); font: 400 16px/1.6 var(--text); -webkit-font-smoothing: antialiased; }
  .wrap { max-width: 1120px; margin: 0 auto; padding: 0 40px; }
  .label { font: 400 13px/1.4 var(--text); color: var(--ink-3); }
  .dot { width: 9px; height: 9px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 0 1px color-mix(in srgb, var(--ink) 18%, transparent); display: inline-block; }
  mark { color: inherit; background: linear-gradient(transparent 60%, color-mix(in srgb, var(--accent) 55%, transparent) 60%, color-mix(in srgb, var(--accent) 55%, transparent) 93%, transparent 93%); }

  .bar { display: flex; justify-content: space-between; align-items: center; padding: 22px 0; border-bottom: 1px solid var(--line); }
  .bar .tag { display: inline-flex; align-items: center; gap: 10px; color: var(--ink); }
  .draft { border: 1px solid var(--ink-3); border-radius: 99px; padding: 3px 9px; margin-left: 8px; }

  .cover { min-height: min(78vh, 760px); display: flex; flex-direction: column; justify-content: flex-end; padding: 96px 0 56px; border-bottom: 1px solid var(--ink); }
  h1 { font: 600 clamp(64px, 12vw, 160px)/.9 var(--display); letter-spacing: -.045em; margin: 0 0 36px; }
  .cover p { font: 400 clamp(22px, 2.6vw, 30px)/1.3 var(--display); letter-spacing: -.015em; max-width: 30ch; margin: 0 0 56px; }
  .toc { display: grid; grid-template-columns: repeat(5, 1fr); border-top: 1px solid var(--line); }
  .toc span { padding: 16px 0 0; color: var(--ink); text-decoration: none; font-size: 14px; }
  
  section.chapter { display: grid; grid-template-columns: 220px 1fr; gap: 40px; padding: 88px 0; border-bottom: 1px solid var(--line); }
  section.chapter > header { position: sticky; top: 24px; align-self: start; }
  section.chapter > header h2 { font: 500 15px/1.3 var(--display); margin: 6px 0 0; }
  .lede { font: 400 clamp(26px, 3vw, 38px)/1.22 var(--display); letter-spacing: -.025em; margin: 0 0 48px; max-width: 26ch; }
  h3 { margin: 56px 0 16px; }
  h3:first-child { margin-top: 0; }
  p { margin: 0 0 14px; }
  .muted { color: var(--ink-2); }

  .statement { font: 400 clamp(24px, 2.6vw, 32px)/1.3 var(--display); letter-spacing: -.02em; margin: 0; max-width: 30ch; }

  .house { border: 1px solid var(--line); border-radius: 14px; overflow: hidden; }
  .house .roof { padding: 26px 24px; text-align: center; font: 500 22px/1.3 var(--display); letter-spacing: -.015em; border-bottom: 1px solid var(--line); }
  .house .roof .dot { margin-right: 10px; vertical-align: 3px; }
  .house .pillars { display: grid; grid-template-columns: repeat(3, 1fr); }
  .house .pillar { padding: 22px 24px; border-right: 1px solid var(--line); }
  .house .pillar:last-child { border-right: 0; }
  .house .pillar b { display: block; font: 600 16px/1.3 var(--display); margin-bottom: 6px; }
  .house .pillar p { color: var(--ink-2); font-size: 15px; margin: 0; }
  .house .pillar .label { margin-top: 14px; }
  .house .base { border-top: 1px solid var(--line); padding: 14px; text-align: center; background: var(--panel); }

  .cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; }
  .col { border-top: 1px solid var(--ink); padding-top: 16px; }
  .col b { display: block; font: 600 17px/1.3 var(--display); margin: 10px 0 6px; }
  .col p { color: var(--ink-2); font-size: 15px; margin: 0; }

  table { width: 100%; border-collapse: collapse; }
  th { text-align: left; padding: 0 24px 12px 0; border-bottom: 1px solid var(--ink); font: 400 13px/1.4 var(--text); color: var(--ink-3); }
  td { padding: 16px 24px 16px 0; border-bottom: 1px solid var(--line); vertical-align: top; font-size: 15px; }

  .rule { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.3fr); gap: 40px; padding: 22px 0; border-top: 1px solid var(--line); }
  .rule b { display: block; font: 600 17px/1.3 var(--display); margin-bottom: 4px; }
  .rule p { color: var(--ink-2); margin: 0; font-size: 15px; }
  .rule q { font: 400 20px/1.4 var(--display); letter-spacing: -.01em; quotes: "\201C" "\201D"; }

  .words { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }
  .chips span { display: inline-block; padding: 6px 12px; margin: 0 6px 8px 0; border-radius: 99px; background: var(--panel); font-size: 14px; }
  .chips.dont span { background: none; border: 1px solid var(--line); color: var(--ink-3); text-decoration: line-through; }

  .ba { display: grid; grid-template-columns: 1fr 1fr; border-top: 1px solid var(--line); }
  .ba > div { padding: 20px 24px 22px 0; }
  .ba > div + div { padding-left: 24px; border-left: 1px solid var(--line); }
  .ba .before p { color: var(--ink-3); margin: 8px 0 0; }
  .ba .after p { font: 400 18px/1.45 var(--display); margin: 8px 0 0; }
  .ba .after .label { color: var(--ink); }

  .swatches { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 16px; }
  .swatch .chip { aspect-ratio: 4 / 3; border-radius: 12px; box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--ink) 10%, transparent); }
  .swatch b { display: block; font: 600 15px/1.3 var(--display); margin: 12px 0 2px; }
  .swatch .label { text-transform: none; }
  .swatch p { color: var(--ink-2); font-size: 14px; margin: 6px 0 0; }

  .types { display: grid; grid-template-columns: 1fr 1fr; gap: 32px; }
  .type { border-top: 1px solid var(--ink); padding-top: 16px; }
  .type .aa { font-size: 88px; line-height: 1; letter-spacing: -.03em; margin: 10px 0 14px; }
  .type b { display: block; font: 600 16px/1.3 var(--display); }
  .type p { color: var(--ink-2); font-size: 15px; margin: 4px 0 0; }

  footer { display: grid; grid-template-columns: 220px 1fr; gap: 40px; padding: 48px 0 80px; color: var(--ink-3); font-size: 13px; }

  @media (max-width: 860px) {
    .wrap { padding: 0 22px; }
    section.chapter, footer { grid-template-columns: 1fr; gap: 20px; padding: 56px 0; }
    section.chapter > header { position: static; }
    .toc { grid-template-columns: repeat(3, 1fr); }
    .house .pillars, .cols, .types, .words { grid-template-columns: 1fr; }
    .house .pillar { border-right: 0; border-bottom: 1px solid var(--line); }
    .rule, .ba { grid-template-columns: 1fr; gap: 8px; }
    .ba > div + div { padding-left: 0; border-left: 0; border-top: 1px dashed var(--line); }
  }
  @media print {
    :root { --bg: #fff; }
    * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .cover { min-height: 0; height: 96vh; break-after: page; }
    section.chapter { break-before: page; border: 0; padding-top: 24px; }
    section.chapter > header { position: static; }
    .rule, .ba, .swatch, .house, .col, .type, tr { break-inside: avoid; }
  }
</style>
</head>
<body>
<div class="wrap">

  <div class="bar label">
    <span class="tag"><span class="dot"></span>Brand book<!-- <span class="draft">Draft</span> --></span>
    <span>v{{VERSION}}, {{DATE}}, for {{reader, e.g. the team}}</span>
  </div>

  <div class="cover">
    <h1>{{BRAND}}</h1>
    <p>{{One-sentence description from brand.md.}}</p>
    <nav class="toc">
      <span>Who we are</span>
      <span>Strategy</span>
      <span>Voice</span>
      <span>Look</span>
      <span>Proof</span>
    </nav>
  </div>

  <section class="chapter" id="who">
    <header><h2>Who we are</h2></header>
    <div>
      <p class="lede">{{Origin story in 2–4 sentences, real details.}}</p>
      <h3 class="label">Who it's for</h3>
      <p class="statement">{{One specific person, from strategy.md.}}</p>
    </div>
  </section>

  <section class="chapter" id="strategy">
    <header><h2>Strategy on a page</h2></header>
    <div>
      <h3 class="label">The insight</h3>
      <p class="lede">{{Insight}}</p>
      <h3 class="label">Positioning</h3>
      <p class="statement">For <mark>{{audience}}</mark> who {{need}}, {{BRAND}} is <mark>{{the frame}}</mark> that {{benefit}}, because {{reason to believe}}.</p>
      <h3 class="label">Message house</h3>
      <div class="house">
        <div class="roof"><span class="dot"></span>{{Proposition}}</div>
        <div class="pillars">
          <div class="pillar"><b>{{Pillar}}</b><p>{{Message}}</p><div class="label">Proof: {{proof}}</div></div>
          <!-- 3 pillars -->
        </div>
        <div class="base label">{{Values / personality}}</div>
      </div>
      <h3 class="label">What we talk about</h3>
      <div class="cols">
        <div class="col"><div class="label">{{share of mix, e.g. 30%}}</div><b>{{Content pillar}}</b><p>{{Why the audience cares. Example idea.}}</p></div>
        <!-- 3 to 5 -->
      </div>
      <h3 class="label">We are / we are not</h3>
      <table>
        <thead><tr><th>We are</th><th>We are not</th></tr></thead>
        <tbody><tr><td>{{…}}</td><td class="muted">{{…}}</td></tr></tbody>
      </table>
    </div>
  </section>

  <section class="chapter" id="voice">
    <header><h2>How we sound</h2></header>
    <div>
      <p class="lede">{{The voice as a person, 1–2 sentences.}}</p>
      <h3 class="label">The rules</h3>
      <div class="rule"><div><b>{{Rule}}</b><p>{{One-line explanation}}</p></div><q>{{real example}}</q></div>
      <!-- 5 to 8 rules -->
      <h3 class="label">Words</h3>
      <div class="words">
        <div><p class="muted">We say</p><div class="chips">{{<span>word</span> …}}</div></div>
        <div><p class="muted">We don't say</p><div class="chips dont">{{<span>word</span> …}}</div></div>
      </div>
      <h3 class="label">Not this, this</h3>
      <div class="ba"><div class="before"><div class="label">Not this</div><p>{{generic version}}</p></div><div class="after"><div class="label">This</div><p>{{on-voice version}}</p></div></div>
      <!-- 3 pairs -->
      <h3 class="label">Per channel</h3>
      <div class="cols">
        <div class="col"><div class="label">{{Channel}}</div><b>{{Length, shape}}</b><p>{{Structure, formatting, what to avoid.}}</p></div>
      </div>
    </div>
  </section>

  <section class="chapter" id="look">
    <header><h2>How we look</h2></header>
    <div>
      <p class="lede">{{The visual idea in one sentence.}}</p>
      <h3 class="label">Colour</h3>
      <div class="swatches">
        <div class="swatch"><div class="chip" style="background:{{#hex}}"></div><b>{{Name}}</b><div class="label">{{#HEX}}, rgb {{r, g, b}}</div><p>{{Use}}</p></div>
        <!-- one per colour -->
      </div>
      <h3 class="label">Type</h3>
      <div class="types">
        <div class="type"><div class="label">{{Role, e.g. Headlines}}</div><div class="aa" style="font-family: {{font stack}}">Aa</div><b>{{Font name}}</b><p>{{Rules}}</p></div>
      </div>
      <h3 class="label">Do / don't</h3>
      <table>
        <thead><tr><th>Do</th><th>Don't</th></tr></thead>
        <tbody><tr><td>{{…}}</td><td class="muted">{{…}}</td></tr></tbody>
      </table>
    </div>
  </section>

  <section class="chapter" id="proof">
    <header><h2>What we can say</h2></header>
    <div>
      <p class="lede">Facts we can use in public. If it's not here, check before you say it.</p>
      <table>
        <thead><tr><th>Claim</th><th>How to say it</th><th>Source</th></tr></thead>
        <tbody><tr><td>{{…}}</td><td>{{…}}</td><td class="muted">{{…}}</td></tr></tbody>
      </table>
    </div>
  </section>

  <footer>
    <div class="label">{{BRAND}}, v{{VERSION}}</div>
    <div>{{DATE}}. Questions: {{contact, if given}}. Made with Creative Strategist.</div>
  </footer>

</div>
</body>
</html>
````
