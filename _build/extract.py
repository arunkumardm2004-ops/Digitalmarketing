"""Extract text blocks (h1-h4, p, li) from the original WordPress export pages into content.json."""
import json, re, subprocess, sys
from html.parser import HTMLParser

ROOT = r"C:\Users\Arun\Digitalmarketing"
PAGES = {
    "home": "index.html",
    "about": "about-us/index.html",
    "service": "service/index.html",
    "contact": "contact-us/index.html",
    "madurai": "digital-marketing-freelancer-madurai/index.html",
    "ramnad": "digital-marketing-freelancer-ramanathapuram/index.html",
    "notfound": "custom-404/index.html",
    "author": "author/arun/index.html",
}
SKIP = {"script", "style", "svg", "noscript", "head", "form", "button", "nav", "template", "select", "textarea"}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.skip, self.cur, self.tag = [], 0, None, None
        self.inbody = False
    def handle_starttag(self, t, a):
        if t == "body": self.inbody = True
        if t in SKIP: self.skip += 1; return
        if self.skip or not self.inbody: return
        if t in ("a","span") and re.search("elementor-toggle-title|ekit-accordion-title", dict(a).get("class","")):
            self.flush(); self.cur, self.tag = [], t
        elif t in ("h1","h2","h3","h4","p","li"):
            self.flush(); self.cur, self.tag = [], t
        elif t == "br" and self.cur is not None: self.cur.append(" ")
    def handle_endtag(self, t):
        if t in SKIP: self.skip = max(0, self.skip-1); return
        if self.skip: return
        if t == self.tag:
            if t in ("a","span"): self.blocks.append(["q", re.sub(r"\s+"," ","".join(self.cur)).strip()]); self.cur, self.tag = None, None
            else: self.flush()
    def handle_data(self, d):
        if self.skip or self.cur is None: return
        self.cur.append(d)
    def flush(self):
        if self.cur is not None:
            txt = re.sub(r"\s+", " ", "".join(self.cur)).strip()
            if txt: self.blocks.append([self.tag, txt])
        self.cur, self.tag = None, None

out = {}
for key, path in PAGES.items():
    raw = subprocess.run(["git","show",f"HEAD:{path}"],cwd=ROOT,capture_output=True).stdout.decode("utf-8","replace")
    p = P(); p.feed(raw)
    g = lambda rx: (re.search(rx, raw, re.S) or [None,""])[1].strip()
    out[key] = {
        "title": g(r"<title>(.*?)</title>"),
        "desc": g(r'<meta name="description" content="(.*?)"'),
        "canonical": g(r'rel="canonical" href="(.*?)"'),
        "blocks": p.blocks,
    }
json.dump(out, open(ROOT+r"\_build\content.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
for k,v in out.items(): print(k, len(v["blocks"]))
