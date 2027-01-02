"""Note: Combines the hub pages listed in PAGES into all-pages.html.

Edit those pages (and hub.css) as usual, then run this from the project folder:  python3 "Knowledge hub/build-all-pages.py"
Don't edit all-pages.html by hand: the next run replaces it.
Also refreshes the saved copies of persona.md, journey-map.md, opportunities.md and opportunity-maps.md inside their pages in 03-define/, and runs build-insight-hub.py.
"""
import re
import runpy
from pathlib import Path

HUB = Path(__file__).resolve().parent  # the Knowledge hub folder
ROOT = HUB.parent  # the project folder
PAGES = [("home", "index.html"), ("context", "context.html"), ("research", "research.html"),
         ("desk-research", "desk-research.html"), ("user-interview", "user-interview.html")]
PARENT = {"desk-research": "research", "user-interview": "research"}  # which menu item to highlight

ROUTER = r"""
/* Pages and tabs. An address can name a page (#context), a tab (#design-principles) or a section (#journey). */
(() => {
  const pages = [...document.querySelectorAll(".page")];
  const menu = [...document.querySelectorAll(".side-nav a")];
  const sections = document.querySelector(".site-header nav");  // Purpose and Journey, on Product intro only
  const remember = (key, how) => { try { history[how](null, "", "#" + key); } catch (e) { /* some file previews block this */ } };

  function showTab(tab) {
    tab.closest(".tabs").querySelectorAll(".tab").forEach((t) => {
      const on = t === tab;
      t.setAttribute("aria-selected", on);
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
  }
  function showPage(page) {
    pages.forEach((p) => { p.hidden = p !== page; });
    sections.hidden = page.dataset.page !== "home";
    const parent = page.dataset.parent;
    menu.forEach((a) => {
      if (a.getAttribute("href") === "#" + (parent || page.dataset.page)) a.setAttribute("aria-current", parent ? "true" : "page");
      else a.removeAttribute("aria-current");
    });
    document.title = page.dataset.title;
  }
  /* Returns false when the address isn't a page, tab or section. */
  function go(key) {
    const page = pages.find((p) => p.dataset.page === (key || "home"));
    if (page) { showPage(page); window.scrollTo({ top: 0, behavior: "instant" }); return true; }
    const tab = document.getElementById("tab-" + key);
    if (tab) { showPage(tab.closest(".page")); showTab(tab); window.scrollTo({ top: 0, behavior: "instant" }); return true; }
    const section = document.getElementById(key);
    if (section && section.matches("section")) { showPage(section.closest(".page")); section.scrollIntoView(); return true; }
    return false;
  }

  document.querySelectorAll(".tabs").forEach((list) => {
    const tabs = [...list.querySelectorAll(".tab")];
    const open = (tab) => { showTab(tab); remember(tab.id.replace("tab-", ""), "replaceState"); };
    tabs.forEach((t) => t.addEventListener("click", () => open(t)));
    list.addEventListener("keydown", (e) => {
      const i = tabs.indexOf(document.activeElement), last = tabs.length - 1;
      const to = { ArrowRight: i === last ? 0 : i + 1, ArrowLeft: i === 0 ? last : i - 1, Home: 0, End: last }[e.key];
      if (to === undefined) return;
      e.preventDefault();
      open(tabs[to]);
      tabs[to].focus();
    });
    showTab(tabs[0]);
  });

  document.addEventListener("click", (e) => {
    const link = e.target.closest('a[href^="#"]');
    if (!link || e.metaKey || e.ctrlKey || e.shiftKey) return;
    const key = link.getAttribute("href").slice(1);
    if (go(key)) { e.preventDefault(); remember(key, "pushState"); }
  });
  window.addEventListener("popstate", () => go(location.hash.slice(1)));
  if (!go(location.hash.slice(1))) go("home");
})();
"""


def one(pattern, text):
    found = re.findall(pattern, text, re.S)
    if len(found) != 1:
        raise SystemExit(f"Expected one match for {pattern!r}, found {len(found)}")
    return found[0]


def local_links(text):
    """index.html#journey -> #journey, context.html -> #context, and so on."""
    for name, file in PAGES:
        text = text.replace(f'href="{file}#', 'href="#').replace(f'href="{file}"', f'href="#{name}"')
    return text


src = {name: (HUB / file).read_text(encoding="utf-8") for name, file in PAGES}
home = src["home"]

mains = []
for name, _ in PAGES:
    title = one(r"<title>(.*?)</title>", src[name])
    parent = f' data-parent="{PARENT[name]}"' if name in PARENT else ""
    body = one(r'<main id="main">\n(.*?)</main>', src[name])
    mains.append(f'<div class="page" data-page="{name}" data-title="{title}"{parent}{"" if name == "home" else " hidden"}>\n{body}</div>\n')

nav = one(r'(<nav class="side-nav".*?</nav>)', home).replace('href="#top"', 'href="#home"')
home_script = one(r"<script>\n(.*?)</script>", home)
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{one(r"<title>(.*?)</title>", home)}</title>
<meta name="description" content="{one(r'<meta name="description" content="(.*?)">', home)}">
<!-- Note: Built by build-all-pages.py from {", ".join(file for _, file in PAGES)} and hub.css.
  Don't edit this file: change those, then run the script again. -->
<style>
{(HUB / "hub.css").read_text(encoding="utf-8")}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<div class="layout">
{nav}

<div class="content">
{one(r'(<header class="site-header">.*?</header>)', home)}

<main id="main">
{"".join(mains)}</main>

{one(r"(<footer>.*?</footer>)", home)}
</div>
</div>

<script>
(() => {{
{home_script}}})();
{ROUTER}</script>
</body>
</html>
"""
page = local_links(page)

ids = re.findall(r'\sid="([^"$]+)"', page.split("<script>\n")[0])
repeated = {i for i in ids if ids.count(i) > 1}
if repeated:
    raise SystemExit(f"These ids are used on more than one page: {sorted(repeated)}")

(HUB / "all-pages.html").write_text(page, encoding="utf-8")
print(f"Built all-pages.html ({len(page) // 1024} KB)")

# Keep each page's saved copy the same as its .md file, for when it's opened as a file.
for page_name, md_name in [("bookkeeper.html", "persona.md"), ("journey-map.html", "journey-map.md"),
                           ("opportunities.html", "opportunities.md"), ("opportunity-maps.html", "opportunity-maps.md")]:
    md_page = ROOT / "03-define" / page_name
    md = (ROOT / "03-define" / md_name).read_text(encoding="utf-8").strip().replace("</script", "<\\/script")
    html = md_page.read_text(encoding="utf-8")
    opening = '<script type="text/markdown" id="saved-copy">\n'
    one(re.escape(opening) + r"(.*?)</script>", html)
    before, after = html.split(opening)
    md_page.write_text(before + opening + md + "\n" + after[after.index("</script>"):], encoding="utf-8")
    print(f"Updated the saved copy in 03-define/{page_name}")

# The insight hub is its own page, built from the insight files.
runpy.run_path(str(HUB / "build-insight-hub.py"))
