# -*- coding: utf-8 -*-
from pages1 import *

CTA_T={"utility-trenching":("Need a trench dug?","Tell us where the line starts and ends. We'll give you a straightforward quote."),
"water-sewer-lines":("Want water where you need it?","House to garden, gate or barn. Call Mark for a free estimate."),
"excavation":("Ready to dig the footprint?","Foundations, pads and footers. Let us bid your next project."),
"grading":("Ready to set the grade?","Driveways, lots, lawns and pads. Get a free estimate."),
"drainage":("Tired of standing water?","Let's give it somewhere to go. Free estimates on drainage work."),
"site-preparation":("Ready to break ground?","Tell us about your project and McCutcheon Services will provide a free estimate."),
"land-clearing":("Ready to take the land back?","Clearing, fence lines and bush hogging. Call for a free estimate."),
"pond-excavation":("Thinking about a pond?","New pond or muck clean-out. Call Mark for a straightforward quote."),
"stump-removal":("Stumps still in the way?","Get them dug out, roots and all. Free estimates.")}

def services_hub(pc):
  if True:
    grp=""
    for gi,(g,gn,gd) in enumerate(GROUPS):
        cards="".join(svc_card(pc,s,i) for i,s in enumerate([s for s in SERVICES if s["group"]==g]))
        grp+=f'<div class="sgroup"><h3 class="gh"><span class="gnum">0{gi+1}</span>{gn}<small>{gd}</small></h3><div class="sgrid three">{cards}</div></div>'
    return phero(pc,"Excavation &amp; site work services","Services","Every job we dig","ALL SERVICES","p02",
        "Utility trenching, water and sewer lines, excavation, grading, drainage, site preparation, land clearing and bush hogging, pond excavation, and stump and root removal, for builders, contractors and property owners across Marion and surrounding counties.",
        [("Home","index.html"),("Services",None)])+f'''<section class="sec svc-s"><div class="wrap">{sec_h("Pick your dig","Nine services, one dependable crew")}{grp}</div></section>{decoder(pc)}{cta_band(pc,"Not sure which service you need?","Describe the job and we'll tell you what it takes. Estimates are free.")}'''

def service_page(s):
    def body(pc):
        rv=[r for r in REVIEWS if s["slug"] in r["svc"]]
        inc="".join(f'<li>{ico("check")}<span>{E(x)}</span></li>' for x in s["includes"])
        steps="".join(f'<li class="dstep" style="--i:{i}"><span class="ds-n">0{i+1}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for i,(t,d) in enumerate(s["steps"]))
        fit="".join(f'<li>{ico("flag")}<span>{E(x)}</span></li>' for x in s["fit"])
        ph="".join(f'<figure class="sp-ph" data-r style="--i:{i}">{img(pc,p,sizes="(max-width:800px) 92vw, 33vw")}<figcaption>{E(PH[p][0])}</figcaption></figure>' for i,p in enumerate(s["photos"][1:] if s["photos"][0]==s["photos"][0] else s["photos"]))
        rel="".join(svc_card(pc,SV[x],i) for i,x in enumerate(s["related"]))
        areas="".join(f'<a class="achip" href="{pc.u("areas/"+a["slug"]+".html")}">{ico("pin")}{E(a["name"])}</a>' for a in AREAS)
        revh=f'<section class="sec rev-s"><div class="wrap">{sec_h("Signed off","What clients say about this kind of work")}<div class="tgrid">{"".join(ticket(r,i) for i,r in enumerate(rv[:3]))}</div></div></section>' if rv else ""
        cta=CTA_T[s["slug"]]
        return phero(pc,E(s["h1"]),s["name"],s["name"],s["flag"],s["photos"][0],E(s["lead"]),[("Home","index.html"),("Services","services/index.html"),(s["name"],None)],s["color"])+f'''
<section class="sec sp-intro"><div class="wrap sp-g"><div>{sec_h("What's included",f"{E(s['name'])} from McCutcheon Services")}<p class="pull">{E(s["orig"])}</p><ul class="inc">{inc}</ul></div>
<aside class="sp-side"><div class="ticket mini"><header class="tk-h"><span class="tk-t">QUOTE TICKET</span><span class="tk-j">{E(s["name"])}</span></header><p>Free estimate, direct from Mark. Commercial or residential.</p>{btn_call(pc,"dark")}{btn_est(pc,"ghost-d")}<p class="sp-h">{ico("clock")}Open 24 hours · {ico("pin")}Marion &amp; surrounding counties</p></div></aside></div></section>
<section class="sec dig-s"><div class="wrap">{sec_h("Dig sequence",f"How {E(s['name'].lower())} goes")}<div class="trench" aria-hidden="true"><div class="tr-fill"></div><div class="tr-ex">{ico("bucket")}</div></div><ol class="dsteps">{steps}</ol></div></section>
<section class="sec fit-s"><div class="wrap fit-g"><div>{sec_h("Good fit","Who calls us for this")}<ul class="fit">{fit}</ul></div><div class="sp-phs">{ph}</div></div></section>
{revh}
<section class="sec faq-s"><div class="wrap faq-g"><div>{sec_h("Questions","Common questions")}</div>{faq_html(s["faqs"])}</div></section>
<section class="sec rel-s"><div class="wrap">{sec_h("Where we dig","Serving these Marion County communities","And the counties around Marion.")}<div class="achips">{areas}</div>
{sec_h("Related work","Often paired with "+E(s["name"].lower()),cls="mt")}<div class="sgrid three">{rel}</div></div></section>
{cta_band(pc,cta[0],cta[1])}'''
    ld=[{"@type":"Service","name":s["name"],"serviceType":s["name"],"description":s["meta"],"provider":{"@id":BASE+"#business"},"url":BASE+"services/"+s["slug"]+".html",
         "areaServed":[{"@type":"AdministrativeArea","name":"Marion County, FL"}]+[{"@type":"City","name":a["name"]+", FL"} for a in AREAS],"image":BASE+"img/"+s["photos"][0]+".webp"},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in s["faqs"]]}]
    return body,ld

def areas_hub(pc):
    cards="".join(f'<a class="acard" href="{pc.u("areas/"+a["slug"]+".html")}" data-r style="--i:{i%4}">{img(pc,a["photo"],sizes="(max-width:800px) 92vw, 25vw")}<span class="ac-t">{ico("flag")}{E(a["name"])}{" · home base" if a.get("home") else ""}</span><span class="ac-d">{E(a["intro"].split(". ")[0])}.</span></a>' for i,a in enumerate(AREAS))
    cty="".join(f'<li>{E(c)} County</li>' for c in COUNTIES)
    return phero(pc,"Service areas across Marion County","Service Areas","Dig map","SERVICE AREA","p20",
        "McCutcheon Services is based in Silver Springs and serves Marion and surrounding counties: Ocala, Belleview, Dunnellon, Summerfield, the Lake Weir communities, horse country to the north and everywhere in between.",
        [("Home","index.html"),("Service Areas",None)])+f'''
<section class="sec map-s"><div class="wrap map-g"><div>{sec_h("Dig map","Flagged across the county","Tap a flag to see what we do in that community.")}<p>From our Silver Springs base, most of Marion County is a short haul for the trailer. Each community page covers the ground, the property types and the services that fit.</p></div>{dig_map(pc,"silver-springs")}</div></section>
<section class="sec area-s"><div class="wrap">{sec_h("Communities","Marion County towns we serve")}<div class="agrid">{cards}</div></div></section>
<section class="sec cty-s" id="counties"><div class="wrap cty-g"><div>{sec_h("Beyond the county line","Surrounding counties","We serve Marion and surrounding counties. If your job is just over the line, call and tell us where it is.")}</div><ul class="cty">{cty}</ul></div></section>
{cta_band(pc,"Is your job on the map?","Call Mark with the address and what you need dug. Estimates are free.")}'''

def area_page(a):
    def body(pc):
        gr="".join(f'<div class="gcard" data-r style="--i:{i}"><span class="g-n">LAYER 0{i+1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i,(t,d) in enumerate(a["ground"]))
        fits="".join(svc_card(pc,SV[x],i) for i,x in enumerate(a["fits"]))
        others="".join(f'<a class="achip" href="{pc.u("services/"+s["slug"]+".html")}" style="--lc:{LOC[s["color"]]}">{E(s["name"])}</a>' for s in SERVICES if s["slug"] not in a["fits"])
        near="".join(f'<a class="achip" href="{pc.u("areas/"+n+".html")}">{ico("pin")}{E(AR[n]["name"])}</a>' for n in a["near"])
        idx=[x["slug"] for x in AREAS].index(a["slug"])
        rv=[REVIEWS[idx%len(REVIEWS)],REVIEWS[(idx+2)%len(REVIEWS)]]
        return phero(pc,E(a["h1"]),a["name"],f'Service area · {E(a["name"])}, FL',a["name"].upper()+(" · HOME BASE" if a.get("home") else ""),a["photo"],E(a["intro"]),[("Home","index.html"),("Service Areas","areas/index.html"),(a["name"],None)])+f'''
<section class="sec ground-s"><div class="wrap">{sec_h("Soil report",f"The ground in {E(a['name'])}","What shapes dirt work on properties here.")}<div class="ggrid">{gr}</div></div></section>
<section class="sec svc-s"><div class="wrap">{sec_h("Fits the land",f"Services that suit {E(a['name'])} properties")}<div class="sgrid four">{fits}</div><p class="also">Also available in {E(a["name"])}:</p><div class="achips">{others}</div></div></section>
<section class="sec map-s"><div class="wrap map-g"><div>{sec_h("On the dig map",f"{E(a['name'])} and nearby")}<p>Nearby communities we also serve:</p><div class="achips">{near}</div></div>{dig_map(pc,a["slug"],"sm")}</div></section>
<section class="sec rev-s"><div class="wrap">{sec_h("Signed off","What clients say")}<div class="tgrid two">{ticket(rv[0],0)}{ticket(rv[1],1)}</div></div></section>
<section class="sec faq-s"><div class="wrap faq-g"><div>{sec_h("Questions",f"{E(a['name'])} questions")}</div>{faq_html(a["faqs"])}</div></section>
{cta_band(pc,f"Breaking ground in {E(a['name'])}?","Tell us about your project and McCutcheon Services will provide a free estimate.")}'''
    ld=[{"@type":"Service","name":f"Excavation and site work in {a['name']}, FL","serviceType":"Excavation contractor","provider":{"@id":BASE+"#business"},"areaServed":{"@type":"City","name":a["name"]+", FL"},"url":BASE+"areas/"+a["slug"]+".html",
         "hasOfferCatalog":{"@type":"OfferCatalog","name":"Services in "+a["name"],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":SV[x]["name"]}} for x in a["fits"]]}},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in a["faqs"]]}]
    return body,ld
