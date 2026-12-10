# Template: the strategy deck

The page to fill for the strategy deck. Copy everything inside the code block below into a new `.html` file, replace each `{{placeholder}}`, and save it where the skill says. It's one self-contained page: no external requests, light and dark mode, print styles.

````html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{BRAND}} strategy</title>
<style>
  /* Creative Strategist house style, dressed in the brand: set --accent, --display, --text from visual.md.
     --accent is only used as a FILL (dots, markers), so any colour works. Self-contained: no external requests. */
  :root {
    --accent: #8A877D; /* brand main colour; neutral if none */
    --bg: #FBFBFA;
    --ink: #0E0E0C;
    --ink-2: #57564F;
    --ink-3: #9A988F;
    --line: #E7E6E1;
    --panel: #F2F1EE;
    --display: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif;
    --text: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif;
    
  }
  * { box-sizing: border-box; }
  html, body { margin: 0; height: 100%; background: #0B0B0A; }
  body { font-family: var(--text); color: var(--ink); overflow: hidden; -webkit-font-smoothing: antialiased; }

  /* Every slide is designed at 1280 × 720 and scaled to fit. */
  .deck { position: fixed; inset: 0; }
  .slide { position: absolute; left: 50%; top: 50%; width: 1280px; height: 720px; padding: 56px 72px 48px; background: var(--bg); display: none; flex-direction: column; overflow: hidden; }
  .slide.active { display: flex; }
  .slide.dark { --bg: #0E0E0C; --ink: #F3F2EE; --ink-2: #B4B2AA; --ink-3: #75736C; --line: #2A2A27; --panel: #1A1A18; color: var(--ink); }
  .slide .notes { display: none; }

  .label { font: 400 16px/1.4 var(--text); color: var(--ink-3); }
  .dot { width: 11px; height: 11px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 0 1px color-mix(in srgb, var(--ink) 20%, transparent); display: inline-block; }
  mark { color: inherit; background: linear-gradient(transparent 60%, color-mix(in srgb, var(--accent) 60%, transparent) 60%, color-mix(in srgb, var(--accent) 60%, transparent) 93%, transparent 93%); }

  .top { display: flex; justify-content: space-between; align-items: center; padding-bottom: 18px; border-bottom: 1px solid var(--line); }
  .top .tag { display: inline-flex; align-items: center; gap: 10px; color: var(--ink); }
  .body { flex: 1; display: flex; flex-direction: column; padding-top: 44px; min-height: 0; }

  h1 { font: 600 132px/.9 var(--display); letter-spacing: -.045em; margin: auto 0 28px; }
  h2 { font: 500 46px/1.08 var(--display); letter-spacing: -.03em; margin: 0 0 44px; max-width: 22ch; }
  p, li, td { font-size: 22px; line-height: 1.45; }
  p { margin: 0 0 14px; }
  .muted { color: var(--ink-2); }

  /* layouts */
  .statement h2 { font-size: 76px; line-height: 1.02; letter-spacing: -.04em; max-width: 18ch; margin: auto 0; }
  .split { display: grid; grid-template-columns: 1fr 1fr; gap: 56px; }
  .split > div { border-top: 1px solid var(--ink); padding-top: 18px; }
  .split .label { margin-bottom: 12px; }
  .cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; }
  .col { border-top: 1px solid var(--ink); padding-top: 18px; }
  .col b { display: block; font: 600 24px/1.2 var(--display); letter-spacing: -.015em; margin: 12px 0 8px; }
  .col p { font-size: 19px; color: var(--ink-2); margin: 0; }
  .quote { font: 400 58px/1.12 var(--display); letter-spacing: -.035em; max-width: 20ch; margin: auto 0; quotes: "\201C" "\201D"; }
  table { width: 100%; border-collapse: collapse; }
  th { text-align: left; padding: 0 28px 12px 0; border-bottom: 1px solid var(--ink); font: 400 16px/1.4 var(--text); color: var(--ink-3); }
  td { padding: 18px 28px 18px 0; border-bottom: 1px solid var(--line); vertical-align: top; font-size: 20px; }
  td:first-child { font-weight: 600; }
  .house { border: 1px solid var(--line); border-radius: 16px; overflow: hidden; }
  .house .roof { padding: 22px; text-align: center; font: 500 28px/1.25 var(--display); letter-spacing: -.02em; border-bottom: 1px solid var(--line); }
  .house .roof .dot { margin-right: 12px; vertical-align: 4px; }
  .house .pillars { display: grid; grid-template-columns: repeat(3, 1fr); }
  .house .pillar { padding: 22px 24px; border-right: 1px solid var(--line); }
  .house .pillar:last-child { border-right: 0; }
  .house .pillar b { display: block; font: 600 22px/1.25 var(--display); margin-bottom: 6px; }
  .house .pillar p { font-size: 18px; color: var(--ink-2); margin: 0; }
  .house .pillar .label { font-size: 12px; margin-top: 14px; }
  .house .base { border-top: 1px solid var(--line); padding: 14px; text-align: center; background: var(--panel); }

  .foot { display: flex; justify-content: space-between; padding-top: 16px; }

  /* controls */
  .hud { position: fixed; bottom: 14px; right: 18px; font: 12px/1 var(--text); color: #8a8a84; user-select: none; }
  .hud button { background: none; border: 1px solid #3a3a36; color: #ddd; border-radius: 6px; padding: 6px 10px; margin-left: 6px; cursor: pointer; font: inherit; }

  @media print {
    @page { size: 1280px 720px; margin: 0; }
    html, body { background: none; overflow: visible; height: auto; }
    .deck { position: static; }
    .slide { display: flex !important; position: relative; left: auto; top: auto; transform: none !important; break-after: page; }
    .hud { display: none; }
    * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  }
</style>
</head>
<body>
<div class="deck">

  <!-- COVER -->
  <section class="slide">
    <div class="top label"><span class="tag"><span class="dot"></span>{{BRAND}} strategy</span><span>{{DATE}}</span></div>
    <div class="body">
      <h1>{{Deck title}}</h1>
      <p class="muted">{{For whom, and what we need from them}}</p>
    </div>
    <aside class="notes">{{What to say}}</aside>
  </section>

  <!-- STATEMENT: one big sentence. Mark 2–4 key words with <mark>. -->
  <section class="slide">
    <div class="top label"><span>{{The problem}}</span><span>{{BRAND}}</span></div>
    <div class="body statement"><h2>{{Headline that states the point, with <mark>key words</mark>}}</h2></div>
    <aside class="notes">{{…}}</aside>
  </section>

  <!-- SPLIT: headline + two halves -->
  <section class="slide">
    <div class="top label"><span>{{Who it's for}}</span><span>{{BRAND}}</span></div>
    <div class="body">
      <h2>{{Headline that states the point}}</h2>
      <div class="split">
        <div><div class="label">{{Label}}</div><p>{{Left}}</p></div>
        <div><div class="label">{{Label}}</div><p class="muted">{{Right}}</p></div>
      </div>
    </div>
    <aside class="notes">{{…}}</aside>
  </section>

  <!-- QUOTE: the insight (dark) -->
  <section class="slide dark">
    <div class="top label"><span>What we learned</span><span>{{BRAND}}</span></div>
    <div class="body"><q class="quote">{{Insight}}</q></div>
    <aside class="notes">{{…}}</aside>
  </section>

  <!-- TABLE: competition -->
  <section class="slide">
    <div class="top label"><span>The competition</span><span>{{BRAND}}</span></div>
    <div class="body">
      <h2>{{Headline: the gap nobody fills}}</h2>
      <table>
        <thead><tr><th>Brand</th><th>Owns</th><th>Misses</th></tr></thead>
        <tbody><tr><td>{{…}}</td><td>{{…}}</td><td class="muted">{{…}}</td></tr></tbody>
      </table>
    </div>
    <aside class="notes">{{…}}</aside>
  </section>

  <!-- PROPOSITION: alone (dark) -->
  <section class="slide dark">
    <div class="top label"><span>What people should remember</span><span>{{BRAND}}</span></div>
    <div class="body statement"><h2><mark>{{Proposition}}</mark></h2></div>
    <aside class="notes">{{…}}</aside>
  </section>

  <!-- MESSAGE HOUSE -->
  <section class="slide">
    <div class="top label"><span>Why they'll believe it</span><span>{{BRAND}}</span></div>
    <div class="body">
      <h2>{{Headline}}</h2>
      <div class="house">
        <div class="roof"><span class="dot"></span>{{Proposition}}</div>
        <div class="pillars">
          <div class="pillar"><b>{{Pillar}}</b><p>{{Message}}</p><div class="label">Proof: {{proof}}</div></div>
          <div class="pillar"><b>{{Pillar}}</b><p>{{Message}}</p><div class="label">Proof: {{proof}}</div></div>
          <div class="pillar"><b>{{Pillar}}</b><p>{{Message}}</p><div class="label">Proof: {{proof}}</div></div>
        </div>
        <div class="base label">{{Values}}</div>
      </div>
    </div>
    <aside class="notes">{{…}}</aside>
  </section>

  <!-- COLUMNS: content pillars, success metrics -->
  <section class="slide">
    <div class="top label"><span>{{What we'll talk about}}</span><span>{{BRAND}}</span></div>
    <div class="body">
      <h2>{{Headline}}</h2>
      <div class="cols">
        <div class="col"><div class="label">{{label}}</div><b>{{…}}</b><p>{{…}}</p></div>
        <div class="col"><div class="label">{{label}}</div><b>{{…}}</b><p>{{…}}</p></div>
        <div class="col"><div class="label">{{label}}</div><b>{{…}}</b><p>{{…}}</p></div>
      </div>
    </div>
    <aside class="notes">{{…}}</aside>
  </section>

  <!-- THE ASK (dark) -->
  <section class="slide dark">
    <div class="top label"><span>What we need from you</span><span>{{BRAND}}</span></div>
    <div class="body statement"><h2>{{The decision or next step}}</h2></div>
    <div class="foot"><p class="muted">{{Open questions, short}}</p></div>
    <aside class="notes">{{…}}</aside>
  </section>

</div>
<div class="hud"><span id="count"></span><button id="prev" aria-label="Previous slide">←</button><button id="next" aria-label="Next slide">→</button></div>
<script>
  // Arrow keys, space, click buttons. F for full screen. Slides scale to fit the window.
  const slides = [...document.querySelectorAll('.slide')];
  let i = Math.max(0, Math.min(slides.length - 1, (parseInt(location.hash.slice(1)) || 1) - 1));
  function fit() { const s = Math.min(innerWidth / 1280, innerHeight / 720); slides.forEach(el => el.style.transform = 'translate(-50%, -50%) scale(' + s + ')'); }
  function show(n) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach((el, k) => el.classList.toggle('active', k === i));
    document.getElementById('count').textContent = (i + 1) + ' / ' + slides.length;
    history.replaceState(null, '', '#' + (i + 1));
  }
  addEventListener('keydown', e => {
    if (['ArrowRight', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); show(i + 1); }
    if (['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); show(i - 1); }
    if (e.key === 'f') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
  });
  document.getElementById('prev').onclick = () => show(i - 1);
  document.getElementById('next').onclick = () => show(i + 1);
  addEventListener('resize', fit);
  fit(); show(i);
</script>
</body>
</html>
````
