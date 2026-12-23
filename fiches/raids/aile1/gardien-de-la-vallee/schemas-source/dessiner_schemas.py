# SPDX-FileCopyrightText: 2026 mmaura
# SPDX-License-Identifier: MIT
"""Dessine les schémas de la fiche et prépare ses captures. Dépendances : numpy et Pillow.

    python3 fiches/raids/aile1/gardien-de-la-vallee/schemas-source/dessiner_schemas.py                 # écrit dans le dossier images/ de la fiche
    python3 fiches/raids/aile1/gardien-de-la-vallee/schemas-source/dessiner_schemas.py --sortie /tmp/essai  # écrit ailleurs, sans toucher à la fiche
    python3 fiches/raids/aile1/gardien-de-la-vallee/schemas-source/dessiner_schemas.py --police /chemin/vers/une-police-grasse.ttf
"""
import argparse, math, os, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
ICI=Path(__file__).resolve().parent
a=argparse.ArgumentParser(description="Schémas de la fiche Gardien de la Vallée")
a.add_argument("--sortie",type=Path,default=ICI.parent/"images")
a.add_argument("--police",help="police grasse TrueType (défaut : DejaVu Sans Bold)")
a=a.parse_args()
W=f"{ICI}/captures/"; I=f"{ICI.parents[4]}/icones/"
OUT=f"{a.sortie}/"; os.makedirs(OUT,exist_ok=True)
def trouver_police():
    for nom in [a.police] if a.police else ["DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/TTF/DejaVuSans-Bold.ttf","/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf","arialbd.ttf","Arial Bold.ttf"]:
        try: ImageFont.truetype(nom,20); return nom
        except OSError: pass
    raise SystemExit("Police introuvable : installer DejaVu Sans, ou indiquer une police avec --police")
POLICE=trouver_police()
C=math.cos(math.pi/6)
src=[(0,0),(0,1),(-C,-.5),(C,-.5)]; dst=[(964,490),(960,284),(300,692),(1634,690)]
A=[];B=[]
for (x,y),(u,v) in zip(src,dst):
    A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
H=np.append(np.linalg.solve(np.array(A,float),np.array(B,float)),1).reshape(3,3)
def P(x,y):
    a=H@np.array([x,y,1]);return (a[0]/a[2],a[1]/a[2])
def pol(r,deg): return (r*math.cos(math.radians(deg)),r*math.sin(math.radians(deg)))
def F(s): return ImageFont.truetype(POLICE,s)
COL={'r':(235,60,60),'v':(60,220,110),'b':(80,150,255)}
SEC={'v':(90,210),'b':(-30,90),'r':(210,330)}
base=ImageEnhance.Brightness(Image.open(W+"VG_Arena.jpg").convert("RGB")).enhance(.8).convert("RGBA")
class S:
    def __init__(s): s.im=base.copy()
    def poly(s,pts,fill,out=None,w=4):
        o=Image.new("RGBA",s.im.size,(0,0,0,0));d=ImageDraw.Draw(o);q=[P(*p) for p in pts]
        d.polygon(q,fill=fill)
        if out:d.line(q+[q[0]],fill=out,width=w,joint="curve")
        s.im=Image.alpha_composite(s.im,o)
    def sec(s,k,a,col=None):
        d0,d1=SEC[k];s.poly([(0,0)]+[pol(.99,d0+(d1-d0)*i/40) for i in range(41)],(col or COL[k])+(a,),(255,255,255,150),3)
    def circ(s,x,y,r,col,a=90): s.poly([(x+r*math.cos(t/30*math.pi),y+r*math.sin(t/30*math.pi)) for t in range(60)],col+(a,),col+(255,),5)
    def arrow(s,a,b,col=(255,255,255),w=9,world=True):
        d=ImageDraw.Draw(s.im);p,q=(P(*a),P(*b)) if world else (a,b)
        t=math.atan2(q[1]-p[1],q[0]-p[0]);L=w*3.2
        e=(q[0]-L*.8*math.cos(t),q[1]-L*.8*math.sin(t))
        for ww,c in((w+6,(0,0,0)),(w,col)):
            d.line([p,e],fill=c,width=ww)
            k=L+(ww-w)
            d.polygon([(q[0]+(ww-w)*.6*math.cos(t),q[1]+(ww-w)*.6*math.sin(t))]+[(q[0]-k*math.cos(t+z),q[1]-k*math.sin(t+z)) for z in(.5,-.5)],fill=c)
    def icon(s,f,x,y,size,ring=(255,255,255),world=True):
        u,v=P(x,y) if world else (x,y);ic=Image.open(f).convert("RGBA").resize((size,size),3)
        d=ImageDraw.Draw(s.im);r=size/2+5;d.ellipse([u-r,v-r,u+r,v+r],fill=(15,15,20,255),outline=ring,width=5)
        m=Image.new("L",(size,size),0);ImageDraw.Draw(m).ellipse([0,0,size-1,size-1],fill=255)
        bg=Image.new("RGBA",(size,size),(15,15,20,255));bg.alpha_composite(ic);s.im.paste(bg,(int(u-size/2),int(v-size/2)),m)
    def disc(s,t,x,y,r,col):
        u,v=P(x,y);d=ImageDraw.Draw(s.im);d.ellipse([u-r,v-r,u+r,v+r],fill=col,outline=(0,0,0),width=4);d.text((u,v),t,font=F(int(r*.95)),fill=(0,0,0),anchor="mm")
    def lab(s,t,u,v,size=30,col=(255,255,255),anchor="mm"):
        d=ImageDraw.Draw(s.im);b=d.multiline_textbbox((u,v),t,font=F(size),anchor=anchor,align="center",spacing=6)
        o=Image.new("RGBA",s.im.size,(0,0,0,0));ImageDraw.Draw(o).rounded_rectangle([b[0]-12,b[1]-8,b[2]+12,b[3]+8],10,fill=(0,0,0,190));s.im=Image.alpha_composite(s.im,o)
        ImageDraw.Draw(s.im).multiline_text((u,v),t,font=F(size),fill=col,anchor=anchor,align="center",spacing=6)
    def title(s,t):
        s.lab(t,960,38,34); s.lab("SCHÉMA",1895,1050,26,(255,220,90),"rm")
    def save(s,n,w=1400): s.im.convert("RGB").resize((w,int(s.im.height*w/s.im.width)),1).save(OUT+n,quality=88)
VG=I+"divers/vale-guardian.png";R=I+"divers/red-guardian-portrait.png";G=I+"divers/green-guardian-portrait.png";Bl=I+"divers/blue-guardian-portrait.png";SK=I+"divers/seeker-portrait.png"
OR=(255,190,40);TK=(255,230,120)
rune={'v':pol(.6,150),'b':pol(.6,30),'r':pol(.6,270)}
E=-30 # limite bleu/rouge
# 1 arène
s=S()
for k in 'vbr': s.sec(k,55)
for k in 'vbr': s.icon(SK,*rune[k],64,COL['r'])
s.circ(*pol(.86,E),.09,TK,150)
s.title("Arène vue du sud (pylône rouge au premier plan)")
s.lab("Pylône vert\n(nord-ouest)",330,250,30,COL['v']);s.lab("Pylône bleu\n(nord-est)",1640,250,30,(150,195,255));s.lab("Pylône rouge (sud)",690,990,30,(255,130,130))
s.lab("Apparition des Fureteurs\n(centre de chaque dalle)",560,560,26);s.arrow((560,520),(P(*rune['v'])[0]-5,P(*rune['v'])[1]+48),world=False,w=6)
u=P(*pol(.86,E));s.lab("Poste de départ du tank\n(limite bleu / rouge)",1610,790,28,TK);s.arrow((1600,745),(u[0]+20,u[1]+35),TK,6,False)
s.lab("Barrière mortelle autour\nde l'arène pendant le combat",210,860,24,(255,150,150))
s.save("schema-arene.jpg")
# 2 phase 1
s=S()
for k in 'vbr': s.sec(k,25)
b=pol(.72,E);t=pol(.93,E);sq=pol(.45,E)
s.circ(*pol(.62,-50),.15,(60,230,90),90)
for k in 'vbr': s.arrow(rune[k],(rune[k][0]*.55+sq[0]*.45,rune[k][1]*.55+sq[1]*.45),(255,110,110),7);s.icon(SK,*rune[k],64,COL['r'])
s.disc("T",*t,30,TK);s.icon(VG,*b,84);s.disc("E",*sq,42,(150,220,255));s.arrow(pol(.76,E),pol(.88,E),(255,90,90),6)
s.title("Phase 1 : tank au bord, sur la limite bleu / rouge")
s.lab("T : tank, dos au bord\nle boss regarde vers l'extérieur",1650,850,27,TK);s.lab("E : escouade groupée\nderrière le boss",1010,365,27,(170,225,255))
s.lab("Les Fureteurs convergent\nvers les joueurs",470,560,27,(255,150,150));s.lab("Cercle vert : dans la dalle\noù se trouve le boss",1330,980,27,(140,255,160))
s.save("schema-phase-1.jpg")
# 3 séparation
s=S()
for k in 'vbr': s.sec(k,45)
pv,pb,pr=pol(.78,150),pol(.72,30),pol(.72,270)
for p,k in((pv,'v'),(pb,'b'),(pr,'r')): s.circ(*p,.24,COL[k],60)
s.arrow(pol(.62,140),pol(.55,48),COL['v'],10)
s.icon(G,*pv,86,COL['v']);s.icon(Bl,*pb,86,COL['b']);s.icon(R,*pr,86,COL['r'])
s.icon(SK,*pol(.35,270),56,COL['r'])
s.disc("E",*pol(.50,20),42,(150,220,255));s.disc("A",*pol(.70,293),34,(255,170,90));s.disc("V",*pol(.60,160),30,(150,255,170))
s.title("Phases 2 et 4 : séparation en trois gardiens")
s.lab("A : équipe rouge\n(DPS condi)",1370,900,27,(255,190,120));s.lab("E : reste de l'escouade\nretrait d'avantages + 3 joueurs\ndans le cercle vert",1640,520,26,(170,225,255));s.lab("V : un joueur attire\nle Gardien vert vers le bleu",330,560,26,(150,255,170))
s.save("schema-separation.jpg")
# panneaux
def panel(lit,boss,txt,arrow=None,safe=None):
    s=S()
    for k in 'vbr':
        if k in lit: s.sec(k,150,(255,120,30))
        else: s.sec(k,35)
    if arrow:
        a0,a1=arrow;n=4;pts=[pol(.66,a0+(a1-a0)*i/n) for i in range(n+1)]
        d=ImageDraw.Draw(s.im)
        d.line([P(*q) for q in pts[:-1]],fill=(0,0,0),width=22,joint="curve")
        d.line([P(*q) for q in pts[:-1]],fill=(255,255,255),width=14,joint="curve")
        s.arrow(pts[-2],pts[-1],w=14)
    s.icon(VG,*pol(*boss),150,(255,255,255))
    s.lab(txt,960,60,54);return s.im.convert("RGB").resize((800,450),1)
def strip(ps,n,foot):
    im=Image.new("RGB",(800*len(ps)+10*(len(ps)-1),520),(20,20,24))
    for i,p in enumerate(ps): im.paste(p,(i*810,0))
    d=ImageDraw.Draw(im);d.text((14,485),foot,font=F(24),fill=(255,255,255),anchor="lm");d.text((im.width-14,485),"SCHÉMA",font=F(24),fill=(255,220,90),anchor="rm")
    im.resize((1600,int(520*1600/im.width)),1).save(OUT+n,quality=90)
strip([panel('v',(.72,-42),"0 à 20 s : dalle verte allumée"),panel('b',(.72,-42),"20 à 40 s : dalle bleue allumée"),panel('r',(.80,-5),"40 à 60 s : dalle rouge allumée",(-52,-19))],
 "schema-phase-3.jpg","Orange = dalle allumée (dégâts). Le boss reste au bord, côté rouge, et passe côté bleu quand la dalle rouge s'allume.")
strip([panel('vb',(.55,-90),"0 à 17 s : rouge sûre"),panel('br',(.55,150),"17 à 34 s : verte sûre",(-90,-186)),panel('rv',(.55,30),"34 à 51 s : bleue sûre",(150,54))],
 "schema-phase-5.jpg","Orange = dalles allumées (dégâts). La dalle sûre tourne dans le sens horaire : rouge, verte, bleue, puis rouge.")
# captures
for f,n in(("Distributed_Magic.jpg","capture-cercle-vert.jpg"),("Unstable_Magic_Spike.jpg","capture-cercle-bleu.jpg"),("Seeker.jpg","capture-fureteur.jpg")): Image.open(W+f).convert("RGB").save(OUT+n,quality=92)
Image.open(W+"Vale_Guardian.jpg").convert("RGB").save(OUT+"portrait-gardien-de-la-vallee.jpg",quality=92)
s=Image.new("RGB",(1080,640),(20,20,24))
for i,(f,t) in enumerate((("Blue","Gardien bleu"),("Green","Gardien vert"),("Red","Gardien rouge"))):
    im=Image.open(W+f+"_Guardian.jpg").convert("RGB");k=560/im.height;im=im.resize((int(im.width*k),560),1);s.paste(im,(180+i*360-im.width//2,10));ImageDraw.Draw(s).text((180+i*360,605),t,font=F(26),fill=(255,255,255),anchor="mm")
s.save(OUT+"trois-gardiens.jpg",quality=90)
# signaux visuels, dessinés d'après leur description en attendant de vraies captures (affichés en petit : presque sans texte)
def signal(s,n,boite):
    im=s.im.convert("RGB").crop(boite).resize((800,round(800*(boite[3]-boite[1])/(boite[2]-boite[0]))),1);d=ImageDraw.Draw(im)
    d.rounded_rectangle([590,im.height-54,794,im.height-6],10,fill=(0,0,0));d.text((692,im.height-30),"SCHÉMA",font=F(38),fill=(255,220,90),anchor="mm")
    im.save(OUT+n,quality=88)
def vue(sol=()):
    s=S()
    for k in sol: s.sec(k,170,(255,120,30))
    return s
# Tempête magique : boss immobile, orbes projetés tout autour, barre de défiance
s=vue()
for i in range(8):
    p=pol(.60 if i%2 else .74,22+i*45);s.arrow(pol(.24,22+i*45),pol(.46,22+i*45),(255,255,255),7);u,v=P(*p)
    o=Image.new("RGBA",s.im.size,(0,0,0,0));d=ImageDraw.Draw(o);d.ellipse([u-42,v-42,u+42,v+42],fill=(190,150,255,110));d.ellipse([u-24,v-24,u+24,v+24],fill=(245,235,255,255));s.im=Image.alpha_composite(s.im,o)
s.icon(VG,0,0,170);u,v=P(0,0);d=ImageDraw.Draw(s.im)
d.rounded_rectangle([u-190,v+110,u+190,v+152],10,fill=(10,20,25),outline=(255,255,255),width=5);d.rectangle([u-181,v+119,u+110,v+143],fill=(40,205,215))
signal(s,"signal-tempete-magique.jpg",(360,190,1560,890))
# Dalle allumée : une dalle sur trois
s=vue("v");s.icon(VG,*pol(.72,-42),130)
signal(s,"signal-dalle-allumee.jpg",(260,170,1660,990))
# Séparation : un gardien et sa zone
s=vue();s.circ(0,-.52,.42,(235,50,50),110);s.icon(R,0,-.52,170,COL['r'])
for x,y in((-.62,-.42),(.62,-.42)): s.disc("",*pol(math.hypot(x,y),math.degrees(math.atan2(y,x))),34,(150,220,255))
u,v=P(0,-.52);s.lab("Dégâts dans toute la zone rouge",u,v+165,38,(255,170,170))
signal(s,"signal-separation.jpg",(360,380,1560,1080))
