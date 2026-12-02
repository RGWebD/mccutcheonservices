# -*- coding: utf-8 -*-
import json, html
from data_base import *
from data_services import SERVICES, GROUPS
from data_areas import AREAS, COUNTIES
E=html.escape
SV={s["slug"]:s for s in SERVICES}
AR={a["slug"]:a for a in AREAS}
LOC={"red":"#E0322B","blue":"#2F6FDE","green":"#2E9E4F","white":"#F4F1EA","pink":"#F27BB0","orange":"#F08234","yellow":"#F2C230","purple":"#8E5BD6","brown":"#9A6A45"}

ICON={
"trench":'<path d="M3 9h6l2 9h2l2-9h6" /><path d="M11 18h2M6 6l1 3M18 6l-1 3"/>',
"water":'<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/>',
"bucket":'<path d="M4 6h9l5 4-3 9H7z"/><path d="M7 19l-1 2M11 19v2M15 19l1 2"/>',
"grade":'<path d="M2 18c5-1 7-6 11-6s6 3 9 3"/><path d="M2 21h20"/><path d="M6 8l3-3 3 3"/>',
"drain":'<path d="M3 7h18M3 12h18"/><path d="M5 17c2 0 2 2 4 2s2-2 4-2 2 2 4 2 2-2 4-2"/>',
"site":'<path d="M3 20h18"/><path d="M5 20V9l7-5 7 5v11"/><path d="M9 20v-6h6v6"/>',
"brush":'<path d="M12 21V11"/><path d="M12 11c-4 0-6-3-6-6 3 0 6 2 6 6zM12 13c4 0 6-3 6-6-3 0-6 2-6 6z"/><path d="M5 21h14"/>',
"pond":'<ellipse cx="12" cy="14" rx="9" ry="5"/><path d="M7 14c1.5-1 3-1 5 0s3.5 1 5 0"/>',
"stump":'<path d="M6 10h12v5H6z"/><ellipse cx="12" cy="10" rx="6" ry="2"/><path d="M6 15l-3 4M18 15l3 4M12 15v5"/>',
"phone":'<path d="M5 4h4l2 5-3 2a12 12 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
"mail":'<rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3 6l9 7 9-7"/>',
"clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
"pin":'<path d="M12 22s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
"check":'<path d="M4 12l5 5L20 6"/>',
"arrow":'<path d="M5 12h14M13 6l6 6-6 6"/>',
"fb":'<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8z"/>',
"flag":'<path d="M5 22V3"/><path d="M5 4h12l-3 4 3 4H5"/>',
"talk":'<path d="M4 5h16v11H9l-5 4z"/>',
"shield":'<path d="M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
"cal":'<rect x="3" y="5" width="18" height="16" rx="1"/><path d="M3 10h18M8 3v4M16 3v4"/>',
"handshake":'<path d="M2 12l5-5 4 2 4-2 7 5"/><path d="M7 13l3 3a2 2 0 0 0 3 0l4-4"/>',
}
def ico(n,cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'

class P:
    """page context: depth for relative links"""
    def __init__(s,path): s.path=path; s.d=path.count("/")
    def u(s,p): return ("../"*s.d)+p
def img(pc,pid,cls="",size="",eager=False,alt=None,sizes=None):
    a,w,h=PH[pid]
    alt=E(alt if alt is not None else a)
    src=pc.u(f"img/{pid}.webp"); small=pc.u(f"img/{pid}-s.webp")
    import os
    has_s=os.path.exists(os.path.join(os.path.dirname(__file__),"..","src","img",f"{pid}-s.webp"))
    srcset=f' srcset="{small} 800w, {src} {w}w" sizes="{sizes or "(max-width:800px) 100vw, 50vw"}"' if has_s else ""
    ld='loading="eager" fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="{src}"{srcset} width="{w}" height="{h}" alt="{alt}" {ld}>'

def sec_h(kicker,title,sub="",cls=""):
    s=f'<p class="sub">{sub}</p>' if sub else ""
    return f'<div class="sech {cls}"><p class="kick"><span class="kdash" aria-hidden="true"></span>{kicker}</p><h2>{title}</h2>{s}</div>'

def btn_call(pc,cls="",label=None):
    return f'<a class="btn call {cls}" href="tel:{TEL}">{ico("phone")}<span>{label or "Call "+PHONE}</span></a>'
def btn_est(pc,cls="",label="Free estimate"):
    return f'<a class="btn est {cls}" href="{pc.u("contact.html")}#planner">{ico("flag")}<span>{label}</span></a>'

def meter(val,unit,label,i=0):
    digs="".join(f'<span class="dg" data-v="{c}"><span class="dcol">0123456789</span></span>' if c.isdigit() else f'<span class="dfx">{c}</span>' for c in val)
    return (f'<div class="meter" data-r style="--i:{i}"><div class="mface"><span class="mlab" aria-hidden="true">HOURS</span>'
            f'<div class="mdig" aria-hidden="true">{digs}</div><span class="munit" aria-hidden="true">{unit}</span>'
            f'<span class="sr">{val} {unit}</span></div><p class="mcap">{label}</p></div>')

def ticket(r,i=0,cls=""):
    return (f'<article class="ticket {cls}" data-r style="--i:{i}"><header class="tk-h"><span class="tk-t">JOB TICKET</span>'
            f'<span class="tk-j">{E(r["job"])}</span></header><blockquote class="rq"><p>“{E(r["text"])}”</p></blockquote>'
            f'<footer class="tk-f"><span class="tk-n">{E(r["name"])}</span><span class="tk-s">{E(r["src"])}</span></footer>'
            f'<span class="stamp" aria-hidden="true">COMPLETE</span></article>')

def cta_band(pc,title,sub,word="BREAK GROUND"):
    return (f'<section class="cta" aria-label="Get a free estimate"><div class="cta-bg" aria-hidden="true"><span class="cta-word">{word}</span>'
            f'<svg class="cta-x" viewBox="0 0 120 120"><path d="M18 20 L102 100 M100 18 L20 104"/></svg></div>'
            f'<div class="wrap cta-in"><p class="kick dark"><span class="kdash" aria-hidden="true"></span>Mark it. Call it. Dig it.</p><h2>{title}</h2><p class="cta-sub">{sub}</p>'
            f'<div class="ctas">{btn_call(pc,"dark")}{btn_est(pc,"ghost-d")}</div></div></section>')

def svc_card(pc,s,i=0,show_short=True):
    return (f'<a class="scard" href="{pc.u("services/"+s["slug"]+".html")}" data-r style="--i:{i};--lc:{LOC[s["color"]]}">'
            f'<span class="paint" aria-hidden="true"></span>{ico(s["icon"],"sic")}<h3>{E(s["name"])}</h3>'
            f'<p>{E(s["short"]) if show_short else ""}</p><span class="more">Dig in <span aria-hidden="true">▸</span></span></a>')

def flag_svg(cls="stake"):
    return (f'<svg class="{cls}" viewBox="0 0 60 300" aria-hidden="true"><defs><linearGradient id="wd" x1="0" x2="1">'
            f'<stop offset="0" stop-color="#c9a172"/><stop offset=".5" stop-color="#e2c194"/><stop offset="1" stop-color="#b08356"/></linearGradient></defs>'
            f'<path d="M22 20h16v240l-8 34-8-34z" fill="url(#wd)"/><path d="M22 20h16v10H22z" fill="#F08234"/><path d="M26 60v180M33 40v200" stroke="#a37b52" stroke-width=".8" opacity=".6"/></svg>')

def phero(pc,title_html,sr_title,kicker,flag,pid,lead,crumbs,color="orange",extra=""):
    cr=" <span aria-hidden='true'>/</span> ".join(f'<a href="{pc.u(h)}">{E(n)}</a>' if h else f'<span aria-current="page">{E(n)}</span>' for n,h in crumbs)
    return (f'<section class="phero" style="--lc:{LOC[color]}"><div class="topo" aria-hidden="true"></div><div class="wrap ph-g">'
            f'<div class="ph-tx"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><p class="kick"><span class="kdash" aria-hidden="true"></span>{kicker}</p>'
            f'<h1>{title_html}</h1><p class="lead">{lead}</p><div class="ctas">{btn_call(pc)}{btn_est(pc,"ghost")}</div>{extra}</div>'
            f'<figure class="ph-fr"><div class="frame">{img(pc,pid,"ph-img",eager=True)}<div class="strata" aria-hidden="true"><i></i><i></i><i></i>'
            f'<b class="pipe" style="--pc:{LOC[color]}"></b></div></div>{flag_svg()}<figcaption class="tape" style="--lc:{LOC[color]}"><span>{E(flag)}</span></figcaption></figure></div></section>')

def faq_html(faqs):
    return '<div class="faq">'+"".join(f'<details><summary><span>{E(q)}</span><span class="pl" aria-hidden="true"></span></summary><p>{E(a)}</p></details>' for q,a in faqs)+'</div>'
