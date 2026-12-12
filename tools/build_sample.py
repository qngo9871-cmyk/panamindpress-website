#!/usr/bin/env python3
"""Build the free sample PDF (sign-up reward) from the book's Kindle EPUB.
python3 tools/build_sample.py  -> free/learning-to-pay-attention-sample.pdf
Text comes verbatim from the published EPUB (Introduction + Chapters 1-2)."""
import re, zipfile, html, pathlib, subprocess, tempfile, os
ROOT = pathlib.Path(__file__).resolve().parent.parent
EPUB = pathlib.Path.home() / "Books Published/Learning to pay attention/Kindle/Learning-to-Pay-Attention-Kindle.epub"
PARTS = ["introduction-what-this-book-is-for", "chapter-1-attention-not-silence", "chapter-2-what-happens-when-you-sit-still"]
OUT = ROOT / "free/learning-to-pay-attention-sample.pdf"
z = zipfile.ZipFile(EPUB)
def chapter(name):
    x = z.read(f"OEBPS/{name}.xhtml").decode()
    title = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", x, re.S).group(1)).strip()
    title = title.title().replace(": ", ":<br>") if title.isupper() else title
    body = re.search(r'<div class="text"[^>]*>(.*)</div>\s*</div>\s*</body>', x, re.S).group(1)
    body = re.sub(r'<p class="implicit-break scene-break"></p>', '<p class="brk">&#8258;</p>', body)
    body = re.sub(r'<p class="first first-in-section[^"]*"><b>(.*?)</b></p>', r'<h3>\1</h3>', body)
    body = re.sub(r'<p class="[^"]*">', '<p>', body)
    return f'<section class="ch"><h2>{title}</h2>{body}</section>'
cover = (ROOT / "covers/learning-to-pay-attention.jpg").as_uri()
doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400&family=Spectral:ital,wght@0,400;0,500;1,400&family=Inter:wght@500;600&display=block" rel="stylesheet">
<style>
@page{{size:A5;margin:18mm 17mm 20mm;}}
@page :first{{margin:0;}}
body{{font:400 11pt/1.62 Spectral,Georgia,serif;color:#141209;margin:0;}}
.cover{{height:210mm;width:148mm;break-after:page;}} .cover img{{width:100%;height:100%;object-fit:cover;display:block;}}
.front{{break-after:page;padding-top:30mm;text-align:center;}}
.kick{{font:600 7.5pt/1 Inter,sans-serif;letter-spacing:.28em;text-transform:uppercase;color:#5f6b54;}}
.front h1{{font:400 26pt/1.1 Fraunces,Georgia,serif;margin:8mm 0 3mm;}}
.front .sub{{font-style:italic;font-size:12pt;color:#2b2920;}}
.front .by{{font:600 8pt/1 Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;margin-top:10mm;}}
.front .note{{margin-top:30mm;font-size:10pt;color:#2b2920;}}
.ch{{break-before:page;}}
h2{{font:400 19pt/1.15 Fraunces,Georgia,serif;margin:6mm 0 9mm;}}
h3{{font:600 8pt/1.3 Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#5f6b54;margin:7mm 0 3mm;break-after:avoid;}}
p{{margin:0 0 2.6mm;orphans:2;widows:2;}}
.brk{{text-align:center;color:#5f6b54;margin:4mm 0;}}
.end{{break-before:page;text-align:center;padding-top:22mm;}}
.end h2{{margin-bottom:5mm;}} .end p{{color:#2b2920;}}
.end a{{color:#141209;}}
.btn{{display:inline-block;margin:7mm 0 4mm;padding:3.2mm 7mm;background:#141209;color:#f7f4ee!important;text-decoration:none;font:600 8pt/1 Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;}}
.small{{font:500 8pt/1.6 Inter,sans-serif;color:#312e23;margin-top:12mm;}}
</style></head><body>
<div class="cover"><img src="{cover}"></div>
<div class="front"><div class="kick">Free sample</div><h1>Learning to Pay Attention</h1>
<div class="sub">A Short Introduction to Meditation</div><div class="by">Quinn Path</div>
<div class="note">The Introduction and the first two chapters,<br>with the compliments of Pana Mind Press.</div></div>
{''.join(chapter(c) for c in PARTS)}
<div class="end"><div class="kick">End of the sample</div><h2>Keep going</h2>
<p>Eleven more short chapters take the practice from one breath<br>to ten minutes of sitting, and into ordinary life.</p>
<a class="btn" href="https://payhip.com/b/87ByN">Get the full ebook</a>
<p><a href="https://panamindpress.com/#learning-to-pay-attention">panamindpress.com</a> &middot; also on Kindle, Apple Books and Kobo</p>
<p class="small">Copyright &copy; 2026 by Quinn Path. All rights reserved.<br>Published by Pana Mind Press.</p></div>
</body></html>"""
with tempfile.TemporaryDirectory() as d:
    h = pathlib.Path(d) / "s.html"; h.write_text(doc)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu",
                    "--no-pdf-header-footer", "--virtual-time-budget=8000", f"--print-to-pdf={OUT}", h.as_uri()],
                   check=True, capture_output=True)
print(OUT, OUT.stat().st_size)
