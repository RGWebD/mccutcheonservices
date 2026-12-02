# -*- coding: utf-8 -*-
NAME="McCutcheon Services, LLC."
SHORT="McCutcheon Services"
OWNER="Mark McCutcheon"
PHONE="(352) 843-3665"
TEL="+13528433665"
EMAIL="McCutcheonServicesLLC@gmail.com"
FB="https://www.facebook.com/profile.php?id=61593687506713"
GMAPS="https://www.google.com/maps/place/McCutcheon+Services,+LLC./@29.174022,-82.140464,12z/data=!4m6!3m5!1s0x29a6f5668e94eb09:0xb0fe49515ad37aed!8m2!3d29.174022!4d-82.140464"
BASE="https://rgwebd.github.io/mccutcheonservices/"
REPO="mccutcheonservices"
CITY="Silver Springs"; REGION="FL"; ZIP="34488"
AREA_LINE="Serving Marion and surrounding counties"
TAGLINE="Underground Utility & Excavation"

MISSION=("McCutcheon Services provides dependable, high-quality excavation and site work services built on integrity, "
"professionalism, and hard work. We are committed to delivering reliable results, maintaining strong relationships with "
"contractors and property owners, and approaching every project with the same dedication to quality and customer satisfaction.")

# Verbatim reviews. src: fb = Facebook recommendation (Sep 16, 2026); site = testimonial on the original site
REVIEWS=[
 dict(id="connie",name="Connie Sue Archer",src="Facebook recommendation",job="200 ft utility trench",svc=["utility-trenching","water-sewer-lines"],
  text="McCutcheon Services dug a 200 foot trench for underground utilities on my property.  Mark showed up when scheduled and worked efficiently, completing the job before the rain hit. I will use McCutcheon Services again and highly recommend them for a skilled job well done at a fair price."),
 dict(id="mafarm",name="MA's Farm Stand",src="Facebook recommendation",job="Water line + spigots",svc=["water-sewer-lines","utility-trenching"],
  text="Mark trenched a water line from our house, to our garden, and out to our front gate, then installed the pipe and spickets. He did a great job and I love having easy access to water across my property now!"),
 dict(id="cj",name="CJ Carter",src="Facebook recommendation",job="Fence-line brush clearing",svc=["land-clearing","site-preparation"],
  text="I was very pleased with Mark's work. He was clean and precise. The area he cleaned was along a fence line and he successfully removed the brush without harming the fence. I highly recommend McCutcheon Services!"),
 dict(id="michael",name="Michael Anthony",src="Facebook recommendation",job="Clearing & digging",svc=["land-clearing","excavation","site-preparation"],
  text="Mark completed significant clearing & digging work at a newly acquired property. He did an outstanding job. Professional, fair and showed up when he said he would.  Highly recommend"),
 dict(id="celeste",name="Celeste V.",src="Client review",job="Trenching & backhoe",svc=["utility-trenching","excavation"],
  text="Thank you, Mark, for the excellent service. You were very conscientious and skilled. We will be recommending you to anyone who needs trenching and backhoe service."),
]
for r in REVIEWS: r["text"]=" ".join(r["text"].split())

# photos: id -> (alt, w, h)
PH={
 "p01":("Orange Kubota mini excavator parked on a grassy lot between tall palm trunks",1800,1350),
 "p02":("Running a Kubota KX030-4 mini excavator in an open Marion County field",1800,1350),
 "p03":("Narrow utility trench with conduit laid in the bottom, mini excavator working at the far end",841,1800),
 "p04":("Freshly cleared and graded lot with a mini excavator parked at the tree line at sunset",1800,840),
 "p05":("Kubota KX030-4 mini excavator on a freshly graded dirt pad with woods behind",1800,840),
 "p06":("Mini excavator chained down on a flatbed trailer, ready to haul to the job",1800,1350),
 "p07":("Kubota mini excavator in a fenced yard with palm trees, after site work",1448,1086),
 "p08":("Long drainage trench holding water across a field at sunset",1350,1800),
 "p09":("Kubota excavator arm digging a utility trench along a wooden fence line",1136,1384),
 "p10":("Mini excavator on a fresh dirt path through a wooded property",1012,1800),
 "p11":("Mini excavator parked on a cleared yard ready for the next pass",1012,1800),
 "p12":("Muddy utility trench cut through soft ground after rain",1012,1800),
 "p13":("Gray conduit pipe set in a trench beside a yellow locate line",956,956),
 "p14":("Open utility trench running across a yard toward the mini excavator",900,900),
 "p15":("Cleared, raked yard between palm trees with the mini excavator in the background",1536,1536),
 "p16":("Dense overgrown brush and vines before clearing",967,967),
 "p17":("Freshly cleared dirt path beside a shed after brush and root removal",1399,1399),
 "p18":("Thick tropical brush and palms along a property edge",720,720),
 "p20":("Kubota mini excavator loaded on a trailer behind the work truck at dusk",1536,1536),
 "p21":("Mini excavator parked inside an equipment shed",1536,1536),
 "p22":("Mini excavator being loaded onto the trailer at a residential job",826,826),
 "p23":("Before: overgrown shrubs and brush crowding a sidewalk and yard",1035,2048),
 "p24":("After: brush removed, leaving a clean cleared strip of bare soil beside the house",1009,2048),
}
