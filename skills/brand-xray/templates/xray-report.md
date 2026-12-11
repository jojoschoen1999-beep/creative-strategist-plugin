# Template: the X-ray report

The page to fill for the X-ray report. Copy everything inside the code block below into a new `.html` file, replace each `{{placeholder}}`, and save it where the skill says. It's one self-contained page: no external requests, light and dark mode, print styles.

````html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>Brand X-ray: {{BRAND}}</title>
<style>
  /* Creative Strategist house style. Self-contained: no external requests.
     --accent is the brand's main colour. It is only ever used as a FILL behind or under ink
     (dots, markers, highlight), so it works whether the colour is light or dark. */
  :root {
    --accent: #8A877D; /* brand main colour; neutral if none found */
    --bg: #FBFBFA;
    --ink: #0E0E0C;
    --ink-2: #57564F;
    --ink-3: #9A988F;
    --line: #E7E6E1;
    --panel: #F2F1EE;
    --sans: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif; /* brand body font first, if found */
    --display: var(--sans); /* brand headline font first, if found */
    --mono: ui-monospace, Menlo, Consolas, monospace; /* sources only */
  }
  @media (prefers-color-scheme: dark) {
    :root { --bg: #0F0F0E; --ink: #F3F2EE; --ink-2: #B4B2AA; --ink-3: #6F6D66; --line: #262623; --panel: #181816; }
  }
  * { box-sizing: border-box; }
  html { -webkit-text-size-adjust: 100%; }
  body { margin: 0; background: var(--bg); color: var(--ink); font: 400 16px/1.55 var(--sans); font-feature-settings: "ss01", "cv11"; -webkit-font-smoothing: antialiased; }
  .wrap { max-width: 1120px; margin: 0 auto; padding: 0 40px; }
  .label { font: 400 13px/1.4 var(--sans); color: var(--ink-3); }

  /* top bar */
  .bar { display: flex; justify-content: space-between; align-items: center; padding: 22px 0; border-bottom: 1px solid var(--line); }
  .bar .tag { display: inline-flex; align-items: center; gap: 10px; color: var(--ink); }
  .dot { width: 9px; height: 9px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 0 1px color-mix(in srgb, var(--ink) 18%, transparent); display: inline-block; }

  /* hero */
  .hero { padding: 96px 0 64px; }
  h1 { font: 600 clamp(56px, 10vw, 132px)/.92 var(--display); letter-spacing: -.045em; margin: 0 0 40px; }
  .verdict { font: 400 clamp(22px, 2.6vw, 30px)/1.3 var(--sans); letter-spacing: -.015em; max-width: 30ch; margin: 0; color: var(--ink); }

  /* summary strip */
  .strip { display: grid; grid-template-columns: repeat(4, 1fr); border-top: 1px solid var(--ink); border-bottom: 1px solid var(--line); }
  .strip > div { padding: 20px 24px 22px 0; }
  .strip > div + div { padding-left: 24px; border-left: 1px solid var(--line); }
  .strip .v { font: 500 22px/1.2 var(--sans); letter-spacing: -.02em; margin-top: 8px; }

  /* sections: label column + content */
  section { display: grid; grid-template-columns: 220px 1fr; gap: 40px; padding: 72px 0; border-bottom: 1px solid var(--line); }
    section > header h2 { font: 600 15px/1.3 var(--sans); letter-spacing: -.005em; margin: 2px 0 0; }
  .lede { font: 400 clamp(24px, 2.6vw, 32px)/1.25 var(--sans); letter-spacing: -.02em; margin: 0 0 40px; max-width: 26ch; }

  /* voice traits: one row each, trait left, quote right */
  .trait { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.4fr); column-gap: 40px; padding: 22px 0 24px; border-top: 1px solid var(--line); }
  .trait h3 { font: 600 17px/1.3 var(--sans); letter-spacing: -.01em; margin: 0 0 4px; }
  .trait p { margin: 0; color: var(--ink-2); font-size: 15px; }
  .trait q { display: block; font: 400 21px/1.35 var(--sans); letter-spacing: -.015em; quotes: "\201C" "\201D"; }
  .trait .src { margin-top: 10px; }

  /* sliders */
  .sliders { display: grid; gap: 0; }
  .s { display: grid; grid-template-columns: 96px 1fr 96px 36px; align-items: center; gap: 18px; padding: 18px 0 14px; border-top: 1px solid var(--line); }
  .s .l { text-align: right; font-size: 14px; color: var(--ink-2); }
  .s .r { font-size: 14px; color: var(--ink-2); }
  .s .val { font: 400 13px/1 var(--sans); color: var(--ink-3); text-align: right; font-variant-numeric: tabular-nums; }
  .track { position: relative; height: 18px; }
  .track::before { content: ""; position: absolute; left: 0; right: 0; top: 50%; height: 1px; background: var(--line); background-image: linear-gradient(90deg, var(--ink-3) 1px, transparent 1px); background-size: 25% 100%; }
  .track::after { content: ""; position: absolute; top: 50%; left: calc(var(--v) * 1%); width: 14px; height: 14px; margin: -7px 0 0 -7px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 0 1.5px var(--ink); }
  .s .why { grid-column: 2 / 4; font-size: 13.5px; color: var(--ink-3); margin-top: -2px; }

  /* positioning */
  .pos { font: 400 clamp(26px, 3vw, 38px)/1.25 var(--sans); letter-spacing: -.025em; margin: 0 0 28px; max-width: 24ch; }
  .pos b { font-weight: 400; background: linear-gradient(transparent 62%, color-mix(in srgb, var(--accent) 55%, transparent) 62%, color-mix(in srgb, var(--accent) 55%, transparent) 94%, transparent 94%); }
  .duo { display: grid; grid-template-columns: 1fr 1fr; gap: 48px; border-top: 1px solid var(--line); padding-top: 24px; }
  .duo p { color: var(--ink-2); margin: 0; }

  /* table */
  table { width: 100%; border-collapse: collapse; }
  th { text-align: left; padding: 0 24px 12px 0; border-bottom: 1px solid var(--ink); font: 400 13px/1.4 var(--sans); color: var(--ink-3); }
  td { padding: 20px 24px 20px 0; border-bottom: 1px solid var(--line); vertical-align: top; font-size: 15px; }
  td:first-child { font-weight: 600; white-space: nowrap; }
  td.quote { color: var(--ink-2); }

  /* gaps */
  .rows { list-style: none; margin: 0; padding: 0; counter-reset: r; }
  .rows li { padding: 20px 0; border-top: 1px solid var(--line); }
  .rows h3 { font: 600 17px/1.35 var(--sans); letter-spacing: -.01em; margin: 0 0 4px; }
  .rows p { margin: 0; color: var(--ink-2); }

  /* wins */
  .wins { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; }
  .win { border-top: 1px solid var(--ink); padding-top: 18px; }
  .win h3 { font: 600 18px/1.3 var(--sans); letter-spacing: -.015em; margin: 14px 0 8px; }
  .win p { margin: 0; color: var(--ink-2); font-size: 15px; }

  /* posts */
  .posts { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
  .post { background: var(--panel); border-radius: 14px; padding: 20px; display: flex; flex-direction: column; min-height: 220px; }
  .post .who { display: flex; align-items: center; gap: 10px; font: 600 13.5px/1 var(--sans); margin-bottom: 18px; }
  .post .who .dot { width: 22px; height: 22px; }
  .post .who .label { margin-left: auto; }
  .post .body { white-space: pre-line; font-size: 16px; line-height: 1.5; flex: 1; }
  .post .why { margin-top: 18px; }

  footer { display: grid; grid-template-columns: 220px 1fr; gap: 40px; padding: 48px 0 80px; }
  footer ul { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 32px; }
  footer li { font: 400 12.5px/1.9 var(--mono); color: var(--ink-3); overflow-wrap: anywhere; }
  footer .made { grid-column: 2; font-size: 13px; color: var(--ink-3); }

  @media (max-width: 860px) {
    .wrap { padding: 0 22px; }
    section, footer { grid-template-columns: 1fr; gap: 20px; padding: 52px 0; }
    footer .made { grid-column: 1; }
    .trait, .duo { grid-template-columns: 1fr; }
    .trait q { margin-top: 14px; }
    .wins, .posts { grid-template-columns: 1fr; }
    .strip { grid-template-columns: 1fr 1fr; }
    .strip > div:nth-child(3) { padding-left: 0; border-left: 0; }
    .strip > div:nth-child(n+3) { border-top: 1px solid var(--line); }
    .s { grid-template-columns: 64px 1fr 64px; }
    .s .val { display: none; }
    footer ul { columns: 1; }
  }
  @media print {
    :root { --bg: #fff; }
    * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .hero { padding-top: 48px; }
    section { break-inside: avoid; padding: 40px 0; }
  }
</style>
</head>
<body>
<div class="wrap">

  <div class="bar label">
    <span class="tag"><span class="dot"></span>Brand X-ray</span>
    <span>{{DOMAIN}}, {{DATE, e.g. 10 December 2026}}</span>
  </div>

  <div class="hero">
    <h1>{{BRAND}}</h1>
    <!-- One sentence, plain. No highlighted words. -->
    <p class="verdict">{{The most interesting thing we found.}}</p>
  </div>

  <!-- Four facts at a glance -->
  <div class="strip">
    <div><div class="label">Sounds like</div><div class="v">{{2–4 words}}</div></div>
    <div><div class="label">Repeats most</div><div class="v">{{"word" ×N}}</div></div>
    <div><div class="label">Biggest gap</div><div class="v">{{2–4 words}}</div></div>
    <div><div class="label">Pages read</div><div class="v">{{N}}</div></div>
  </div>

  <section>
    <header><h2>The voice</h2></header>
    <div>
      <p class="lede">{{How the brand sounds, described as a person.}}</p>
      <div class="traits">
        <div class="trait">
          <div><h3>{{Trait name}}</h3><p>{{What it is, in one line.}}</p></div>
          <div><q>{{exact quote}}</q><div class="label src">{{Source page}}</div></div>
        </div>
        <!-- 5 traits -->
      </div>
    </div>
  </section>

  <section>
    <header><h2>Where it sits</h2></header>
    <div class="sliders">
      <!-- --v from 0 (left word) to 100 (right word); put the same number in .val -->
      <div class="s"><span class="l">Formal</span><div class="track" style="--v:{{0-100}}"></div><span class="r">Casual</span><span class="val">{{n}}</span><span class="why">{{one-line reason}}</span></div>
      <div class="s"><span class="l">Serious</span><div class="track" style="--v:{{0-100}}"></div><span class="r">Playful</span><span class="val">{{n}}</span><span class="why">{{one-line reason}}</span></div>
      <div class="s"><span class="l">Plain</span><div class="track" style="--v:{{0-100}}"></div><span class="r">Ornate</span><span class="val">{{n}}</span><span class="why">{{one-line reason}}</span></div>
      <div class="s"><span class="l">Modest</span><div class="track" style="--v:{{0-100}}"></div><span class="r">Bold</span><span class="val">{{n}}</span><span class="why">{{one-line reason}}</span></div>
      <div class="s"><span class="l">Expert</span><div class="track" style="--v:{{0-100}}"></div><span class="r">Everyday</span><span class="val">{{n}}</span><span class="why">{{one-line reason}}</span></div>
      <div class="s"><span class="l">Warm</span><div class="track" style="--v:{{0-100}}"></div><span class="r">Cool</span><span class="val">{{n}}</span><span class="why">{{one-line reason}}</span></div>
    </div>
  </section>

  <section>
    <header><h2>How it comes across</h2></header>
    <div>
      <p class="pos">For <b>{{audience}}</b> who {{need}}, {{BRAND}} is <b>{{the frame of reference}}</b> that {{benefit}}.</p>
      <div class="duo">
        <div><div class="label">How sharp</div><p style="margin-top:10px">{{Could a competitor say the same? One or two lines.}}</p></div>
        <div><div class="label">Known for</div><p style="margin-top:10px">{{"word" appears N times on M pages. Does it land?}}</p></div>
      </div>
    </div>
  </section>

  <section>
    <header><h2>Next to the competition</h2></header>
    <table>
      <thead><tr><th>Brand</th><th>Their promise</th><th>How {{BRAND}} differs</th></tr></thead>
      <tbody>
        <tr><td>{{Competitor}}</td><td class="quote">“{{their homepage line}}”</td><td>{{difference, or "it doesn't, yet"}}</td></tr>
      </tbody>
    </table>
  </section>

  <section>
    <header><h2>Gaps</h2></header>
    <ol class="rows">
      <li><div><h3>{{Gap in a few words}}</h3><p>{{What we saw, and where.}}</p></div></li>
    </ol>
  </section>

  <section>
    <header><h2>Quick wins</h2></header>
    <div class="wins">
      <div class="win"><div class="label">This week, 1</div><h3>{{The change}}</h3><p>{{Why, tied to a gap or strength.}}</p></div>
      <div class="win"><div class="label">This week, 2</div><h3>{{The change}}</h3><p>{{Why}}</p></div>
      <div class="win"><div class="label">This week, 3</div><h3>{{The change}}</h3><p>{{Why}}</p></div>
    </div>
  </section>

  <section>
    <header><h2>Three posts in their voice</h2></header>
    <div class="posts">
      <div class="post">
        <div class="who"><span class="dot"></span>{{handle}}<span class="label">{{channel}}</span></div>
        <div class="body">{{post text}}</div>
        <div class="label why">Shows: {{trait}}</div>
      </div>
    </div>
  </section>

  <footer>
    <div class="label">Sources, {{N}} pages</div>
    <ul><li>{{page address}}</li></ul>
    <div class="made">Quotes are exact and short. Everything else is our reading of public pages on {{DATE}}. Made with Creative Strategist.</div>
  </footer>

</div>
</body>
</html>
````
