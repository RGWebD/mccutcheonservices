# -*- coding: utf-8 -*-
from comp import *

def biz_ld():
    return {"@type":"HomeAndConstructionBusiness","@id":BASE+"#business","name":NAME,"alternateName":SHORT,
     "description":"Underground utility and excavation contractor in Silver Springs, Florida: utility trenching, water and sewer line trenching, excavation, grading, drainage, site preparation, land clearing and bush hogging, pond excavation and stump removal for homeowners, builders and contractors in Marion and surrounding counties.",
     "url":BASE,"telephone":"+1-352-843-3665","email":EMAIL,"logo":BASE+"img/logo-full.webp","image":[BASE+"img/og.jpg",BASE+"img/p01.webp",BASE+"img/p02.webp"],
     "address":{"@type":"PostalAddress","addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "areaServed":[{"@type":"AdministrativeArea","name":"Marion County, FL"}]+[{"@type":"City","name":a["name"]+", FL"} for a in AREAS]+[{"@type":"AdministrativeArea","name":c+" County, FL"} for c in COUNTIES],
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"}],
     "sameAs":[FB,GMAPS],
     "knowsAbout":[s["name"] for s in SERVICES],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Excavation and site work services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s["name"],"url":BASE+"services/"+s["slug"]+".html"}} for s in SERVICES]}}

def crumbs_ld(crumbs,path):
    items=[];
    for i,(n,h) in enumerate(crumbs):
        items.append({"@type":"ListItem","position":i+1,"name":n,"item":BASE+(h if h else path).replace("index.html","")})
    return {"@type":"BreadcrumbList","itemListElement":items}

NAV=[("Home","index.html"),("Services","services/index.html"),("Areas","areas/index.html"),("Projects","projects.html"),("About","about.html"),("Reviews","reviews.html"),("Contact","contact.html")]

def header(pc):
    def cur(h): return ' aria-current="page"' if pc.path==h else ''
    sv="".join(f'<a href="{pc.u("services/"+s["slug"]+".html")}" style="--lc:{LOC[s["color"]]}"><i aria-hidden="true"></i>{E(s["name"])}</a>' for s in SERVICES)
    ar="".join(f'<a href="{pc.u("areas/"+a["slug"]+".html")}">{E(a["name"])}</a>' for a in AREAS)
    nav=[]
    for n,h in NAV:
        if n=="Services":
            nav.append(f'<div class="dd"><a href="{pc.u(h)}"{cur(h)}>Services</a><button class="dd-btn" aria-expanded="false" aria-label="Show all services"><span aria-hidden="true">▾</span></button><div class="dd-panel sv">{sv}<a class="all" href="{pc.u(h)}">All services ▸</a></div></div>')
        elif n=="Areas":
            nav.append(f'<div class="dd"><a href="{pc.u(h)}"{cur(h)}>Service Areas</a><button class="dd-btn" aria-expanded="false" aria-label="Show all service areas"><span aria-hidden="true">▾</span></button><div class="dd-panel ar">{ar}<a class="all" href="{pc.u(h)}">Surrounding counties ▸</a></div></div>')
        else: nav.append(f'<a href="{pc.u(h)}"{cur(h)}>{n}</a>')
    msv="".join(f'<a href="{pc.u("services/"+s["slug"]+".html")}">{E(s["name"])}</a>' for s in SERVICES)
    mar="".join(f'<a href="{pc.u("areas/"+a["slug"]+".html")}">{E(a["name"])}</a>' for a in AREAS)
    return f'''<a class="skip" href="#main">Skip to main content</a>
<div class="depth" aria-hidden="true"><div class="d-rule">{"".join(f"<span>{i}'</span>" for i in range(7))}</div><div class="d-mark"><b>0.0</b> FT</div></div>
<div class="dbar" aria-hidden="true"></div>
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="{pc.u("index.html")}" aria-label="McCutcheon Services home"><img src="{pc.u("img/logo-head.webp")}" width="436" height="266" alt="McCutcheon Services, LLC. logo"></a>
<nav class="nav" aria-label="Main">{"".join(nav)}</nav>
<a class="ph-pill" href="tel:{TEL}">{PHONE}</a>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button>
</div>
<nav class="mnav" id="mnav" aria-label="Mobile" hidden><a href="{pc.u("index.html")}">Home</a>
<button class="acc" aria-expanded="false">Services <span aria-hidden="true">▾</span></button><div class="accp" hidden><a href="{pc.u("services/index.html")}">All services</a>{msv}</div>
<button class="acc" aria-expanded="false">Service Areas <span aria-hidden="true">▾</span></button><div class="accp" hidden><a href="{pc.u("areas/index.html")}">All areas</a>{mar}</div>
<a href="{pc.u("projects.html")}">Projects</a><a href="{pc.u("about.html")}">About</a><a href="{pc.u("reviews.html")}">Reviews</a><a href="{pc.u("contact.html")}">Contact</a>
<div class="ctas">{btn_call(pc)}{btn_est(pc,"ghost-d")}</div></nav></header>'''

def footer(pc):
    sv="".join(f'<li><a href="{pc.u("services/"+s["slug"]+".html")}">{E(s["name"])}</a></li>' for s in SERVICES)
    ar="".join(f'<li><a href="{pc.u("areas/"+a["slug"]+".html")}">{E(a["name"])}</a></li>' for a in AREAS)
    return f'''<footer class="foot"><div class="wrap">
<div class="f-top"><a class="f-logo" href="{pc.u("index.html")}"><img src="{pc.u("img/logo-full.webp")}" width="900" height="475" alt="McCutcheon Services, LLC. Underground Utility and Excavation, 352-843-3665" loading="lazy"></a>
<div class="f-contact"><p class="f-name">{NAME}</p><p>{TAGLINE}<br>{CITY}, Florida · {AREA_LINE}</p>
<p><a href="tel:{TEL}">{ico("phone")}{PHONE}</a><br><a href="mailto:{EMAIL}">{ico("mail")}{EMAIL}</a><br><span>{ico("clock")}Open 24 hours</span></p>
<p><a class="f-fb" href="{FB}" rel="noopener" target="_blank">{ico("fb")}Facebook</a></p></div></div>
<div class="f-cols"><div><h3>Services</h3><ul>{sv}</ul></div><div><h3>Service areas</h3><ul class="two">{ar}<li><a href="{pc.u("areas/index.html")}#counties">Surrounding counties</a></li></ul></div>
<div><h3>Company</h3><ul>{"".join(f'<li><a href="{pc.u(h)}">{n}</a></li>' for n,h in NAV if n not in ("Services","Areas"))}<li><a href="{pc.u("sitemap.xml")}">Sitemap</a></li></ul></div></div>
<div class="f-bot"><p>© 2026 {NAME} All rights reserved.</p><p class="hint">Know what's below. Call 811 before you dig. <span aria-hidden="true">(Psst: type 811.)</span></p></div>
</div></footer>
<div class="mbar"><a href="tel:{TEL}" class="mb-call">{ico("phone")}Call Mark</a><a href="{pc.u("contact.html")}#planner" class="mb-est">{ico("flag")}Free estimate</a></div>
<div class="demo" role="note"><span>Design preview by RGWebD</span><button aria-label="Dismiss preview note">×</button></div>'''

def page(path,title,desc,body,crumbs=None,ld_extra=None,home=False,ogimg="img/og.jpg"):
    pc=P(path)
    canon=BASE+path.replace("index.html","")
    graph=[biz_ld(),{"@type":"WebSite","@id":BASE+"#site","url":BASE,"name":NAME}]
    if crumbs: graph.append(crumbs_ld(crumbs,path))
    if ld_extra: graph+=ld_extra
    ld=json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False).replace("</","<\\/")
    intro=""
    if home:
        intro=f'''<div class="boot" hidden aria-hidden="true"><div class="boot-in"><svg class="boot-mark" viewBox="0 0 400 200"><path class="bm1" pathLength="1" d="M40 160 L80 40 L320 40 L360 160 Z"/><path class="bm2" pathLength="1" d="M60 175 L340 175"/><path class="bm3" pathLength="1" d="M180 100 l40 0 M200 80 l0 40"/></svg>
<img class="boot-logo" src="{pc.u("img/logo-head.webp")}" width="436" height="266" alt=""><p class="boot-t">MARKING THE DIG SITE…</p><p class="boot-s">Click or press any key to skip</p></div></div>'''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(NAME)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}{ogimg}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}{ogimg}">
<meta name="theme-color" content="#F08234"><link rel="icon" href="{pc.u("favicon.ico")}" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="{pc.u("img/fav-32.png")}"><link rel="apple-touch-icon" href="{pc.u("img/fav-180.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pc.u("styles.css")}"><script type="application/ld+json">{ld}</script></head>
<body class="{"home" if home else "inner"}">{intro}{header(pc)}<main id="main">{body(pc)}</main>{footer(pc)}<script src="{pc.u("script.js")}" defer></script></body></html>'''
