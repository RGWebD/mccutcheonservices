# -*- coding: utf-8 -*-
import os, shutil, re, sys
sys.path.insert(0,os.path.dirname(__file__))
from pages3 import *
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
OUT=os.path.join(ROOT,"site")
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT); shutil.copytree(os.path.join(ROOT,"src","img"),os.path.join(OUT,"img"))
for f in ["styles.css","script.js","favicon.ico"]: shutil.copy(os.path.join(ROOT,"src",f),OUT)
PAGES=[]
def w(path,html):
    p=os.path.join(OUT,path); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,"w").write(html); PAGES.append(path)

w("index.html",page("index.html","Excavation & Utility Trenching in Ocala, FL | McCutcheon Services",
  "McCutcheon Services, LLC.: underground utility trenching, excavation, grading, drainage, land clearing and site work in Ocala, Silver Springs and Marion County, FL. Free estimates: (352) 843-3665.",home_body,home=True))
w("services/index.html",page("services/index.html","Excavation & Site Work Services | McCutcheon Services, Marion County FL",
  "Utility trenching, water and sewer lines, excavation, grading, drainage, site prep, land clearing, bush hogging, pond excavation and stump removal across Marion County, FL.",services_hub,crumbs=[("Home","index.html"),("Services",None)]))
for s in SERVICES:
    b,ld=service_page(s)
    w(f"services/{s['slug']}.html",page(f"services/{s['slug']}.html",s["title"]+" | McCutcheon Services",s["meta"],b,crumbs=[("Home","index.html"),("Services","services/index.html"),(s["name"],None)],ld_extra=ld,ogimg="img/"+s["photos"][0]+".webp"))
w("areas/index.html",page("areas/index.html","Service Areas: Ocala, Silver Springs & Marion County | McCutcheon Services",
  "McCutcheon Services serves Marion and surrounding counties from Silver Springs: Ocala, Belleview, Dunnellon, Summerfield, Ocklawaha, Fort McCoy, Citra, Reddick and more.",areas_hub,crumbs=[("Home","index.html"),("Service Areas",None)]))
for a in AREAS:
    b,ld=area_page(a)
    w(f"areas/{a['slug']}.html",page(f"areas/{a['slug']}.html",a["title"]+" | McCutcheon Services",a["meta"],b,crumbs=[("Home","index.html"),("Service Areas","areas/index.html"),(a["name"],None)],ld_extra=ld,ogimg="img/"+a["photo"]+".webp"))
w("projects.html",page("projects.html","Projects: Excavation, Trenching & Clearing Photos | McCutcheon Services",
  "Photos of completed excavation, utility trenching, grading, drainage and land clearing work by McCutcheon Services in Marion County, FL.",projects,crumbs=[("Home","index.html"),("Projects",None)]))
w("about.html",page("about.html","About Mark McCutcheon & McCutcheon Services | Silver Springs, FL",
  "McCutcheon Services, LLC. is Mark McCutcheon's underground utility and excavation company in Silver Springs, FL, with over 10 years of experience serving Marion County.",about,crumbs=[("Home","index.html"),("About",None)]))
rld=[{"@type":"Review","itemReviewed":{"@id":BASE+"#business"},"author":{"@type":"Person" if r["id"]!="mafarm" else "Organization","name":r["name"]},"reviewBody":r["text"],"publisher":{"@type":"Organization","name":"Facebook" if r["src"].startswith("Facebook") else NAME}} for r in REVIEWS]
w("reviews.html",page("reviews.html","Client Reviews | McCutcheon Services Excavation, Marion County FL",
  "Read what clients say about McCutcheon Services: utility trenching, water lines, land clearing and excavation in Marion County, FL.",reviews,crumbs=[("Home","index.html"),("Reviews",None)],ld_extra=rld))
w("contact.html",page("contact.html","Contact McCutcheon Services | Free Excavation Estimates, (352) 843-3665",
  "Call (352) 843-3665 or email McCutcheonServicesLLC@gmail.com for a free estimate on trenching, excavation, grading, drainage or site work in Marion County, FL.",contact,crumbs=[("Home","index.html"),("Contact",None)]))
nf=page("404.html","Page not found | McCutcheon Services","That page isn't marked here. Head back to McCutcheon Services.",notfound)
nf=re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|data:)([^"]+)"',lambda m:f'{m.group(1)}="/{REPO}/{m.group(2)}"',nf)
nf=nf.replace('<meta name="viewport"','<meta name="robots" content="noindex"><meta name="viewport"')
open(os.path.join(OUT,"404.html"),"w").write(nf)
# sitemap/robots/llms
urls=[BASE+p.replace("index.html","") for p in PAGES]
open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>2026-12-02</lastmod></url>\n" for u in urls)+"</urlset>\n")
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
L=[f"# {NAME}",f"> Underground utility and excavation contractor based in Silver Springs, Florida, serving Marion and surrounding counties. Owner: {OWNER}.","",
"## Contact",f"- Phone: {PHONE}",f"- Email: {EMAIL}","- Hours: Open 24 hours",f"- Facebook: {FB}","- Free estimates; commercial and residential","- Over 10 years of experience; direct communication from estimate through completion","",
"## Services"]+[f"- [{s['name']}]({BASE}services/{s['slug']}.html): {s['short']}" for s in SERVICES]+["","## Service areas (Marion County, FL)"]+[f"- [{a['name']}]({BASE}areas/{a['slug']}.html)" for a in AREAS]+[f"- Surrounding counties: "+", ".join(COUNTIES),"",
"## Pages"]+[f"- [{n}]({BASE}{h.replace('index.html','')})" for n,h in NAV]+["","## Reviews (verbatim)"]+[f"- {r['name']} ({r['src']}): \"{r['text']}\"" for r in REVIEWS]
open(os.path.join(OUT,"llms.txt"),"w").write("\n".join(L)+"\n")
open(os.path.join(OUT,".nojekyll"),"w").write("")
print("pages",len(PAGES)+1)
for p in PAGES: print(p)
