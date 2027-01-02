"""Note: Builds insight-hub.html from the insight files in 02-research/insights/.

Run from the project folder:  python3 "Knowledge hub/build-insight-hub.py"   (build-all-pages.py runs it too)
It applies the gate in 02-research/insights/hub-rules.md. An insight that fails stays out of the page, and the reason is printed.
Don't edit insight-hub.html by hand: the next run replaces it. The look comes from hub.css and the style block below.
"""
import html
import re
from pathlib import Path

HUB = Path(__file__).resolve().parent  # the Knowledge hub folder
ROOT = HUB.parent  # the project folder
FOLDER = ROOT / "02-research" / "insights"
REPO = "https://github.com/Jiannn94/UX-Level-Up-Cost-Splitting-App/blob/main/02-research/insights/"
PEOPLE = 8
read = lambda p: p.read_text(encoding="utf-8")
words = lambda t: " ".join(re.findall(r"\w+", t.lower()))


def rows(text):
    """Table rows as lists of cells, without the heading and divider rows."""
    lines = [l for l in text.splitlines() if l.startswith("|") and not re.fullmatch(r"[\s|:-]+", l)]
    return [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines][1:]


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"(?<![\w*])\*([^*]+)\*", r"<em>\1</em>", text)


TAG_GROUPS = [(r[0], [t.strip() for t in r[1].split(",")]) for r in rows(read(FOLDER / "themes.md").split("## Tags\n")[1].split("\n## ")[0])]
TAGS = {t for _, tags in TAG_GROUPS for t in tags}
CODES = set(re.findall(r"^\| (I-\d+) \|", read(FOLDER / "quote-index.md"), re.M))
TRANSCRIPTS = words(html.unescape(re.sub(r"<[^>]+>", " ", " ".join(
    re.findall(r'<details class="transcript".*?</details>', read(HUB / "user-interview.html"), re.S)))))


def load(path):
    md = read(path)
    sections = {m[1].strip(): m[2].strip() for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", md, re.M | re.S)}
    top = md.split("\n## ")[0]
    field = lambda name: (re.search(rf"^\*\*{name}:\*\*\s*(.+)$", top, re.M) or [0, ""])[1].strip()
    facts = {r[0]: r[1] for r in rows("| Field |" + top.split("| Field |")[1].split("\n\n")[0])} if "| Field |" in top else {}
    rank = rows("| Rank |" + top.split("| Rank |")[1].split("\n\n")[0])[0] if "| Rank |" in top else [""] * 5
    known = {"Rank reason", "Insight", "Participants", "Answers", "Status", "Split from"}
    return {
        "file": path.name, "id": facts.get("ID", ""), "title": re.match(r"# \S+ · (.+)", md)[1], "facts": facts,
        "insight": field("Insight"), "people": field("Participants"), "answers": field("Answers"),
        "rank": rank[0].split(" ")[0], "impact": rank[1], "confidence": rank[2], "strength": rank[3], "source": rank[4],
        "notes": [(k, v) for k, v in re.findall(r"^\*\*([^*:]+(?:, not a finding\.)?):?\*\*\s*(.+)$", top, re.M) if k not in known],
        "tags": [t.strip() for t in facts.get("Tags", "").split(",") if t.strip()],
        "evidence": rows(sections.get("Evidence", "")), "opposing": rows(sections.get("Opposing or different views", "")),
        "gaps": re.findall(r"^- (.+)$", sections.get("What the data doesn't tell us", ""), re.M),
        "challenge": rows(sections.get("Challenge", "")),
    }


def gate(i):
    """Reasons to keep an insight out. Numbers match hub-rules.md."""
    why = []
    missing = [n for n, v in [("ID", i["id"]), ("Type", i["facts"].get("Type")), ("Decision", i["facts"].get("Decision")), ("Date", i["facts"].get("Date")),
                              ("Insight", i["insight"]), ("strength", i["strength"]), ("tags", i["tags"])] if not v]
    if missing: why.append("G1: missing " + ", ".join(missing))
    if not i["evidence"]: why.append("G2: no evidence")
    for code, _, quote, *_ in i["evidence"] + i["opposing"]:
        if code not in CODES: why.append(f"G2: {code} isn't in quote-index.md")
        if words(quote) not in TRANSCRIPTS: why.append(f"G2: {code}'s quote isn't in the published transcripts")
    if not i["gaps"]: why.append("G3: nothing under \"What the data doesn't tell us\"")
    if len([c for c in i["challenge"] if len(c) > 1 and c[1] and "_TBD_" not in c[1]]) < 5: why.append("G4: Challenge isn't fully answered")
    if not i["facts"].get("Checked", "").startswith("Yes"): why.append("G6: not checked by the owner yet")
    unknown = [t for t in i["tags"] if t not in TAGS]
    if unknown: why.append("tags not in themes.md: " + ", ".join(unknown))
    return why


def quotes(table):
    return "".join(f"""
          <li><p class="said" lang="vi">{inline(q.strip('"').join("“”"))}</p>
            <p class="en">{inline(en.strip("*"))}</p>
            <p class="src">{who.strip("[]")} · {code} · {inline(shows)}</p></li>""" for code, who, q, en, shows in table)


def tag_links(i):
    return "".join(f'<li><button type="button" class="tag" data-tag="{t}">{"AI" if t == "ai" else t.replace("-", " ")}</button></li>' for t in i["tags"])


def heard(i):
    return i["people"].split(" ")[0] + f" of {PEOPLE} people"


def card(i):
    everything = " ".join([i["id"], i["title"], i["insight"], " ".join(i["tags"]), " ".join(i["tags"]).replace("-", " "), i["facts"]["Decision"]]
                          + [" ".join(r[:5]) for r in i["evidence"] + i["opposing"]] + i["gaps"])
    return f"""
        <li class="card insight" data-type="{i["facts"]["Type"]}" data-strength="{i["strength"]}" data-tags="{" ".join(i["tags"])}" data-text="{html.escape(everything)}">
          <p class="meta"><span>{i["id"]}</span><span class="badge {i["strength"].lower()}">{i["strength"]}</span>{'<span class="badge">Hypothesis</span>' if i["facts"]["Type"] == "Hypothesis" else ""}</p>
          <h2><a href="#{i["id"]}">{inline(i["title"])}</a></h2>
          <p class="say">{inline(i["insight"])}</p>
          <ul class="tags">{tag_links(i)}</ul>
        </li>"""


def detail(i):
    facts = [("Type", i["facts"]["Type"]), ("Strength", i["strength"]), ("Heard from", heard(i)), ("Helps decide", re.sub(r" \(RQ\d\)", "", i["facts"]["Decision"]).replace(" · ", "<br>")),
             ("Source", i["source"]), ("Date", i["facts"]["Date"].replace(" · ", "<br>")), ("Checked", i["facts"]["Checked"]),
             ("Rank", f'{i["rank"]} of {TOTAL}, an AI proposal')]
    notes = "".join(f"<p><strong>{inline(k)}{'' if k.endswith('.') else ':'}</strong> {inline(v)}</p>" for k, v in i["notes"])
    return f"""
    <article class="detail" id="{i["id"]}" aria-labelledby="{i["id"]}-title">
      <p class="back"><a href="#all">← All insights</a></p>
      <p class="kicker">{i["id"]}</p>
      <h2 id="{i["id"]}-title" tabindex="-1">{inline(i["title"])}</h2>
      <p class="big">{inline(i["insight"])}</p>
      <ul class="tags">{tag_links(i)}</ul>
      <div class="two">
        <dl class="side">{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)}</dl>
        <div class="body">
          {notes}
          <h3>What people said</h3>
          <ul class="quotes">{quotes(i["evidence"])}</ul>
          <h3>Different views</h3>
          <ul class="quotes">{quotes(i["opposing"])}</ul>
          <h3>What we don't know</h3>
          <ul class="plain">{"".join(f"<li>{inline(g)}</li>" for g in i["gaps"])}</ul>
          <details class="transcript"><summary>How we challenged it</summary><dl class="qa">{"".join(f"<dt>{inline(q.split('. ', 1)[-1])}</dt><dd>{inline(a)}</dd>" for q, a in i["challenge"])}</dl></details>
          <p class="src"><a href="{REPO}{i["file"]}">Open the source file</a></p>
        </div>
      </div>
    </article>"""


every = sorted((load(p) for p in FOLDER.glob("IN-*.md")), key=lambda i: int(i["rank"] or 99))
ids = [i["id"] for i in every]
if len(set(ids)) != len(ids):
    raise SystemExit("Two insight files use the same ID")
insights = []
TOTAL = len(every)
for i in every:
    why = gate(i)
    if why: print(f'Left out {i["id"] or i["file"]}: ' + "; ".join(why))
    else: insights.append(i)

used = {t for i in insights for t in i["tags"]}
tag_options = "".join(f'<optgroup label="{g}">' + "".join(f'<option value="{t}">{"AI" if t == "ai" else t.replace("-", " ").capitalize()}</option>' for t in tags if t in used) + "</optgroup>"
                      for g, tags in TAG_GROUPS if used & set(tags))
research = read(HUB / "research.html")
piece = lambda pattern: re.search(pattern, research, re.S)[0]

STYLE = """
  .hub { padding-top: 32px; padding-bottom: 64px; scroll-margin-top: 64px; }
  .find { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.35fr); gap: 12px; }
  .find label { display: block; font-size: 14px; font-weight: 600; }
  .find input, .find select { display: block; width: 100%; min-height: 48px; margin-top: 4px; padding: 0 12px; font: inherit; font-size: 16px; font-weight: 400; color: var(--text); background: var(--bg); border: 1px solid color-mix(in srgb, var(--muted) 70%, var(--bg)); border-radius: 8px; }
  .find select { appearance: none; -webkit-appearance: none; padding-right: 36px; text-overflow: ellipsis; cursor: pointer; background: var(--bg) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16' fill='none' stroke='%2371717a' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m4 6 4 4 4-4'/%3E%3C/svg%3E") no-repeat right 12px center / 16px; }
  .find input:hover, .find select:hover { border-color: var(--text); }
  .find select.on { color: var(--accent); font-weight: 600; background-color: var(--accent-soft); border-color: var(--accent); } .find option, .find optgroup { color: var(--text); background: var(--bg); }
  .count-row { display: flex; align-items: center; gap: 16px; min-height: 44px; margin: 12px 0; color: var(--muted); } .count-row p { margin: 0; }
  .clear, .tag { font: inherit; cursor: pointer; } .clear { min-height: 44px; padding: 0 4px; color: var(--accent); background: none; border: 0; text-decoration: underline; text-underline-offset: 3px; }
  .insight { display: flex; flex-direction: column; } .insight[hidden] { display: none; }
  .insight h2 { font-size: 21px; } .insight .say { margin: 8px 0 20px; color: var(--muted); font-size: 16px; line-height: 1.5; }
  .meta { display: flex; align-items: center; gap: 8px; margin: 0 0 10px; font-family: var(--mono); font-size: 13px; color: var(--muted); } .meta .badge { font-family: var(--font); }
  .badge.strong { background: var(--done-soft); color: var(--done); border-color: transparent; } .badge.medium { background: var(--accent-soft); color: var(--accent); border-color: transparent; }
  .tags { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; margin: auto 0 0; padding: 0; }
  .tag { min-height: 32px; padding: 0 12px; font-size: 14px; color: var(--text); background: var(--surface); border: 1px solid var(--line); border-radius: 999px; } .tag:hover { border-color: var(--accent); color: var(--accent); }
  .none { padding: 32px 24px; border: 2px dashed var(--line); border-radius: var(--radius); } .none p { margin: 4px 0 0; color: var(--muted); } .none strong { font-size: 19px; }
  .detail { max-width: 920px; } .detail .kicker { margin-top: 20px; } .detail h2 { font-size: clamp(28px, 4vw, 38px); } .detail h2:focus { outline: none; }
  .detail .big { max-width: 62ch; margin: 12px 0 20px; font-size: 20px; line-height: 1.5; } .back { margin: 0; } .back a { display: inline-flex; align-items: center; min-height: 44px; font-weight: 600; }
  .two { display: grid; grid-template-columns: 220px minmax(0, 1fr); gap: 40px; margin-top: 32px; padding-top: 28px; border-top: 1px solid var(--line); }
  .side { margin: 0; } .side div + div { margin-top: 16px; } .side dt { font-size: 14px; color: var(--muted); } .side dd { margin: 0; font-size: 16px; line-height: 1.45; }
  .body > :first-child { margin-top: 0; } .body h3 { margin: 32px 0 12px; } .quotes { list-style: none; margin: 0; padding: 0; }
  .quotes li { padding: 14px 0; border-top: 1px solid var(--line); } .quotes p { margin: 0; } .quotes .en { color: var(--muted); font-size: 16px; } .quotes .src { margin-top: 6px; font-size: 14px; }
  .plain { margin: 0; padding-left: 20px; } .plain li + li { margin-top: 6px; } .qa dt { margin-top: 14px; font-weight: 600; } .qa dd { margin: 2px 0 0; color: var(--muted); }
  .js .detail:not(.open), .js .viewing .list { display: none; }
  @media (max-width: 1000px) { .find { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.35fr); } .find .wide { grid-column: 1 / -1; } }
  @media (max-width: 900px) { .two { grid-template-columns: 1fr; gap: 28px; } .side { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; } .side div + div { margin-top: 0; } }
  @media (max-width: 560px) { .find { grid-template-columns: 1fr 1fr; } .find .full { grid-column: 1 / -1; } .tag { min-height: 36px; } }
"""
SCRIPT = r"""
(() => {
  const hub = document.querySelector(".hub"), cards = [...document.querySelectorAll(".insight")];
  const q = document.getElementById("q"), picks = ["type", "strength", "tag"].map((id) => document.getElementById(id));
  const count = document.getElementById("count"), clear = document.getElementById("clear"), none = document.getElementById("none");
  document.documentElement.classList.add("js");
  /* "tien mat" finds "tiền mặt", but accents that are typed have to match. Words match from their start. */
  const exact = (s) => " " + s.toLowerCase().normalize("NFC").replace(/[’‘]/g, "'").replace(/[^\p{L}\p{N}'-]+/gu, " ").trim();
  const simple = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
  const texts = cards.map((c) => { const t = exact(c.dataset.text); return [t, simple(t)]; });
  /* The whole phrase first. If no insight has it, every word on its own. */
  function search(text) {
    const phrase = exact(text), which = simple(phrase) === phrase ? 1 : 0;
    if (!phrase.trim()) return texts.map(() => true);
    const whole = texts.map((t) => t[which].includes(phrase));
    return whole.includes(true) ? whole : texts.map((t) => phrase.trim().split(" ").every((w) => t[which].includes(" " + w)));
  }

  function filter(save = true) {
    const found = search(q.value), [type, strength, tag] = picks.map((p) => p.value);
    let n = 0;
    cards.forEach((c, i) => {
      const on = found[i] && (!type || c.dataset.type === type) && (!strength || c.dataset.strength === strength) && (!tag || c.dataset.tags.split(" ").includes(tag));
      c.hidden = !on; n += on;
    });
    const active = q.value.trim() || type || strength || tag;
    count.textContent = active ? `${n} of ${cards.length} insights` : `${cards.length} insights`;
    picks.forEach((p) => p.classList.toggle("on", !!p.value));  // highlights the filters in use
    clear.hidden = !active; none.hidden = n > 0;
    if (save) {
      const keep = new URLSearchParams(); if (q.value.trim()) keep.set("q", q.value.trim()); picks.forEach((p) => p.value && keep.set(p.id, p.value));
      try { history.replaceState(null, "", location.pathname + (String(keep) && "?" + keep) + location.hash); } catch (e) { /* some file previews block this */ }
    }
  }
  function show(move) {
    const id = location.hash.slice(1).toLowerCase(), open = [...document.querySelectorAll(".detail")].find((d) => d.id.toLowerCase() === id);
    document.querySelectorAll(".detail").forEach((d) => d.classList.toggle("open", d === open));
    hub.classList.toggle("viewing", !!open);
    document.title = (open ? open.querySelector("h2").textContent + " · " : "") + "Insight hub · Group Trip Expense Splitting";
    if (open) { hub.scrollIntoView({ behavior: "instant", block: "start" }); if (move) open.querySelector("h2").focus({ preventScroll: true }); }
    else if (move) hub.scrollIntoView({ behavior: "instant", block: "start" });
  }
  q.addEventListener("input", () => filter()); picks.forEach((p) => p.addEventListener("change", () => filter()));
  clear.addEventListener("click", () => { q.value = ""; picks.forEach((p) => { p.value = ""; }); filter(); q.focus(); });
  document.addEventListener("click", (e) => {
    const t = e.target.closest(".tag"); if (!t) return;
    q.value = ""; picks[0].value = picks[1].value = ""; picks[2].value = t.dataset.tag;
    if (hub.classList.contains("viewing")) { location.hash = "all"; }
    filter(); picks[2].focus();
  });
  window.addEventListener("hashchange", () => show(true));
  const start = new URLSearchParams(location.search);
  q.value = start.get("q") || ""; picks.forEach((p) => { const v = start.get(p.id); if ([...p.options].some((o) => o.value === v)) p.value = v; });
  filter(false); show(false);
})();
"""

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Insight hub · Group Trip Expense Splitting</title>
<meta name="description" content="Search what we already know before asking again. {len(insights)} checked insights from {PEOPLE} interviews.">
<!-- Note: Built by build-insight-hub.py from the insight files in 02-research/insights/. Don't edit this file: change those, then run the script again. -->
<link rel="stylesheet" href="hub.css">
<style>{STYLE}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<div class="layout">
{piece(r'<nav class="side-nav".*?</nav>').replace(' aria-current="page"', '').replace('href="insight-hub.html"', 'href="insight-hub.html" aria-current="page"')}

<div class="content">
{piece(r'<header class="site-header">.*?</header>')}

<main id="main">
    <div class="page-head">
      <div class="wrap">
        <h1>Insight hub</h1>
        <p class="lede">Search what we already know before asking again. Every insight here has been checked against what people said.</p>
      </div>
    </div>
    <div class="wrap hub">
      <div class="list" id="all">
      <form class="find" role="search" onsubmit="return false">
        <label class="wide full">Search<input id="q" type="search" placeholder="Try “cash” or “tiền mặt”" autocomplete="off"></label>
        <label>Type<select id="type"><option value="">All</option><option>Finding</option><option>Hypothesis</option></select></label>
        <label>Strength<select id="strength"><option value="">All</option><option>Strong</option><option>Medium</option><option>Weak</option></select></label>
        <label class="full">Tag<select id="tag"><option value="">All</option>{tag_options}</select></label>
      </form>
      <div class="count-row"><p id="count" role="status">{len(insights)} insights</p><button type="button" class="clear" id="clear" hidden>Clear</button></div>
      <div class="none" id="none" hidden><strong>Nothing found</strong><p>Try another word. If it's still not here, we haven't learned it yet, so it may be worth asking in the next interviews.</p></div>
      <ul class="grid grid-2">{"".join(card(i) for i in insights)}
      </ul>
      <p class="footnote">Strength shows how many people back an insight from their own experience. It doesn't show how common it is: we spoke to {PEOPLE} people.</p>
      </div>
{"".join(detail(i) for i in insights)}
    </div>
</main>

{piece(r'<footer>.*?</footer>')}
</div>
</div>
<script>{SCRIPT}</script>
</body>
</html>
"""
(HUB / "insight-hub.html").write_text(page, encoding="utf-8")
print(f"Built insight-hub.html ({len(insights)} of {len(every)} insights, {len(page) // 1024} KB)")
