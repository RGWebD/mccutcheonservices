# -*- coding: utf-8 -*-
from layout import *

APWA=[("red","Electric","Electric power lines, cables, conduit and lighting cables","utility-trenching"),
("orange","Communications","Telephone, cable TV, fiber, alarm and signal lines","utility-trenching"),
("yellow","Gas & oil","Natural gas, oil, steam and petroleum lines","utility-trenching"),
("blue","Potable water","Drinking water lines","water-sewer-lines"),
("green","Sewer & drain","Sewer and storm drain lines","drainage"),
("purple","Reclaimed water","Reclaimed water, irrigation and slurry lines","water-sewer-lines"),
("pink","Survey","Temporary survey markings","grading"),
("white","Proposed dig","The outline of the proposed excavation","excavation")]

def decoder(pc):
    tabs="".join(f'<button role="tab" id="lt-{c}" aria-controls="lp-{c}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" style="--lc:{LOC[c]}"><i aria-hidden="true"></i><span>{n}</span></button>' for i,(c,n,_,_) in enumerate(APWA))
    pans="".join(f'<div role="tabpanel" id="lp-{c}" aria-labelledby="lt-{c}" class="lpan" style="--lc:{LOC[c]}" {"" if i==0 else "hidden"}><p class="lp-c">{c.upper()} PAINT &amp; FLAGS</p><h3>{n}</h3><p>{d}.</p><p class="lp-s">Digging near it? <a href="{pc.u("services/"+s+".html")}">{E(SV[s]["name"])} ▸</a></p></div>' for i,(c,n,d,s) in enumerate(APWA))
    return f'''<section class="sec decoder" id="decoder"><div class="wrap dec-g">
<div>{sec_h("Read the marks","What do the paint colors in my yard mean?","Before any dig in Florida, a Sunshine 811 ticket gets buried lines marked with colored paint and flags. Here's the standard color code, so you know what's under that stripe.")}
<div class="lt" role="tablist" aria-label="Utility marking colors">{tabs}</div></div>
<div class="lp-wrap"><div class="spray" aria-hidden="true"></div>{pans}<p class="lp-n">Florida law requires a locate ticket at least two full business days before digging. Call 811 or visit sunshine811.com.</p></div>
</div></section>'''

MAP_OUT="M120 80 L470 62 L640 58 L760 70 L880 150 L930 330 L915 520 L880 700 L560 715 L300 720 L130 700 L90 560 L70 380 L95 220 Z"
def dig_map(pc,hl=None,cls=""):
    pins=[]
    for a in AREAS:
        on=" on" if a["slug"]==hl else ""
        home=" home" if a.get("home") else ""
        lab_dx=14 if a["x"]<800 else -14
        anchor="start" if a["x"]<800 else "end"
        pins.append(f'<a class="mpin{on}{home}" href="{pc.u("areas/"+a["slug"]+".html")}" aria-label="{E(a["name"])}"><g transform="translate({a["x"]} {a["y"]})"><circle class="pd" r="7"/><path class="pf" d="M0 0V-34h20l-6 7 6 7H0"/><text x="{lab_dx}" y="18" text-anchor="{anchor}">{E(a["name"])}</text></g></a>')
    return f'''<figure class="dmap {cls}"><svg viewBox="0 0 1000 780" role="group" aria-label="Stylized map of Marion County service area with town flags">
<defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V10" stroke="rgba(240,130,52,.16)" stroke-width="3"/></pattern></defs>
<path class="m-out" d="{MAP_OUT}"/><path d="{MAP_OUT}" fill="url(#hatch)"/>
<g class="rings">{"".join(f'<circle cx="560" cy="330" r="{r}"/>' for r in (110,230,350,470))}</g>
<path class="m-riv" d="M60 560 C140 540 170 520 210 530 C250 545 270 600 330 640"/><path class="m-riv" d="M560 330 C610 320 650 315 690 300 C720 260 700 200 740 150 C760 120 790 100 820 70"/>
<ellipse class="m-lake" cx="655" cy="650" rx="46" ry="24"/><ellipse class="m-lake" cx="470" cy="70" rx="40" ry="18"/>
<text class="m-lbl lk" x="655" y="655" text-anchor="middle">Lake Weir</text><text class="m-lbl" x="820" y="260" text-anchor="middle">Ocala National Forest</text>
{"".join(pins)}</svg><figcaption>Stylized map, approximate positions, not to scale. Serving Marion and surrounding counties.</figcaption></figure>'''

def prop(pc):
    slides=[("p01","FLAG 01 · SITE WORK"),("p03","FLAG 02 · UTILITY TRENCH"),("p02","FLAG 03 · EXCAVATION"),("p15","FLAG 04 · LAND CLEARING"),("p08","FLAG 05 · DRAINAGE"),("p06","FLAG 06 · ON THE TRAILER")]
    imgs="".join(f'<div class="slide{" on" if i==0 else ""}" data-l="{E(l)}">{img(pc,p,"",eager=(i==0),sizes="(max-width:900px) 92vw, 600px")}</div>' for i,(p,l) in enumerate(slides))
    dots="".join(f'<button class="pdot{" on" if i==0 else ""}" aria-label="Show photo {i+1}"></button>' for i in range(len(slides)))
    return f'''<div class="prop" role="region" aria-roledescription="carousel" aria-label="Job site photos">
<div class="frame big"><div class="slides">{imgs}</div><div class="wipe" aria-hidden="true"></div>
<div class="strata" aria-hidden="true"><i></i><i></i><i></i><b class="pipe" style="--pc:#2F6FDE;left:18%"></b><b class="pipe" style="--pc:#E0322B;left:46%"></b><b class="pipe" style="--pc:#F08234;left:72%"></b></div></div>
{flag_svg("stake big")}<p class="tape big"><span aria-live="polite" class="tlab">FLAG 01 · SITE WORK</span></p>
<div class="pctl"><button class="pbtn prev" aria-label="Previous photo">◂</button><div class="pdots">{dots}</div><button class="pbtn next" aria-label="Next photo">▸</button></div>
<div class="hm-badge"><span class="hm-n">10</span><span class="hm-t">YEARS INDUSTRY EXPERIENCE</span></div></div>'''

def home_body(pc):
    s_cards="".join(svc_card(pc,s,i) for i,s in enumerate(SERVICES))
    tickets="".join(ticket(r,i) for i,r in enumerate(REVIEWS[:3]))
    steps=[("01","Call Mark",f"Tell us about the job. You'll talk directly with Mark from estimate through completion."),("02","Mark & locate","We walk the site, and existing lines get marked through Sunshine 811 before any digging."),("03","Dig","The right compact equipment, working safely and efficiently, dug to depth and to plan."),("04","Backfill & grade","Trenches backfilled to spec, ground graded back, and the site left clean.")]
    st="".join(f'<li class="dstep" style="--i:{i}"><span class="ds-n">{n}</span><h3>{t}</h3><p>{d}</p></li>' for i,(n,t,d) in enumerate(steps))
    marq_items=["Water","Sewer","Electrical","Drainage Systems","Utility Trenching","Excavation","Grading","Site Preparation","Bush Hogging","Pond Excavation","Stump & Root Removal"]
    mq="".join(f'<span>{x}</span><i aria-hidden="true">●</i>' for x in marq_items)
    gal=[("p13","Conduit set in a fresh trench"),("p17","Cleared path by the shed"),("p05","Graded pad"),("p14","Utility trench across a yard"),("p20","Loaded and rolling")]
    g="".join(f'<figure class="fl-i fl{i}" data-r style="--i:{i}">{img(pc,p,sizes="(max-width:800px) 50vw, 25vw")}<figcaption>{c}</figcaption></figure>' for i,(p,c) in enumerate(gal))
    return f'''
<section class="hero"><div class="hero-bg" aria-hidden="true">{img(pc,"p07","",eager=False,alt="")}</div><div class="topo" aria-hidden="true"></div>
<div class="wrap hero-g"><div class="hero-tx">
<p class="kick"><span class="kdash" aria-hidden="true"></span>Underground utility &amp; excavation · Silver Springs, FL</p>
<h1><span class="sr">McCutcheon Services: excavation, utility trenching, grading and site work in Ocala, Silver Springs and Marion County, FL. </span><span aria-hidden="true" class="h1a">Quality work.</span> <span aria-hidden="true" class="h1b">Dependable <span class="sprayu">service.<svg viewBox="0 0 300 30" preserveAspectRatio="none"><path pathLength="1" d="M4 20 C60 8 140 26 296 12"/></svg></span></span></h1>
<p class="lead">Trenching, excavation, grading, drainage, land clearing and full site work for builders, contractors and property owners across Marion and surrounding counties. Tell us about your project and we'll provide a free estimate.</p>
<div class="ctas">{btn_call(pc)}{btn_est(pc,"ghost")}</div>
<ul class="chips"><li class="chip live"><i aria-hidden="true"></i>Open 24 hours</li><li class="chip">{ico("fb")}4 Facebook recommendations</li><li class="chip">{ico("check")}Free estimates</li></ul>
</div>{prop(pc)}</div><div class="soil-edge" aria-hidden="true"></div></section>
<div class="tape-band" aria-label="What we dig"><div class="tape-track">{mq}{mq}</div></div>

<section class="sec about-s"><div class="wrap ab-g"><figure class="ab-ph" data-r>{img(pc,"p09",sizes="(max-width:800px) 92vw, 40vw")}<span class="ab-tag">{ico("pin")}Marion County, FL</span></figure>
<div class="ab-tx">{sec_h("Our mission","About McCutcheon Services")}<p class="big">{MISSION}</p>
<ul class="ticks"><li>{ico("check")}Over 10 years of experience</li><li>{ico("check")}Direct communication from estimate through completion</li><li>{ico("check")}Commercial and residential projects</li><li>{ico("check")}Serving Marion and surrounding counties</li></ul>
<a class="tlink" href="{pc.u("about.html")}">Meet Mark <span aria-hidden="true">▸</span></a></div></div></section>

<section class="sec svc-s" id="services"><div class="wrap">{sec_h("Pick your dig","Our excavation services","From one trench to a whole site, every job gets the same dedication to quality.")}
<div class="sgrid">{s_cards}<div class="scard ready" data-r style="--i:9"><h3>Ready to break ground?</h3><p>Tell us about your project and McCutcheon Services will provide a free estimate.</p>{btn_est(pc,"dark sm","Start my estimate")}</div></div></div></section>

<section class="sec meters-s"><div class="wrap">{sec_h("Hour meter","The numbers behind the work","",cls="dark")}
<div class="mgrid">{meter("10","YRS","Years of industry experience",0)}{meter("200","FT","One customer's utility trench, dug before the rain hit",1)}{meter("24","HRS","Open 24 hours on Google",2)}{meter("4","RECS","Facebook recommendations",3)}</div></div></section>

<section class="sec dig-s"><div class="wrap">{sec_h("Dig sequence","How a job goes, start to finish")}
<div class="trench" aria-hidden="true"><div class="tr-fill"></div><div class="tr-ex">{ico("bucket")}</div></div><ol class="dsteps">{st}</ol></div></section>

<section class="sec field-s"><div class="wrap">{sec_h("Field log","Recent work around Marion County","Real jobs, real dirt. Every photo here is from our own job sites.",cls="dark")}
<div class="fl-g">{g}<div class="ba fl5" data-r><div class="ba-fr"><div class="ba-b">{img(pc,"p23",sizes="(max-width:800px) 92vw, 30vw")}</div><div class="ba-a">{img(pc,"p24",sizes="(max-width:800px) 92vw, 30vw")}</div></div>
<div class="ba-t" role="group" aria-label="Before and after"><button aria-pressed="true" data-ba="b">Before</button><button aria-pressed="false" data-ba="a">After</button></div><p class="ba-c">Overgrowth cleared back to clean ground</p></div></div>
<p class="center"><a class="btn dark" href="{pc.u("projects.html")}">{ico("arrow")}<span>See the full field log</span></a></p></div></section>

<section class="sec rev-s"><div class="wrap">{sec_h("Job tickets, signed off","What our clients say","Our clients' satisfaction is our priority. We are proud to earn trust through reliable service, quality workmanship, and results that stand the test of time.")}
<div class="tgrid">{tickets}</div><p class="center"><a class="tlink" href="{pc.u("reviews.html")}">Read every review <span aria-hidden="true">▸</span></a></p></div></section>

<section class="sec map-s"><div class="wrap map-g"><div>{sec_h("Dig map","Serving Marion and surrounding counties","Based in Silver Springs, we work across Marion County and into the counties that border it.")}
<ul class="town-list">{"".join(f'<li><a href="{pc.u("areas/"+a["slug"]+".html")}">{ico("flag")}{E(a["name"])}</a></li>' for a in AREAS)}</ul>
<a class="tlink" href="{pc.u("areas/index.html")}">All service areas <span aria-hidden="true">▸</span></a></div>{dig_map(pc,"silver-springs")}</div></section>
{cta_band(pc,"Ready to break ground?","Tell us about your project and McCutcheon Services will provide a free estimate.")}'''
