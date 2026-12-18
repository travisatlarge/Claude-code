#!/usr/bin/env python3
# © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.
"""Build a GoHighLevel member portal lesson post in the portal style.

Two modes.

Inventory the original post (run first):
  python3 build_post.py inventory original.html

Build the post and its paste pack from source markup:
  python3 build_post.py build source.html --original original.html \
      --pack pack.json --out OUTDIR --name YYYY-MM-DD-course-lesson \
      [--brand brand.json]

brand.json sets the member's colors (any key may be left out):
  {"heading": "#0b213f", "link": "#1f9fe6", "button": "#f86011", "text": "#1f2a3a"}

Source markup uses the component vocabulary in references/style-system.md.
The build converts it to inline-styled HTML that survives the GHL editor,
runs every check, and writes OUTDIR/NAME-post.html and
OUTDIR/NAME-paste-pack.html. Exit code 1 on any failed check.
"""
import argparse, html as H, json, re, sys
from bs4 import BeautifulSoup, NavigableString

FONT = "-apple-system,BlinkMacSystemFont,Roboto,Arial,sans-serif"
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")


def make_styles(NAVY="#0b213f", BLUE="#1f9fe6", ORANGE="#f86011", BODY="#1f2a3a"):
  return {
    "wrap": f"font-family:{FONT};font-size:18px;line-height:1.7;color:{BODY};max-width:800px;margin:0 auto;padding:10px 6px 48px;",
    "h2": f"font-size:32px;line-height:1.2;color:{NAVY};font-weight:800;margin:52px 0 20px;padding-bottom:12px;border-bottom:3px solid #e8edf3;",
    "h2first": f"font-size:32px;line-height:1.2;color:{NAVY};font-weight:800;margin:6px 0 20px;padding-bottom:12px;border-bottom:3px solid #e8edf3;",
    "h3": f"font-size:28px;line-height:1.25;color:{NAVY};font-weight:700;margin:40px 0 14px;",
    "p": "font-size:18px;line-height:1.7;margin:0 0 22px;",
    "list": "font-size:18px;margin:0 0 26px;padding-left:30px;",
    "check": "font-size:18px;margin:0 0 26px;padding-left:0;list-style:none;",
    "li": "margin:0 0 14px;",
    "lip": "font-size:18px;line-height:1.65;margin:0;",
    "strong": f"color:{NAVY};",
    "linkspan": f"color:{BLUE};",
    "big": f"font-size:28px;line-height:1.3;font-weight:800;color:{NAVY};margin:0 0 6px;",
    "bigsub": "font-size:18px;line-height:1.6;color:#44556a;margin:0 0 26px;",
    "linktitle": f"font-size:22px;line-height:1.35;font-weight:800;color:{NAVY};margin:30px 0 8px;",
    "prompt": f"background:#f5f7f8;border-left:5px solid {BLUE};padding:18px 22px;margin:0 0 26px;border-radius:4px;",
    "plabel": f"font-size:13px;line-height:1.4;color:{BLUE};margin:0 0 8px;",
    "ptext": f"font-size:18px;line-height:1.65;color:{NAVY};margin:0;",
    "note": f"background:#fff7f2;border-left:5px solid {ORANGE};padding:18px 22px;margin:0 0 26px;border-radius:4px;",
    "notep": "font-size:18px;line-height:1.7;margin:0 0 14px;",
    "notelast": "font-size:18px;line-height:1.7;margin:0;",
    "btn": f"display:inline-block;background:{ORANGE};padding:14px 28px;margin:0 0 26px;",
    "btnp": "font-size:18px;line-height:1.4;margin:0;",
    "btna": "color:#ffffff;text-decoration:none;",
    "img": "max-width:100%;clear:both;border-radius:8px;",
  }


S = make_styles()


def load_brand(path):
    """Read brand.json and rebuild the styles. Bad or missing colors keep the default."""
    global S
    b = json.load(open(path, encoding="utf-8"))
    keys = {"heading": "NAVY", "link": "BLUE", "button": "ORANGE", "text": "BODY"}
    args = {}
    for k, v in keys.items():
        c = str(b.get(k, "")).strip()
        if c and HEX.match(c): args[v] = c
        elif c: print(f"note  brand color {k}={c!r} is not #RRGGBB: default kept")
    S = make_styles(**args)
    return args
DASHES = ("\u2014", "\u2013")


def styled_link(soup, href, text, size=None):
    """a > strong > u > span(color): the link look that survives the editor."""
    a = soup.new_tag("a", href=href, target="_blank", rel="noopener")
    st = soup.new_tag("strong"); u = soup.new_tag("u")
    sp = soup.new_tag("span", style=S["linkspan"] + (f"font-size:{size}px;" if size else ""))
    sp.string = text
    u.append(sp); st.append(u); a.append(st)
    return a


def convert(src):
    soup = BeautifulSoup(src, "html.parser")
    # buttons: <p><a data-btn href>LABEL</a></p>
    for a in list(soup.find_all("a", attrs={"data-btn": True})):
        text, href, par = a.get_text(), a["href"], a.parent
        div = soup.new_tag("div", style=S["btn"]); p = soup.new_tag("p", style=S["btnp"])
        na = soup.new_tag("a", href=href, target="_blank", rel="noopener", style=S["btna"])
        st = soup.new_tag("strong"); sp = soup.new_tag("span", style="color:#ffffff;"); sp.string = text
        st.append(sp); na.append(st); p.append(na); div.append(p)
        (par if par.name == "p" and par.get_text(strip=True) == text.strip() else a).replace_with(div)
    # big link: one key resource. <p class="mtm-biglink"><a href>Title</a><span>what it is</span></p>
    for p in list(soup.find_all("p", class_="mtm-biglink")):
        a = p.find("a"); sub = p.find("span", recursive=False)
        newp = soup.new_tag("p", style=S["big"]); newp.append(styled_link(soup, a["href"], a.get_text(), 28))
        p.replace_with(newp)
        if sub and sub.get_text(strip=True):
            p2 = soup.new_tag("p", style=S["bigsub"]); p2.string = sub.get_text(); newp.insert_after(p2)
    # link title: an item in a linked series. <p class="mtm-linktitle"><a href>Title</a></p>
    for p in list(soup.find_all("p", class_="mtm-linktitle")):
        a = p.find("a"); newp = soup.new_tag("p", style=S["linktitle"])
        newp.append(styled_link(soup, a["href"], a.get_text(), 22)); p.replace_with(newp)
    # prompt box: <div class="mtm-prompt"><b>Label</b>exact text</div>
    for d in list(soup.find_all("div", class_="mtm-prompt")):
        b = d.find("b"); label = b.get_text().upper(); b.extract()
        nd = soup.new_tag("div", style=S["prompt"])
        pl = soup.new_tag("p", style=S["plabel"]); st = soup.new_tag("strong"); st.string = label; pl.append(st)
        pt = soup.new_tag("p", style=S["ptext"])
        for ch in list(d.children): pt.append(ch.extract())
        nd.append(pl); nd.append(pt); d.replace_with(nd)
    # note box: <div class="mtm-note"><p>...</p></div>
    for d in list(soup.find_all("div", class_="mtm-note")):
        ps = d.find_all("p", recursive=False)
        for i, p in enumerate(ps): p["style"] = S["notelast"] if i == len(ps) - 1 else S["notep"]
        del d["class"]; d["style"] = S["note"]
    # lists, checklists
    for ul in soup.find_all(["ul", "ol"]):
        chk = "mtm-check" in (ul.get("class") or [])
        if ul.get("class"): del ul["class"]
        ul["style"] = S["check"] if chk else S["list"]
        for li in ul.find_all("li", recursive=False):
            li["style"] = S["li"]; p = soup.new_tag("p", style=S["lip"])
            if chk: p.append(NavigableString("☐ "))
            for ch in list(li.children): p.append(ch.extract())
            li.append(p)
    # headings
    first_tag = soup.find(True)
    for h in soup.find_all(["h2", "h3"]):
        h["style"] = (S["h2first"] if h is first_tag else S["h2"]) if h.name == "h2" else S["h3"]
    # images keep their source and alt, styled to fit any column
    for img in soup.find_all("img"):
        w = img.get("width")
        img["style"] = "height:auto;" + (f"width:{w}px;" if w else "") + S["img"]
    for p in soup.find_all("p"):
        if not p.get("style"): p["style"] = S["p"]
    for a in list(soup.find_all("a")):
        if a.find("span"): continue
        a.replace_with(styled_link(soup, a["href"], a.get_text()))
    for s in soup.find_all("strong"):
        if s.find("span") or s.find_parent("a"): continue
        s["style"] = S["strong"]
    return f'<div style="{S["wrap"]}">' + str(soup).strip() + "</div>"


def hrefs(html):
    soup = BeautifulSoup(html, "html.parser")
    return [H.unescape(a.get("href", "")).strip() for a in soup.find_all("a") if a.get("href")]


def inventory(path):
    raw = open(path, encoding="utf-8").read()
    soup = BeautifulSoup(raw, "html.parser")
    words = len(soup.get_text(" ").split())
    print(f"words {words}")
    for h in soup.find_all(["h1", "h2", "h3", "h4"]):
        print(f"{h.name}: {h.get_text(' ', strip=True)}")
    print("links:")
    for a in soup.find_all("a"):
        print(f"  [{a.get_text(' ', strip=True)[:70]}] {H.unescape(a.get('href', ''))}")
    for img in soup.find_all("img"):
        print(f"image: {img.get('src')} alt={img.get('alt')!r}")
    for f in soup.find_all("iframe"):
        print(f"embed: {f.get('src')}")
    print(f"tables {len(soup.find_all('table'))}  lists {len(soup.find_all(['ul', 'ol']))}  empty paragraphs {sum(1 for p in soup.find_all('p') if not p.get_text(strip=True) and not p.find('img'))}")
    text = soup.get_text()
    dashes = "yes" if any(d in text for d in DASHES) else "none"
    arrows = "yes" if re.search("[→←]", text) else "none"
    print(f"em or en dashes {dashes}  arrows {arrows}")


def checks(src, out, original):
    fails, notes = [], []
    soup = BeautifulSoup(out, "html.parser")
    if any(d in out for d in DASHES): fails.append("em or en dash in the output")
    if "class=" in out: fails.append("a class attribute survived: " + ", ".join(sorted(set(re.findall(r'class="([^"]*)"', out)))))
    if soup.find("table"): fails.append("a table survived: convert it to a labeled list")
    if soup.find("h1"): fails.append("an H1 in the body: the lesson title is the H1")
    if "data-btn" in out: fails.append("an unconverted button")
    empties = [p for p in soup.find_all("p") if not p.get_text(strip=True) and not p.find("img")]
    if empties: fails.append(f"{len(empties)} empty paragraph(s)")
    bad = [h for h in hrefs(out) if not re.match(r"^(https?://|mailto:|#)", h)]
    if bad: fails.append("links without a real URL: " + ", ".join(bad))
    if original:
        old, new = set(hrefs(original)), set(hrefs(out))
        gone, added = sorted(old - new), sorted(new - old)
        for g in gone: notes.append("link removed or replaced: " + g)
        for a in added: notes.append("link added: " + a)
    return fails, notes


PACK = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Portal Post Paste Pack</title>
<style>
:root{--navy:#0b213f;--blue:#1f9fe6;--orange:#f86011;--bg:#f3f5f8;--card:#fff;--rule:#e6e9ee;--muted:#55657a}
*{box-sizing:border-box} body{margin:0;background:var(--bg);color:#1f2a3a;font-family:-apple-system,BlinkMacSystemFont,Roboto,Arial,sans-serif}
.wrap{max-width:880px;margin:0 auto;padding:28px 16px 60px}
.k{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--blue);font-weight:700;margin:0 0 8px}
h1{font-size:30px;line-height:1.2;color:var(--navy);margin:0 0 10px} .sub{font-size:17px;line-height:1.6;color:var(--muted);margin:0 0 22px}
.bar{position:sticky;top:0;z-index:5;display:flex;gap:12px;align-items:center;flex-wrap:wrap;background:var(--card);border:1px solid var(--rule);border-radius:10px;padding:14px 16px;margin:0 0 22px;box-shadow:0 10px 24px -18px rgba(11,33,63,.4)}
.btn{min-height:48px;padding:0 22px;border:0;border-radius:8px;background:var(--orange);color:#fff;font-weight:800;font-size:16px;cursor:pointer}
.btn:hover{background:#e54f04} .btn:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.how{font-size:14.5px;color:var(--muted);line-height:1.5}
.card{background:var(--card);border:1px solid var(--rule);border-radius:10px;padding:20px 22px;margin:0 0 22px}
.card h2{font-size:20px;color:var(--navy);margin:0 0 10px} .card ul{margin:0;padding-left:22px} .card li{margin:0 0 8px;line-height:1.55;font-size:16px}
.flag{border-left:5px solid var(--orange);background:#fff7f2}
.portal{background:var(--card);border:1px solid var(--rule);border-radius:10px;padding:22px 26px}
.portal .lbl{font-size:15px;font-weight:600;margin:0 0 14px;color:#111}
textarea{position:absolute;left:-9999px;top:0}
@media (max-width:600px){.portal{padding:16px}}
</style></head><body><div class="wrap">
<p class="k">__KICKER__</p><h1>__TITLE__</h1>
<p class="sub">__SUB__</p>
<div class="bar"><button class="btn" id="copy">Copy the post HTML</button><span class="how">__CHARS__ characters, styles built into every line so the editor keeps them.</span></div>
__CARDS__
<div class="portal"><p class="lbl">About this Lesson (preview)</p>__POST__</div>
<textarea id="src" aria-hidden="true" tabindex="-1">__ESCAPED__</textarea>
</div>
<script>
(function(){var b=document.getElementById('copy'),t=document.getElementById('src');
function done(ok){b.textContent=ok?'Copied':'Copy failed: select the preview instead';setTimeout(function(){b.textContent='Copy the post HTML'},2200);}
function fb(){try{t.style.left='0';t.select();var ok=document.execCommand('copy');t.style.left='-9999px';done(ok);}catch(e){done(false)}}
b.addEventListener('click',function(){var v=t.value;if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(v).then(function(){done(true)},fb);}else fb();});})();
</script></body></html>"""


def card(title, items, flag=False):
    if not items: return ""
    lis = "".join("<li>" + H.escape(x) + "</li>" for x in items)
    return f'<div class="card{" flag" if flag else ""}"><h2>{H.escape(title)}</h2><ul>{lis}</ul></div>'


def build(a):
    src = open(a.source, encoding="utf-8").read()
    original = open(a.original, encoding="utf-8").read() if a.original else ""
    brand = load_brand(a.brand) if a.brand else {}
    pack = json.load(open(a.pack, encoding="utf-8")) if a.pack else {}
    out = convert(src)
    fails, notes = checks(src, out, original)
    logged = " ".join(pack.get("requested", []) + pack.get("also", []))
    unlogged = [n for n in notes if n.startswith("link removed") and n.split(": ", 1)[1] not in logged]
    soup = BeautifulSoup(out, "html.parser")
    h2, h3 = len(soup.find_all("h2")), len(soup.find_all("h3"))
    words = len(soup.get_text(" ").split()); links = len(hrefs(out))
    post_path = f"{a.out}/{a.name}-post.html"; pack_path = f"{a.out}/{a.name}-paste-pack.html"
    open(post_path, "w", encoding="utf-8").write(out)
    cards = (card("One call for you" if len(pack.get("flags", [])) == 1 else "Calls for you", pack.get("flags", []), True)
             + card("Your changes", pack.get("requested", []))
             + card("Also fixed while I was in there", pack.get("also", []))
             + card("Structure", pack.get("structure", [])))
    page = (PACK.replace("__KICKER__", H.escape(pack.get("kicker", "Member portal post")))
            .replace("__TITLE__", H.escape(pack.get("title", a.name)))
            .replace("__SUB__", H.escape(pack.get("sub", "Copy the HTML, open the post in GoHighLevel, switch the editor to its HTML view, replace everything, save.")))
            .replace("__CHARS__", f"{len(out):,}").replace("__CARDS__", cards)
            .replace("--navy:#0b213f", "--navy:" + brand.get("NAVY", "#0b213f"))
            .replace("--blue:#1f9fe6", "--blue:" + brand.get("BLUE", "#1f9fe6"))
            .replace("--orange:#f86011", "--orange:" + brand.get("ORANGE", "#f86011"))
            .replace("__POST__", out).replace("__ESCAPED__", H.escape(out)))
    if any(d in page for d in DASHES): fails.append("em or en dash in the paste pack text")
    open(pack_path, "w", encoding="utf-8").write(page)
    for n in notes: print("note  " + n)
    for u in unlogged: print("WARN  removed link not mentioned in the change log: " + u.split(": ", 1)[1])
    for f in fails: print("FAIL  " + f)
    print(f"QA: {h2} H2s | {h3} H3s | {words} words | {links} links | {len(out):,} characters | "
          f"{'PASS' if not fails else 'FAIL'}")
    print(post_path); print(pack_path)
    return 1 if fails else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    i = sp.add_parser("inventory"); i.add_argument("original")
    b = sp.add_parser("build"); b.add_argument("source"); b.add_argument("--original"); b.add_argument("--pack")
    b.add_argument("--out", default="."); b.add_argument("--name", required=True); b.add_argument("--brand")
    a = ap.parse_args()
    if a.cmd == "inventory": inventory(a.original); sys.exit(0)
    sys.exit(build(a))
