from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=H=1024
BG=(11,38,27); CREAM=(247,240,214); INK=(18,32,24); PAPER=(238,242,226)
CARD=(36,96,64); CARD2=(27,76,52); ACC=(226,108,28); GOLD=(238,183,64)
TEAL=(64,178,154); MUT=(178,200,180); RED=(214,69,52); WHITE=(250,250,244)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s): return ImageFont.truetype(FD+n,s)
def fb(s): return F("DejaVuSans-Bold.ttf",s)
def fr(s): return F("DejaVuSans.ttf",s)
def fs(s): return F("DejaVuSerif-Bold.ttf",s)
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
# subtle diagonal texture
for i in range(-H,W,46): d.line([(i,0),(i+H,H)],fill=(14,46,33),width=10)
def wrap(t,font,mw):
    words=t.split(); lines=[]; cur=""
    for w in words:
        x=(cur+" "+w).strip()
        if d.textlength(x,font=font)<=mw: cur=x
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill,mw,lh=None,maxl=99):
    lh=lh or int(font.size*1.18)
    for ln in wrap(t,font,mw)[:maxl]:
        d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
def box(x0,y0,x1,y1,fill,outline=None,r=10):
    d.rounded_rectangle([x0,y0,x1,y1],radius=r,fill=fill,outline=outline,width=2 if outline else 1)
def badge(x,y,num,col=ACC):
    d.ellipse([x,y,x+26,y+26],fill=col)
    t=str(num); f=fb(13 if num<10 else 11)
    d.text((x+13-d.textlength(t,font=f)/2,y+5),t,font=f,fill=WHITE)
# masthead cream
d.rectangle([0,0,W,90],fill=CREAM)
d.rectangle([0,90,W,96],fill=ACC)
d.text((18,8),"THE WORLD TODAY",font=fs(40),fill=INK)
d.text((20,56),"Friday 4 December 2026  •  29 stories  •  verified two-source pool",font=fb(15),fill=(120,64,20))
d.text((W-18-d.textlength("FOREST EDITION",font=fb(15)),16),"FOREST EDITION",font=fb(15),fill=(20,90,58))
d.text((W-18-d.textlength("No. 20261204",font=fr(13)),40),"No. 20261204",font=fr(13),fill=INK)
# ticker
d.rectangle([0,96,W,118],fill=(8,26,18))
tick="US PAYROLL -6,000  •  RBI 6.00%  •  BITCOIN ~$51,100 FRI SNAPSHOT  •  BRENT ~$93  •  GOLD ~$3,735  •  SENSEX 83,796.94"
d.text((14,100),tick,font=fb(12),fill=GOLD)
HEROES=[
(1,"INDONESIA · PAPUA","62 dead in Papua, 2 in Kendari","Police said Friday: 64 dead in the series, 69 injured, 11,111 displaced. Wamena recorded 39 deaths. Main unrest was 1–2 Dec — not all deaths on Friday.","Reuters · AP · OFFICIAL","64"),
(5,"IRAN · HORMUZ — CLAIM","IRGC claims 3 tankers hit mines","Claimed Friday: three tankers hit mines overnight and burned — two north of Khasab, one near Musandam. No names/casualties; unverified.","AP · Arab News · CLAIM","3"),
(7,"UNITED STATES · JOBS","Payroll falls 6,000 in November","Released Friday: nonfarm payroll -6,000 vs Reuters forecast +90,000. Unemployment fell 4.1% to 4.0% as labour force shrank. October revised to +144,000.","Reuters · BLS · OFFICIAL","-6k"),
]
y=126
for num,tag,title,body,src,big in HEROES:
    box(10,y,332,y+186,CARD,GOLD if num==1 else None,12)
    d.rectangle([10,y,16,y+186],fill=ACC)
    badge(22,y+10,num)
    d.text((56,y+14),tag,font=fb(12),fill=GOLD)
    d.text((332-12-d.textlength(big,font=fs(38)),y+34),big,font=fs(38),fill=(38,96,66))
    yy=text(22,y+44,title,fb(21),WHITE,250,24,3)
    yy=text(22,yy+2,body,fr(12.5),PAPER,296,15,4)
    d.text((22,y+164),src,font=fb(10.5),fill=TEAL)
    y+=194
CARDS=[
(2,"RUSSIA · NUCLEAR","5 dead at Sarov arms centre","Disclosed Fri; blast Thu night. Gunpowder self-detonated, conventional site; radiation normal.","Reuters · AP · OFFICIAL"),
(3,"UKRAINE · WAR","Sverdlov explosives plant hit","Ukraine: struck Dzerzhinsk plant overnight into Fri; 53rd GRAU Arsenal also targeted.","Reuters · Ukraine Gen. Staff"),
(4,"GAZA · AID","Sites are 'disaster zones'","Committee Fri urged higher ground. 22,500 tents flooded/damaged (Thu); child drowned Wed.","Anadolu · ANTARA"),
(6,"RUSSIA · UK/FRANCE","Transcript row escalates","Casey told MFA Fri Burnham–Macron transcript is fake; France summoned Russian official.","Reuters · AP · CONFIRMED"),
(8,"INDIA · RATES","RBI hikes repo to 6.00%","Fri +50bp from 5.50%, vote 5–1. Oct inflation 6.09%, above 6% ceiling.","RBI · Reuters · OFFICIAL"),
(9,"MARKETS · CRYPTO","Bitcoin tests $50,000","Fri snapshot ~$51,100, lowest since Aug 2024. US spot ETFs lost $715.6m Thu.","CoinDesk · Reuters · TODAY"),
(10,"TECH · OPENAI","Revenue ~$50bn, flat","WSJ Fri: annualised to end-Nov ~$50bn, ~20% below Q4 target; Nvidia ~-4% early.","WSJ · Investopedia"),
(11,"S. KOREA · COURTS","Yoon cut 30 to 23 years","Seoul appeals Fri, N. Korea drone case. Kim Yong-hyun 23 yrs; Yeo In-hyung 10.","Reuters · Yonhap"),
(12,"N. KOREA · SUB","8,700-ton nuclear sub","Intel disclosed Fri: exterior in final stage; reactor/operational date unclear.","Reuters · Yonhap"),
(13,"SAUDI · HOUTHI","Cruise missile intercepted","Toward Riyadh region Fri, 2nd straight night. Debris injuring 4 was Thursday.","Al Jazeera · Gulf News/SPA"),
]
# center grid 2 cols x 5
for i,(num,tag,title,body,src) in enumerate(CARDS):
    cx=342+(i%2)*164; cy=126+(i//2)*116
    box(cx,cy,cx+156,cy+108,CARD2 if i%2 else CARD,None,9)
    badge(cx+7,cy+6,num,TEAL if i%3 else ACC)
    d.text((cx+38,cy+10),tag,font=fb(8.5),fill=GOLD)
    yy=text(cx+8,cy+34,title,fb(12),WHITE,140,13,2)
    yy=text(cx+8,yy+1,body,fr(9.3),PAPER,140,10,3)
    d.text((cx+8,cy+95),src,font=fb(7.5),fill=MUT)
# DATE CHECK right-top
box(678,126,1014,306,(247,240,214),RED,10)
d.rectangle([678,126,1014,154],fill=RED)
d.text((688,131),"DATE CHECK — NOT FRIDAY (3 DEC)",font=fb(13),fill=WHITE)
checks=["González returned to Venezuela — Thu 3 Dec","Carney: Canada to miss 2030 emissions — Thu","Kyiv mall strike, 4 dead — Thu 3 Dec","Nepal: 3,915 missing declared dead — 3 Dec","WMO strongest El Niño since 1950 — 3 Dec","Kim Jong Un ended China visit — 3 Dec","1 Hormuz tanker claim — Thu; similar 1 Dec","Houthi debris injured 4 in Riyadh — Thu","Gaza 22,500 tents announced Thu; child Wed","Ethiopia amendments approved Thu 3 Dec"]
yy=160
for c in checks:
    d.text((688,yy),"✕",font=fb(10),fill=RED)
    text(704,yy,c,fr(10.5),INK,300,12,1)
    yy+=14.5
# MAP right-bottom
mx,my,mw,mh=678,314,336,392
box(mx,my,mx+mw,my+mh,(13,52,64),TEAL,10)
d.text((mx+10,my+7),"WORLD MAP — PINS 1–13",font=fb(13),fill=WHITE)
d.text((mx+10,my+25),"whole world · pin = story number",font=fr(9.5),fill=MUT)
def P(lon,lat):
    return (mx+8+(lon+180)/360*(mw-16), my+44+(78-lat)/140*(mh-56))
CONT=[
[(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,73),(-75,62),(-65,60),(-55,52),(-65,45),(-70,42),(-74,40),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-83,9),(-79,9),(-83,15),(-90,14),(-97,16),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
[(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-65,-45),(-67,-50),(-68,-55),(-71,-54),(-73,-46),(-73,-37),(-71,-30),(-70,-20),(-75,-15),(-79,-8),(-80,-4),(-77,4)],
[(-17,15),(-10,31),(0,36),(10,37),(20,32),(30,31),(33,28),(35,24),(38,20),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(36,-20),(33,-26),(28,-33),(20,-35),(17,-32),(14,-22),(12,-15),(13,-5),(9,4),(4,6),(-7,4),(-13,8)],
[(-9,44),(-2,44),(0,46),(3,43),(7,44),(12,46),(18,40),(23,36),(28,41),(30,46),(28,50),(20,55),(18,56),(12,56),(8,57),(5,58),(5,61),(10,64),(18,69),(25,71),(32,70),(40,67),(45,60),(40,52),(35,48),(30,46),(24,42),(19,42),(12,44),(3,43),(-2,44)],
[(32,70),(45,68),(60,69),(75,72),(95,76),(110,74),(130,72),(150,70),(170,67),(178,65),(162,60),(156,52),(142,50),(140,40),(129,38),(122,38),(120,30),(110,20),(108,12),(104,8),(100,6),(98,10),(94,17),(91,22),(86,20),(80,15),(77,8),(72,20),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(44,29),(42,15),(43,12),(39,21),(35,29),(34,31),(36,36),(42,42),(48,50),(40,58),(35,64)],
[(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(150,-22),(146,-19),(143,-15),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
[(95,5),(100,0),(104,-3),(110,-7),(114,-8),(119,-9),(125,-9),(131,-3),(136,-2),(141,-3),(146,-6),(150,-9),(147,-9),(141,-8),(136,-7),(131,-9),(125,-10),(119,-10),(114,-10),(108,-10),(102,-6),(97,2)],
[(-52,60),(-44,60),(-40,63),(-32,68),(-22,70),(-20,76),(-30,82),(-45,80),(-55,72),(-58,64)],
[(129,33),(133,34),(137,35),(140,36),(141,40),(142,44),(140,42),(139,38),(136,35),(132,33)],
[(-5,50),(-3,53),(-5,56),(-3,58),(-1,55),(1,52),(0,51)],
[(43,-12),(47,-15),(50,-16),(49,-20),(47,-24),(45,-25),(44,-20),(43,-16)],
]
for poly in CONT:
    d.polygon([P(a,b) for a,b in poly],fill=(46,122,92),outline=(110,190,150))
for lat in (60,30,0,-30):
    x0,y0=P(-180,lat); x1,y1=P(180,lat); d.line([(x0,y0),(x1,y1)],fill=(24,78,88),width=1)
PINS=[(1,138,-4),(2,43,55),(3,50,60),(4,34,31),(5,58,24),(6,18,50),(7,-98,39),(8,78,21),(9,-35,18),(10,-122,37),(11,124,34),(12,132,42),(13,47,20)]
for num,lon,lat in PINS:
    x,y=P(lon,lat)
    d.ellipse([x-10,y-10,x+10,y+10],fill=ACC,outline=WHITE,width=2)
    t=str(num); f=fb(10 if num<10 else 8.5)
    d.text((x-d.textlength(t,font=f)/2,y-6),t,font=f,fill=WHITE)
d.text((mx+10,my+mh-18),"Pins approximate · 9 = global crypto",font=fr(9),fill=MUT)
ALSO=[
(14,"OECD lifts global growth to 3.2% in 2026, 3.3% in 2027–28, published Friday — OECD · Reuters"),
(15,"EU anti-subsidy duties: Chinese tyres 23.89–24.01%, light thermal paper 28.8–70.5%, 5 years, Friday — Reuters · MLex"),
(16,"Mercosur leaders meet Montevideo Friday amid Milei–Lula tension, collective vs solo trade talks — Reuters · CNA"),
(17,"Abby Choi's ex-husband and two ex-in-laws guilty Friday in Hong Kong, life sentences — AP · BBC"),
(18,"Ethiopia parliament Friday approved proclamation: amended constitution effective 8 Dec; amendments passed Thu — Abay Times/Fana · EthioAffairs"),
(19,"France & UK lead Paris talks Friday, ~40 countries, on Russia 'shadow fleet' sanctions — Reuters · Le Monde"),
(20,"Estonia FM Tsahkna, interview out Friday: would close Baltic to Russia if it attacks EU/NATO — RND/Spiegel · DW"),
(21,"Kyiv mayor declares Friday mourning; city sometimes has 700 MW of 1,600 MW needed — Reuters · SRN"),
(22,"Bodies of 4 Syrian officers reach Damascus Friday; died Thu in Saudi, officially training accident — SANA · MEE"),
(23,"Trump Friday: does not expect Putin at Florida G20 summit 14–15 Dec; Russia sends senior official — AP · NY Post"),
(24,"John Bolton sentencing Friday 09:30 EST; prosecutors seek 5 years + $2.25m fine; outcome unconfirmed — Reuters · AP"),
(25,"Japan weighs 5-year defence budget ~¥70tn ($439bn), above current ¥43tn plan; not final — Reuters · Traders Union"),
(26,"France Friday backs EU authorisation of Tesla assisted driving ahead of 15 Dec vote — Reuters · CryptoBriefing"),
(27,"Six EU public banks plan defence infrastructure fund of at least €500m in two funds, maybe 2027 — Reuters · Euronext"),
(28,"Tesla starts sending assisted-driving upgrade to some China models Friday; ready 2–6 weeks after — Reuters · CarNewsChina"),
(29,"Kioxia files draft US listing registration Friday, buyback up to 25% of shares, ¥2.2tn — Reuters · Morningstar"),
]
d.rectangle([0,714,W,1014],fill=ACC)
d.rectangle([0,714,W,740],fill=(160,72,16))
d.text((14,718),"ALSO TODAY  14–29",font=fb(16),fill=WHITE)
d.text((W-14-d.textlength("all Friday 4 Dec unless dated",font=fb(11)),722),"all Friday 4 Dec unless dated",font=fb(11),fill=CREAM)
for i,(num,t) in enumerate(ALSO):
    cx=10+(i%4)*254; cy=746+(i//4)*66
    box(cx,cy,cx+244,cy+60,(252,238,214),None,7)
    badge(cx+5,cy+5,num,(20,90,58))
    text(cx+36,cy+5,t,fr(9.6),INK,202,11.5,5)
d.rectangle([0,1014,W,1024],fill=(8,26,18))
d.text((14,1015),"Sources on every story · Hormuz = CLAIM, unverified · Date Check = 3 Dec quarantine",font=fb(8.5),fill=MUT)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out,optimize=True)
print(out,os.path.getsize(out))

