#!/usr/bin/env python3
"""Make a Pinterest card (1000x1500 PNG) for one Dhammapada verse.

Uses the same verses and the same day rule as the site's 'Verse for today' box
(verse/dhammapada.js: 31 Dec 2026 = verse 1, one verse a day, all 423 in turn).
Text: Bhikkhu Sujato's translation, CC0.

  python3 tools/verse_pin.py            # today's verse
  python3 tools/verse_pin.py 62         # a given verse
Prints the PNG path, then the pin title, description and link as JSON.
"""
import datetime, html, json, os, re, subprocess, sys, tempfile

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.expanduser("~/Books Published/_Pins/dhammapada")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def load():
    js = open(os.path.join(SITE, "verse/dhammapada.js"), encoding="utf-8").read()
    verses = {}
    for n, text, slug in re.findall(r'\[\s*(\d+),\s*"((?:[^"\\]|\\.)*)",\s*"([a-z0-9-]+)"\s*\]', js):
        verses[int(n)] = (json.loads('"' + text + '"'), slug)
    titles = dict(re.findall(r'"([a-z0-9-]+)"\s*:\s*"((?:[^"\\]|\\.)*)"', js.split("var T", 1)[1])) if "var T" in js else {}
    return verses, titles


def todays_number(total):
    d = datetime.date.today()
    day = (datetime.date(d.year, d.month, d.day) - datetime.date(1970, 1, 1)).days
    return ((day - 20818) % total) + 1


def render(n, text, path):
    lines = text.split("\n")
    longest = max(len(l) for l in lines)
    size = 58 if len(text) < 140 else 50 if len(text) < 230 else 43 if len(text) < 330 else 37
    if longest * size * 0.47 > 820:
        size = int(820 / (longest * 0.47))
    body = "<br>".join(html.escape(l) for l in lines)
    page = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;1,9..144,400&family=Inter:wght@500;600&display=block" rel="stylesheet">
<style>
html,body{{margin:0;width:1000px;height:1500px;overflow:hidden;background:#f7f4ee;color:#141209}}
.wrap{{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 90px}}
.kicker{{font:600 22px/1 Inter,sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#5f6b54;margin-bottom:56px}}
.rule{{width:90px;height:3px;background:#5f6b54;margin-bottom:56px}}
.verse{{font:400 {size}px/1.38 Fraunces,Georgia,serif;letter-spacing:-.005em}}
.ref{{font:500 24px/1.4 Inter,sans-serif;color:#2b2920;margin-top:60px}}
.foot{{position:absolute;left:90px;right:90px;bottom:80px;display:flex;justify-content:space-between;align-items:center;
  font:600 22px/1 Inter,sans-serif;letter-spacing:.14em;color:#2b2920;border-top:2px solid #ddd7c8;padding-top:34px}}
.foot img{{height:46px}}
</style></head><body><div class="wrap">
<div class="kicker">Dhammapada &middot; Verse {n}</div><div class="rule"></div>
<div class="verse">{body}</div>
<div class="ref">Translated by Bhikkhu Sujato</div></div>
<div class="foot"><span>PANA MIND PRESS</span><span>panamindpress.com</span></div>
</body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(page)
        src = f.name
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1000,1500", "--virtual-time-budget=6000", f"--screenshot={path}", "file://" + src],
                   check=True, capture_output=True)
    os.unlink(src)


def main():
    verses, titles = load()
    n = int(sys.argv[1]) if len(sys.argv) > 1 else todays_number(len(verses))
    text, slug = verses[n]
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"dhammapada-{n:03d}.png")
    render(n, text, path)
    book = titles.get(slug, slug.replace("-", " ").title())
    first = text.split("\n")[0].rstrip(";:,.")
    info = {
        "verse": n,
        "png": path,
        "title": f"Dhammapada, verse {n}: {first}"[:100],
        "description": f"{text.replace(chr(10), ' ')}\n\nDhammapada, verse {n}, translated by Bhikkhu Sujato. "
                       f"A new verse every day at panamindpress.com. Related reading: {book}.",
        "link": f"https://panamindpress.com/books/{slug}/",
        "board": "Dhammapada Verses",
    }
    print(path)
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
