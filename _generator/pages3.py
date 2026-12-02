# -*- coding: utf-8 -*-
from pages2 import *

GAL=[("p03","trench"),("p13","trench"),("p14","trench"),("p12","trench"),("p09","trench"),("p08","drain"),
("p05","grade"),("p04","grade"),("p07","grade"),("p01","grade"),("p15","clear"),("p17","clear"),("p16","clear"),("p18","clear"),("p10","clear"),("p11","clear"),
("p02","equip"),("p20","equip"),("p21","equip"),("p22","equip")]
FIL=[("all","All"),("trench","Trenching"),("drain","Drainage"),("grade","Grading & site"),("clear","Clearing"),("equip","Equipment")]

def projects(pc):
    chips="".join(f'<button class="fchip" aria-pressed="{"true" if k=="all" else "false"}" data-f="{k}">{n}</button>' for k,n in FIL)
    items="".join(f'<figure class="gi" data-c="{c}"><button class="gi-b" aria-label="Open photo: {E(PH[p][0])}">{img(pc,p,sizes="(max-width:800px) 50vw, 25vw")}</button><figcaption>{E(PH[p][0])}</figcaption></figure>' for p,c in GAL)
    return phero(pc,"Projects: our field log","Projects","Field log","PROJECTS","p06",
        "Completed excavation, trenching, grading, drainage, and site work for builders, contractors, and property owners.",[("Home","index.html"),("Projects",None)])+f'''
<section class="sec gal-s"><div class="wrap">{sec_h("Field log","Every photo from our own job sites")}<div class="fchips" role="group" aria-label="Filter photos">{chips}</div><div class="gal">{items}</div></div></section>
<section class="sec ba-s"><div class="wrap ba-g"><div>{sec_h("Before & after","Overgrowth cleared back to clean ground","A property edge crowded with shrubs and brush, cleared down to bare soil along the house. Tap to compare.")}</div>
<div class="ba"><div class="ba-fr"><div class="ba-b">{img(pc,"p23",sizes="(max-width:800px) 92vw, 40vw")}</div><div class="ba-a">{img(pc,"p24",sizes="(max-width:800px) 92vw, 40vw")}</div></div><div class="ba-t" role="group" aria-label="Before and after"><button aria-pressed="true" data-ba="b">Before</button><button aria-pressed="false" data-ba="a">After</button></div></div></div></section>
<div class="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden><button class="tlb-x" aria-label="Close">×</button><button class="tlb-p" aria-label="Previous photo">◂</button><figure><img alt=""><figcaption></figcaption></figure><button class="tlb-n" aria-label="Next photo">▸</button></div>
{cta_band(pc,"Want your job in the log?","Tell us about your project and McCutcheon Services will provide a free estimate.")}'''

def about(pc):
    vals=[("talk","Direct communication","From estimate through completion, you deal with Mark."),("shield","Integrity","Dependable, high-quality work built on integrity, professionalism and hard work."),("handshake","Strong relationships","With the contractors and property owners we work for."),("cal","Shows up when scheduled","Our clients say it more than anything else.")]
    v="".join(f'<div class="vcard" data-r style="--i:{i}">{ico(ic,"sic")}<h3>{t}</h3><p>{d}</p></div>' for i,(ic,t,d) in enumerate(vals))
    return phero(pc,"About McCutcheon Services","About","Our mission","ABOUT US","p02",MISSION,[("Home","index.html"),("About",None)])+f'''
<section class="sec about-s"><div class="wrap ab-g"><figure class="ab-ph" data-r>{img(pc,"p21",sizes="(max-width:800px) 92vw, 40vw")}<span class="ab-tag">{ico("pin")}Silver Springs, FL</span></figure>
<div class="ab-tx">{sec_h("Meet Mark","A Silver Springs underground utility &amp; excavation company")}
<p class="big">McCutcheon Services, LLC. is Mark McCutcheon's underground utility and excavation company, based in Silver Springs and serving Marion and surrounding counties. With over 10 years of experience, Mark handles utility trenching, excavation, grading, drainage and site work for builders, contractors and property owners.</p>
<p>When you call, you get Mark. That means direct communication from the estimate through completion, a straightforward quote, and someone who shows up when he says he will. Quality work, exceeding customer satisfaction: that's the standard.</p>
<div class="ctas">{btn_call(pc,"",f"Call Mark: {PHONE}")}</div></div></div></section>
<section class="sec meters-s"><div class="wrap">{sec_h("Hour meter","By the numbers","",cls="dark")}<div class="mgrid">{meter("10","YRS","Years of industry experience",0)}{meter("9","SVCS","Services, from trenching to bush hogging",1)}{meter("24","HRS","Open 24 hours on Google",2)}{meter("4","RECS","Facebook recommendations",3)}</div></div></section>
<section class="sec val-s"><div class="wrap">{sec_h("What's in the bucket","How we work")}<div class="vgrid">{v}</div></div></section>
{cta_band(pc,"Let us bid your next project.","Call Mark for a straightforward quote, or send the details and we'll get back to you.")}'''

def reviews(pc):
    t="".join(ticket(r,i%3) for i,r in enumerate(REVIEWS))
    return phero(pc,"Client reviews","Client Reviews","Signed off","CLIENT REVIEWS","p14",
        "Our clients' satisfaction is our priority. Hear how McCutcheon Services delivers dependable excavation, trenching, grading, drainage, and site work for builders, contractors, and property owners.",[("Home","index.html"),("Reviews",None)])+f'''
<section class="sec rev-s"><div class="wrap">{sec_h("Job tickets","Read what our clients have to say about working with our team")}<div class="tgrid">{t}</div>
<p class="center"><a class="btn dark" href="{FB}" target="_blank" rel="noopener">{ico("fb")}<span>Recommend us on Facebook</span></a></p></div></section>
{cta_band(pc,"Be our next signed-off ticket.","Tell us about your project and McCutcheon Services will provide a free estimate.")}'''

def planner(pc):
    so="".join(f'<option value="{E(s["name"])}">{E(s["name"])}</option>' for s in SERVICES)
    ao="".join(f'<option>{E(a["name"])}</option>' for a in AREAS)+"<option>Another town in Marion County</option><option>A surrounding county</option>"
    return f'''<form class="planner" id="planner" novalidate>
<div class="pl-h"><p class="kick dark"><span class="kdash" aria-hidden="true"></span>Locate your project</p><h2>Get a Quote</h2><p class="pl-sub">SERVING MARION AND SURROUNDING COUNTIES</p></div>
<fieldset class="pl-type"><legend>Choose one of the following</legend><label><input type="radio" name="type" value="Residential" checked><span>Residential</span></label><label><input type="radio" name="type" value="Commercial"><span>Commercial</span></label></fieldset>
<div class="pl-row"><label>Service needed<select name="svc">{so}</select></label><label>Project location<select name="loc">{ao}</select></label></div>
<div class="pl-run"><label for="run">Approximate trench run</label><input type="range" id="run" name="run" min="0" max="500" step="10" value="0"><output for="run" class="run-o">Not sure yet</output><div class="run-bar" aria-hidden="true"><i></i></div></div>
<div class="pl-row"><label>First name<input name="fn" autocomplete="given-name" required></label><label>Last name<input name="ln" autocomplete="family-name"></label></div>
<div class="pl-row"><label>Phone<input name="ph" type="tel" autocomplete="tel" required></label><label>Email<input name="em" type="email" autocomplete="email"></label></div>
<label>Company name (optional)<input name="co" autocomplete="organization"></label>
<label>Tell us about your project<textarea name="msg" rows="4" placeholder="Where the line starts and ends, what's in the way, when you'd like it done…"></textarea></label>
<div class="pl-ticket" aria-live="polite"><span class="pt-h">YOUR TICKET</span><span class="pt-l">Residential · {E(SERVICES[0]["name"])} · {E(AREAS[0]["name"])}</span></div>
<div class="ctas"><button class="btn dark" type="submit">{ico("mail")}<span>Email my request</span></button>{btn_call(pc,"ghost-d")}</div>
<p class="pl-note">Opens your email app with everything filled in, addressed to {EMAIL}.</p></form>'''

def contact(pc):
    return phero(pc,"Let's talk about your project","Contact Us","Contact us","CONTACT","p20",
        f"McCutcheon Services, LLC. is ready to help with your excavation and site work needs. Serving Marion and surrounding counties, we provide dependable service for builders, contractors, and property owners. Call us at {PHONE} or email {EMAIL} to discuss your project.",[("Home","index.html"),("Contact",None)])+f'''
<section class="sec contact-s"><div class="wrap ct-g"><div class="ct-info">{sec_h("Reach Mark","Call, email or send the details")}
<ul class="ct-list"><li>{ico("phone")}<div><b>Phone</b><a href="tel:{TEL}">{PHONE}</a></div></li><li>{ico("mail")}<div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li><li>{ico("clock")}<div><b>Hours</b>Open 24 hours</div></li><li>{ico("pin")}<div><b>Based in</b>Silver Springs, FL · serving Marion and surrounding counties</div></li><li>{ico("fb")}<div><b>Facebook</b><a href="{FB}" target="_blank" rel="noopener">McCutcheon Services, LLC.</a></div></li></ul>
<p class="ct-h">We can help with:</p><ul class="ticks">{"".join(f'<li>{ico("check")}<a href="{pc.u("services/"+s["slug"]+".html")}">{E(s["name"])}</a></li>' for s in SERVICES)}</ul></div>
<div class="pl-wrap">{planner(pc)}</div></div></section>{decoder(pc)}'''

def notfound(pc):
    return f'''<section class="nf"><div class="topo" aria-hidden="true"></div><div class="wrap nf-in"><p class="kick"><span class="kdash" aria-hidden="true"></span>Error 404 · Line not found</p>
<h1>Nothing's marked here.</h1><p class="lead">We dug where this link pointed and came up empty. Call before you dig again: try one of these instead.</p>
<div class="ctas"><a class="btn call" href="{pc.u("index.html")}">{ico("arrow")}<span>Back to the dig site</span></a><a class="btn ghost" href="{pc.u("services/index.html")}"><span>All services</span></a>{btn_call(pc,"ghost")}</div>
<svg class="nf-x" viewBox="0 0 200 200" aria-hidden="true"><path d="M30 30 L170 170 M170 30 L30 170"/></svg></div></section>'''
