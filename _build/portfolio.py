"""Portfolio home page (index.html). Imported by build.py.

Positioning: SEO analyst & performance marketer, based in Chennai, working worldwide.

Case studies come from _build/work.json (a list). While it is empty the "Selected
work" section is omitted - never publish numbers that are not real. Arun works under
employers / NDAs, so NEVER use a real client name: "client" must be an anonymised
sector label only (e.g. "Dental clinic, Chennai", "D2C apparel brand", "Local gym").
Entry shape:
  {"client": "Dental clinic (anonymised)", "channel": "Google Ads", "metric": "-42", "unit": "%",
   "label": "cost per lead", "title": "Rebuilt search around treatment intent",
   "summary": "One or two honest sentences, no client name.", "period": "Jan - Jun 2026"}
"""
import json, os
from html import escape as esc
from urllib.parse import quote

import build as B

ROOT = B.ROOT
OG_HOME = "/assets/img/og-portfolio.png"

TITLE = "Arun | SEO Analyst & Performance Marketer | Google & Meta Ads"
DESC = ("Arun is a Google Ads & Meta certified SEO analyst and performance marketer. I run Google and Meta "
        "Ads, fix your SEO, and get you found in AI answers with AEO and GEO. Based in Chennai, working worldwide.")

ARR = '<span aria-hidden="true">&#8599;</span>'
AUDIT_WA = f"https://wa.me/{B.PHONE_WA}?text=" + quote("Hi Arun, I'd like a free audit of my Google Ads / Meta Ads / website.")

DISCIPLINES = [
    ("Google Ads",
     "Search campaigns built around buying intent: tight keyword and negative control, conversion tracking that matches real enquiries, and landing pages that agree with the ad.",
     ["Search", "Shopping", "Lead generation", "Conversion tracking"]),
    ("Meta Ads",
     "Facebook and Instagram campaigns for lead generation and reach: audience structure, creative testing, and a habit of reading the actual lead sheet, not just the dashboard.",
     ["Lead ads", "Creative testing", "Retargeting", "Lead quality"]),
    ("SEO analysis",
     "Technical audits, keyword and search-intent research, on-page work and Local SEO, plus AEO and GEO so your business is also named in AI answers.",
     ["Technical SEO", "Local SEO", "Content", "AEO / GEO"]),
    ("Tracking & reporting",
     "GA4, Search Console and call, WhatsApp and form tracking, so every rupee has a trail. Monthly reports in plain language: what moved, why, and what next.",
     ["GA4", "Search Console", "Event tracking", "Monthly reports"]),
]

STEPS = [
    ("Audit", "Account, site and tracking review. I find what is wasting budget and what is missing before I change anything."),
    ("Structure", "Campaigns, keywords, audiences and pages organised around how your customers actually search and decide."),
    ("Launch & test", "Small, controlled tests on ads, audiences and pages. Keep what works, cut what does not."),
    ("Review", "Weekly checks and a monthly report. Lead quality matters as much as lead count."),
]

CHECKS = [
    ("Google Ads", "What I check first", [
        "Conversion tracking fires on real actions",
        "Search terms against the negative list",
        "Match types and bidding against budget",
        "Ad and landing page relevance",
        "Location and schedule settings"]),
    ("Meta Ads", "What I check first", [
        "Pixel, events and lead form setup",
        "Audience overlap and placement spend",
        "Creative fatigue and variations",
        "Lead sheet quality against dashboard CPL",
        "How fast leads get followed up"]),
    ("SEO", "What I check first", [
        "Crawl, indexation and Core Web Vitals",
        "Keyword-to-page mapping",
        "Titles, headings and internal links",
        "Google Business Profile and citations",
        "Structured data and AI-answer readiness"]),
]

TOOLS = [("Google Ads", "Paid"), ("Meta Ads Manager", "Paid"), ("Google Analytics 4", "Analytics"),
         ("Search Console", "SEO"), ("SEMrush", "SEO"), ("Looker Studio", "Reporting"),
         ("PageSpeed Insights", "Performance"), ("Business Profile", "Local")]

VOICES = [("Saravanan", "Local services", "I got great results for my website. The team was friendly and helpful."),
          ("Janani", "Social media", "My social media pages grew fast. Their advice was clear and simple."),
          ("Suresh", "SEO", "They always reply quickly and solve my problems. I trust their service.")]

STATS = [
    ("Coverage", "Global", "Based in Chennai, working worldwide"),
    ("Channels", "04", "Google Ads, Meta Ads, SEO, analytics"),
    ("You deal with", "1:1", "Me directly &mdash; no account manager"),
    ("Reporting", "Monthly", "Plain-language, lead quality included"),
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
<a href="#disciplines">Work</a><a href="/service/">Services</a><a href="#about">About</a><a href="#contact">Contact</a>
<a class="pill" href="{AUDIT_WA}" data-social="whatsapp" rel="noopener">Free audit {ARR}</a></nav>
<button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="pfNav">Menu</button>
</div></header>'''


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
    m = B.C["home"]
    robots, dates, _ = B.meta_of("index.html")
    blocks = m["blocks"]
    faqs = B.pair_faq(blocks[next(i for i, b in enumerate(blocks) if b[0] == "q"):])

    mq = "".join(f"<span>{t}</span>" for t in
                 ["Google Ads", "Meta Ads", "SEO analysis", "Local SEO", "GEO &amp; AEO", "GA4", "Conversion tracking", "Lead quality"])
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
<div class="hero-top mono"><span class="avail"><span class="dot"></span>Available for new projects</span><span>Chennai, IN &middot; <time data-clock>--:--</time> IST</span></div>
<div class="hero-grid">
<div class="hero-l">
<p class="role mono rv">SEO Analyst &amp; Performance Marketer</p>
<h1><span class="ln" style="--i:0"><span>Marketing that</span></span><span class="ln" style="--i:1"><span>brings <em>leads,</em></span></span><span class="ln" style="--i:2"><span>not just clicks.</span></span></h1>
<p class="intro rv" style="--d:.1s">I run Google Ads and Meta Ads and fix the SEO behind them, so the traffic you pay for turns into real enquiries &mdash; not just numbers on a dashboard. Based in Chennai, working with businesses worldwide.</p>
<div class="hero-actions rv" style="--d:.16s"><a class="pill solid" href="{AUDIT_WA}" data-social="whatsapp" rel="noopener">Request a free audit {ARR}</a>
<a class="link-arrow" href="#disciplines">See how I work <span aria-hidden="true">&#8595;</span></a></div>
<p class="certs mono rv" style="--d:.22s">Google Ads Certified &middot; Meta Certified</p></div>
<div class="hero-r">
<div class="meta-row"><span>Portfolio</span><span data-year>2026</span></div>
{portrait}
<div class="meta-row"><span>Remote</span><span>Worldwide</span></div></div>
</div>
{stats}</div>{marquee}</section>'''

    rows = "".join(
        f'''<li class="row rv"><span class="num">0{i + 1}</span><div><h3>{esc(t)}</h3></div><div class="col-r"><p class="mute">{esc(d)}</p>
<ul class="tags">{"".join(f"<li>{esc(x)}</li>" for x in tags)}</ul></div><span class="arr" aria-hidden="true">&#8599;</span></li>'''
        for i, (t, d, tags) in enumerate(DISCIPLINES))
    disciplines = f'''<section class="sec" id="disciplines"><div class="w">{sh("What I <em>do</em>", ("/service/", "All services"))}
<ol class="rows">{rows}</ol></div></section>'''

    ai = f'''<section class="sec" id="ai"><div class="w">{sh("Found in <em>AI answers</em>")}
<div class="ai-lead rv"><p>Your customers are starting to ask ChatGPT, Gemini and Google AI Overviews instead of typing into search. I make sure your business is the <em>answer they get</em> &mdash; named, cited and recommended.</p></div>
<div class="ai-defs">
<div class="ai-def rv"><span class="t">AEO</span><h3>Answer Engine Optimization</h3><p>Optimising your content so your business is the direct answer in voice search, featured snippets, &ldquo;near me&rdquo; results and question-and-answer boxes.</p></div>
<div class="ai-def rv" style="--d:.08s"><span class="t">GEO</span><h3>Generative Engine Optimization</h3><p>Structuring your content, entities and authority so AI tools understand, trust and cite your business by name when they generate answers.</p></div>
</div>
<div class="engines rv"><span class="lbl">Optimised to appear in</span><ul>
<li>ChatGPT</li><li>Google AI Overviews</li><li>Gemini</li><li>Perplexity</li><li>Copilot</li></ul></div>
</div></section>'''

    compare = f'''<section class="sec" id="why"><div class="w">{sh("Why work <em>with me</em>")}
<div class="vs">
<div class="vs-col me rv"><span class="vs-tag">Working with me</span><h3>A specialist, hands-on</h3><ul>
<li>You talk to the person actually running your campaigns</li>
<li>Google Ads &amp; Meta certified, in the accounts every day</li>
<li>I check lead quality, not just clicks on a dashboard</li>
<li>Found in Google and in AI answers (AEO &amp; GEO)</li>
<li>Flexible and clear &mdash; no long lock-in contracts</li></ul></div>
<div class="vs-col them rv" style="--d:.08s"><span class="vs-tag">A typical agency</span><h3>One of many accounts</h3><ul>
<li>An account manager relays to a junior you never meet</li>
<li>Your budget shares attention with dozens of clients</li>
<li>Reports often stop at impressions and clicks</li>
<li>SEO and AI search treated as an afterthought</li>
<li>Long contracts and slow changes</li></ul></div>
</div></div></section>'''

    work = build_work()

    offer = f'''<section class="offer" id="audit"><div class="w">
<div><span class="tag">No cost &middot; no obligation</span>
<h2 class="rv">Get a free audit of your <em>ads or website.</em></h2>
<p class="rv" style="--d:.06s">Send me your Google Ads, Meta Ads or website. I&rsquo;ll record a short screen review showing where budget is leaking, what&rsquo;s missing, and the three things I&rsquo;d fix first &mdash; whether or not we end up working together.</p></div>
<div class="o-cta rv" style="--d:.12s"><a class="obtn" href="{AUDIT_WA}" data-social="whatsapp" rel="noopener">Request your free audit {ARR}</a>
<span class="ohint"><span>Short video review</span><span>Quick turnaround</span><span>Yours to keep</span></span></div>
</div></section>'''

    steps = "".join(f'<li class="step rv" style="--d:{i * .08:.2f}s"><span class="n">{i + 1}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></li>'
                    for i, (t, d) in enumerate(STEPS))
    method = f'''<section class="night" id="method"><div class="w"><div class="sec">{sh("How a campaign <em>runs</em>")}
<ol class="steps">{steps}</ol></div></div></section>'''

    chk = "".join(f'<div class="chk rv" style="--d:{i * .08:.2f}s"><h3>{esc(t)}</h3><span class="mono">{esc(sub)}</span><ul>{"".join(f"<li>{esc(x)}</li>" for x in items)}</ul></div>'
                  for i, (t, sub, items) in enumerate(CHECKS))
    checks = f'<section class="sec"><div class="w">{sh("The first <em>pass</em>")}<div class="checks">{chk}</div></div></section>'

    facts = [("Based in", "Chennai, Tamil Nadu"), ("Certified", "Google Ads &amp; Meta"),
             ("Availability", "Remote &mdash; India &amp; worldwide"), ("Focus", "Google Ads, Meta Ads, SEO, AEO/GEO"),
             ("Works with", "Local shops, clinics &amp; online brands"), ("Reporting", "Monthly, plain-language")]
    fl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)
    about_html = f'''<section class="sec" id="about"><div class="w">{sh("About <em>me</em>")}<div class="about"><span class="mono" style="color:var(--mute)"></span><div>
<p class="lede rv">I&rsquo;m Arun, an SEO analyst and performance marketer based in Chennai, working with businesses across India and around the world. You work with me directly &mdash; the person running your campaigns is the person you talk to. I optimise for <em>leads that turn into customers,</em> not vanity metrics, and I report in plain language every month.</p>
<dl class="facts rv">{fl}</dl>
<p class="rv" style="margin-top:34px"><a class="link-arrow" href="/about-us/">More about me {ARR}</a></p></div></div></div></section>'''

    tl = "".join(f'<li class="rv" style="--d:{i * .04:.2f}s">{esc(t)}<small>{esc(k)}</small></li>' for i, (t, k) in enumerate(TOOLS))
    toolkit = f'<section class="sec"><div class="w">{sh("The <em>toolkit</em>")}<ul class="tools">{tl}</ul></div></section>'

    vl = "".join(f'<figure class="voice rv" style="--d:{i * .08:.2f}s"><span class="stars" aria-label="5 out of 5">&#9733;&#9733;&#9733;&#9733;&#9733;</span><blockquote>&ldquo;{esc(q)}&rdquo;</blockquote><figcaption>{esc(n)}<small>{esc(r)}</small></figcaption></figure>'
                 for i, (n, r, q) in enumerate(VOICES))
    voices = f'<section class="sec"><div class="w">{sh("Kind <em>words</em>")}<div class="voices">{vl}</div></div></section>'

    qa = "".join(f'<details class="rv"><summary>{esc(q)}</summary><div class="a">{B.ans_html(a)}</div></details>' for q, a in faqs)
    faq = f'''<section class="sec"><div class="w">{sh("Good <em>questions</em>")}<div class="qa">{qa}</div>
<div class="also"><span class="lbl">Also serving</span><a href="/digital-marketing-freelancer-ramanathapuram/">Ramanathapuram</a><a href="/digital-marketing-freelancer-madurai/">Madurai</a></div></div></section>'''

    contact = f'''<section class="contact" id="contact"><div class="w">
<span class="mono eyebrow">({_n[0] + 1:02d}) Contact</span>
<h2 class="rv" style="margin-top:18px">Let&rsquo;s talk about your next <em>campaign.</em></h2>
<div class="c-grid"><div><div class="c-links rv">
<a href="{AUDIT_WA}" data-social="whatsapp" rel="noopener"><small>Free audit</small>Request on WhatsApp</a>
<a href="https://wa.me/{B.PHONE_WA}" data-social="whatsapp" rel="noopener"><small>WhatsApp</small>{B.PHONE_INTL}</a>
<a href="mailto:{B.EMAIL}"><small>Email</small>{B.EMAIL}</a></div>
<p class="c-addr rv">Chennai, Tamil Nadu, India &middot; Available for remote work worldwide.</p></div>
<form class="form rv" data-wa-form data-wa="{B.PHONE_WA}" action="#" method="POST">
<label><span>Your name</span><input type="text" name="name" placeholder="Your Name" required autocomplete="name"></label>
<label><span>Phone number</span><input type="tel" name="phone" placeholder="Phone Number" required autocomplete="tel"></label>
<label><span>Email address</span><input type="email" name="email" placeholder="Email Address" required autocomplete="email"></label>
<label><span>What do you need help with?</span><textarea name="message" rows="3" placeholder="Google Ads, Meta Ads, SEO, or all of it - tell me about your business" required></textarea></label>
<button type="submit">Send on WhatsApp {ARR}</button><p class="note">Opens WhatsApp with your message ready to send.</p></form></div>
<div class="foot mono"><span>&copy; <span data-year>2026</span> Arun &mdash; SEO Expert</span>
<span>Chennai, India &middot; Available worldwide</span>
<nav aria-label="Footer"><a href="/about-us/">About</a><a href="/service/">Services</a><a href="/contact-us/">Contact</a><a href="#top">Back to top &#8593;</a></nav></div></div></section>'''

    body = hero + f"<div class=\"main-flow\">{disciplines}{ai}{compare}{work}{offer}{method}{checks}{about_html}{toolkit}{voices}{faq}</div>" + contact

    ld = B.schema("home", path, TITLE, DESC, faqs=faqs, dates=dates, og=OG_HOME)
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
<meta property="og:type" content="website">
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
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%2314130f'/%3E%3Ctext x='32' y='47' font-family='Georgia,serif' font-size='44' text-anchor='middle' fill='%23efe9df'%3EA%3C/text%3E%3Ccircle cx='50' cy='46' r='5' fill='%23f0491d'/%3E%3C/svg%3E">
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
