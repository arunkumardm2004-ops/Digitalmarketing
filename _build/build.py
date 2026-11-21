"""Rebuild the site pages (same URLs) from the extracted content + new design.

Run:  python _build/extract.py   (once, reads the ORIGINAL pages from git HEAD)
      python _build/build.py     (writes the redesigned index.html files)
"""
import json, os, re, subprocess
from html import escape as esc
from urllib.parse import quote

ROOT = r"C:\Users\Arun\Digitalmarketing"
SITE = "https://seoexpertarun.com"
PHONE_INTL, PHONE_TEL, PHONE_WA = "+91 93440 68650", "+919344068650", "919344068650"
EMAIL = "info@seoexpertarun.com"
ADDRESS = "Chennai, Tamil Nadu, India"
AUDIT_WA = f"https://wa.me/{PHONE_WA}?text=" + quote("Hi Arun, I'd like a free audit of my Google Ads / Meta Ads / website.")
LINKEDIN = "https://www.linkedin.com/in/arun-kumar-5706a72b5/"
GA_ID = "GT-KDD6TH7Z"
TAGLINE = "We give honest advice and deliver clear results, helping your business grow online with simple solutions."
OG_DEFAULT = "/assets/img/og-default.png"

C = json.load(open(os.path.join(ROOT, "_build", "content.json"), encoding="utf-8"))

# SEO-optimised title + meta description per page (home = portfolio.py; city pages left as-is).
SEO_OVERRIDE = {
    "about": ("About Arun | SEO Analyst & Performance Marketer, Chennai",
              "Meet Arun — a Google Ads & Meta certified SEO analyst and performance marketer in Chennai, helping businesses worldwide turn search and ads into real leads."),
    "service": ("SEO, Google Ads & Meta Ads Services | Arun",
                "SEO, Google Ads, Meta Ads, content and AI-search (AEO/GEO) services that turn paid traffic into real, trackable leads. Google & Meta certified freelancer."),
    "contact": ("Contact Arun | Free SEO & Ads Audit in Chennai",
                "Get a free Google Ads, Meta Ads or SEO audit. Message Arun on WhatsApp or request a callback — SEO analyst & performance marketer in Chennai, worldwide."),
    "notfound": ("Page Not Found (404) | Arun — SEO Expert",
                 "The page you're looking for doesn't exist. Return to the homepage or explore Arun's SEO, Google Ads and Meta Ads services for businesses worldwide."),
    "author": ("Arun — SEO Analyst & Performance Marketer, Chennai",
               "Arun is a Google Ads & Meta certified SEO analyst and performance marketer in Chennai, helping businesses worldwide grow with SEO, paid ads and AEO/GEO."),
}
for _k, (_t, _d) in SEO_OVERRIDE.items():
    if _k in C:
        C[_k]["title"], C[_k]["desc"] = _t, _d


def orig(path):
    return subprocess.run(["git", "show", f"HEAD:{path}"], cwd=ROOT, capture_output=True).stdout.decode("utf-8", "replace")


def fix(t):
    t = t.replace(" | am ", " I am ").replace("| assist", "I assist").replace("can | get", "can I get").replace("| ", "I ")
    t = t.replace("freelancer , Tamil Nadu", "freelancer in Tamil Nadu")
    t = t.replace("We design websites that look great and are simple to use for everyone.",
                  "We design and manage Google Ads campaigns that bring instant traffic and quality leads.")
    t = re.sub(r"(?<=[a-z])\.(?=[A-Z])", ". ", t)
    t = re.sub(r"\s+([,.;:?])", r"", t)
    return t


def T(page, prefix):
    for _, x in C[page]["blocks"]:
        if x.startswith(prefix):
            return fix(x)
    raise KeyError(prefix)


# ---------------------------------------------------------------- icons
def ico(name, size=24):
    p = {
        "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
        "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
        "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
        "social": '<path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.5 8.5 0 0 1-3.8-.9L3 21l1.9-5.7A8.4 8.4 0 0 1 12 3a8.5 8.5 0 0 1 9 8.5z"/>',
        "content": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
        "chart": '<path d="M18 20V10M12 20V4M6 20v-6"/>',
        "award": '<circle cx="12" cy="8" r="6"/><path d="m8.2 13.9-1.2 8.1 5-3 5 3-1.2-8.1"/>',
        "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "headset": '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/>',
        "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
        "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
        "plus": '<path d="M12 5v14M5 12h14"/>',
        "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
        "close": '<path d="M6 6l12 12M18 6 6 18"/>',
        "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    }[name]
    return (f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>')


WA_SVG = ('<svg class="i" width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
          '<path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.9L2 22l5.2-1.4A9.9 9.9 0 1 0 12.04 2zm0 1.8a8.1 8.1 0 1 1-4.2 15l-.3-.2-3 .8.8-2.9-.2-.3a8.1 8.1 0 0 1 6.9-12.4zM8.7 7.5c-.2 0-.5.1-.7.4-.3.3-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.1 4.9 4.2 2.4.9 2.9.7 3.4.7.5-.1 1.7-.7 1.9-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3l-1.9-.9c-.3-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.6.1-.3-.1-1.1-.4-2.1-1.3-.8-.7-1.3-1.5-1.4-1.8-.2-.3 0-.4.1-.6l.4-.5.3-.4c.1-.2.1-.3 0-.5l-.9-2.1c-.2-.5-.4-.5-.6-.5z"/></svg>')

NAV = [("/", "Home"), ("/about-us/", "About us"), ("/service/", "Services"), ("/contact-us/", "Contact us")]


# ---------------------------------------------------------------- shell
def header(active):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header" id="top">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="Arun - home"><strong>Arun</strong><i>.</i></a>
    <nav class="nav" id="nav" aria-label="Main">{links}
      <a class="btn nav-cta" href="/contact-us/">Get in touch {ico("arrow", 16)}</a>
    </nav>
    <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu">Menu</button>
  </div>
</header>'''


def footer():
    return f'''<footer class="site-footer">
  <div class="wrap foot-top">
    <div>
      <p class="foot-eyebrow">Let&rsquo;s connect</p>
      <p class="foot-head">Open to <em>SEO &amp; performance marketing</em> roles.</p>
    </div>
    <a class="foot-cta" href="{LINKEDIN}" target="_blank" rel="noopener">Connect on LinkedIn <span aria-hidden="true">&#8599;</span></a>
  </div>
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <a class="brand brand-light" href="/"><strong>Arun</strong><i>.</i></a>
      <p class="foot-note">SEO analyst &amp; performance marketer. Google Ads &amp; Meta certified, specialising in SEO, paid media and AI-search (AEO/GEO). Based in Chennai.</p>
    </div>
    <div>
      <h3>Navigate</h3>
      <ul><li><a href="/">Home</a></li><li><a href="/service/">What I do</a></li><li><a href="/about-us/">About</a></li><li><a href="/contact-us/">Contact</a></li></ul>
    </div>
    <div>
      <h3>Profiles</h3>
      <ul><li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="/about-us/">About me</a></li></ul>
    </div>
    <div>
      <h3>Contact</h3>
      <ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="tel:{PHONE_TEL}">{PHONE_INTL}</a></li>
        <li><a href="https://wa.me/{PHONE_WA}" data-social="whatsapp" rel="noopener">WhatsApp</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <span>&copy; <span data-year>2026</span> Arun &mdash; SEO Expert. All rights reserved.</span>
    <span>Chennai, India &middot; Available worldwide</span>
    <a href="#top">Back to top <span aria-hidden="true">&#8593;</span></a>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/{PHONE_WA}" data-social="whatsapp" rel="noopener" aria-label="Chat on WhatsApp">{WA_SVG}</a>'''


def schema(page_name, path, title, desc, faqs=None, crumbs=None, service=None, og=OG_DEFAULT, dates=None):
    url = SITE + path
    graph = [
        {"@type": ["Person", "ProfessionalService"], "@id": SITE + "/#arun", "name": "Arun", "alternateName": "SEO Expert Arun",
         "url": SITE + "/", "image": SITE + "/assets/img/arun.webp", "telephone": PHONE_TEL, "email": EMAIL,
         "jobTitle": "SEO Analyst & Performance Marketer",
         "worksFor": {"@type": "Organization", "name": "Softknack"},
         "sameAs": [LINKEDIN],
         "knowsAbout": ["SEO", "Technical SEO", "On-page SEO", "Off-page SEO", "Local SEO", "Keyword research",
                        "Google Ads", "Meta Ads", "Generative Engine Optimization", "Google Analytics", "Search Console",
                        "SEMrush", "Ahrefs", "Moz"],
         "address": {"@type": "PostalAddress", "addressLocality": "Chennai",
                     "addressRegion": "Tamil Nadu", "addressCountry": "IN"},
         "areaServed": [{"@type": "Country", "name": "India"}, {"@type": "Place", "name": "Chennai"},
                        {"@type": "Place", "name": "Tamil Nadu"}, "Worldwide"],
         "availableLanguage": ["English", "Tamil"]},
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Arun Digital",
         "alternateName": "Digital Marketing", "publisher": {"@id": SITE + "/#arun"}, "inLanguage": "en-IN"},
    ]
    wp = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
          "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#arun"},
          "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + og}, "inLanguage": "en-IN"}
    if dates:
        wp["datePublished"], wp["dateModified"] = dates
    graph.append(wp)
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (h, n) in enumerate(crumbs)]})
    if service:
        s = {"@type": "Service", "@id": url + "#service", "name": title, "description": desc,
             "serviceType": "Digital Marketing Service", "provider": {"@id": SITE + "/#arun"},
             "areaServed": service.get("area"), "mainEntityOfPage": {"@id": url + "#webpage"}}
        if service.get("price"):
            s["offers"] = {"@type": "Offer", "price": service["price"], "priceCurrency": "INR", "availability": "https://schema.org/InStock"}
        graph.append(s)
    if faqs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans_text(a)}} for q, a in faqs]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


def page(path, active, title, desc, body, robots, extra_ld="", og=OG_DEFAULT, og_type="website", body_class=""):
    url = SITE + path
    og_abs = SITE + og
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc, quote=True)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:locale" content="en_IN">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title, quote=True)}">
<meta property="og:description" content="{esc(desc, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Arun Digital">
<meta property="og:image" content="{og_abs}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Arun — SEO analyst and performance marketer">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title, quote=True)}">
<meta name="twitter:description" content="{esc(desc, quote=True)}">
<meta name="twitter:image" content="{og_abs}">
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
<link rel="stylesheet" href="/assets/css/site.css">
<script type="application/ld+json">{extra_ld}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}");</script>
</head>
<body class="{body_class}">
{header(active)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- components
def hero(h1, lead, eyebrow=None, crumbs=None, cta=True, aside=""):
    bc = ""
    if crumbs:
        bc = '<nav class="crumbs" aria-label="Breadcrumb">' + " <span>/</span> ".join(
            f'<a href="{h}">{n}</a>' if h else f'<span aria-current="page">{n}</span>' for h, n in crumbs) + "</nav>"
    ey = f'<p class="eyebrow">{esc(eyebrow)}</p>' if eyebrow else ""
    btns = (f'<div class="hero-cta"><a class="btn btn-wa btn-lg" href="https://wa.me/{PHONE_WA}" data-social="whatsapp" rel="noopener">{WA_SVG} Chat on WhatsApp</a>'
            f'<a class="btn btn-ghost btn-lg" href="/service/">View services {ico("arrow", 18)}</a></div>') if cta else ""
    cls = "hero has-aside" if aside else "hero"
    return f'''<section class="{cls}"><div class="wrap hero-grid"><div class="hero-copy">{bc}{ey}<h1>{esc(h1)}</h1><p class="lead">{esc(lead)}</p>{btns}</div>{aside}</div></section>'''


def section(inner, cls="", id_="", head=None, sub=None, center=False):
    h = ""
    if head:
        h = f'<div class="sec-head{" center" if center else ""}"><h2>{esc(head)}</h2>{f"<p>{esc(sub)}</p>" if sub else ""}</div>'
    return f'<section class="sec {cls}"{f" id=\"{id_}\"" if id_ else ""}><div class="wrap">{h}{inner}</div></section>'


def cards(items, cls="cards"):
    out = []
    for icon, title, text in items:
        out.append(f'<article class="card reveal"><span class="card-ic">{ico(icon)}</span><h3>{esc(title)}</h3><p>{esc(text)}</p></article>')
    return f'<div class="{cls}">{"".join(out)}</div>'


def pair_faq(blocks):
    """q block starts an item; following p/li blocks (until next q/heading) are its answer."""
    items = []
    for t, x in blocks:
        x = fix(x)
        if t == "q":
            items.append((x, []))
        elif t in ("p", "li") and items:
            items[-1][1].append((t, x))
        elif t.startswith("h") and items:
            break
    return items


def ans_html(a):
    if isinstance(a, str):
        return f"<p>{esc(a)}</p>"
    out, ul = [], []
    for t, x in a:
        if t == "li":
            ul.append(x)
        else:
            if ul: out.append("<ul class=\"ticks\">" + "".join(f"<li>{ico('check', 20)}{esc(l)}</li>" for l in ul) + "</ul>"); ul = []
            out.append(f"<p>{esc(x)}</p>")
    if ul: out.append("<ul class=\"ticks\">" + "".join(f"<li>{ico('check', 20)}{esc(l)}</li>" for l in ul) + "</ul>")
    return "".join(out)


def ans_text(a):
    return a if isinstance(a, str) else " ".join(x for _, x in a)


def faq_html(pairs):
    return '<div class="faq">' + "".join(
        f'<details class="reveal"><summary>{esc(q)}<span class="plus">{ico("plus", 20)}</span></summary><div class="ans">{ans_html(a)}</div></details>'
        for q, a in pairs) + "</div>"


def cta_band(title, text, form=False):
    f = ""
    if form:
        f = enquiry_form()
    return f'''<section class="sec cta-sec"><div class="wrap"><div class="cta-band">
<div class="cta-copy"><h2>{esc(title)}</h2><p>{esc(text)}</p>
<div class="hero-cta"><a class="btn btn-wa btn-lg" href="https://wa.me/{PHONE_WA}" data-social="whatsapp" rel="noopener">{WA_SVG} Chat on WhatsApp</a>
<a class="btn btn-ghost btn-lg" href="/contact-us/">Contact us</a></div></div>{f}</div></div></section>'''


def enquiry_form():
    return f'''<form class="enquiry" data-wa-form data-wa="{PHONE_WA}" action="#" method="POST">
<h3>Send a Quick Enquiry</h3><p>Fill this form and I will contact you shortly.</p>
<div class="grid2"><label><span>Your Name</span><input type="text" name="name" placeholder="Your Name" required autocomplete="name"></label>
<label><span>Phone Number</span><input type="tel" name="phone" placeholder="Phone Number" required autocomplete="tel"></label>
<label class="full"><span>Email Address</span><input type="email" name="email" placeholder="Email Address" required autocomplete="email"></label>
<label class="full"><span>Tell me about your business and requirement</span><textarea name="message" rows="4" placeholder="Tell me about your business and requirement" required></textarea></label></div>
<button class="btn btn-wa btn-lg" type="submit">{WA_SVG} Send on WhatsApp</button></form>'''


def meta_of(path):
    raw = orig(path)
    g = lambda rx: (re.search(rx, raw, re.S) or [None, ""])[1]
    robots = g(r'<meta name="robots" content="(.*?)"') or "follow, index, max-snippet:-1, max-video-preview:-1, max-image-preview:large"
    pub = g(r'"datePublished":"(.*?)"')
    mod = g(r'"dateModified":"(.*?)"')
    price = g(r'"price":"(\d+)"')
    return robots, ((pub, mod) if pub and mod else None), price


# ---------------------------------------------------------------- pages
SERVICES = [
    ("search", "SEO Booster", "AI-Powered SEO (AEO & GEO)",
     "We help your website rank higher on Google, bringing you more visitors every day.", "service", "AI-Powered SEO (AEO & GEO)"),
    ("target", "Pay Per Click (Google Ads)", "Pay Per Click (Google Ads)",
     "Profit-focused Google Ads campaigns that bring instant traffic and quality leads.", "service", "Pay Per Click (Google Ads)"),
    ("code", "WordPress Website Development", "Wordpress Website Development",
     "We build fast and safe websites for your business needs.", "service", "Wordpress Website Development"),
    ("social", "Social Media Marketing", "Social Media Marketing",
     "We help you connect with more people and grow your brand on Facebook, Instagram, and other social media.", "service", "Social Media Marketing"),
    ("content", "Content Marketing", "Content Marketing",
     "We write and manage clear, helpful content for your website and online platforms.", "service", "Content Marketing"),
    ("chart", "Analytics & Reporting", "Analytics & Reporting",
     "We look at your business data to find easy ways to grow and improve your results.", "service", "Analytics & Reporting"),
]


SERVICE_FEATURES = {
    "AI-Powered SEO (AEO & GEO)": ["Technical &amp; on-page SEO", "Local SEO &amp; Google Business Profile", "AEO &amp; GEO for AI answers"],
    "Pay Per Click (Google Ads)": ["Search &amp; Shopping campaigns", "Conversion tracking setup", "Budget &amp; bid optimisation"],
    "Wordpress Website Development": ["Fast, mobile-friendly builds", "SEO-ready structure", "Built to convert visitors"],
    "Social Media Marketing": ["Instagram &amp; Facebook", "Content &amp; engagement", "Lead-generation campaigns"],
    "Content Marketing": ["SEO &amp; AI-optimised content", "Service &amp; landing pages", "Blogs &amp; articles"],
    "Analytics & Reporting": ["GA4 &amp; Search Console", "Lead &amp; conversion tracking", "Clear monthly reports"],
}

PROCESS = [
    ("01", "Audit", "I review your account, site and tracking to find what is wasting budget and what is missing."),
    ("02", "Strategy", "Campaigns, keywords, audiences and pages organised around how your customers search and decide."),
    ("03", "Launch &amp; test", "Small, controlled tests on ads, audiences and pages. Keep what works, cut what does not."),
    ("04", "Report", "A monthly report in plain language. Lead quality matters as much as lead count."),
]


def service_desc(title):
    blocks = C["service"]["blocks"]
    for i, (t, x) in enumerate(blocks):
        if t == "h3" and x == title:
            return blocks[i + 1][1]
    raise KeyError(title)


def service_cards(items):
    """items: (icon, title, text, [features])."""
    out = []
    for n, (icon, title, text, feats) in enumerate(items, 1):
        fl = "".join(f"<li>{ico('check', 16)}{f}</li>" for f in feats)
        out.append(
            f'<article class="card scard reveal"><div class="scard-top"><span class="card-ic">{ico(icon)}</span>'
            f'<span class="scard-n">{n:02d}</span></div><h3>{esc(title)}</h3><p>{esc(text)}</p>'
            f'<ul class="card-feats">{fl}</ul></article>')
    return f'<div class="cards cards-3 scards">{"".join(out)}</div>'


def process_cards():
    out = "".join(
        f'<article class="pcard reveal"><span class="pn">{n}</span><h3>{t}</h3><p>{d}</p></article>'
        for n, t, d in PROCESS)
    return f'<div class="pcards">{out}</div>'


def build_home():
    path = "/"
    m = C["home"]
    robots, dates, _ = meta_of("index.html")
    faqs = pair_faq(m["blocks"][next(i for i, b in enumerate(m["blocks"]) if b[0] == "q"):])
    aside = f'''<aside class="hero-card" aria-label="Where I help you get found">
<p class="hc-title">Be found wherever customers search</p>
<ul>
<li><span>{ico("search", 20)}</span><div><strong>Google Search</strong><small>SEO &amp; Local SEO</small></div></li>
<li><span>{ico("pin", 20)}</span><div><strong>Google Maps</strong><small>Local visibility, calls &amp; walk-ins</small></div></li>
<li><span>{ico("zap", 20)}</span><div><strong>AI answers</strong><small>ChatGPT, Gemini &amp; Google AI Overviews</small></div></li>
<li><span>{ico("target", 20)}</span><div><strong>Paid ads</strong><small>Google Ads &amp; social campaigns</small></div></li>
</ul></aside>'''
    body = hero("Digital Marketing Freelancer", T("home", "Grow your business online"),
                eyebrow="SEO · Google Ads · Social Media · Tamil Nadu", aside=aside)
    body += section(cards([
        ("award", "High Quality Services", T("home", "We work hard")),
        ("zap", "Creativity", T("home", "We find new")),
        ("clock", "Project on Time", T("home", "Your projects")),
        ("headset", "24/7 Support", "You can talk to us any time you need help."),
    ], "cards cards-4"), head="Why Choose Us", sub=T("home", "Many businesses trust us"), center=True, cls="alt")
    about = T("home", "I’m Arun")
    about_html = f'''<div class="split"><div class="split-media reveal"><div class="portrait"><span>A</span><p>Arun</p><small>Digital marketing freelancer<br>Ramanathapuram, Tamil Nadu</small></div></div>
<div class="split-copy reveal"><p class="eyebrow dark">About Us</p><h2>Meet Arun, your marketing partner</h2><p>{esc(about)}</p>
<ul class="ticks"><li>{ico("check", 20)}Get more customers</li><li>{ico("check", 20)}Boost your website traffic</li><li>{ico("check", 20)}Support from expert team</li></ul>
<a class="btn btn-primary" href="/about-us/">Learn More {ico("arrow", 18)}</a></div></div>'''
    body += section(about_html)
    sv = [(ic, name, desc) for ic, name, _, desc, _, _ in SERVICES]
    body += section(cards(sv, "cards cards-3"), head="Our Services", sub=T("home", "We offer easy"), center=True, cls="alt",
                    id_="services")
    tests = [("Saravanan", "Social media optimization", "I got great results for my website. The team was friendly and helpful."),
             ("Janani", "Website development", "My social media pages grew fast. Their advice was clear and simple."),
             ("Suresh", "SEO", "They always reply quickly and solve my problems. I trust their service.")]
    tl = "".join(f'<figure class="quote reveal"><div class="stars">{ico("star", 18) * 5}</div><blockquote>“{esc(q)}”</blockquote><figcaption><span class="av">{n[0]}</span><div><strong>{n}</strong><small>{r}</small></div></figcaption></figure>' for n, r, q in tests)
    body += section(f'<div class="cards cards-3">{tl}</div>', head="What Clients Say", sub=T("home", "Our clients are happy"), center=True)
    body += section(faq_html(faqs), head="Frequently Asked Questions", cls="alt narrow", center=True)
    city = f'''<div class="cities"><a class="city reveal" href="/digital-marketing-freelancer-ramanathapuram/">{ico("pin", 22)}<span>Digital Marketing Freelancer in Ramanathapuram</span>{ico("arrow", 18)}</a>
<a class="city reveal" href="/digital-marketing-freelancer-madurai/">{ico("pin", 22)}<span>Digital Marketing Freelancer in Madurai</span>{ico("arrow", 18)}</a></div>'''
    body += section(city, head="Cities we do freelancing", center=True)
    body += cta_band("Ready to get more customers online?", "Message me on WhatsApp and tell me about your business. I will reply with simple, honest advice.")
    ld = schema("home", path, m["title"], m["desc"], faqs=faqs, dates=dates)
    return "index.html", page(path, "/", m["title"], m["desc"], body, robots, ld, og_type="website")


def build_about():
    path = "/about-us/"
    m = C["about"]
    robots, dates, _ = meta_of("about-us/index.html")
    body = hero("About Us", T("about", "I am Arun"), eyebrow="SEO Expert Arun", crumbs=[("/", "Home"), (None, "About Us")], cta=False)
    intro = f'''<div class="split"><div class="split-copy reveal"><p class="eyebrow dark">SEO Expert Arun</p><h2>Visible on Google and in AI answers</h2><p>{esc(T("about", "I am Arun"))}</p>
<div class="mini-cards"><div><span class="card-ic">{ico("users" if False else "headset")}</span><h3>Expert Team</h3><p>SEO, Social Media Marketing &amp; PPC</p></div>
<div><span class="card-ic">{ico("chart")}</span><h3>Business Analysis</h3><p>Data-Driven Digital Marketing Strategy</p></div></div>
<p class="muted">{esc(T("about", "We build thoughtful"))}</p></div>
<div class="split-media reveal"><div class="portrait"><span>A</span><p>Arun</p><small>Digital marketing freelancer<br>Tamil Nadu</small></div></div></div>'''
    body += section(intro)
    why = [("award", "High-Quality Services", T("about", "I provide result-driven")),
           ("clock", "On-Time Delivery", T("about", "Every project is delivered")),
           ("zap", "Innovative Solutions", T("about", "I combine traditional")),
           ("headset", "Dedicated Freelancer Support", T("about", "You work directly"))]
    body += section(cards(why, "cards cards-2"), head="Why Choose Us", sub=T("about", "I help businesses in Tamil Nadu"), center=True, cls="alt")
    body += cta_band("Let's grow your business together", "Honest advice, clear results and direct communication with the person doing the work.")
    ld = schema("about", path, m["title"], m["desc"], crumbs=[("/", "Home"), (path, "About Us")], dates=dates)
    return "about-us/index.html", page(path, path, m["title"], m["desc"], body, robots, ld)


def build_service():
    path = "/service/"
    m = C["service"]
    robots, dates, _ = meta_of("service/index.html")
    body = hero("Services", T("service", "I deliver result-driven"), eyebrow="Explore Our Services",
                crumbs=[("/", "Home"), (None, "Services")], cta=False)
    items = []
    for ic, _, title, _, _, key in SERVICES:
        t = title.replace("Wordpress", "WordPress")
        items.append((ic, t, service_desc(title), SERVICE_FEATURES[title]))
    body += section(service_cards(items), head="Explore Our Services",
                    sub="Six focused services, each built to turn attention into enquiries you can measure.", center=True)
    body += section(process_cards(), head="How I work", sub="A clear, simple process from first audit to monthly report.",
                    center=True, cls="alt")
    ct = f'''<div class="cities cities-wide"><a class="city-card reveal" href="/digital-marketing-freelancer-ramanathapuram/"><h3>Digital Marketing Freelancer in Ramanathapuram</h3><p>{esc(T("service", "Looking for a reliable digital marketing freelancer in Ramanathapuram"))}</p><span class="more">View Ramanathapuram page {ico("arrow", 18)}</span></a>
<a class="city-card reveal" href="/digital-marketing-freelancer-madurai/"><h3>Digital Marketing Freelancer in Madurai</h3><p>{esc(T("service", "Searching for a digital marketing freelancer in Madurai"))}</p><span class="more">View Madurai page {ico("arrow", 18)}</span></a></div>'''
    body += section(ct, head="Cities we do freelancing", center=True)
    body += cta_band("Not sure which service you need?", "Tell me about your business on WhatsApp and I will suggest the simplest plan that fits.")
    ld = schema("service", path, m["title"], m["desc"], crumbs=[("/", "Home"), (path, "Services")], dates=dates)
    return "service/index.html", page(path, path, m["title"], m["desc"], body, robots, ld)


def build_contact():
    path = "/contact-us/"
    m = C["contact"]
    robots, dates, _ = meta_of("contact-us/index.html")
    body = hero("Contact Us", T("contact", "Have a question"), eyebrow="Get In Touch",
                crumbs=[("/", "Home"), (None, "Contact Us")], cta=False)
    info = f'''<div class="contact-grid"><div class="contact-side reveal">
<div class="info-card"><span class="card-ic">{ico("pin")}</span><div><h3>Chennai</h3><p>{ADDRESS} &middot; Available for remote work worldwide.</p></div></div>
<div class="info-card"><span class="card-ic">{ico("phone")}</span><div><h3>Contact Info</h3><p><a href="tel:{PHONE_TEL}">{PHONE_INTL}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></div>
<a class="btn btn-wa btn-lg wide" href="https://wa.me/{PHONE_WA}" data-social="whatsapp" rel="noopener">{WA_SVG} Chat on WhatsApp</a></div>
<div class="reveal">{enquiry_form()}</div></div>'''
    body += section(info, head="Get In Touch", cls="")
    ld = schema("contact", path, m["title"], m["desc"], crumbs=[("/", "Home"), (path, "Contact Us")], dates=dates)
    return "contact-us/index.html", page(path, path, m["title"], m["desc"], body, robots, ld)


def build_city(key, rel, label, area):
    path = f"/{rel}/"
    m = C[key]
    robots, dates, price = meta_of(f"{rel}/index.html")
    blocks = [b for b in m["blocks"] if not (b[0] == "p" and b[1] == TAGLINE)]
    # main region: from first h1 to the footer "Information" heading
    start = next(i for i, b in enumerate(blocks) if b[0] == "h1")
    end = next(i for i, b in enumerate(blocks) if b[0] == "h2" and b[1] == "Information")
    blocks = blocks[start:end]
    h1 = blocks[0][1]
    rest = blocks[1:]

    # group into h2 sections
    secs, cur = [], None
    for t, x in rest:
        x = fix(x)
        if t == "h2":
            cur = {"h": x, "items": []}; secs.append(cur)
        else:
            if cur is None:
                cur = {"h": None, "items": []}; secs.append(cur)
            cur["items"].append((t, x))

    def prose(items, chips=True):
        out, ul = [], []
        def flush():
            nonlocal ul
            if not ul:
                return
            # short, scannable lists become a card grid; longer ones stay as tick lists
            if chips and len(ul) >= 3 and all(len(l) <= 46 for l in ul):
                out.append('<ul class="chip-cards">' + "".join(
                    f'<li>{ico("check", 16)}<span>{esc(l)}</span></li>' for l in ul) + "</ul>")
            else:
                out.append('<ul class="ticks">' + "".join(f"<li>{ico('check', 20)}{esc(l)}</li>" for l in ul) + "</ul>")
            ul = []
        for t, x in items:
            if t == "li": ul.append(x); continue
            flush()
            if t == "h3": out.append(f"<h3>{esc(x)}</h3>")
            elif t == "p": out.append(f"<p>{esc(x)}</p>")
        flush()
        return "".join(out)

    def toc_id(h): return re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-")[:60]

    html, toc, faqs = "", [], []
    n_sec = 0
    contact_sec = None
    intro_done = False
    for s in secs:
        h = s["h"]
        if h is None:
            continue
        low = h.lower()
        if low.startswith("frequently asked"):
            faqs = pair_faq(s["items"])
            html += section(faq_html(faqs), head=h.rstrip(" ?") + "?", id_="faq", cls="alt narrow", center=True)
            toc.append(("faq", "FAQ")); continue
        if low.startswith("contact digital") or low == "contact me":
            contact_sec = s; continue
        has_h3 = any(t == "h3" for t, _ in s["items"])
        sid = toc_id(h)
        if has_h3 and any(t == "p" for t, _ in s["items"][:1]) is not None and sum(1 for t, _ in s["items"] if t == "h3") >= 3 and not low.startswith("what i do"):
            # card grid: intro paragraphs, then h3 blocks
            intro = [(t, x) for t, x in s["items"] if True][: next((i for i, (t, _) in enumerate(s["items"]) if t == "h3"), 0)]
            groups, g = [], None
            for t, x in s["items"][len(intro):]:
                if t == "h3":
                    g = {"h": x, "items": []}; groups.append(g)
                else:
                    g["items"].append((t, x))
            card_html = "".join(
                f'<article class="svc reveal"><span class="svc-n">{i:02d}</span><h3>{esc(g["h"])}</h3>{prose(g["items"], chips=False)}</article>'
                for i, g in enumerate(groups, 1))
            html += section((prose(intro) if intro else "") + f'<div class="svc-grid">{card_html}</div>', head=h, id_=sid, cls="alt" if n_sec % 2 else "")
        else:
            html += section(f'<div class="prose reveal">{prose(s["items"])}</div>', head=h, id_=sid,
                            cls=("alt " if n_sec % 2 else "") + "narrow")
        n_sec += 1
        toc.append((sid, h))

    lead = next((x for t, x in secs[0]["items"] if t == "p"), m["desc"]) if secs and secs[0]["h"] is None else m["desc"]
    chips = ["SEO &amp; Local SEO", "Google Ads", "Social Media", "AI search (GEO)"]
    aside = f'''<aside class="hero-card" aria-label="Quick contact"><p class="hc-title">Talk to Arun directly</p>
<p class="hc-text">No agency layers. Message me about your {area} business and get honest advice.</p>
<a class="btn btn-wa btn-lg wide" href="https://wa.me/{PHONE_WA}" data-social="whatsapp" rel="noopener">{WA_SVG} Chat on WhatsApp</a>
<a class="hc-link" href="tel:{PHONE_TEL}">{ico("phone", 18)} {PHONE_INTL}</a>
<a class="hc-link" href="mailto:{EMAIL}">{ico("mail", 18)} {EMAIL}</a></aside>'''
    sub = {"madurai": "Local SEO, Google Ads, social media and AI-search visibility for Madurai businesses, with direct one-to-one support.",
           "ramnad": "Local SEO, Google Ads, social media and AI-search visibility for Ramanathapuram businesses, from someone born and raised here."}[key]
    body = hero(h1, sub, eyebrow="Digital marketing freelancer · " + area,
                crumbs=[("/", "Home"), ("/service/", "Services"), (None, area)], cta=False, aside=aside)
    body += html
    if contact_sec:
        ps = [x for t, x in contact_sec["items"] if t == "p"]
        text = " ".join(ps[:1]) if ps else ""
        lis = [x for t, x in contact_sec["items"] if t == "li"]
        extra = ""
        if lis:
            extra = '<ul class="ticks tight">' + "".join(f"<li>{ico('check', 18)}{esc(l)}</li>" for l in lis) + "</ul>"
        title = contact_sec["h"]
        body += f'''<section class="sec cta-sec" id="contact"><div class="wrap"><div class="cta-band">
<div class="cta-copy"><h2>{esc(title)}</h2><p>{esc(text)}</p>{extra}<p class="cta-last">{esc(ps[-1]) if len(ps) > 1 else ""}</p>
<div class="hero-cta"><a class="btn btn-wa btn-lg" href="https://wa.me/{PHONE_WA}" data-social="whatsapp" rel="noopener">{WA_SVG} Chat on WhatsApp</a>
<a class="btn btn-ghost btn-lg" href="/contact-us/">Contact us</a></div></div>{enquiry_form()}</div></div></section>'''
    else:
        body += cta_band("Ready to get more customers?", "Message me on WhatsApp for honest advice.")
    ld = schema(key, path, m["title"], m["desc"], faqs=[(q, a) for q, a in faqs],
                crumbs=[("/", "Home"), ("/service/", "Services"), (path, area)],
                service={"area": area + ", Tamil Nadu", "price": price}, og=OG_DEFAULT, dates=dates)
    return f"{rel}/index.html", page(path, path, m["title"], m["desc"], body, robots, ld, og_type="website")


def build_404():
    m = C["notfound"]
    robots = "noindex, follow"  # error pages should not be indexed
    body = f'''<section class="hero nf"><div class="wrap center-all"><p class="nf-code">404</p><h1>Oops! Page Not Found!</h1>
<p class="lead">{esc(T("notfound", "Sorry, the page you are looking for"))}</p>
<div class="hero-cta"><a class="btn btn-primary btn-lg" href="/">Go to Home {ico("arrow", 18)}</a><a class="btn btn-ghost btn-lg" href="/contact-us/">Contact us</a></div></div></section>'''
    return "custom-404/index.html", page("/custom-404/", None, m["title"], m["desc"] or "Page not found", body, robots,
                                         schema("nf", "/custom-404/", m["title"], m["desc"] or "Page not found"))


def build_author():
    m = C["author"]
    robots, _, _ = meta_of("author/arun/index.html")
    title = m["title"] or "Arun | Digital Marketing Freelancer"
    desc = m["desc"] or "Arun is a digital marketing freelancer in Tamil Nadu helping businesses grow with SEO, Local SEO, Google Ads and GEO."
    body = hero("Author: Arun", T("about", "I am Arun"), eyebrow="SEO Expert Arun", crumbs=[("/", "Home"), (None, "Author: Arun")], cta=True)
    return "author/arun/index.html", page("/author/arun/", None, title, desc, body, robots,
                                          schema("author", "/author/arun/", title, desc))


if __name__ == "__main__":
    import portfolio
    outs = [portfolio.build_home(), build_about(), build_service(), build_contact(),
            build_city("madurai", "digital-marketing-freelancer-madurai", "Madurai", "Madurai"),
            build_city("ramnad", "digital-marketing-freelancer-ramanathapuram", "Ramanathapuram", "Ramanathapuram"),
            build_404(), build_author()]
    for rel, html in outs:
        full = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8", newline="\n").write(html)
        print("wrote", rel, len(html) // 1024, "KB")
