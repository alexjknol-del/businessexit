# -*- coding: utf-8 -*-
"""Generator core for businessexit.eu. Dark editorial layout with a timeline rail."""

import os, html

BASE = "https://businessexit.eu"
NAME = "Business Exit"
MAIL = "info@businessexit.eu"
PLATFORM = "https://www.businessforsale.eu"

NAV = [
    ("/journey/", "The journey"),
    ("/questions/", "Questions"),
    ("/situations/", "Situations"),
    ("/after/", "Afterwards"),
]

PAGES = []


def esc(t):
    return html.escape(t, quote=False)


CSS = r"""
:root{
  --bg:#12141a; --bg2:#171a21; --line:#2a2f39; --text:#ece9e3; --dim:#9aa1ab;
  --amber:#e0a44a; --amber2:#c98a2c; --sage:#8fb59b;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);
 font-family:ui-sans-serif,system-ui,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
 font-size:17px;line-height:1.7;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-weight:600;line-height:1.15;margin:0}
h1{font-size:clamp(2rem,1.4rem + 2.7vw,3.2rem);letter-spacing:-.015em}
h2{font-size:clamp(1.3rem,1.1rem + .9vw,1.7rem);margin:2.2rem 0 .6rem}
h3{font-size:1.08rem;margin:1.6rem 0 .35rem}
p{margin:0 0 1.05em}
a{color:var(--amber)}
a:hover{color:#f2c179}
.wrap{max-width:960px;margin:0 auto;padding:0 24px}
.narrow{max-width:720px}

.bar{border-bottom:1px solid var(--line);background:rgba(18,20,26,.92);position:sticky;top:0;z-index:9;backdrop-filter:blur(6px)}
.bar .wrap{display:flex;align-items:center;gap:22px;min-height:66px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--text);font-family:"Iowan Old Style",Georgia,serif;font-size:1.2rem;letter-spacing:.01em}
.logo i{width:10px;height:10px;border-radius:50%;background:var(--amber);display:inline-block}
.bar nav{margin-left:auto;display:flex;gap:20px;flex-wrap:wrap;font-size:.94rem}
.bar nav a{color:var(--dim);text-decoration:none;padding-bottom:3px;border-bottom:1px solid transparent}
.bar nav a:hover{color:var(--text)}
.bar nav a[aria-current]{color:var(--amber);border-color:var(--amber)}

main{padding:44px 0 20px}
.eyebrow{font-size:.76rem;letter-spacing:.16em;text-transform:uppercase;color:var(--amber);margin:0 0 12px}
.stand{font-size:1.22rem;line-height:1.6;color:#d7d3cb;margin:1.1em 0 1.6em;max-width:62ch}
.byline{font-size:.85rem;color:var(--dim);border-top:1px solid var(--line);padding-top:12px;margin-top:6px}

/* timeline rail */
.stage{display:grid;grid-template-columns:78px minmax(0,1fr);gap:0;align-items:start}
@media(max-width:700px){.stage{grid-template-columns:1fr}}
.stage .mark{position:relative;padding-top:8px}
@media(max-width:700px){.stage .mark{display:none}}
.stage .mark span{display:block;font-family:"Iowan Old Style",Georgia,serif;font-size:1.5rem;color:var(--amber)}
.stage .mark:after{content:"";position:absolute;left:11px;top:52px;bottom:-20px;width:1px;background:var(--line)}

.rows{list-style:none;margin:26px 0;padding:0}
.rows li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:20px;padding:20px 0;border-top:1px solid var(--line)}
.rows li:last-child{border-bottom:1px solid var(--line)}
.rows .no{font-family:"Iowan Old Style",Georgia,serif;font-size:1.35rem;color:var(--amber)}
.rows a{text-decoration:none;font-size:1.12rem;color:var(--text);font-family:"Iowan Old Style",Georgia,serif}
.rows a:hover{color:var(--amber)}
.rows p{margin:.25em 0 0;color:var(--dim);font-size:.96rem}

.block{border:1px solid var(--line);background:var(--bg2);border-radius:4px;padding:20px 24px;margin:24px 0}
.block h3{margin-top:0}
.pull{border-left:2px solid var(--amber);padding-left:20px;margin:26px 0;font-family:"Iowan Old Style",Georgia,serif;font-size:1.3rem;line-height:1.45;color:#f0ece4}
.aside{border:1px dashed var(--line);border-radius:4px;padding:16px 20px;margin:22px 0;color:var(--dim);font-size:.95rem}
.aside b{display:block;color:var(--sage);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;margin-bottom:4px}

ul,ol{margin:0 0 1.05em;padding-left:1.15em}
li{margin:0 0 .45em}
.tick{list-style:none;padding-left:0}
.tick li{padding-left:26px;position:relative}
.tick li:before{content:"";position:absolute;left:4px;top:.62em;width:8px;height:8px;border:1px solid var(--amber);transform:rotate(45deg)}

figure.art{margin:28px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:22px 0}
figure.art svg{display:block;width:100%;max-width:600px;height:auto;margin:0 auto}
figure.art figcaption{color:var(--dim);font-size:.86rem;margin-top:14px;text-align:center}

table{border-collapse:collapse;width:100%;margin:18px 0;font-size:.95rem}
th,td{border-bottom:1px solid var(--line);padding:10px;text-align:left;vertical-align:top}
th{color:var(--sage);font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;font-weight:600}
.tablewrap{overflow-x:auto}

.next{display:flex;justify-content:space-between;gap:20px;border-top:1px solid var(--line);margin-top:38px;padding-top:18px;font-size:.95rem;flex-wrap:wrap}

.foot{border-top:1px solid var(--line);margin-top:60px;padding:34px 0 46px;color:var(--dim);font-size:.92rem}
.foot .cols{display:grid;grid-template-columns:2fr 1fr 1fr;gap:26px}
@media(max-width:760px){.foot .cols{grid-template-columns:1fr}}
.foot h4{color:var(--text);font-family:"Iowan Old Style",Georgia,serif;margin:0 0 .5rem;font-size:1rem}
.foot ul{list-style:none;margin:0;padding:0}
.foot li{margin:0 0 6px}
.foot a{color:var(--dim);text-decoration:none}
.foot a:hover{color:var(--amber)}
.foot .end{margin-top:26px;padding-top:16px;border-top:1px solid var(--line);font-size:.83rem}
"""


def page(path, title, meta, body, prio="0.6", stage=None):
    nav = "".join('<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if path.startswith(u) else "", esc(n))
                  for u, n in NAV)
    inner = body
    if stage is not None:
        inner = '<div class="stage"><div class="mark"><span>%02d</span></div><div>%s</div></div>' % (stage, body)
    doc = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(meta)s">
<link rel="canonical" href="%(canon)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(meta)s">
<meta property="og:type" content="article">
<meta property="og:url" content="%(canon)s">
<meta property="og:site_name" content="%(name)s">
<meta name="theme-color" content="#12141a">
<meta name="color-scheme" content="dark">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="bar"><div class="wrap">
<a class="logo" href="/"><i></i>Business Exit</a>
<nav>%(nav)s</nav>
</div></header>
<main class="wrap">
%(body)s
</main>
<footer class="foot"><div class="wrap">
<div class="cols">
<div><h4>Business Exit</h4>
<p>Written from the seller's side: what selling a company actually involves, from the first doubt to the last handover call.</p></div>
<div><h4>Read</h4><ul>
<li><a href="/journey/">The journey, nine stages</a></li>
<li><a href="/questions/">Questions owners ask</a></li>
<li><a href="/situations/">Situations</a></li>
<li><a href="/after/">Afterwards</a></li>
</ul></div>
<div><h4>This site</h4><ul>
<li><a href="/about/">About</a></li>
<li><a href="/partners/">Partners</a></li>
<li><a href="/contact/">Contact</a></li>
<li><a href="/privacy/">Privacy</a></li>
<li><a href="/cookies/">Cookies</a></li>
</ul></div>
</div>
<div class="end">2026 &middot; businessexit.eu</div>
</div></footer>
</body>
</html>
""" % dict(title=esc(title), meta=esc(meta), canon=BASE + path, name=NAME, nav=nav, body=inner)
    PAGES.append((path, title, meta, doc, prio))
    return doc


def write(dist):
    for path, t, m, doc, prio in PAGES:
        d = os.path.join(dist, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(doc)
    urls = "".join('<url><loc>%s%s</loc><priority>%s</priority></url>\n' % (BASE, p, pr)
                   for p, t, m, d, pr in PAGES if p != "/404/")
    open(os.path.join(dist, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)
    open(os.path.join(dist, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    open(os.path.join(dist, "style.css"), "w", encoding="utf-8").write(CSS)
