#!/usr/bin/env python3
"""Generates the static pages. Run: python3 build.py  (output is committed, so GitHub Pages needs no build step)."""
import json
import math
import pathlib
ROOT = pathlib.Path(__file__).parent
IG = "https://www.instagram.com/imkatietaylor/"
LT = "https://linktr.ee/imkatietaylor"
SITE_NAME = "Katie Taylor"
# Instagram stats live in data/stats.json. To refresh the site: edit that file, run `python3 build.py`, commit.
STATS = json.loads((ROOT / "data" / "stats.json").read_text())
ASOF = STATS["as_of"]

def _num(key):
    return int(STATS[key])

def _pct(key):
    return str(STATS[key]).strip().rstrip("%")

F_FOLLOWERS = f'{_num("followers"):,}'                      # 53,412
F_VIEWS_30 = f'{_num("views_30d"):,}'                        # 1,907,409
F_VIEWS_90 = f'{_num("views_90d"):,}'                        # 3,683,181
F_VIEWERS_30 = f'{_num("viewers_30d"):,}'                    # 751,447
F_VIEWERS_90 = f'{_num("viewers_90d"):,}'                    # 1,136,439
F_INTERACTIONS_30 = f'{_num("interactions_30d"):,}' if "interactions_30d" in STATS else ""
F_PROFILE_VISITS_30 = f'{_num("profile_visits_30d"):,}' if "profile_visits_30d" in STATS else ""
F_VIEWS_90_M = f'{_num("views_90d") / 1_000_000:.2f}M'        # 3.68M
# Rounded-down "+" figures for the private rate card
F_FOLLOWERS_PLUS = f'{_num("followers") // 100 * 100:,}+'     # 53,400+
F_VIEWS_30_PLUS = f'{math.floor(_num("views_30d") / 100_000) / 10:.1f}M+'  # 1.9M+
WOMEN = _pct("women_pct")                                    # 92.6
US = _pct("us_pct")                                          # 86.6
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%238E2A3B'/%3E%3Ctext x='32' y='45' font-family='Arial' font-weight='900' font-size='38' text-anchor='middle' fill='%23FBF5EE'%3EK%3C/text%3E%3C/svg%3E"

NAV = [("", "Home"), ("about/", "About"), ("media-kit/", "Media Kit"), ("tear-sheet/", "Tear Sheet"), ("contact/", "Contact")]

def pic(root, name, alt, cls="", eager=False, sizes="(min-width:860px) 40vw, 92vw", w=900, h=1180):
    base = f"{root}assets/img/{name}"
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source type="image/webp" srcset="{base}-480.webp 480w, {base}-900.webp 900w" sizes="{sizes}">'
            f'<img src="{base}-900.jpg" srcset="{base}-480.jpg 480w, {base}-900.jpg 900w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load} decoding="async" class="{cls}"></picture>')

BEANIE_ALT = "Katie Taylor in a red beanie and leather jacket"
SCARF_ALT = "Katie Taylor in a red scarf"

def page(path, root, title, desc, body, current, extra_head=""):
    nav = "".join(
        f'<a href="{root}{href}"{" aria-current=\"page\"" if href == current else ""}{" class=\"nav-cta\"" if href=="contact/" and href != current else ""}>{label}</a>'
        for href, label in NAV)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#8e2a3b">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{root}assets/img/katie-beanie-900.jpg">
<link rel="icon" href="{FAV}">
<link rel="preload" href="{root}assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/poppins-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/style.css">
{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="logo" href="{root or './'}">Katie Taylor<span>.</span></a>
<nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="wrap">
<div><a class="logo" href="{root or './'}">Katie Taylor<span>.</span></a>
<p style="margin-top:.6rem">Lil funny. Oversharer? Esthetician sharing all my finds and every outfit detail, mothering toddlers and teens. Your relatable bestie. Let&rsquo;s be buds.</p>
<p class="fine">California &middot; Stats from Instagram Insights, as of {ASOF}.</p></div>
<div><h2>Explore</h2><ul>
<li><a href="{root}about/">About</a></li><li><a href="{root}media-kit/">Media Kit</a></li><li><a href="{root}tear-sheet/">Brand Tear Sheet</a></li><li><a href="{root}contact/">Contact</a></li></ul></div>
<div><h2>Find me</h2><ul>
<li>{EMAIL_LINK}</li>
<li><a href="{IG}" rel="noopener">Instagram @imkatietaylor</a></li>
<li><a href="{LT}" rel="noopener">Linktree (TikTok, Threads &amp; shop links)</a></li></ul></div>
</div></footer>
</body>
</html>
'''
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

EMAIL = "hello@imkatietaylor.com"
MAILTO = "mailto:hello@imkatietaylor.com?subject=Brand%20partnership"
EMAIL_LINK = f'<a href="{MAILTO}">{EMAIL}</a>'
EMAIL_BTN = f'<a class="btn" href="{MAILTO}">Email me</a>'
BRANDS = ["LTK", "Amazon Storefront", "LUMEBOX"]
brand_chips = "".join(f"<li>{b}</li>" for b in BRANDS)

# Fraunces (SOFT 100, WONK 0, opsz 144, weight 700) advance widths (em) so each big number can be sized to fit its card (see .stat .big in style.css)
ADV = {'0': 0.636, '1': 0.424, '2': 0.582, '3': 0.539, '4': 0.586, '5': 0.549, '6': 0.592, '7': 0.505, '8': 0.591, '9': 0.596, ',': 0.258, '.': 0.257, '%': 0.774, '+': 0.485, 'K': 0.752, 'M': 0.895}

def stat(big, lbl, sub=""):
    s = f'<span class="sub">{sub}</span>' if sub else ""
    em = round(sum(ADV[c] for c in big) + 0.08, 2)  # + small allowance for kerning/rounding
    return f'<div class="stat"><span class="big" style="--em:{em}">{big}</span><span class="lbl">{lbl}</span>{s}</div>'

def bars(items):
    return '<ul class="bars">' + "".join(
        f'<li><span>{k}</span><span class="track" aria-hidden="true"><span class="fill" style="--w:{v*100/mx:.1f}%"></span></span><b>{v}%</b></li>'
        for k, v, mx in items) + "</ul>"

AGES = bars([("25&ndash;34", 11.4, 60), ("35&ndash;44", 54.4, 60), ("45&ndash;54", 24.8, 60), ("55&ndash;64", 6.1, 60)])
COUNTRIES = bars([("United States", float(US), 90), ("Canada", 5.9, 90), ("Australia", 2.0, 90), ("UK", 1.9, 90)])
GENDER = f'<ul class="bars"><li><span>Women</span><span class="track" aria-hidden="true"><span class="fill" style="--w:{WOMEN}%"></span></span><b>{WOMEN}%</b></li></ul>'

OFFERINGS = [
    ("Sponsored Reels", "Humor- and story-style videos where your product shows up in real life, not a stiff ad read. This is the format that gets people watching."),
    ("Story sets with links", "A run of Stories with tappable links, so people can go straight from &ldquo;ooh&rdquo; to your product page."),
    ("Esthetician skincare reviews &amp; routines", "A licensed esthetician&rsquo;s honest take on your skincare product, and how it fits into a real routine."),
    ("UGC", "Content made for your brand to use on your own channels."),
    ("Giveaways", "Giveaways that get my audience talking and your product in their hands."),
]
offer_cards = "".join(f'<article class="card"><h3>{t}</h3><p>{d}</p></article>' for t, d in OFFERINGS)

# ---------------- HOME ----------------
home = f'''
<section class="hero"><div class="wrap">
<div>
<p class="eyebrow">Creator &middot; Licensed esthetician &middot; Mom</p>
<h1>Katie Taylor</h1>
<p class="lede">Lil funny. Oversharer? Esthetician sharing all my finds and every outfit detail, mothering toddlers and teens. Your relatable bestie. Let&rsquo;s be buds.</p>
<ul class="chips berry" aria-label="What I post about"><li>Humor</li><li>Lifestyle</li><li>Beauty &amp; skincare</li><li>Family</li></ul>
<div class="btn-row"><a class="btn" href="{IG}" rel="noopener">Follow @imkatietaylor</a><a class="btn ghost" href="{{root}}contact/">Work together</a></div>
</div>
<div class="hero-photo">{pic("", "katie-beanie", BEANIE_ALT, eager=True)}<span class="sticker">Laughs &amp; links to brighten your day</span></div>
</div></section>

<section class="band" aria-labelledby="nums"><div class="wrap">
<p class="eyebrow">The numbers (the fun ones)</p>
<h2 id="nums">I feel like you can relate.</h2>
<div class="grid c4 stats">
{stat(F_FOLLOWERS,"Instagram followers","Licensed esthetician &amp; creator")}
{stat(F_VIEWS_30,"Views, last 30 days",F_VIEWERS_30 + " viewers")}
{stat(F_VIEWS_90_M,"Views, last 90 days",F_VIEWERS_90 + " viewers")}
{stat(US + "%","US audience",WOMEN + "% women")}
</div>
<p class="asof" style="margin-top:1rem">Instagram Insights, as of {ASOF}. <a href="{{root}}media-kit/">See the full media kit &rarr;</a></p>
</div></section>

<section aria-labelledby="make"><div class="wrap">
<p class="eyebrow">What I make</p>
<h2 id="make">Funny first. Skincare-smart always.</h2>
<div class="grid c2">
<article class="card"><span class="num">01</span><h3>Humor &amp; family chaos</h3><p>Story-time reels about life with toddlers and teens. My spray-tan humor reel earned 8,629 likes, so yes, you can make people laugh about beauty.</p></article>
<article class="card"><span class="num">02</span><h3>Esthetician-approved skincare</h3><p>Reviews and routines from someone who&rsquo;s actually licensed. No mystery ingredients, no hype.</p></article>
<article class="card"><span class="num">03</span><h3>Beauty &amp; lifestyle finds</h3><p>The stuff I actually use and love, shared in Stories and Reels with links so you can shop it fast.</p></article>
<article class="card"><span class="num">04</span><h3>Real talk, as a mom</h3><p>Oversharing is the brand. If it happened in my house this week, you&rsquo;ll probably hear about it.</p></article>
</div></div></section>

<section class="band" aria-labelledby="shop"><div class="wrap two">
<div><p class="eyebrow">Shop my finds</p><h2 id="shop">Where I send you to shop.</h2>
<p>Find my picks through my Amazon Storefront, LTK, and Stories. The brands and stores I&rsquo;ve shared:</p>
<ul class="chips">{brand_chips}</ul>
<div class="btn-row"><a class="btn" href="{LT}" rel="noopener">All my links on Linktree</a></div>
<p class="asof" style="margin-top:1rem">Some links are affiliate links.</p>
<!-- TODO: add direct links to Amazon Storefront and LTK (URLs not yet provided) -->
</div>
<div class="photo-frame">{pic("", "katie-scarf", SCARF_ALT)}</div>
</div></section>

<section class="cta"><div class="wrap">
<p class="eyebrow">Brands, hi</p>
<h2>Want to work together?</h2>
<p class="lede">My audience is mostly women aged 35&ndash;54, mostly in the US. Grab the media kit or the one-page tear sheet.</p>
<div class="btn-row"><a class="btn" href="{{root}}media-kit/">Media Kit</a><a class="btn ghost" href="{{root}}tear-sheet/">Brand Tear Sheet</a><a class="btn ghost" href="{{root}}contact/">Contact</a></div>
</div></section>
'''.replace("{root}", "")
page("index.html", "", "Katie Taylor | Creator, esthetician, mom (@imkatietaylor)",
     "Katie Taylor (@imkatietaylor): humor, lifestyle, beauty & skincare, and family. Licensed esthetician and mom of toddlers and teens. Let's be buds.", home, "")

# ---------------- ABOUT ----------------
about = f'''
<section class="page-head"><div class="wrap"><p class="eyebrow">About</p><h1>Hi, I&rsquo;m Katie.</h1></div></section>
<section style="padding-top:1rem"><div class="wrap split">
<div class="photo-frame">{pic("../", "katie-scarf", SCARF_ALT, eager=True)}</div>
<div>
<p class="lede">I&rsquo;m a licensed esthetician and a mom of toddlers and teens, based in California. I make content about humor, lifestyle, beauty and skincare, and family.</p>
<p>My bio says it best: <em>Lil funny. Oversharer? Esthetician sharing all my finds mothering toddlers and teens. Let&rsquo;s be buds.</em></p>
<p>Online, that means two kinds of videos. One is the funny, tell-you-everything stories about life in a house with kids of very different ages. The other is skincare and beauty from someone who&rsquo;s licensed to talk about it, so you get an honest take, not just a pretty flatlay.</p>
<p>I&rsquo;m on Instagram (with {F_FOLLOWERS} followers and counting), on TikTok and Threads, and everything I love to shop is a tap away from my Linktree.</p>
<div class="btn-row"><a class="btn" href="{IG}" rel="noopener">Instagram</a><a class="btn ghost" href="{LT}" rel="noopener">Linktree</a><a class="btn ghost" href="../contact/">Work with me</a></div>
</div></div></section>
<section class="band"><div class="wrap">
<p class="eyebrow">The short version</p>
<div class="grid c3">
<article class="card"><h3>Licensed esthetician</h3><p>Skincare advice with real training behind it.</p></article>
<article class="card"><h3>Mom of toddlers &amp; teens</h3><p>Two very different eras of parenting, one very tired person.</p></article>
<article class="card"><h3>Funny, not fake</h3><p>I&rsquo;d rather be relatable than perfect. Sponsored content stays in my own voice.</p></article>
</div>
<!-- TODO: Katie to add her own About story (how she became an esthetician, what her family looks like, etc.). Only facts supplied so far are used. -->
</div></section>
'''
page("about/index.html", "../", "About Katie Taylor | @imkatietaylor",
     "About Katie Taylor: licensed esthetician, mom of toddlers and teens, and creator of funny, skincare-smart content in California.", about, "about/")

# ---------------- MEDIA KIT ----------------
mk = f'''
<section class="page-head"><div class="wrap"><p class="eyebrow">Media Kit</p><h1>Let&rsquo;s make something people actually watch.</h1>
<p class="lede">Katie Taylor (@imkatietaylor): humor, lifestyle, beauty &amp; skincare, and family. Stats are from Instagram app Insights, as of {ASOF}.</p></div></section>

<section style="padding-top:1.5rem"><div class="wrap split">
<div class="photo-frame">{pic("../", "katie-beanie", BEANIE_ALT, eager=True)}</div>
<div>
<h2>The creator</h2>
<p>Licensed esthetician, makeup artist, and creator, and a mom of toddlers and teens in California. I mix humor, lifestyle, beauty &amp; skincare, and family, and I&rsquo;m also on TikTok and Threads.</p>
<ul class="chips berry"><li>Humor</li><li>Lifestyle</li><li>Beauty &amp; skincare</li><li>Family</li></ul>
<h3 style="margin-top:1.5rem">Brands I&rsquo;ve shared</h3>
<ul class="chips">{brand_chips}</ul>
<p class="asof" style="margin-top:.8rem">Shared through affiliate links.</p>
</div></div></section>

<section class="band" aria-labelledby="reach"><div class="wrap">
<p class="eyebrow">Reach &amp; engagement</p><h2 id="reach">The stats.</h2>
<h3>Last 30 days</h3>
<div class="grid c4 stats">
{stat(F_VIEWS_30,"Views",F_VIEWERS_30 + " viewers")}
{stat(F_VIEWERS_30,"Viewers")}
{stat(F_INTERACTIONS_30,"Interactions")}
{stat("15,589","Accounts engaged")}
</div>
<h3 style="margin-top:2rem">Last 90 days</h3>
<div class="grid c4 stats">
{stat(F_VIEWS_90,"Views")}
{stat(F_VIEWERS_90,"Viewers")}
{stat("1.7M","Reel views")}
{stat("1.1M","Story views")}
</div>
<h3 style="margin-top:2rem">Account</h3>
<div class="grid c4 stats">
{stat(F_FOLLOWERS,"Followers")}
{stat("+465","Net followers, last 30 days")}
{stat("1,835","Posts")}
{stat("8,629","Likes on my spray-tan humor reel")}
</div>
<h3 style="margin-top:2rem">Top recent Reels (views)</h3>
<div class="grid c3">
{stat("51.8K","Top reel")}
{stat("44.8K","Second")}
{stat("33K","Third")}
</div>
<p class="asof" style="margin-top:1rem">Source: Instagram app Insights, as of {ASOF}.</p>
</div></section>

<section aria-labelledby="aud"><div class="wrap">
<p class="eyebrow">Audience</p><h2 id="aud">Who&rsquo;s watching.</h2>
<p class="lede">Overwhelmingly women, mostly 35&ndash;54, mostly in the US.</p>
<div class="grid c3" style="margin-top:1.5rem">
<div class="card"><h3>Gender</h3>{GENDER}<p class="asof" style="margin-top:.8rem">{WOMEN}% women.</p></div>
<div class="card"><h3>Age</h3>{AGES}</div>
<div class="card"><h3>Top countries</h3>{COUNTRIES}</div>
</div></div></section>

<section class="band" aria-labelledby="off"><div class="wrap">
<p class="eyebrow">Ways to work together</p><h2 id="off">What I offer.</h2>
<div class="grid c3">{offer_cards}
<article class="card" style="background:var(--blush);border-color:transparent"><h3>Rates</h3><p>Available on request. Send me a note with what you have in mind.</p></article>
</div></div></section>

<section class="cta"><div class="wrap">
<h2>Let&rsquo;s be buds (and business buds).</h2>
<p>{EMAIL_LINK}</p>
<div class="btn-row">{EMAIL_BTN}<a class="btn ghost" href="../tear-sheet/">Brand tear sheet (1 page)</a></div>
</div></section>
'''
page("media-kit/index.html", "../", "Media Kit | Katie Taylor (@imkatietaylor)",
     f"Katie Taylor media kit: {F_FOLLOWERS} Instagram followers, {F_VIEWS_30} views in 30 days, audience demographics, and brand partnership offerings.", mk, "media-kit/")

# ---------------- TEAR SHEET ----------------
ts = f'''
<section class="page-head"><div class="wrap"><p class="eyebrow">For brands</p><h1>Brand Tear Sheet</h1>
<p class="lede">A one-page snapshot for teams considering an influencer partnership.</p></div></section>
<div class="wrap">
<div class="print-bar"><button class="btn" type="button" onclick="window.print()">Print / save as PDF</button><span class="asof">Prints as a single letter-size page.</span></div>
<article class="sheet" aria-label="Katie Taylor brand tear sheet">
<div class="sheet-top">{pic("../", "katie-scarf", SCARF_ALT, sizes="120px", w=120, h=150, eager=True)}
<div><p class="eyebrow" style="margin-bottom:.4rem">Creator one-pager</p><h1>Katie Taylor</h1>
<p style="margin:0"><strong>@imkatietaylor</strong> &middot; Licensed esthetician &middot; Makeup artist &middot; Creator &middot; Mom of toddlers &amp; teens &middot; California</p>
<p style="margin:.3rem 0 0;color:var(--muted)">Humor &middot; Lifestyle &middot; Beauty &amp; skincare &middot; Family &middot; also on TikTok &amp; Threads</p></div></div>

<h2>Reach (Instagram, as of {ASOF})</h2>
<div class="stats-row">
{stat(F_FOLLOWERS,"Followers")}
{stat(F_VIEWS_30,"Views, last 30 days",F_VIEWERS_30 + " viewers")}
{stat(F_VIEWS_90_M,"Views, last 90 days",F_VIEWERS_90 + " viewers")}
{stat("15,589","Accounts engaged","30 days &middot; " + F_INTERACTIONS_30 + " interactions")}
</div>

<div class="two">
<div><h2>Audience</h2>
<ul class="list" style="margin:0">
<li><strong>{WOMEN}%</strong> women</li>
<li>Ages: <strong>35&ndash;44 (54.4%)</strong>, 45&ndash;54 (24.8%), 25&ndash;34 (11.4%), 55&ndash;64 (6.1%)</li>
<li>Top countries: <strong>US {US}%</strong>, Canada 5.9%, Australia 2.0%, UK 1.9%</li></ul></div>
<div><h2>Why it works</h2>
<ul class="list" style="margin:0">
<li>Funny, story-style Reels people watch: top recent reels hit 51.8K, 44.8K and 33K views</li>
<li>Real esthetician credibility for skincare and beauty</li>
<li>Shoppable: I share links through my Amazon Storefront, LTK, and Stories</li></ul></div>
</div>

<h2>Partnership formats</h2>
<div class="grid c3">
<div class="card"><h3>Sponsored Reels</h3><p>Humor- and story-style, in my voice.</p></div>
<div class="card"><h3>Story sets with links</h3><p>Tappable links straight to your product.</p></div>
<div class="card"><h3>Skincare reviews &amp; routines</h3><p>An esthetician&rsquo;s honest take.</p></div>
<div class="card"><h3>UGC</h3><p>Content for your own channels.</p></div>
<div class="card"><h3>Giveaways</h3><p>Audience engagement plus product reach.</p></div>
<div class="card" style="background:var(--blush);border-color:transparent"><h3>Rates</h3><p>Available on request.</p></div>
</div>

<h2>Brands I&rsquo;ve shared</h2>
<ul class="chips" style="margin:0">{brand_chips}</ul>

<h2>Contact</h2>
<p style="margin:0">Email: {EMAIL_LINK} &middot; Instagram: <a href="{IG}">@imkatietaylor</a> &middot; <a href="{LT}">linktr.ee/imkatietaylor</a></p>
</article></div>
'''
page("tear-sheet/index.html", "../", "Brand Tear Sheet | Katie Taylor (@imkatietaylor)",
     "One-page brand tear sheet for Katie Taylor (@imkatietaylor): reach, audience, partnership formats and contact.", ts, "tear-sheet/")

# ---------------- CONTACT ----------------
contact = f'''
<section class="page-head"><div class="wrap"><p class="eyebrow">Contact</p><h1>Say hi. Or pitch me.</h1>
<p class="lede">Brand partnerships, collabs, or just a good laugh: here&rsquo;s how to reach me.</p></div></section>
<section style="padding-top:1.5rem"><div class="wrap two">
<div class="card"><h3>Email</h3>
<p>{EMAIL_LINK}</p>
{EMAIL_BTN}
<h3 style="margin-top:1.2rem">Instagram DMs</h3>
<p>You can also send a DM.</p>
<a class="btn ghost" href="{IG}" rel="noopener">DM @imkatietaylor</a></div>
<div class="card"><h3>If you&rsquo;re a brand, it helps to include</h3>
<ul class="list">
<li>Your brand and product</li><li>What you have in mind (Reel, Stories, UGC, giveaway, review)</li><li>Timeline and any must-haves</li><li>Budget range (my rates are available on request)</li></ul>
<p style="margin-top:1rem">Grab the <a href="../media-kit/">Media Kit</a> or the one-page <a href="../tear-sheet/">Tear Sheet</a> first.</p>
<!-- TODO: optional contact form (e.g., Formspree/Google Form link) if Katie wants one -->
</div></div></section>
'''
page("contact/index.html", "../", "Contact | Katie Taylor (@imkatietaylor)",
     "Work with Katie Taylor: brand partnerships, sponsored Reels, UGC, giveaways and skincare reviews.", contact, "contact/")

# ---------------- 404 ----------------
nf = '''<section class="page-head"><div class="wrap"><p class="eyebrow">404</p><h1>Oops, overshared this page into the void.</h1>
<p class="lede">Let&rsquo;s get you back home.</p><div class="btn-row"><a class="btn" href="/">Home</a></div></div></section>'''
# 404 uses relative-safe root: absolute path differs between project site and custom domain, so link via <base>-free relative to repo root
page("404.html", "", "Page not found | Katie Taylor", "Page not found.", nf.replace('href="/"', 'href="./"'), "!")

# ---------------- COMMERCIALS (private, unindexed, password-gated) ----------------
# The rate-card markup is NOT written into the page. It is XOR-obfuscated (keyed with the
# normalized password) and base64-encoded at build time; the browser only decodes and renders
# it after the correct password is entered. Casual deterrent only, not real security.
import base64 as _b64
GATE_KEY = "imkatietaylor"
RC_SENTINEL = "<!--rc-ok-->"

def _xor_b64(text, key):
    data = text.encode("utf-8"); kb = key.encode("utf-8")
    return _b64.b64encode(bytes(b ^ kb[i % len(kb)] for i, b in enumerate(data))).decode("ascii")

def rc_table(rows):
    body = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    return f'<table class="rc-table"><tbody>{body}</tbody></table>'

ratecard = RC_SENTINEL + f'''
<div class="rc-toolbar no-print"><div class="wrap"><span class="asof">Private rate card</span><button type="button" class="rc-lock" id="rc-lock">Lock</button></div></div>
<section class="page-head rc-head"><div class="wrap">
<p class="eyebrow">For brands &amp; agencies</p>
<h1>Commercials &amp; Partnership Rates</h1>
<p class="lede">Katie Taylor (@imkatietaylor), Licensed Esthetician, Makeup Artist &amp; Creator (Irvine, CA).</p>
</div></section>

<section class="rc-section" aria-labelledby="rc-aud"><div class="wrap">
<h2 id="rc-aud">Audience snapshot</h2>
<dl class="rc-stats">
<div><dt>IG Followers</dt><dd>{F_FOLLOWERS_PLUS}</dd></div>
<div><dt>30-Day Views</dt><dd>{F_VIEWS_30_PLUS}</dd></div>
<div><dt>90-Day Views</dt><dd>{F_VIEWS_90_M}</dd></div>
<div><dt>Women</dt><dd>{WOMEN}%</dd></div>
<div><dt>US Audience</dt><dd>{US}%</dd></div>
</dl>
<p class="asof">Source: Instagram Insights.</p>
</div></section>

<section class="rc-section" aria-labelledby="rc-rates"><div class="wrap">
<h2 id="rc-rates">Rates</h2>

<div class="rc-group">
<h3>Instagram (Organic)</h3>
{rc_table([
  ("Dedicated Reel", "$2,000 &ndash; $2,500"),
  ("Reel Integration", "$1,500 &ndash; $2,000"),
  ("Story Set (3&ndash;5 frames with clickable link)", "$500 &ndash; $850 standalone<br><span class=\"rc-note\">$350 &ndash; $500 when added onto a Reel</span>"),
  ("Reel + Story Set Bundle", "$2,000 &ndash; $3,000"),
])}
</div>

<div class="rc-group">
<h3>TikTok</h3>
{rc_table([
  ("Cross-Post / Add-On Video (paired with an Instagram Reel)", "$400 &ndash; $600"),
  ("Standalone TikTok", "Custom quote per brief"),
])}
</div>

<div class="rc-group">
<h3>UGC-Only Video</h3>
{rc_table([
  ("Brand channels only (no feed post)", "$500 &ndash; $900 per video"),
])}
</div>

<div class="rc-group">
<h3>Usage, Whitelisting &amp; Exclusivity Add-Ons</h3>
<p class="rc-note">Quoted separately from organic base rates.</p>
{rc_table([
  ("Paid Usage Rights (running video as a paid ad)", "+30% &ndash; 50% of base rate per 30 days"),
  ("Whitelisting (running ads from @imkatietaylor)", "+25% &ndash; 35% of base rate per 30 days"),
  ("Category Exclusivity", "+20% &ndash; 30% of base rate per 30 days"),
])}
</div>
</div></section>

<section class="rc-section rc-cta"><div class="wrap">
<h2>Booking &amp; Custom Quotes</h2>
<p>Final quotes are tailored to deliverables, timeline, and usage rights. To request a quote or discuss a partnership, please email <a href="{MAILTO}">{EMAIL}</a>.</p>
<div class="btn-row"><a class="btn" href="{MAILTO}">Email {EMAIL}</a></div>
</div></section>
'''

RC_PAYLOAD = _xor_b64(ratecard, GATE_KEY)

gate_body = '''
<div id="rc-root"></div>
<div class="gate" id="gate" role="dialog" aria-modal="true" aria-labelledby="gate-title">
<form class="gate-card" id="gate-form" novalidate>
<p class="eyebrow">Private page</p>
<h1 id="gate-title">Password required</h1>
<p class="gate-text">Please enter the password to view this page.</p>
<label for="gate-pw">Password</label>
<input id="gate-pw" name="password" type="password" autocomplete="current-password" autocapitalize="off" autocorrect="off" spellcheck="false" autofocus aria-describedby="gate-err">
<p class="gate-err" id="gate-err" role="alert" hidden>Incorrect password. Please try again.</p>
<button class="btn" type="submit">Enter</button>
<noscript><style>html.gate-pending .gate{visibility:visible}</style><p class="gate-err">JavaScript is required to view this page.</p></noscript>
</form>
</div>
'''

gate_js = '''<script>
document.addEventListener("DOMContentLoaded", function(){
  var P = "__PAYLOAD__";
  var MARK = "<!--rc-ok-->";
  var KEY = "kt-commercials-unlock";
  var gate = document.getElementById("gate"), form = document.getElementById("gate-form"),
      input = document.getElementById("gate-pw"), err = document.getElementById("gate-err"),
      root = document.getElementById("rc-root");
  function decode(b64, pw){
    var bin = atob(b64), out = new Uint8Array(bin.length), kb = new TextEncoder().encode(pw);
    for (var i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i) ^ kb[i % kb.length];
    try { return new TextDecoder("utf-8", {fatal:true}).decode(out); } catch(e) { return null; }
  }
  function unlock(pw, remember){
    pw = (pw || "").trim().toLowerCase();
    if (!pw) return false;
    var html = decode(P, pw);
    if (!html || html.indexOf(MARK) !== 0) return false;
    root.innerHTML = html.slice(MARK.length);
    gate.hidden = true;
    document.documentElement.classList.remove("locked");
    if (remember) { try { sessionStorage.setItem(KEY, pw); } catch(e) {} }
    var lock = document.getElementById("rc-lock");
    if (lock) lock.addEventListener("click", function(){
      try { sessionStorage.removeItem(KEY); } catch(e) {}
      root.innerHTML = "";
      gate.hidden = false;
      document.documentElement.classList.add("locked");
      input.value = ""; err.hidden = true;
      input.focus();
    });
    return true;
  }
  document.documentElement.classList.add("locked");
  // Listeners are attached before any auto-unlock so the form still works after "Lock".
  form.addEventListener("submit", function(e){
    e.preventDefault();
    if (unlock(input.value, true)) { err.hidden = true; input.value = ""; window.scrollTo(0, 0); }
    else { err.hidden = false; input.select(); }
  });
  function urlPassword(){
    try {
      var qs = new URLSearchParams(window.location.search), names = ["pw", "password", "p"], i;
      for (i = 0; i < names.length; i++) { if (qs.get(names[i])) return qs.get(names[i]); }
      var h = window.location.hash || "";
      if (h.charAt(0) === "#") h = h.slice(1);
      if (!h) return null;
      try { h = decodeURIComponent(h); } catch(e) {}
      var m = /^(?:pw|password|p)=(.*)$/i.exec(h);
      return m ? m[1] : h;
    } catch(e) { return null; }
  }
  function cleanUrl(){
    try { history.replaceState(null, "", window.location.pathname); } catch(e) {}
  }
  function done(){ document.documentElement.classList.remove("gate-pending"); }
  var fromUrl = urlPassword();
  if (fromUrl && unlock(fromUrl, true)) { cleanUrl(); done(); return; }
  var saved = null;
  try { saved = sessionStorage.getItem(KEY); } catch(e) {}
  if (saved && unlock(saved, false)) { if (fromUrl) cleanUrl(); done(); return; }
  if (fromUrl) { err.hidden = false; cleanUrl(); }
  done();
  input.addEventListener("input", function(){ err.hidden = true; });
  setTimeout(function(){ input.focus(); }, 0);
});
</script>'''.replace("__PAYLOAD__", RC_PAYLOAD)

gate_head = '''<script>document.documentElement.classList.add("locked", "gate-pending")</script>
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<meta name="googlebot" content="noindex, nofollow, noarchive">
<style>html.gate-pending .gate{visibility:hidden}html.locked,html.locked body{overflow:hidden}html.locked .site-header,html.locked .site-footer{visibility:hidden}</style>
''' + gate_js
page("commercials/index.html", "../", "Private Page | Katie Taylor", "Private page.", gate_body, "!", gate_head)

# ---------------- LINKS (link-in-bio, mirrors linktr.ee/imkatietaylor) ----------------
def links_thumb(name):
    b = f"../assets/links/{name}"
    return (f'<picture><source type="image/webp" srcset="{b}-112.webp 112w, {b}-224.webp 224w" sizes="56px">'
            f'<img src="{b}-224.jpg" width="56" height="56" alt="" loading="lazy" decoding="async"></picture>')

LINKS_ICONS = {
    "skincare": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 2h6v3H9zM8 6h8a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12 10.2c1.6 2 2.6 3.3 2.6 4.5a2.6 2.6 0 0 1-5.2 0c0-1.2 1-2.5 2.6-4.5z" fill="currentColor"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M16.6 3c.3 2.2 1.6 3.7 3.9 3.9v3.1c-1.4.1-2.7-.3-3.9-1.1v6.3a5.6 5.6 0 1 1-5.6-5.6c.3 0 .6 0 .9.1v3.2a2.5 2.5 0 1 0 1.6 2.3V3h3.1z" fill="currentColor"/></svg>',
}
LINKS_IG_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>'

# Same order as the Linktree (checked Dec 19, 2026)
LINKS_ITEMS = [
    ("Get 80% off your first order when signing up to be a VIP!", "https://fabletics.sjv.io/c/5163860/951477/12340?subId1=63e33d14-4009-11eb-85b8-0a26086d88df", "fabletics"),
    ("Shop my LTK", "https://www.shopltk.com/explore/imkatietaylor", "ltk"),
    ("Amazon Storefront", "https://www.amazon.com/shop/imkatietaylor?ref_=cm_sw_r_apin_aipsfshop_3H4HZR3TEZ66F9RHHJ19&amp;language=en-US", "amazon"),
    ("Jan Marini Skin Care", "https://marini.life/112764", "icon:skincare"),
    ("LUMEBOX discount link", "https://thelumebox.com/pages/lb68/?_ef_transaction_id=&amp;oid=3&amp;affid=3812&amp;discount=imkatietaylor", "lumebox"),
    ("TikTok - Make Your Day", "https://www.tiktok.com/@imkatietaylor?_t=8plf1ll4rie&amp;_r=1", "icon:tiktok"),
]

def links_item(title, url, thumb):
    if thumb.startswith("icon:"):
        t = f'<span class="links-thumb links-thumb-icon">{LINKS_ICONS[thumb[5:]]}</span>'
    else:
        t = f'<span class="links-thumb">{links_thumb(thumb)}</span>'
    return (f'<li><a class="links-btn" href="{url}" target="_blank" rel="noopener">{t}'
            f'<span class="links-label">{title}</span><span class="links-spacer" aria-hidden="true"></span></a></li>')

links_body = f'''
<section class="links-page" aria-labelledby="links-name"><div class="links-wrap">
<div class="links-profile">
<div class="links-avatar"><picture><source type="image/webp" srcset="../assets/links/avatar-160.webp 160w, ../assets/links/avatar-320.webp 320w" sizes="132px"><img src="../assets/links/avatar-320.jpg" srcset="../assets/links/avatar-160.jpg 160w, ../assets/links/avatar-320.jpg 320w" sizes="132px" width="132" height="132" alt="Katie Taylor" fetchpriority="high" decoding="async"></picture></div>
<h1 id="links-name">Katie Taylor</h1>
<p class="links-handle"><a href="{IG}" target="_blank" rel="noopener">@imkatietaylor</a></p>
<p class="links-bio">Linking yoh up to all the goodies i love!</p>
<p class="links-role">Licensed esthetician, makeup artist &amp; creator &middot; Irvine, CA</p>
</div>
<ul class="links-list">
{chr(10).join(links_item(*i) for i in LINKS_ITEMS)}
</ul>
<p class="links-note">Links may earn commission</p>
<div class="links-social" aria-label="Social">
<a href="https://instagram.com/imkatietaylor" target="_blank" rel="noopener" aria-label="Katie Taylor on Instagram">{LINKS_IG_ICON}</a>
</div>
</div></section>
'''
page("links/index.html", "../", "Links | Katie Taylor (@imkatietaylor)",
     "All of Katie Taylor's links in one place: LTK, Amazon Storefront, skincare, LUMEBOX, TikTok and Instagram (@imkatietaylor).", links_body, "links/")
