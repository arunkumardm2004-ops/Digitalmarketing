"""Portfolio home page (index.html) - a professional JOB portfolio.

Arun is a working professional (employed) with two roles: SEO analyst and
performance marketer. This page showcases expertise, experience and skills
for recruiters / employers - not a freelancer sales page.

Data you own:
  _build/experience.json  -> work history (role, company, period, points[])
  build.LINKEDIN          -> your real LinkedIn URL
Case studies (optional) come from _build/work.json; omitted while empty.
"""
import json, os
from html import escape as esc

import build as B

ROOT = B.ROOT
OG_HOME = "/assets/img/og-portfolio.png"

TITLE = "Arun | SEO Analyst & Performance Marketer | Google & Meta Ads"
DESC = ("Professional portfolio of Arun — a Google Ads & Meta certified SEO analyst and performance marketer "
        "in Chennai, specialising in SEO, paid media (Google & Meta Ads) and AI-search (AEO/GEO).")

ARR = '<span aria-hidden="true">&#8599;</span>'

ROLES = [
    ("search", "SEO Analyst",
     "I run technical, on-page and off-page SEO — audits, keyword research, SEO copywriting and AI-search (AEO/GEO) — so brands grow qualified organic traffic and visibility.",
     ["Technical SEO", "On-page & off-page", "Keyword research", "SEO audits", "AEO / GEO"]),
    ("target", "Performance Marketer",
     "I plan, launch and optimise Google Ads and Meta Ads campaigns — campaign structure, audience targeting, conversion tracking and budget efficiency — for measurable leads.",
     ["Google Ads", "Meta Ads", "Campaign management", "Conversion tracking", "Analytics & reporting"]),
]

STEPS = [
    ("Audit", "Account, site and tracking review to find what is wasting budget and what is missing."),
    ("Structure", "Campaigns, keywords, audiences and pages organised around how customers search and decide."),
    ("Launch & test", "Small, controlled tests on ads, audiences and pages. Keep what works, cut what does not."),
    ("Review", "A monthly report in plain language. Lead quality matters as much as lead count."),
]

CHECKS = [
    ("Google Ads", "What I check first", [
        "Conversion tracking fires on real actions", "Search terms against the negative list",
        "Match types and bidding against budget", "Ad and landing page relevance", "Location and schedule settings"]),
    ("Meta Ads", "What I check first", [
        "Pixel, events and lead form setup", "Audience overlap and placement spend",
        "Creative fatigue and variations", "Lead sheet quality against dashboard CPL", "How fast leads get followed up"]),
    ("SEO", "What I check first", [
        "Crawl, indexation and Core Web Vitals", "Keyword-to-page mapping", "Titles, headings and internal links",
        "Google Business Profile and citations", "Structured data and AI-answer readiness"]),
]

TOOLS = [("Google Ads", "Paid"), ("Meta Ads Manager", "Paid"), ("Google Analytics", "Analytics"),
         ("Search Console", "SEO"), ("SEMrush", "SEO"), ("Ahrefs", "SEO"),
         ("Moz", "SEO"), ("WordPress", "CMS")]

VOICES = [("Saravanan", "Local services", "I got great results for my website. The team was friendly and helpful."),
          ("Janani", "Social media", "My social media pages grew fast. Their advice was clear and simple."),
          ("Suresh", "SEO", "They always reply quickly and solve my problems. I trust their service.")]

STATS = [
    ("Currently", "Softknack", "SEO associate &amp; performance marketer"),
    ("Roles", "SEO + PPC", "Analyst &amp; performance marketer"),
    ("Certified", "Google &amp; Meta", "Google Ads &amp; Meta certified"),
    ("Based", "Chennai", "Tamil Nadu, India"),
]

_n = [0]


def sh(title_html, more=None):
    _n[0] += 1
    num = f"{_n[0]:02d}"
    m = f'<a class="link-arrow more" href="{more[0]}">{more[1]} {ARR}</a>' if more else ""
    return f'<div class="sh"><span class="mono">({num})</span><h2 class="rv">{title_html}</h2>{m}</div>'


def header():
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="pf-head" id="top"><div class="w">
<a class="logo" href="/" aria-label="Arun - home">Arun<i>.</i></a>
<nav class="pf-nav" id="pfNav" aria-label="Main">
<a href="#roles">What I do</a><a href="#experience">Experience</a><a href="#about">About</a><a href="#contact">Contact</a>
<a class="pill" href="{B.LINKEDIN}" target="_blank" rel="noopener">LinkedIn {ARR}</a></nav>
<button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="pfNav">Menu</button>
</div></header>'''


def build_experience():
    p = os.path.join(ROOT, "_build", "experience.json")
    items = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
    if not items:
        return ""
    rows = ""
    for e in items:
        pts = "".join(f"<li>{esc(pt)}</li>" for pt in e.get("points", []))
        rows += (f'<article class="exp-item rv"><div class="exp-meta"><span class="exp-period">{esc(e.get("period", ""))}</span>'
                 f'<h3>{esc(e["role"])}</h3><span class="exp-co">{esc(e.get("company", ""))}</span></div>'
                 f'<ul class="exp-points">{pts}</ul></article>')
    return f'<section class="sec" id="experience"><div class="w">{sh("Experience")}<div class="exp">{rows}</div></div></section>'


def build_work():
    p = os.path.join(ROOT, "_build", "work.json")
    cases = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
    if not cases:
        return ""
    cards = "".join(
        f'''<article class="case rv"><span class="mono mute">{esc(c["channel"])} &middot; {esc(c.get("period", ""))}</span>
<p class="big">{esc(c["metric"])}<small>{esc(c.get("unit", ""))}</small></p><h3>{esc(c["title"])}</h3>
<p class="mute">{esc(c["label"])}. {esc(c["summary"])} <span class="mono">&mdash; {esc(c["client"])}</span></p></article>''' for c in cases)
    return f'<section class="sec" id="work"><div class="w">{sh("Selected <em>work</em>")}<div class="work">{cards}</div></div></section>'


def build_home():
    _n[0] = 0
    path = "/"
    robots, dates, _ = B.meta_of("index.html")

    mq = "".join(f"<span>{t}</span>" for t in
                 ["SEO analysis", "Google Ads", "Meta Ads", "Local SEO", "GEO &amp; AEO", "GA4", "Conversion tracking", "Looker Studio"])
    marquee = f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{mq}{mq}</div></div>'

    photo = next((p for p in ("arun.jpg", "arun.jpeg", "arun.png", "arun.webp")
                  if os.path.exists(os.path.join(ROOT, "assets", "img", p))), None)
    portrait_inner = (f'<img src="/assets/img/{photo}" alt="Arun, SEO analyst and performance marketer" width="640" height="800">'
                      if photo else
                      '''<div class="plate"><span class="swap">Portrait</span><span class="initial">A</span>
<span class="ptag"><strong>Arun</strong><small>SEO analyst<br>&amp; performance<br>marketer</small></span></div>''')
    portrait = f'<figure class="por rv" style="--d:.25s">{portrait_inner}</figure>'

    stats = '<div class="stats">' + "".join(
        f'<div class="stat rv" style="--d:{i * .06:.2f}s"><span class="k">{k}</span><span class="v">{v}</span><span class="s">{s}</span></div>'
        for i, (k, v, s) in enumerate(STATS)) + '</div>'

    hero = f'''<section class="hero"><div class="w">
<div class="hero-top mono"><span>Professional portfolio</span><span>Chennai, IN &middot; <time data-clock>--:--</time> IST</span></div>
<div class="hero-grid">
<div class="hero-l">
<p class="role mono rv">SEO Analyst &middot; Performance Marketer</p>
<h1><span class="ln" style="--i:0"><span>SEO analyst</span></span><span class="ln" style="--i:1"><span>&amp; <em>performance</em></span></span><span class="ln" style="--i:2"><span>marketer.</span></span></h1>
<p class="intro rv" style="--d:.1s">I&rsquo;m Arun. I plan and run SEO and paid campaigns across Google Ads and Meta, turning search and ad spend into measurable growth. Google Ads &amp; Meta certified, based in Chennai and currently an SEO associate &amp; performance marketer at Softknack.</p>
<div class="hero-actions rv" style="--d:.16s"><a class="pill solid" href="{B.LINKEDIN}" target="_blank" rel="noopener">Connect on LinkedIn {ARR}</a>
<a class="link-arrow" href="#experience">View experience <span aria-hidden="true">&#8595;</span></a></div>
<p class="certs mono rv" style="--d:.22s">Google Ads Certified &middot; Meta Certified</p></div>
<div class="hero-r">
<div class="meta-row"><span>Portfolio</span><span data-year>2026</span></div>
{portrait}
<div class="meta-row"><span>Role</span><span>SEO &amp; Performance</span></div></div>
</div>
{stats}</div>{marquee}</section>'''

    # (01) Two roles
    rl = "".join(
        f'''<article class="role-card rv" style="--d:{i * .08:.2f}s"><div class="rc-top"><span class="rc-ic">{B.ico(ic)}</span><span class="rc-n">Role 0{i + 1}</span></div>
<h3>{esc(title)}</h3><p>{esc(desc)}</p><ul class="rc-skills">{"".join(f"<li>{s}</li>" for s in skills)}</ul></article>'''
        for i, (ic, title, desc, skills) in enumerate(ROLES))
    roles = f'''<section class="sec" id="roles"><div class="w">{sh("Two roles, one <em>skill set</em>", ("/service/", "What I do in detail"))}
<div class="roles">{rl}</div></div></section>'''

    # (02) AEO / GEO
    ai = f'''<section class="sec" id="ai"><div class="w">{sh("Found in <em>AI answers</em>")}
<div class="ai-lead rv"><p>Search is moving into AI. I optimise for ChatGPT, Gemini and Google AI Overviews as well as classic search &mdash; so brands are <em>named, cited and recommended.</em></p></div>
<div class="ai-defs">
<div class="ai-def rv"><span class="t">AEO</span><h3>Answer Engine Optimization</h3><p>Optimising content so a business is the direct answer in voice search, featured snippets, &ldquo;near me&rdquo; results and question-and-answer boxes.</p></div>
<div class="ai-def rv" style="--d:.08s"><span class="t">GEO</span><h3>Generative Engine Optimization</h3><p>Structuring content, entities and authority so AI tools understand, trust and cite a business by name when they generate answers.</p></div>
</div>
<div class="engines rv"><span class="lbl">Optimised to appear in</span><ul>
<li>ChatGPT</li><li>Google AI Overviews</li><li>Gemini</li><li>Perplexity</li><li>Copilot</li></ul></div>
</div></section>'''

    experience = build_experience()
    work = build_work()

    steps = "".join(f'<li class="step rv" style="--d:{i * .08:.2f}s"><span class="n">{i + 1}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></li>'
                    for i, (t, d) in enumerate(STEPS))
    method = f'''<section class="night" id="method"><div class="w"><div class="sec">{sh("How I <em>work</em>")}
<ol class="steps">{steps}</ol></div></div></section>'''

    chk = "".join(f'<div class="chk rv" style="--d:{i * .08:.2f}s"><h3>{esc(t)}</h3><span class="mono">{esc(sub)}</span><ul>{"".join(f"<li>{esc(x)}</li>" for x in items)}</ul></div>'
                  for i, (t, sub, items) in enumerate(CHECKS))
    checks = f'<section class="sec"><div class="w">{sh("How I approach an <em>account</em>")}<div class="checks">{chk}</div></div></section>'

    facts = [("Based in", "Chennai, Tamil Nadu"), ("Currently", "SEO &amp; performance marketer, Softknack"),
             ("Certified", "Google Ads &amp; Meta"), ("Roles", "SEO analyst &amp; performance marketer"),
             ("Focus", "SEO, Google Ads, Meta Ads, AEO/GEO"), ("Tools", "SEMrush, Ahrefs, GA, Search Console")]
    fl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)
    about_html = f'''<section class="sec" id="about"><div class="w">{sh("About <em>me</em>")}<div class="about"><span class="mono" style="color:var(--mute)"></span><div>
<p class="lede rv">I&rsquo;m Arun, a digital marketing professional based in Chennai working across two roles &mdash; <em>SEO analyst</em> and <em>performance marketer.</em> I like the mix: the analytical side of SEO and the fast feedback of paid media, both pointed at the same goal &mdash; leads that turn into customers, measured honestly.</p>
<dl class="facts rv">{fl}</dl>
<p class="rv" style="margin-top:34px"><a class="link-arrow" href="/about-us/">More about me {ARR}</a></p></div></div></div></section>'''

    tl = "".join(f'<li class="rv" style="--d:{i * .04:.2f}s">{esc(t)}<small>{esc(k)}</small></li>' for i, (t, k) in enumerate(TOOLS))
    toolkit = f'<section class="sec"><div class="w">{sh("The <em>toolkit</em>")}<ul class="tools">{tl}</ul></div></section>'

    vl = "".join(f'<figure class="voice rv" style="--d:{i * .08:.2f}s"><span class="stars" aria-label="5 out of 5">&#9733;&#9733;&#9733;&#9733;&#9733;</span><blockquote>&ldquo;{esc(q)}&rdquo;</blockquote><figcaption>{esc(n)}<small>{esc(r)}</small></figcaption></figure>'
                 for i, (n, r, q) in enumerate(VOICES))
    voices = f'<section class="sec"><div class="w">{sh("Kind <em>words</em>")}<div class="voices">{vl}</div></div></section>'

    contact = f'''<section class="contact" id="contact"><div class="w">
<span class="mono eyebrow">({_n[0] + 1:02d}) Contact</span>
<h2 class="rv" style="margin-top:18px">Let&rsquo;s <em>connect.</em></h2>
<div class="c-grid"><div><div class="c-links rv">
<a href="{B.LINKEDIN}" target="_blank" rel="noopener"><small>LinkedIn</small>Connect with me</a>
<a href="mailto:{B.EMAIL}"><small>Email</small>{B.EMAIL}</a>
<a href="https://wa.me/{B.PHONE_WA}" data-social="whatsapp" rel="noopener"><small>WhatsApp</small>{B.PHONE_INTL}</a></div>
<p class="c-addr rv">Based in Chennai, Tamil Nadu. Open to conversations about SEO and performance marketing.</p></div>
<form class="form rv" data-wa-form data-wa="{B.PHONE_WA}" action="#" method="POST">
<label><span>Your name</span><input type="text" name="name" placeholder="Your Name" required autocomplete="name"></label>
<label><span>Company / role</span><input type="text" name="company" placeholder="Company or role" autocomplete="organization"></label>
<label><span>Email address</span><input type="email" name="email" placeholder="Email Address" required autocomplete="email"></label>
<label><span>Your message</span><textarea name="message" rows="3" placeholder="Tell me what you're reaching out about" required></textarea></label>
<button type="submit">Send message {ARR}</button><p class="note">Opens WhatsApp with your message ready to send.</p></form></div>
<div class="foot mono"><span>&copy; <span data-year>2026</span> Arun &mdash; SEO Analyst &amp; Performance Marketer</span>
<span>Chennai, India</span>
<nav aria-label="Footer"><a href="{B.LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a href="/about-us/">About</a><a href="/contact-us/">Contact</a><a href="#top">Back to top &#8593;</a></nav></div></div></section>'''

    body = hero + f"<div class=\"main-flow\">{roles}{ai}{experience}{work}{method}{checks}{about_html}{toolkit}{voices}</div>" + contact

    ld = B.schema("home", path, TITLE, DESC, dates=dates, og=OG_HOME)
    url = B.SITE + path
    esc_a = lambda s: esc(s, quote=True)
    html = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc_a(DESC)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:locale" content="en_IN">
<meta property="og:type" content="profile">
<meta property="og:title" content="{esc_a(TITLE)}">
<meta property="og:description" content="{esc_a(DESC)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Arun Digital">
<meta property="og:image" content="{B.SITE}{OG_HOME}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Arun — SEO analyst and performance marketer">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc_a(TITLE)}">
<meta name="twitter:description" content="{esc_a(DESC)}">
<meta name="twitter:image" content="{B.SITE}{OG_HOME}">
<meta name="twitter:image:alt" content="Arun — SEO analyst and performance marketer">
<meta name="author" content="Arun">
<meta name="publisher" content="Arun">
<meta name="geo.region" content="IN-TN">
<meta name="geo.placename" content="Chennai">
<meta name="theme-color" content="#f4f1ea">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%2314130f'/%3E%3Ctext x='32' y='47' font-family='Georgia,serif' font-size='44' text-anchor='middle' fill='%23f4f1ea'%3EA%3C/text%3E%3Ccircle cx='50' cy='46' r='5' fill='%23e5451a'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400;1,9..144,500&family=Inter:wght@400;500;600&family=Geist+Mono:wght@500;600&display=swap">
<link rel="stylesheet" href="/assets/css/portfolio.css">
<script type="application/ld+json">{ld}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={B.GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{B.GA_ID}");</script>
</head>
<body class="pf">
<div class="prog" id="prog" aria-hidden="true"></div>
{header()}
<main id="main">
{body}
</main>
<script src="/assets/js/portfolio.js" defer></script>
</body>
</html>
'''
    return "index.html", html
