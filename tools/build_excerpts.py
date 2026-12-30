#!/usr/bin/env python3
"""Build the "Read the opening" excerpt for every book page, verbatim from each book's Kindle EPUB.

Writes excerpts/<slug>.json ({heading, paras}); build_book_pages.py shows it under the blurb.
Takes the first chapter-like section (skips title, copyright, contents, acknowledgments, epigraph,
preface, author's note and part dividers) and stops at the paragraph end after ~WORDS words.
New book = add its EPUB path to E, run this, then build_book_pages.py.
"""
import html, json, os, re, zipfile

H = os.path.expanduser("~/Books Published/")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS = 650
SKIP = re.compile(r"^(title-page|contents|copyright|acknowledg|epigraph|preface|authors-note|dedication|also-by|part-\d+$|part-[ivx]+-)")
E={
'forty-three-days':'Forty Three Days Of Fire - A Journey Into The Hidden Universe/Kindle_v2/Forty-Three-Days-Of-Fire-Kindle.epub',
'between-sets':'Between Set Book/Revised Edition/Ebooks/Kindle/Between-Sets-Kindle.epub',
'learning-to-pay-attention':'Learning to pay attention/Revised Edition/Ebooks/Learning to Pay Attention - A Short Introduction to Meditation/Kindle/Learning-to-Pay-Attention-Kindle.epub',
'morning-coffee':'Morning Coffee /Revised Edition 2026/Ebooks/Morning Coffee - A Simple Daily Practice for Difficult Feelings/Kindle/Morning-Coffee-Kindle.epub',
'what-you-carry-to-bed':'What You Carry to Bed/Ebooks/What You Carry to Bed - Mindfulness for a Racing Mind and Better Sleep/Kindle/What-You-Carry-to-Bed-Kindle.epub',
'where-your-eyes-go':'Where Your Eyes Go/Ebooks/Where Your Eyes Go - Mindfulness for a Phone-Tired Mind/Kindle/Where-Your-Eyes-Go-Kindle.epub',
'next-please':'Next, Please/Ebooks/Next, Please - How to Stay Calm When You Deal with People All Day/Kindle/Next-Please-Kindle.epub',
'the-trip-you-dont-remember':"The Trip You Don't Remember/Ebooks/The Trip You Don't Remember - Mindfulness for Driving/Kindle/The-Trip-You-Dont-Remember-Kindle.epub",
'the-walk-you-already-take':'The Walk You Already Take/Ebooks/The Walk You Already Take - Mindfulness for Walking/Kindle/The-Walk-You-Already-Take-Kindle.epub',
'the-meal-you-dont-taste':"The Meal You Don't Taste/Ebooks/The Meal You Don't Taste - Mindfulness for Cooking & Eating/Kindle/The-Meal-You-Dont-Taste-Kindle.epub",
'the-conversation-you-dont-hear':"The Conversation You Don't Hear/Ebooks/The Conversation You Don't Hear - Mindfulness for Listening/Kindle/The-Conversation-You-Dont-Hear-Kindle.epub",
'the-punch-you-dont-see':"The Punch You Don't See/Ebooks/The Punch You Don't See - Mindfulness for Martial Arts/Kindle/The-Punch-You-Dont-See-Kindle.epub",
'running-with-a-free-mind':"Running with a Free Mind/Ebooks/Running with a Free Mind - Mindfulness for Running/Kindle/Running-with-a-Free-Mind-Kindle.epub",
'notes-from-the-cushion':'Notes From The Cushion /Kindle/Notes-from-the-Cushion-and-the-Kitchen-Table-Kindle.epub',
'one-bag-to-burma':"One Bag To Burma/One Bag to Burma - A Traveller's Tale of Monks, Monasteries and an Unlikely Friendship/Kindle/One-Bag-to-Burma-Kindle.epub",
'can-you-do-dubbo-monday':"Can You Do Dubbo Monday/Can You Do Dubbo Monday - An Optometrist's Travels Around Australia/Kindle/Can-You-Do-Dubbo-Monday-Kindle.epub",
'until-its-right':"Until It's Right/Until It's Right - Six Weeks in Vietnam with My Father/Kindle/Until-Its-Right-Kindle.epub",
'a-pen-torch-and-a-surfboard':'A Pen Torch and a Surfboard/A Pen Torch and a Surfboard - From Sumatra to the Sahara to the Footsteps of the Buddha/Kindle/A-Pen-Torch-and-a-Surfboard-Kindle.epub',
'way-of-insight':'Way of Insight Book/Kindle/Way-of-Insight-Kindle.epub',
'buddhism-come-and-see':'Buddhism Come and See/Buddhism- Come and See - A Beginner’s Guide to the Buddha’s Teaching, the Traditions, and the Practice/Kindle/Buddhism-Come-and-See-Kindle.epub',
'dreaming-mind':'The Dreaming Mind book/Published_Dreaming Mind final files/Kindle/The-Dreaming-Mind-Kindle.epub',
'night-as-path':'The Night As Path/Revised Edition/Ebooks Tibetan Dream Yoga/Tibetan Dream Yoga and Lucid Dreaming - A Thousand-Year-Old Buddhist Practice and How to Begin/Kindle/Tibetan-Dream-Yoga-and-Lucid-Dreaming-Kindle.epub',
'the-recognition':'The Recognition/Final book files/With Amazon Review Request Version/Kindle/The-Recognition-Kindle.epub',
'blood-and-leaves':'Blood & Leaves/Final book files/v9-with Amazon review request/Kindle/Blood--Leaves-Kindle.epub',
'the-last-telegraph-pole':'The Last Telegraph Pole/The Last Telegraph Pole/Kindle/The-Last-Telegraph-Pole-Kindle.epub',
'table-fourteen':'Table Fourteen/Ebooks/Table Fourteen/Kindle/Table-Fourteen-Kindle.epub',
}


def text(frag):
    frag = re.sub(r"<br\s*/?>", " ", frag)
    return html.unescape(re.sub(r"<[^>]+>", "", frag)).strip()

for slug, rel in E.items():
    z = zipfile.ZipFile(H + rel)
    opf = [n for n in z.namelist() if n.endswith(".opf")][0]
    o = z.read(opf).decode()
    man = {}
    for item in re.findall(r"<item\b[^>]*>", o):
        i = re.search(r'id="([^"]+)"', item); h = re.search(r'href="([^"]+)"', item)
        if i and h: man[i.group(1)] = h.group(1)
    base = os.path.dirname(opf)
    for idref in re.findall(r'<itemref[^>]*idref="([^"]+)"', o):
        href = man[idref]
        if SKIP.match(os.path.splitext(os.path.basename(href))[0]):
            continue
        doc = z.read(os.path.join(base, href).lstrip("/")).decode()
        body = doc.split("<body", 1)[1]
        heads = [text(h) for h in re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", body, re.S)]
        heads = [h for h in heads if h]
        paras, n = [], 0
        for p in re.findall(r"<p\b[^>]*>(.*?)</p>", body, re.S):
            t = re.sub(r"\s+", " ", text(p))
            if not t or (heads and t in heads):
                continue
            paras.append(t); n += len(t.split())
            if n >= WORDS:
                break
        heading = " ".join(heads[:2]) if heads else ""
        m = re.search(r"chapter-0*(\d+)", href)
        if m and not re.match(r"(?i)(chapter|introduction|prologue)", heading):
            heading = f"Chapter {m.group(1)}: {heading}"
        json.dump({"heading": heading, "paras": paras, "words": n}, open(f"{ROOT}/excerpts/{slug}.json", "w"), ensure_ascii=False, indent=1)
        print(f"{slug}: {os.path.basename(href)} | {heading[:60]} | {n} words, {len(paras)} paras")
        break
