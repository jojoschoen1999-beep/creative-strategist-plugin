#!/usr/bin/env python3
"""De-slop scanner: flags mechanical signs of AI-written text and AI-made design.

Usage:
  python3 scan.py FILE [FILE ...] [--allow "word,phrase"] [--allow-file PATH]
                  [--against PATH [PATH ...]] [--json]

FILE can be .md, .txt or .html (or - for stdin). For HTML, the visible text is checked
as writing, and the CSS/markup is checked for design tells.
--allow / --allow-file: words or phrases the brand uses on purpose (skipped).
--against: files or folders of existing copy (samples, past posts, rejected lines);
           near-repeats of those are flagged.

It only finds mechanical signs. Taste, hedging, sameness and "could anyone say this"
still need a human (or Claude) read: see the de-slop skill.
Standard library only.
"""
import argparse, colorsys, difflib, html, json, os, re, statistics, sys

# ---------- word and phrase lists (keep in step with references/tells.md) ----------
WORDS = """delve delves delving tapestry testament realm intricate intricacies pivotal crucial vital paramount
multifaceted seamless seamlessly robust comprehensive holistic leverage leveraging harness harnessing unlock unlocking
unleash elevate elevates empower empowers empowering foster fosters fostering cultivate embark endeavor beacon cornerstone
vibrant bustling captivating showcase showcases showcasing underscore underscores underscoring resonate resonates
meticulous meticulously invaluable transformative game-changer cutting-edge ever-evolving synergy actionable impactful
enduring interplay myriad plethora moreover furthermore additionally notably ultimately essentially arguably""".split()
CLAUDE_WORDS = """load-bearing substrate quietly genuinely""".split()
PHRASES = [
    # (regex, label, severity)
    (r"\bin today'?s (fast-paced|digital|ever-changing|modern) world\b", "stock opener", "high"),
    (r"\bgreat question\b", "chatbot opener", "high"),
    (r"\blet'?s (dive in|dive into|unpack|break (it|this) down)\b", "stock opener", "high"),
    (r"\b(picture this|imagine a world where)\b", "stock opener", "med"),
    (r"\b(we'?re|i'?m) (thrilled|excited|humbled|honou?red) to (announce|share)\b", "announcement cliché", "high"),
    (r"\bit'?s (worth noting|important to note|worth mentioning)\b", "hedge (Claude)", "med"),
    (r"(^|[.!?]\s+)that said,", "hedge (Claude)", "low"),
    (r"\bi should mention\b", "hedge (Claude)", "med"),
    (r"\b(worth sitting with|sit with (it|this|that))\b", "reflective framing (Claude)", "med"),
    (r"\bthe question i keep coming back to\b", "reflective framing (Claude)", "med"),
    (r"\bthe one that surprised me (the )?most\b", "reflective framing (Claude)", "med"),
    (r"\bthe whole game\b", "stock phrase (Claude)", "med"),
    (r"\bthat'?s the tell\b", "stock phrase (Claude)", "med"),
    (r"\bhere'?s the thing\b", "stock phrase", "med"),
    (r"\bat its core\b", "stock phrase", "low"),
    (r"\bthe (honest|short) answer( is)?\b", "framing (Claude)", "low"),
    (r"\b(plays?|playing) an? (vital|pivotal|crucial|key|important) role\b", "significance padding", "high"),
    (r"\bstands? as an? (testament|reminder)\b", "significance padding", "high"),
    (r"\b(is|serves as) an? (powerful |stark |important )?reminder\b", "significance padding", "med"),
    (r"\b(marks?|marking) an? (significant|major|pivotal) (shift|moment|milestone)\b", "significance padding", "med"),
    (r"\bsetting the stage for\b", "significance padding", "med"),
    (r"\bindelible mark\b", "significance padding", "med"),
    (r"\b(experts|many|studies|research) (say|says|believe|show|shows|suggest)\b", "vague attribution", "low"),
    (r"\bin (conclusion|summary)\b", "stock closer", "high"),
    (r"\bat the end of the day\b", "stock closer", "med"),
    (r"\b(let that sink in|read that again)\b", "stock closer", "high"),
    (r"\bthe (future|possibilities) (is|are) (bright|endless)\b", "stock closer", "high"),
    (r"\bi hope this helps\b", "chatbot leftover", "high"),
    (r"^\s*certainly[!.,]", "chatbot leftover", "high"),
    (r"\bwould you like me to\b", "chatbot leftover", "high"),
    (r"\bbelow is an? (detailed|comprehensive) (overview|breakdown)\b", "chatbot leftover", "high"),
    (r"\bas an ai\b", "chatbot leftover", "high"),
    (r"\b(serves|stands) as\b", "copula avoidance", "low"),
    (r"\bboasts\b", "copula avoidance", "low"),
    (r"\b(i'?ll|i will|let me) (cover|walk you through|go through) (three|four|five|the key)\b", "announces its structure (Claude)", "med"),
    (r"\bhere are (the|some) key (points|takeaways)\b", "announces its structure", "med"),
    (r"\bkey takeaways?\b", "template heading", "med"),
]
NEG_PARALLEL = [
    r"\b(?:it|this|that|they|we|you|he|she)(?:'s| is|'re| are| was)? ?(?:not|n't)\b[^.!?\n]{1,70}?[,;:.—–-]\s*(?:it|this|that|they|we|you|he|she)(?:'s| is|'re| are| was)\b",
    r"\b(?:isn'?t|aren'?t|wasn'?t) (?:just|only|merely|about)\b[^.!?\n]{1,70}?[,;:.—–-]\s*(?:it|this|that|they)(?:'s| is| are|'re)\b",
    r"\bnot (?:just|only|merely)\b[^.!?\n]{1,70}?,?\s*but(?: also)?\b",
    r"\bNo [^.!?\n]{1,40}\. No [^.!?\n]{1,40}\.\s*(?:Just|Only)\b",
]
TAILS = r",\s+(highlighting|underscoring|ensuring|reflecting|showcasing|emphasi[sz]ing|fostering|contributing to|paving the way|making it (a|an|the))\b"
SUSPENSE = r"^\s*(the (result|kicker|answer|catch|twist|secret|truth)\??|spoiler:?)\s*[?:]?\s*$"
ABSTRACT = re.compile(r"(tion|sion|ity|ness|ment|ance|ence|ism|ship|ency)$")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅]")
PLACEHOLDER = re.compile(r"\{\{[^}]*\}\}|\[(insert|brand|company|name|link|url|article title|your)[^\]]*\]|\b20\d\d-XX-XX\b|lorem ipsum", re.I)

SEV_ORDER = {"high": 0, "med": 1, "low": 2}


# ---------- helpers ----------
def read(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def html_split(raw):
    """Return (visible text with line structure, css, markup)."""
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", raw, re.S | re.I))
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", raw, flags=re.S | re.I)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"<br\s*/?>|</(p|div|li|h[1-6]|tr|section|header|footer|blockquote|q)>", "\n", body, flags=re.I)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in text.splitlines()]
    return "\n".join(l for l in lines if l), css, raw


def sentences(text):
    out = []
    for para in re.split(r"\n\s*\n", text):
        para = " ".join(para.split())
        if para:
            out.append([s for s in re.split(r"(?<=[.!?])\s+", para) if s.strip()])
    return out


def hex_to_hls(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return colorsys.rgb_to_hls(r, g, b), (r, g, b)


def allowed(snippet, allow):
    s = snippet.lower()
    return any(a in s for a in allow)


# ---------- checks ----------
def check_text(text, allow):
    found = []
    lines = text.splitlines()

    def add(sev, label, line_no, snippet):
        if not allowed(snippet, allow) and not any(f["kind"] == label and f["line"] == line_no and line_no for f in found):
            found.append({"severity": sev, "kind": label, "line": line_no, "text": snippet.strip()[:140]})

    word_re = re.compile(r"\b(" + "|".join(map(re.escape, WORDS)) + r")\b", re.I)
    claude_re = re.compile(r"\b(" + "|".join(map(re.escape, CLAUDE_WORDS)) + r")\b", re.I)
    phrase_res = [(re.compile(p, re.I | re.M), l, s) for p, l, s in PHRASES]
    neg_res = [re.compile(p, re.I) for p in NEG_PARALLEL]

    bold_label_lines = []
    # Short quoted spans are usually mentions ("seamless" → cut), not usage: blank them for word/shape checks.
    quoted = re.compile(r'"[^"\n]{1,60}"|“[^”\n]{1,60}”|`[^`\n]{1,60}`')
    for n, raw_line in enumerate(lines, 1):
        line = quoted.sub(lambda m: " " * len(m.group(0)), raw_line)
        if "—" in re.sub(r"\|\s*—\s*(?=\|)", "|", raw_line):
            add("high", "em dash", n, raw_line)
        for m in word_re.finditer(line):
            if not allowed(m.group(0), allow):
                add("med", f"AI vocabulary: '{m.group(0)}'", n, raw_line)
        for m in claude_re.finditer(line):
            add("med", f"Claude-favourite word: '{m.group(0)}'", n, raw_line)
        for rx, label, sev in phrase_res:
            if rx.search(line):
                add(sev, label, n, raw_line)
        for rx in neg_res:
            if rx.search(line):
                add("high", "negative parallelism ('not X, it's Y')", n, raw_line)
                break
        if re.search(TAILS, line, re.I):
            add("med", "participle tail (', highlighting…')", n, raw_line)
        if re.search(SUSPENSE, line, re.I):
            add("med", "fake suspense line", n, raw_line)
        for m in re.finditer(r"\b([A-Za-z-]+), ([A-Za-z-]+),? and ([A-Za-z-]+)\b", line):
            if sum(bool(ABSTRACT.search(w.lower())) for w in m.groups()) >= 2:
                add("med", "abstract rule of three", n, raw_line)
        if re.match(r"\s*[-*•]\s+\*\*[^*]{1,40}:?\*\*:?", line):
            bold_label_lines.append(n)
        if re.match(r"\s*([-*•]\s*)?" + EMOJI.pattern, line):
            add("med", "emoji as bullet or marker", n, raw_line)
        if re.match(r"\s*#{1,6}\s", line):
            words = re.findall(r"[A-Za-z][\w'-]*", line)
            small = {"a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "with", "at", "by"}
            big = [w for w in words if w.lower() not in small]
            if len(big) >= 3 and all(w[0].isupper() for w in big):
                add("low", "Title Case Heading", n, raw_line)
        if len(re.findall(r"(^|\s)#\w+", line)) >= 3:
            add("med", "hashtag block", n, raw_line)
        if PLACEHOLDER.search(raw_line):
            add("high", "placeholder left in", n, raw_line)
    if len(bold_label_lines) >= 3:
        add("med", f"bold-label bullets on {len(bold_label_lines)} lines (Claude)", bold_label_lines[0], lines[bold_label_lines[0] - 1])

    # rhythm
    paras = sentences(text)
    flat = [s for p in paras for s in p]
    for p in paras:
        run = 0
        for s in p:
            run = run + 1 if len(s.split()) <= 5 else 0
            if run == 4:
                add("low", "4+ very short sentences in a row", 0, " ".join(p)[:140])
                break
    lengths = [len(s.split()) for s in flat if len(s.split()) >= 3]
    if len(lengths) >= 8:
        cv = statistics.pstdev(lengths) / max(statistics.mean(lengths), 1)
        if cv < 0.35:
            add("med", f"uniform sentence rhythm (variation {cv:.2f}; human writing is usually above 0.45)", 0, "")
    plens = [sum(len(s.split()) for s in p) for p in paras if sum(len(s.split()) for s in p) >= 15]
    if len(plens) >= 4:
        cv = statistics.pstdev(plens) / max(statistics.mean(plens), 1)
        if cv < 0.2:
            add("low", "every paragraph about the same length", 0, "")
    excl = text.count("!")
    if excl >= 3:
        add("low", f"{excl} exclamation marks", 0, "")
    hedges = len(re.findall(r"\b(may|might|could|perhaps|potentially|somewhat|arguably|generally|typically|often)\b", text, re.I))
    words = max(len(text.split()), 1)
    if words >= 150 and hedges / words > 0.02:
        add("med", f"hedging density: {hedges} hedge words in {words} words (Claude posture)", 0, "")
    return found, words


def check_design(css, markup, text, allow):
    found = []

    def add(sev, label, snippet=""):
        if not allowed(label + " " + snippet, allow):
            found.append({"severity": sev, "kind": label, "line": 0, "text": snippet[:140]})

    for stack in re.findall(r"font(?:-family)?\s*:[^;{}]*", css, re.I):
        first = re.split(r"[,;]", re.sub(r"font(-family)?\s*:\s*([\d.]+\w*\s*(/[\d.]+\w*)?\s*)?(\d00\s+)?(italic\s+)?", "", stack, flags=re.I))[0]
        first = first.strip().strip("'\"").lower()
        if first.startswith("var("):
            continue
        if first in {"inter", "roboto", "poppins", "montserrat", "open sans"}:
            add("med", f"default AI font first in the stack: {first.title()}", stack.strip())
    for v in re.findall(r"--[\w-]+\s*:\s*([^;]+);", css):
        fam = v.split(",")[0].strip().strip("'\"").lower()
        if fam in {"inter", "roboto", "poppins", "montserrat", "open sans"}:
            add("med", f"default AI font first in the stack: {fam.title()}", v.strip()[:80])

    for decl in re.findall(r"(background(?:-color)?|--(?:bg|paper|background|accent)[\w-]*)\s*:\s*([^;]+);", css, re.I):
        for hx in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", decl[1]):
            (h, l, s), (r, g, b) = hex_to_hls(hx)
            deg = h * 360
            if l > 0.9 and 25 <= deg <= 50 and s > 0.25 and (r - b) > 0.025:
                add("high", f"cream/beige background {hx} (the 'Claude look')", decl[0])
            if 8 <= deg <= 30 and s > 0.45 and 0.4 <= l <= 0.68:
                add("high", f"terracotta/orange accent {hx} (the 'Claude look')", decl[0])
    if re.search(r"linear-gradient\([^)]*#(?:[6-9a-f][0-9a-f]){1}[0-9a-f]{0,4}[^)]*\)", css, re.I):
        for g in re.findall(r"linear-gradient\(([^)]*)\)", css, re.I):
            hues = []
            for hx in re.findall(r"#[0-9a-fA-F]{6}\b", g):
                (h, l, s), _ = hex_to_hls(hx)
                if s > 0.3:
                    hues.append(h * 360)
            if hues and all(240 <= x <= 300 for x in hues):
                add("high", "purple/indigo gradient", g[:80])

    caps_tracked = 0
    for block in re.findall(r"\{([^{}]*)\}", css):
        if re.search(r"text-transform\s*:\s*uppercase", block) and re.search(r"letter-spacing\s*:\s*(0?\.\d+|[1-9][\d.]*)\s*(em|px)", block):
            caps_tracked += 1
    if caps_tracked >= 2:
        add("med", f"tracked all-caps labels ({caps_tracked} styles), classic template chrome (Claude)")
    mono_uses = len(re.findall(r"font(?:-family)?\s*:[^;]*(\bmonospace\b|var\(--mono\))", css, re.I))
    if mono_uses >= 3:
        add("low", "monospace labels (template chrome)")
    dots = text.count("·")
    if dots >= 3:
        add("med", f"{dots} middle-dot (·) separators (template chrome)")
    if re.search(r"decimal-leading-zero", css) or len(re.findall(r">\s*0[1-9]\s*<", markup)) >= 3:
        add("med", "'01, 02, 03' markers (check the content is really a sequence)")
    radius = len(re.findall(r"border-radius\s*:\s*(1[0-9]|2[0-9])px", css))
    shadow = len(re.findall(r"box-shadow\s*:[^;]*\d+px\s+\d+px\s+[1-9]\d*px", css))
    if radius >= 4 and shadow >= 2:
        add("med", "rounded cards with soft shadows everywhere (card kit)")
    if len(re.findall(r"backdrop-filter\s*:\s*blur", css)) >= 1:
        add("low", "frosted glass")
    arrows = len(re.findall(r"→\s*<", markup))
    if arrows >= 3:
        add("low", f"arrow after {arrows} links or buttons")
    if len(EMOJI.findall(text)) >= 3:
        add("med", "emoji used as icons")
    if re.search(r"h1[^{]*\{[^}]*font-style\s*:\s*italic", css) or re.search(r"<h1[^>]*>(?:(?!</h1>).)*<(em|i|mark)>", markup, re.S | re.I):
        add("low", "italic or highlighted word in the main headline")
    return found


def check_unique(text, against_paths, allow):
    found = []
    pool = []
    for p in against_paths:
        files = [p] if os.path.isfile(p) else [os.path.join(d, f) for d, _, fs in os.walk(p) for f in fs if f.endswith((".md", ".txt", ".html", ".json"))]
        for f in files:
            raw = read(f)
            if f.endswith(".html"):
                raw = html_split(raw)[0]
            for s in re.split(r"(?<=[.!?])\s+|\n", raw):
                s = re.sub(r"^[-*>\s\d.]+", "", s).strip()
                if len(s.split()) >= 3:
                    pool.append((norm(s), s, f))
    if not pool:
        return found
    seen = set()
    for n, line in enumerate(text.splitlines(), 1):
        for s in re.split(r"(?<=[.!?])\s+", line):
            s = re.sub(r"^[-*>\s\d.]+", "", s).strip()
            ns = norm(s)
            if len(s.split()) < 3 or ns in seen:
                continue
            for pn, ps, pf in pool:
                if ns == pn or (abs(len(ns) - len(pn)) < 25 and difflib.SequenceMatcher(None, ns, pn).ratio() >= 0.88):
                    sev = "high" if "/off/" in pf.replace("\\", "/") else "med"
                    what = "repeats a REJECTED line" if sev == "high" else "repeats an existing line"
                    if not allowed(s, allow):
                        found.append({"severity": sev, "kind": f"{what} ({os.path.basename(pf)})", "line": n, "text": s[:140]})
                    seen.add(ns)
                    break
    return found


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower().replace("’", "'")).strip()


def main():
    ap = argparse.ArgumentParser(description="Flag mechanical signs of AI-written text and AI-made design.")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--allow", default="", help="comma-separated words or phrases the brand uses on purpose")
    ap.add_argument("--allow-file", help="file with one allowed word or phrase per line")
    ap.add_argument("--against", nargs="*", default=[], help="existing copy to check for repeats")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    allow = [x.strip().lower() for x in a.allow.split(",") if x.strip()]
    if a.allow_file and os.path.exists(a.allow_file):
        allow += [l.strip().lower() for l in read(a.allow_file).splitlines() if l.strip() and not l.startswith("#")]

    report = []
    for path in a.files:
        raw = read(path)
        is_html = path.endswith((".html", ".htm")) or raw.lstrip().lower().startswith("<!doctype html")
        if is_html:
            text, css, markup = html_split(raw)
        else:
            text, css, markup = raw, "", ""
        found, words = check_text(text, allow)
        if is_html:
            found += check_design(css, markup, text, allow)
        if a.against:
            found += check_unique(text, a.against, allow)
        found.sort(key=lambda x: (SEV_ORDER[x["severity"]], x["line"]))
        counts = {k: sum(1 for f in found if f["severity"] == k) for k in SEV_ORDER}
        score = counts["high"] * 3 + counts["med"] * 2 + counts["low"]
        per100 = score / max(words, 1) * 100
        verdict = "clean" if score == 0 else "a few signs" if per100 < 2 and counts["high"] <= 1 else "noticeable" if per100 < 5 else "heavy"
        report.append({"file": path, "words": words, "counts": counts, "verdict": verdict, "findings": found})

    if a.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return
    for r in report:
        c = r["counts"]
        print(f"\n{r['file']}: {r['verdict']}  ({r['words']} words · {c['high']} high, {c['med']} medium, {c['low']} low)")
        for f in r["findings"]:
            where = f"line {f['line']}: " if f["line"] else ""
            snippet = f'  "{f["text"]}"' if f["text"] else ""
            print(f"  [{f['severity']:<4}] {f['kind']}\n         {where}{snippet}".rstrip())
    print("\nMechanical signs only. Still read it for hedging, sameness and 'could anyone say this'.")


if __name__ == "__main__":
    main()
