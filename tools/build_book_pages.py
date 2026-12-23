#!/usr/bin/env python3
"""Generate one page per book (books/<slug>/index.html) and sitemap.xml from the
catalogue cards in index.html. Run after ANY card change (new book, price, blurb,
trailer id): python3 tools/build_book_pages.py && python3 tools/build_jsonld.py
Pen-name rule: each page names only its own author; "More from" shows other titles
of the same publishing line with their own bylines, never an "also by" grouping."""
import datetime, html, json, pathlib, re

SITE = "https://panamindpress.com/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLE = {"can-you-do-dubbo-monday": "/free/can-you-do-dubbo-monday-sample.pdf"}
LINE_NAMES = {"nf": "Contemplative Nonfiction", "bs": "Buddhist Studies", "fi": "Fiction"}


def txt(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def grab(pat, block, default=""):
    m = re.search(pat, block, re.S)
    return m.group(1) if m else default


def describe(blurb, limit=158):
    out = ""
    for para in re.findall(r"<p[^>]*>(.*?)</p>", blurb, re.S):
        t = txt(para)
        if not t or t.endswith(":"):
            continue
        out = (out + " " + t).strip()
        if len(out) >= limit:
            break
    if len(out) > limit:
        out = out[:limit].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"
    return out


def esc(s):
    return html.escape(s, quote=True)


def fix_links(fragment):
    """Card HTML uses page-relative links; book pages live two levels down."""
    fragment = re.sub(r'href="#', 'href="/#', fragment)
    return re.sub(r'(src|href)="(covers|apps|free)/', r'\1="/\2/', fragment)


def parse():
    src = (ROOT / "index.html").read_text()
    books, line = [], "nf"
    for m in re.finditer(r'<div class="line-intro (\w+)">|<article class="book" id="([^"]+)"([^>]*)>(.*?)</article>', src, re.S):
        if m.group(1):
            line = m.group(1)
            continue
        slug, attrs, b = m.group(2), m.group(3), m.group(4)
        by = re.search(r'class="byline">By <a href="([^"]+)"[^>]*>([^<]+)</a>', b)
        buy = re.search(r'class="buy buy-direct" href="([^"]+)"[^>]*>(.*?)</a>', b, re.S)
        aud = re.search(r'class="buy buy-direct buy-audio" href="([^"]+)"[^>]*>(.*?)</a>', b, re.S)
        books.append({
            "slug": slug, "line": line,
            "short": grab(r'data-short="([^"]+)"', attrs),
            "title_html": re.sub(r"</?a[^>]*>", "", grab(r"<h3>(.*?)</h3>", b)).strip(),
            "sub_html": grab(r'<p class="sub">(.*?)</p>', b).strip(),
            "author": by.group(2).strip() if by else "", "author_url": by.group(1) if by else "",
            "cover": grab(r'<img src="([^"]+)"', b), "cover_alt": grab(r'<img src="[^"]+" alt="([^"]*)"', b),
            "formats": grab(r'<p class="formats">(.*?)</p>', b).strip(),
            "audio": (f'<div class="bp-audio"><a class="bp-buy" href="{aud.group(1)}" target="_blank" rel="noopener">{aud.group(2).strip()}</a>'
                      '<p class="bp-note">Instant MP3 download &middot; plays on any phone or computer</p></div>') if aud else "",
            "buy_href": buy.group(1) if buy else "", "buy_label": buy.group(2).strip() if buy else "",
            "also": re.findall(r'<p class="also">(.*?)</p>', b, re.S),
            "blurb": grab(r'<div class="blurb"[^>]*>(.*?)</div>', b),
        })
    return src, books


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>if(location.protocol==='http:'){{location.replace('https://'+location.host+location.pathname+location.search+location.hash);}}</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{page_title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="book">
<meta property="og:site_name" content="Pana Mind Press">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{cover}">
<meta property="og:image:alt" content="{cover_alt}">
<meta property="book:author" content="{author}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}{cover}">
<link rel="canonical" href="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400&family=Inter:wght@400;500;600&family=Spectral:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
<link rel="stylesheet" href="/css/book.css">
<script type="application/ld+json">
{jsonld}
</script>
<link rel="icon" type="image/png" href="/brand/favicon.png">
<link rel="apple-touch-icon" href="/brand/apple-touch-icon.png">
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <a class="brand" href="/">
      <img class="mark" src="/brand/mark.png" alt="" width="68" height="64">
      <span class="words">
      <span class="name">Pana Mind Press</span>
      <span class="kicker">Independent Publisher</span>
      </span>
    </a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false">&#9776;</button>
    <nav class="main" aria-label="Primary">
      <a href="/" aria-current="page">Catalogue</a>
      <a href="/#apps">Apps</a>
      <a href="/about.html">The Press</a>
      <a href="/contact.html">Contact</a>
    </nav>
  </div>
</header>

<main class="bookpage {line}">
  <div class="wrap">
    <p class="crumbs"><a href="/">Catalogue</a> &rsaquo; <a href="/#{slug}">{line_name}</a></p>
    <div class="bp-grid">
      <aside class="bp-side">
        <img class="bp-cover" src="/{cover}" alt="{cover_alt}" width="776" height="1200">
        <p class="bp-formats">{formats}</p>
        <a class="bp-buy" href="{buy_href}" target="_blank" rel="noopener">{buy_label}</a>
        <p class="bp-note">Instant EPUB download &middot; works on Kindle, Apple Books, Kobo &amp; all e-readers</p>
        {audio}
        <div class="bp-also">{also}</div>
        {trailer}
      </aside>
      <article class="bp-main">
        <p class="bp-line">{line_name}</p>
        <h1>{title_html}</h1>
        <p class="bp-sub">{sub_html}</p>
        <p class="bp-byline">By <a href="{author_url}" target="_blank" rel="noopener">{author}</a></p>
        <div class="bp-rule"></div>
        <div class="bp-blurb">{blurb}</div>
        <div class="bp-end"><a class="bp-buy" href="{buy_href}" target="_blank" rel="noopener">{buy_label}</a><span>Instant download, direct from the press</span></div>
        {sample}
        {excerpt}
      </article>
    </div>
    <section class="bp-more">
      <h2>More {line_name_lower} from Pana Mind Press</h2>
      <div class="row">{more}</div>
    </section>
  </div>
</main>

<footer class="site">
  <div class="wrap">
    <span class="colophon-mark">Pana Mind Press</span>
    <nav aria-label="Footer">
      <a href="/">Catalogue</a>
      <a href="/about.html">The Press</a>
      <a href="/contact.html">Contact</a>
    </nav>
    <p class="legal">&copy; <span id="yr"></span> Pana Mind Press. All rights reserved.</p>
  </div>
</footer>

<script>
  document.getElementById('yr').textContent = new Date().getFullYear();
  var t = document.querySelector('.nav-toggle'), n = document.querySelector('nav.main');
  t && t.addEventListener('click', function(){{ var o = n.classList.toggle('open'); t.setAttribute('aria-expanded', o); }});
</script>
</body>
</html>
"""


def build():
    src, books = parse()
    out_dir = ROOT / "books"
    out_dir.mkdir(exist_ok=True)
    for b in books:
        url = f"{SITE}books/{b['slug']}/"
        title, sub = txt(b["title_html"]), txt(b["sub_html"])
        desc = describe(b["blurb"])
        price = re.search(r"\$([\d.]+)", b["buy_label"])
        node = {"@type": "Book", "@id": SITE + "#" + b["slug"], "name": title, "alternativeHeadline": sub,
                "url": url, "image": SITE + b["cover"], "description": describe(b["blurb"], 400),
                "author": {"@type": "Person", "name": b["author"], "url": b["author_url"]},
                "publisher": {"@type": "Organization", "name": "Pana Mind Press", "url": SITE},
                "inLanguage": "en", "bookFormat": "https://schema.org/EBook"}
        if price:
            node["offers"] = {"@type": "Offer", "price": price.group(1), "priceCurrency": "USD",
                              "url": b["buy_href"], "availability": "https://schema.org/InStock"}
        amazon = [h for p in b["also"] for h in re.findall(r'href="(https://www\.amazon\.com/[^"]*dp/[^"]+)"', p)]
        if amazon:
            node["sameAs"] = amazon
        crumbs = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Catalogue", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": title, "item": url}]}
        jsonld = json.dumps({"@context": "https://schema.org", "@graph": [node, crumbs]},
                            ensure_ascii=False, indent=1).replace("</", "<\\/")
        trailer = ""
        if b["short"]:
            trailer = (f'<div class="bp-trailer"><p>Watch the trailer</p><div class="frame">'
                       f'<iframe src="https://www.youtube-nocookie.com/embed/{b["short"]}?rel=0&amp;modestbranding=1&amp;playsinline=1" '
                       f'title="{esc(title)} trailer" loading="lazy" allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture" '
                       f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div></div>')
        sample = ""
        if b["slug"] in SAMPLE:
            sample = (f'<p class="bp-sample">Not sure yet? <a href="/#subscribe">Get the first three chapters free</a> '
                      f'when you join the Pana Mind Press list.</p>')
        excerpt = ""
        xf = ROOT / "excerpts" / f"{b['slug']}.json"
        if xf.exists():
            x = json.loads(xf.read_text())
            if x["paras"]:
                h = re.sub(r"\s*[—–]\s*", ": ", x["heading"])
                if h.isupper():
                    h = " ".join(w if w in ("I", "II", "III", "IV") else w.capitalize() if i == 0 or w.lower() not in ("a", "an", "the", "and", "of", "in", "to", "for", "on", "at", "or", "with") or i == len(h.split()) - 1 else w.lower() for i, w in enumerate(h.lower().split()))
                    h = re.sub(r"(: )(\w)", lambda m: m.group(1) + m.group(2).upper(), h)
                paras = "".join(f"<p>{esc(t)}</p>" for t in x["paras"])
                excerpt = (f'<section class="bp-excerpt" id="read"><h2>Read the opening</h2>'
                           f'<p class="bp-ex-head">{esc(h)}</p><div class="bp-ex-text">{paras}</div>'
                           f'<p class="bp-ex-cont">Want to keep reading?</p>'
                           f'<a class="bp-buy" href="{b["buy_href"]}" target="_blank" rel="noopener">{b["buy_label"]}</a></section>')
        others = [o for o in books if o["line"] == b["line"] and o["slug"] != b["slug"]]
        more = "".join(
            f'<a href="/books/{o["slug"]}/"><img src="/{o["cover"]}" alt="{esc(o["cover_alt"])}" loading="lazy">'
            f'<span class="t">{o["title_html"]}</span><span class="a">{esc(o["author"])}</span></a>' for o in others)
        page = PAGE.format(
            SITE=SITE, page_title=esc(f"{title} by {b['author']}: {sub}" if len(f"{title} by {b['author']}: {sub}") <= 95 else f"{title} by {b['author']}") + " | Pana Mind Press",
            og_title=esc(f"{title} by {b['author']}"), desc=esc(desc), url=url, cover=b["cover"],
            cover_alt=esc(b["cover_alt"]), author=esc(b["author"]), author_url=b["author_url"],
            jsonld=jsonld, line=b["line"], line_name=LINE_NAMES[b["line"]],
            line_name_lower=LINE_NAMES[b["line"]].lower() if b["line"] != "bs" else "Buddhist studies",
            slug=b["slug"], formats=b["formats"], buy_href=b["buy_href"], buy_label=b["buy_label"],
            audio=b["audio"], also="".join(f"<p>{fix_links(p)}</p>" for p in b["also"]), trailer=trailer,
            title_html=b["title_html"], sub_html=b["sub_html"], blurb=fix_links(b["blurb"]),
            sample=sample, excerpt=excerpt, more=more)
        d = out_dir / b["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page)
    # remove pages for books no longer on the site
    live = {b["slug"] for b in books}
    for d in out_dir.iterdir():
        if d.is_dir() and d.name not in live:
            (d / "index.html").unlink(missing_ok=True)
            d.rmdir()
    today = datetime.date.today().isoformat()
    urls = [(SITE, "1.0"), (SITE + "about.html", "0.5"), (SITE + "contact.html", "0.3")] + \
           [(f"{SITE}books/{b['slug']}/", "0.8") for b in books]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n" for u, p in urls)
        + "</urlset>\n")
    # catalogue titles link to their pages (crawlable; the pop-up JS still opens on click)
    new = re.sub(r'(<article class="book" id="([^"]+)"[^>]*>(?:(?!</article>).)*?)<h3>(?!<a)(.*?)</h3>',
                 lambda m: f'{m.group(1)}<h3><a href="books/{m.group(2)}/">{m.group(3)}</a></h3>', src, flags=re.S)
    if new != src:
        (ROOT / "index.html").write_text(new)
    print(len(books), "book pages + sitemap written")


if __name__ == "__main__":
    build()
