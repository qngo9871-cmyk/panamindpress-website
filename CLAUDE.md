# Pana Mind Press Website

Imprint website for Pana Mind Press. Static HTML/CSS site, published via GitHub
Pages with a custom domain (CNAME). Books-first catalogue: presents titles
grouped by publishing line, with author names as bylines that link OUT to each
author's own home (all three -> their Amazon author pages; quinnpath.org is being retired, Q 12-13; Sage Kane / Quyen Ngo -> their
Amazon author pages). 

## Critical editorial rule
The three pen names (Quinn Path, Sage Kane, Quyen Ngo) must NEVER be presented
as the same person. No shared bios, no author photos on this site, no language
implying common authorship. They are three distinct authors published by one
press. Keep copyright footer as "Pana Mind Press", never a personal name.

## Stack
- Static HTML / CSS / JavaScript (no framework, no build step)
- GitHub Pages hosting; .nojekyll present so all files serve as-is
- CNAME set to panamindpress.com (registered at Cloudflare)

## Structure
- index.html      -- imprint hero + full catalogue (3 lines, 9 books)
- about.html      -- about the press (imprint only, no authors)
- contact.html    -- single imprint contact address
- css/style.css   -- house style (intentionally NOT the Quinn Path look)
- covers/         -- book cover JPGs (see covers/README.md for exact filenames)
- sitemap.xml, robots.txt -- SEO (replace REPLACE-WITH-DOMAIN after domain set)

## Outstanding TODOs (search the code for "TODO")
- Add 4 covers: dreaming-mind, night-as-path, the-recognition, blood-and-leaves
  (Quinn Path's 4 covers also need copying from quinnpath.org into covers/)
- Add prices for the 4 non-Quinn-Path books
- Add Amazon product URLs for the 2 Sage Kane books (currently point to author page)
- Set imprint contact email in contact.html
- Set domain in CNAME, sitemap.xml, robots.txt

## Deploy (GitHub Pages)
1. Create repo, push these files.
2. Settings -> Pages -> deploy from branch (root).
3. Add CNAME file containing the apex domain; set DNS A records to GitHub Pages
   (185.199.108-111.153) + www CNAME to <user>.github.io. Enforce HTTPS.

## NEW BOOK CHECKLIST (Q 2026-12-13: automatic for every new book, no need to ask)
1. Add the card to index.html (cover 776x1200 in covers/, blurb div, Payhip buy button, Amazon + Books2Read "also" line).
2. Add its EPUB to tools/build_excerpts.py and run `python3 -I tools/build_excerpts.py`, then `python3 tools/build_book_pages.py && python3 tools/build_jsonld.py` -> books/<slug>/ page (buy buttons, own title/description), sitemap, Google book data.
3. Post the book's trailer Short on the Pana Mind Press YouTube channel; description includes "Buy the ebook: https://panamindpress.com/books/<slug>/" (recipe: memory project_book_trailers).
4. Add data-short="<id>" to the card, re-run both scripts, commit + push, check the trailer on the book page and in the pop-up.

## Instructions for Claude Code
At the end of every session, update this Current State section to reflect progress.

## Current State (2026-12-26)
- Table Fourteen (Sage Kane, Tom Lam #2, after The Last Telegraph Pole) + The Trip You Don't Remember (Quinn Path, MWYA #3, after Where Your Eyes Go): cards/pages/excerpts/JSON-LD live (110368a). Payhip iAXrN / sfhtA US$4.99; Books2Read Zwxywl / qzKlzO; 'Amazon Kindle: coming soon'. TODO: Google Play links once GGKEY:2RLRFBNWPSC / GGKEY:2UNN9LTJPWS are live; Amazon after KDP (27 Dec+); data-short once the Shorts are up; paperback price once Ingram is set. Trip excerpt heading hand-set to 'INTRODUCTION: THE SAME ROAD TWICE' (builder appends the 'At the wheel' subhead; re-fix after any rerun, and after a rerun restore morning-coffee, night-as-path, what-you-carry-to-bed, where-your-eyes-go excerpts with git checkout).

## Current State (2026-12-23)
- AUDIOBOOKS (Theo Silk digital voice, US$9.99, Q 12-23): What You Carry to Bed Payhip y10wh, Learning to Pay Attention OzyiM, Where Your Eyes Go idAOU. Each card has 'Audiobook $9.99' on the formats line and a second <p class="also"> 'Audiobook (N min, digital voice): buy the MP3 audiobook' line (build_book_pages.py copies every also line). Add Google Play / Spotify / ElevenReader links to that same line as each goes live.

## Current State (2026-12-22)
- Where Your Eyes Go (Quinn Path, Mindfulness Where You Are #1, 18th card, after What You Carry to Bed): card/page/excerpt/JSON-LD live; Payhip qUB6O US$4.99; data-short jt8ChL6_scM; 'also' line = Books2Read xgEdKD + 'Amazon Kindle: coming soon'. TODO: Google Play link once GGKEY:9XZUY2FGUH9 is live; Amazon Kindle link after KDP (27 Dec reset); paperback price on the formats line once Ingram is set.
- FIXED 12-22: build_book_pages.py's heading regex could run past the end of a card, which had linked the Meditation Anchor + Way of Insight app headings to the 43 Days page. It now stays inside one <article>.

## Current State (2026-12-20, evening)
- What You Carry to Bed (Quinn Path, 17th card, after Morning Coffee): card/page/excerpt/JSON-LD live; buy button = Payhip 7yPXU US$4.99; data-short VCvezt7YlyY; 'also' line has Books2Read WKjOnW only. TODO: add Amazon link when the Kindle ASIN (KDP A3GI4G2BGXG0SX) is live and Google Play link when GGKEY:LJDCJ4YW4GW is live, then rerun build_book_pages.py + build_jsonld.py.

## Current State (2026-12-20, later)
- Morning Coffee REVISED EDITION (same ISBN/title; NEW subtitle 'A Simple Daily Practice for Difficult Feelings'): cover covers/morning-coffee.jpg = 776x1200 centre-crop of Dewi's Revs_Morning_KINDLE_4.jpg; card + book page blurb = blurb-FINAL (questions only); formats line now 'Kindle $4.99 · Paperback' (hardcover retired, Q 12-20); build_excerpts.py -> Revised Edition 2026/Ebooks/.../Kindle epub, excerpt heading hand-set to 'Introduction: The Gap' (re-fix after any rerun, like Night as Path). Payhip ePg9v DONE 12-20: new Kindle epub (old 415 kb file deleted), Dewi cover only, new description (Kindle/EPUB notes kept), US$4.99; data-short still the OLD trailer meHtJQwFPac until the new Short is made.

## Current State (2026-12-20)
- Learning to Pay Attention REVISED EDITION (same ISBN/title/subtitle): new cover (covers/learning-to-pay-attention.jpg, 776x1200 centre-crop of the new 1600x2560 Kindle cover: path across a misty lawn at sunrise), card blurb = new store blurb (questions only); build_excerpts.py points at ~/Books Published/Learning to pay attention/Revised Edition/Ebooks/Learning to Pay Attention - A Short Introduction to Meditation/Kindle/ (excerpt = 'Introduction: What This Book Is For'). Night as Path excerpt heading restored by hand after the rerun. Commit 58b6aea, verified live.
- Payhip 87ByN DONE 12-20: revised Kindle epub (old 150 KB file deleted), new cover only, new description (Kindle/EPUB notes kept), US$4.99; site button + JSON-LD now $4.99. Trailer Short P5FQvwl2MEI still shows the OLD cover.

## Current State (2026-12-17)
- Between Sets REVISED EDITION (same ISBN, same title): card blurb replaced with the new store blurb; tools/build_excerpts.py points at ~/Books Published/Between Set Book/Revised Edition/Ebooks/Kindle/Between-Sets-Kindle.epub (excerpt = 'Introduction: One Minute'). Price $3.99 everywhere (Q 12-17). Rebuild also caught up 4 pages that missed the 12-15 Amazon paperback links.
- The Night as Path REVISED EDITION (12-18, same ISBN/title/subtitle): card blurb = Version B store blurb (questions only); build_excerpts.py points at ~/Books Published/The Night As Path/Revised Edition/Ebooks/The Night as Path - .../Kindle/The-Night-as-Path-Kindle.epub; excerpt heading hand-fixed to 'Chapter 1: The Dream You Believed' (the builder joins the first subhead into it; re-fix after any rerun).

## Current State (2026-12-15)
- LOGO (Q approved 12-15): new leaf-page mark in the masthead beside the name on every page (brand/mark.png, .brand .mark in css; book pages via tools/build_book_pages.py template), favicon brand/favicon.png + brand/apple-touch-icon.png. All logo versions: ~/Books Published/_Publisher Logos/Pana Mind Press (...)/. brand/pana-mind-press-logo.png (JSON-LD Organization logo + Payhip About photo) is now the new stacked logo on paper, 800x800 (12-15); the old wordmark copy is in _Publisher Logos/.../old wordmark; brand/logo-source.html renders the OLD wordmark, don't regenerate from it.
- Payhip store About photo swapped to the new logo 12-15 (store builder > About the Press > Replace > upload > select > Choose this image > Save Changes > Publish; verified live).
- Menu links (Q: too faint): nav.main now .8rem, weight 600, color --ink.

## Current State (2026-12-13)
- SITE IMPROVEMENTS (Q approved items 2-5 of the 12-13 review; Q says the Payhip prices below Kindle are correct, leave them):
  - TRAILERS: 10 book cards carry `data-short="<YouTube id>"`; the dialog's side column shows "Watch the trailer" with a 9:16 youtube-nocookie iframe, created on open and removed on close (stops playback). Cards with a trailer show "▶ About & trailer" (kept short so it never wraps on 390px phones and breaks row alignment). NEW SHORT = add data-short to its <article>. Ids are in ~/Projects/bookcovers/trailers/YOUTUBE_TODO.md.
  - SHARE PREVIEW: brand/og-image.jpg 1200x630 (rendered from tools/og-image.html via headless Chrome --window-size=1200,630 --screenshot). og:image/url/site_name + twitter summary_large_image on all 3 pages; canonicals are absolute https URLs.
  - STRUCTURED DATA: JSON-LD (Organization + WebSite + one Book per card: author Person, cover, Payhip Offer price, Amazon sameAs) between JSONLD:START/END markers in index.html head. GENERATED: after any book/price change run `python3 tools/build_jsonld.py`. No ratings in it on purpose (third-party Amazon ratings).
  - BOOK PAGES (12-13, SEO): books/<slug>/index.html for all 14, GENERATED by `python3 tools/build_book_pages.py` from the index.html cards (title/sub/byline/formats/buy/also/blurb/data-short), plus css/book.css. Each has its own <title>/description/og/canonical, Book + Breadcrumb JSON-LD, trailer iframe, "More <line> from Pana Mind Press" (same line, own bylines: pen-name rule). The script also rewrites sitemap.xml (home, about, contact, 14 book pages) and wraps each card <h3> in a link to its page (the pop-up JS still opens on click; the link is for crawlers). RULE: after ANY card change run build_book_pages.py THEN build_jsonld.py, commit both.
  - FIXED 12-13: build_jsonld.py's article regex ignored cards with data-short, so JSON-LD had only 4 books from the trailer change until this fix.
  - SEARCH CONSOLE (12-13): Domain property sc-domain:panamindpress.com owned by eyeq111@gmail.com (Google /u/1/). Verified by DNS TXT google-site-verification=_DNDS_skG0... (KEEP that record or verification lapses). Sitemap https://panamindpress.com/sitemap.xml submitted: Success, 17 pages. Cloudflare login for panamindpress.com is qngo9871@gmail.com (NOT sagekane772, which only has patientvisiononline.com). The old API token at ~/.cloudflare/ was on the previous Mac and is not on this one.
  - EXCERPTS (12-13, unique text for search): every book page has "Read the opening" (~650 words, verbatim from the book's Kindle EPUB; first chapter-like section) + a buy button. GENERATED: `python3 -I tools/build_excerpts.py` -> excerpts/<slug>.json, then build_book_pages.py. New book = add its EPUB path to E in build_excerpts.py.
  - BING (12-13): Bing Webmaster Tools account via Google sign-in (eyeq111); panamindpress.com + qngo9871-cmyk.github.io imported from Search Console, both sitemaps submitted. Bing feeds DuckDuckGo/Yahoo/ChatGPT search.
  - KDP KEYWORDS (12-13, Q approved): new 7 keywords on 43 Days, Recognition, Morning Coffee; typo fixes on Dreaming Mind + Night as Path. Categories: Recognition Literary>Psychological -> Genre Fiction>Metaphysical; Until It's Right = Travel > Asia > Vietnam + Genre Fiction>Biographical & Autofiction + Genre Fiction>Travel & Vacation (General Humor swapped out 12-13, Q approved; re-published, in Amazon review). KDP gotcha: Save and Continue navigates, so click via setTimeout and read the result in a separate step.
  - GOOGLE PLAY BOOKS (12-13): all 14 ebooks added in Partner Center (eyeq111 /u/1/, account 612961090607009186), publisher Pana Mind Press, GGKEY ids, USD = Kindle price, WORLD, paid to the iQ profile. GGKEYs + Play Store ids in ~/Books Published/_GooglePlay/ggkeys.txt. Q 12-13: site cards link Google Play in the 'Or buy from' line (11 live books; JSON-LD sameAs includes the Play URL). Add the link for dreaming-mind, the-recognition, blood-and-leaves when they go live (ids in ggkeys.txt).
  - SEARCH CHECK DUE ~2027-01-03: open Search Console (eyeq111) Performance for panamindpress.com and qngo9871-cmyk.github.io, tune titles/descriptions toward the searches that bring clicks.
  - LEAD MAGNET: sign-up block now "Start with a free sample": free/can-you-do-dubbo-monday-sample.pdf (cover, Author's Note + Ch 1-3 verbatim from the Kindle EPUB, about 14% of the book, end page with Payhip cIHFC/site links), built by `python3 tools/build_sample.py`. Q chose Dubbo 12-13 (funniest, self-contained chapters; first version was Learning to Pay Attention, removed). Success message links the PDF. MailerLite welcome email (automation 'Pana Mind Press Welcome', Sage Kane login) has a 'Your free sample' section linking the PDF since 12-13 (editing needs the automation paused, then Activate).

## Current State (2026-12-12)
- 15th book (2026-12-13): Sage Kane, "The Last Telegraph Pole" (Sahara thriller, no real subtitle; card .sub says "A Novel"). Card after Blood & Leaves (#the-last-telegraph-pole). Cover covers/the-last-telegraph-pole.jpg (776x1200 from Dewi's 1600x2560 ebook cover). Payhip mjeEC $4.99, Books2Read XgBA1L (D2D 4552306). KDP title AFD7JDYG6FI84 in review: add Amazon link + Google Play link when live. data-short TODO when the trailer Short is posted.
- 14th book: Quinn Path, "A Pen Torch and a Surfboard: From Sumatra to the Sahara to the Footsteps of the Buddha" (travel memoir, creative nonfiction). Card after Until It's Right (#a-pen-torch-and-a-surfboard). Cover covers/a-pen-torch-and-a-surfboard.jpg (776x1200 from Dewi's 1600x2560 ebook cover). Payhip 4A3Sa $4.99, Books2Read DAXkvA (D2D 4550764). Amazon link TODO when the Kindle ASIN is live (KDP title A1ZI4G09T7G3II). Paperback via IngramSpark (CSS9930487), live after Q approves the proof.

## Current State (2026-12-11)
- 13th book: Quinn Path, "Until It's Right: Six Weeks in Vietnam with My Father". Card after Dubbo. Payhip FoY4A $4.99, Books2Read qzKn8O. Amazon link TODO when the Kindle ASIN is live.
- BOOK DETAIL POP-UP (Q asked for the Amazon description on click, "professional and compelling"): every card has an id (cover filename slug, e.g. #until-its-right), an "About this book" button, and a hidden `<div class="blurb">` holding the description (copied from the Payhip page, which matches Amazon; Payhip's "What you get"/Kindle lines removed). Clicking the cover, title or button opens `<dialog id="book-dialog">`: cover + price + buy on the left, line label, title, subtitle, byline, first paragraph as a large hook, the rest in body type, lines ending ":" as small labels, "• " lines as a list. Deep link: panamindpress.com/#<slug> opens that book; Back closes it. NEW BOOK = also add its blurb div (paste the Amazon description) or the pop-up is empty.
- Testing locally: the http->https redirect script at the top of index.html breaks localhost; test on a copy with that line removed.

## Current State (2026-11-26)
- 11th book added: Quinn Path, "One Bag to Burma" (novel). Moved 11-26 (Q) to sit right after Notes from the Cushion at the end of the Contemplative Nonfiction line, with the other Quinn Path books, not in Fiction. Cover covers/one-bag-to-burma.jpg (776x1200, from Dewi's 1600x2560 ebook cover). Payhip product ucaCj at US$4.99 (= Kindle). Amazon ASIN B0GXCS44M5. Formats line shows a "New" tag instead of a rating.
- 12th book added 2026-11-28: Quinn Path, "Can You Do Dubbo Monday?: An Optometrist's Travels Around Australia" (travel novel). Card placed right after One Bag to Burma (end of Contemplative Nonfiction line, with the Quinn Path books). Cover covers/can-you-do-dubbo-monday.jpg (776x1200 from Dewi's v2 1600x2560 ebook cover). Payhip cIHFC US$4.99 (= Kindle). Books2Read e0pKAE. Kindle ASIN B0H6BV9Y87 (live 11-28), Amazon link added to the "also" line 11-29.
- Books2Read link added 11-27: https://books2read.com/u/lKZA2q (D2D book id 4525288, D2D ISBN 9798235942660). Paperback via IngramSpark, live after Q approves the proof.

## Current State (2026-11-09)
- MEDITATION APPS section added to index.html (`<section id="apps">`, between the catalogue and the
  signup), styles in the inline <style> (`.apps`/`.app`). "Apps" link added to the primary nav on all
  3 pages (index.html#apps). Presented as "from Pana Mind Press" with no author name (pen-name rule).
  Card 1: Meditation Anchor (App Store id 6763665393, icon apps/meditation-anchor.png 240px from the
  app repo). No prices on the card (subscription prices can change; "Free to download · 7-day free
  trial" stays true).
- 2026-11-10: Card 2 Way of Insight added (app id 6832348129, approved + READY_FOR_SALE 11-10, icon
  apps/way-of-insight.png from the app's AppIcon). Way of Insight book card got a "Companion app" line
  linking to #apps. Each app card now shows 3 screenshots (apps/shots/*.jpg, 360px wide JPEGs, lazy
  loaded; .shots row pinned to card bottom via align-content:space-between). Anchor shots came from
  its US App Store listing (English set isn't in the repo); Way of Insight shots from
  ~/Projects/WayOfInsight/screenshots/final/en. Picks: Anchor idle/sit/summary; WOI home/path/check-in.
  The 404 was not propagation: the USA territory was switched off in ASC (fixed 11-11). Buttons now use
  Apple's full canonical URLs (apps.apple.com/us/app/<slug>/id...), both verified 200.
  Verified via headless Chrome at 1300px and true 390px (iframe).

## Current State (2026-11-08)
- DIRECT EBOOK SALES via Payhip (account qngo9871@gmail.com, store "Pana Mind Press", checkout
  connected). All 10 books are Payhip digital products: EPUB (from ~/Books Published final Kindle
  folders) + cover + description + "Send to Kindle" note, "Product is an ebook" (reduced EU VAT) on,
  Payhip prices set by Q 11-08 (USD): 43 Days 5.99, Learning to Pay Attention 3.99, Morning Coffee 4.99, Blood & Leaves 4.99, others = Kindle price. Several are below Kindle (KDP price-match risk accepted by Q). Card "Kindle $X" labels are US list prices; Blood & Leaves KDP US price is $3.99 (amazon.com.au shows A$5.57, AUD). Other labels not re-verified against KDP. None are in KDP Select.
  Product codes: 43 Days cx0Rg, Between Sets jR45K, Learning to Pay Attention 87ByN, Morning Coffee
  ePg9v, Notes from the Cushion GEh1T, Dreaming Mind nF2WO, Night as Path zjgF0, Way of Insight
  SEnm9, The Recognition 18rlI, Blood & Leaves SYjw4 (https://payhip.com/b/<code>).
- Catalogue cards: primary filled button "Buy the ebook · $X" -> Payhip; Amazon + Books2Read are a
  quiet "Or buy from ..." text line (`.book .buy-direct` / `.book .also`, inline <style>). Catalogue
  intro line now pitches direct EPUB purchase; print is Amazon-only. If a price changes on KDP,
  change it in Payhip AND the button label here.
- Payhip store About section (2026-11-09): heading "About the Press", text = shortened about.html,
  photo = brand/pana-mind-press-logo.png (800x800 wordmark render; the site has no image logo).
  Regenerate from brand/logo-source.html with headless Chrome (--window-size=800,800 --screenshot).
  Edit in Payhip store builder -> About Me section; set image via Replace -> picker -> "Choose this
  image" (closing the picker with X reverts it), then Save Changes + Publish.

## Current State (2026-11-07)
- Secondary store link is now a BOXED BUTTON matching "Buy on Amazon" (people ignored the old
  underlined text link). Label shortened to "Apple Books, Kobo & more" (uppercase via CSS). Styles
  are in the inline <style> in index.html (`.book .buy-alt`); at <=640px both buttons stretch to
  card width, centered, tighter tracking (2-up phone grid wraps the long label to 2 even lines).
  Way of Insight still has the hidden placeholder span (same class) so row alignment holds.
  Verified via headless Chrome render at 1300px and true 390px (iframe).

## Current State (2026-11-06)
- SUBSCRIBE OUTAGE FIXED: every signup failed ("Sorry, something went wrong") because the Sage Kane
  MailerLite account (login sagekane772@gmail.com, account name "Pana Mind Press") had 482 active
  subscribers vs the FREE PLAN LIMIT OF 250 (ML lowered it). ML API returned 413 "might exceed the
  current subscriber limit"; the Worker relays that as success:false. All 482 came from one CSV
  import on 2025-12-07 (scraped business list, never emailed, none from the website). Bulk-moved all
  of them to Unsubscribed (kept as records, not deleted) -> 0 active. Re-tested via the Worker:
  success:true, test address active. NOTE: the Quinn Path ML account (qngo9871@gmail.com login) is
  NOT the one the site uses. If signups fail again, check Plan usage in the Sage Kane account first.
- Welcome automation verified same day: fresh address (Gmail +alias) got "Welcome to Pana Mind Press"
  5s after signup and it arrived in Gmail; test address then unsubscribed. GOTCHA: re-subscribing an
  EXISTING address only restores it (no group re-join) so the welcome email does NOT re-send — always
  test with a brand-new address. Active subscribers now 1 (qngo8@yahoo.com) of 250.

## Current State (2026-06-20)
- 10th book added — Quyen Ngo, "Way of Insight" (Buddhist Studies line). Kindle $3.99
  (ebook; paperback price TBD), Amazon ASIN B0H656DTQJ. Cover covers/way-of-insight.jpg.
  No reviews yet so no star rating shown. NO Books2Read/D2D link yet — the card has an
  INVISIBLE buy-alt placeholder (`<span class="buy-alt" ... visibility:hidden>`) reserving
  the "Also on Apple Books, Kobo & more" line so the Buy button aligns; swap it for the
  real `<a>` once the D2D universal page exists (TODO comment is on the card in index.html).
- ALL 10 COVERS NORMALIZED to 776x1200. Previously off-standard: way-of-insight (749),
  morning-coffee (811 — the old "1025x1200 near-square" note is now STALE), the-recognition
  (847), blood-and-leaves (847). Off-standard aspect ratios render at different heights in a
  row (the CSS frame's aspect-ratio:2/3 acts as a floor, not a hard clip — narrower covers
  overflow taller, wider ones stay shorter), which made rows look uneven. Fixed by trimming
  side margins to 776x1200 (center-crop, no title text lost). RULE: every new cover must be
  exactly 776x1200 or it will be uneven next to the others.
- CSS alignment reserves (css/style.css): `.book .sub { min-height: 4.1rem }` (3 lines) and
  `.book h3 { min-height: 2.36em }` (2 lines) so bylines/prices/buttons line up across a row
  regardless of how many lines each title/subtitle wraps to. Buy button uses margin-top:auto
  (bottom-anchored), so every card needs a buy-alt line (real or the hidden placeholder).
- Verified even via headless Chrome render + per-column text-row measurement (all 3 rows).

## Current State (2026-06-17)
- SUBSCRIBE FORM FIX: the form no longer posts to the MailerLite jsonp endpoint. That endpoint
  forced double opt-in (baked into the form, unchangeable via API or the new UI) and its
  confirmation emails were never delivered, so signups died silently. The form now POSTs (multipart,
  field `email` + `website` honeypot) to a Cloudflare Worker `pmp-subscribe`
  (https://pmp-subscribe.qngo9871.workers.dev), which calls the MailerLite API to add the subscriber
  as `active` to the "Pana Mind Press" group — welcome automation fires immediately, no confirmation
  step. Worker source + deploy.sh live in /Users/user/panamindpress-subscribe-worker/ (not in this
  repo). ML key is the Worker's `ML_TOKEN` secret. CF deploy token: ~/.cloudflare/panamindpress-workers.token.
  Success copy updated to "You're subscribed…". Verified end-to-end (active signup + welcome email).

## Current State (2026-06-15, later)
- Readability pass: darkened the three ink tones (final --ink #141209, --ink-soft #2b2920,
  --ink-faint #312e23) and bolded the small uppercase labels (kicker/eyebrows/colophon/section
  nums/bylines -> font-weight 600, tighter tracking). The faint #8b8678 labels were unreadable.
- Amazon ratings updated on catalogue cards: 43 Days of Fire 4.6 (31), The Recognition 4.6 (26),
  Morning Coffee 5.0 (2), Blood & Leaves 5.0 (3), The Dreaming Mind 5.0 (1),
  Learning to Pay Attention 5.0 (1). Notes from the Cushion already 5.0 (1).
  Between Sets + Night as Path have no reviews yet (no rating shown). All pushed + live.

## Current State (2026-06-15)
- 9th book added — Quinn Path, "Notes from the Cushion and the Kitchen Table" (Kindle $4.99 /
  Paperback $13.99), cover at covers/notes-from-the-cushion.jpg (RGB 776x1200).
- Newsletter migrated Web3Forms -> MailerLite. Subscribe form posts client-side to MailerLite
  jsonp endpoint (account 1967807 "Sage Kane", form 190283260541011131, group "Pana Mind Press",
  double opt-in ON). Sending domain panamindpress.com authenticated (DKIM CNAME + merged SPF +
  verification TXT + DMARC, all in Cloudflare). Welcome automation live; sender + account company
  name set to "Pana Mind Press" <hello@panamindpress.com> (never Sage Kane — pen-name rule).
  Quinn Path uses a SEPARATE MailerLite account (2211845). API key: ~/.mailerlite/api.token.
- Availability: about.html + catalogue note say ebooks are also on Apple Books/Kobo/B&N/etc.;
  every catalogue card has a per-book "Also on Apple Books, Kobo & more" Books2Read link
  (books2read.com/u/CODE, ebooks wide via Draft2Digital). Codes verified live in index.html.
- Outstanding: NOTHING.

## Current State (2026-06-14)
- Scaffold unzipped to /Users/user/Pana Mind Press Website/ (home folder, not iCloud).
- CATALOGUE COMPLETE — all 8 books have cover + USD price + real Amazon product link:
  - Quinn Path: forty-three-days, between-sets, learning-to-pay-attention, morning-coffee.
  - Quyen Ngo: dreaming-mind ($7.99), night-as-path ($7.99).
  - Sage Kane: the-recognition ($4.99), blood-and-leaves ($2.99) — product links wired.
- REDESIGN (2026-06-14): rebuilt css/style.css as a cover-forward literary house style —
  large covers in a centered flex gallery, Fraunces (display) + Spectral (body) + Inter
  (labels) via Google Fonts (links in all 3 HTML heads), stronger line dividers, refined
  hero/footer, hover states, responsive 3-up/2-up. Covers use object-fit:cover @2/3.
  NOTE: morning-coffee.jpg is near-square (1025x1200) so it crops at the sides in the 2/3
  frame — acceptable but a true 2:3 cover would sit better.
- COVERS OPTIMIZED via Pillow: all -> RGB, max 1200px, q80, stripped metadata, progressive.
  Total 7.5MB -> 1.2MB. morning-coffee was CMYK+ICC (wrong colors in some browsers) -> RGB.
- Contact email set to hello@panamindpress.com (still need Cloudflare Email Routing to receive it).
- Domain: CNAME, sitemap.xml, robots.txt all use panamindpress.com.
- Deployed: GitHub repo qngo9871-cmyk/panamindpress-website, Pages from main/root, CNAME live.
  Live over http://panamindpress.com (www -> apex).
- DNS DONE via Cloudflare API (token saved at ~/.cloudflare/panamindpress-dns.token, chmod 600,
  zone a58c37d3cc90fbe26000e02b90bb7afd): 4 apex A (185.199.108-111.153) + www CNAME to
  qngo9871-cmyk.github.io, all DNS-only. Resolves correctly via 1.1.1.1.
- HTTPS LIVE: cert issued (after a domain remove/re-add nudge — it had stalled ~2h); Enforce HTTPS ON.
  https://panamindpress.com (200), http -> 301 https, www -> apex.
- Subscribe form: Web3Forms (client-side FormData fetch + honeypot, key in index.html);
  shows in-page confirmation/error message under the form; notifications -> hello@/Gmail. WORKING + verified.
  (Inline <script> must stay valid JS — a stray }); once broke it and made the form do a default
  submit/page-jump; node --check the script before shipping.)
- Email Routing LIVE (hello@ -> Gmail). Morning-coffee cover fixed (2:3).
- HTTPS verified: Let's Encrypt cert approved, https_enforced=true, http->https. NOTHING outstanding.
- 2026-11-16: app cards updated for the 1.1.0 releases: Meditation Anchor mentions Apple Watch heart rate, shots idle/sit/heart (ma-07-heart); Way of Insight sells the journal + heart rate, shots home/journal/heart (woi-07-journal, woi-08-heart). Shots regenerated from the apps' screenshots/ dirs (en).
- 12-12: Amazon links added (KDP live): Until It's Right B0HVMSSRBL, A Pen Torch and a Surfboard B0HVRDDFCF (amazon.com/dp/<ASIN>/); TODO comments removed.
