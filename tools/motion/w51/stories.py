from kit import *
from gioco import container, clockface
V={}
def story(T,cues):
    def deco(fn): V[fn.__name__]=(T,fn,cues); return fn
    return deco
def seg(t,a,d=.35): return out3((t-a)/d)

# LUNEDI
def c_m1(A):
    for k in range(5): A.put(.3+k*1.3, A.tone(880,1.0,.22,((1,1),(2.01,.2))), .7); A.put(.55+k*1.3, A.tone(880,.6,.12), .2)
@story(7.0,c_m1)
def m1(t):
    s=Scene((5,38,46)); c=s.c
    container(c,540,1330,t,'tappo',1.0)
    lx,ly=540+210*math.sin(t*1.5), 960+300*math.cos(t*1.1)
    if t>4.6: k=seg(t,4.6,.6); lx+= (540-lx)*k; ly+=(785-ly)*k
    c.save(); c.rectangle(0,0,W,H); c.new_sub_path(); c.arc_negative(lx,ly,200,2*math.pi,0); src(c,(3,18,24),.88); c.fill(); c.restore()
    src(c,(120,230,215)); c.set_line_width(18); c.arc(lx,ly,200,0,7); c.stroke()
    c.set_line_width(34); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(lx+150,ly+150); c.line_to(lx+270,ly+270); c.stroke()
    s.text(540,430,'Lo accetti',104,WHITE,seg(t,.2)); s.text(540,545,'o lo rifai?',104,(120,230,215),seg(t,.7))
    s.text(540,1500,'Alle 10:00 il gioco',58,WHITE,seg(t,3.6)); s.text(540,1580,'4 campioni, 2 secondi ciascuno',40,(120,230,215),seg(t,4.0))
    return s.done(light=True)

NOTES=[(150,520,-4,'1','Etichetta sul','contenitore'),(230,860,3,'2','Tappo chiuso','fino in fondo'),(140,1200,-2,'3','Consegna nei','tempi previsti')]
def c_m2(A):
    for i in range(3): A.put(1.0+i*1.3, A.noise(.3,6,.04),1.0); A.put(1.0+i*1.3, A.sweep(180,70,.2,.06),.8); A.put(1.5+i*1.3,A.noise(.25,2,.08),.18)
    A.put(5.4,A.tone(1046,.8,.2,((1,1),(3,.2))),.5)
@story(7.5,c_m2)
def m2(t):
    s=Scene((176,128,86)); c=s.c
    for i in range(380): src(c,(120,82,52),.35); c.arc((i*373)%1080,(i*911)%1920,3+i%5,0,7); c.fill()
    box(c,120,300,840,150,18,(255,252,244))
    s.text(540,375,'Prima di accettare',68,NAVY)
    for i,(x,y,ang,n,l1,l2) in enumerate(NOTES):
        p=seg(t,.75+i*1.3,.25)
        if p<=0: continue
        sc=1+.8*(1-p)
        note=Image.new('RGBA',(700,290),(0,0,0,0)); d=ImageDraw.Draw(note)
        d.rectangle([0,0,700,290],fill=[(255,221,89),(255,170,196),(170,225,255)][i]+(255,))
        d.ellipse([320,18,380,78],fill=MAG+(255,))
        d.text((70,165),n,font=f(130),fill=NAVY+(255,),anchor='mm'); d.text((160,135),l1,font=f(62),fill=NAVY+(255,),anchor='lm'); d.text((160,215),l2,font=f(62),fill=NAVY+(255,),anchor='lm')
        note=note.resize((int(700*sc),int(290*sc))).rotate(ang,expand=True,resample=Image.BICUBIC)
        s.T_note=getattr(s,'T_note',[]); s.T_note.append((note,(x+350-note.width//2,y+145-note.height//2)))
    im=s.flat()
    for n,pos in getattr(s,'T_note',[]): im.alpha_composite(n,(max(0,pos[0]),max(0,pos[1])))
    box_im=Image.new('RGBA',(560,160),(0,0,0,0)); ImageDraw.Draw(box_im).rounded_rectangle([0,0,560,160],30,fill=(255,252,244,255))
    im.alpha_composite(box_im,(260,1570))
    return s.done(y=1600,w=500,im=im)

SLIP=['ISTRUZIONI PER IL PAZIENTE','------------------------','1. Apri il contenitore','   solo al momento','','2. Non toccare l\'interno','','3. Chiudi bene il tappo','','4. Consegna nei tempi','   che ti indichiamo','------------------------','Da dire al banco, sempre.']
def c_m3(A):
    for i,l in enumerate(SLIP):
        if l:
            for k in range(14): A.put(.5+i*.42+k*.022, A.noise(.02,2,.004)+A.tone(2900,.02,.006),.35)
        A.put(.5+i*.42+.34, A.sweep(300,200,.07,.04),.3)
    A.put(6.4,A.noise(.4,3,.09),.8)
@story(8.0,c_m3)
def m3(t):
    s=Scene((46,52,64)); c=s.c
    n=int(clamp((t-.5)/.42/len(SLIP))*len(SLIP)+1) if t>.5 else 0; n=min(n,len(SLIP))
    hh=110+n*68
    box(c,130,470,820,110,30,(20,24,32)); box(c,190,515,700,18,9,(0,0,0))
    box(c,200,530,680,hh,0,(253,251,244))
    for i in range(17): src(c,(253,251,244)); c.move_to(200+i*40,530+hh); c.line_to(220+i*40,556+hh); c.line_to(240+i*40,530+hh); c.fill()
    for i in range(n):
        y=530+hh-60-i*68
        s.text(240,y,SLIP[n-1-i] if False else SLIP[n-1-i],36,(30,30,36),1,True,'lm')
    s.text(540,370,'Da dire al paziente',72,WHITE,seg(t,.1))
    return s.done(light=True,y=1640)

# MARTEDI
def c_t1(A):
    for k in range(10): A.put(.9+k*.28, A.tone(1200+k*40,.05,.01,((1,1),(2.7,.6))),.8)
    A.put(4.0,A.tone(523,1.4,.5,((1,1),(2.76,.4))),.7)
@story(7.5,c_t1)
def t1(t):
    s=Scene((246,240,228)); c=s.c; cx,cy,R=540,1020,340
    src(c,NAVY,.1); c.set_line_width(90); c.arc(cx,cy,R,0,7); c.stroke()
    ang=lambda h: h/24*2*math.pi-math.pi/2
    p=clamp((t-.9)/2.8)
    if p>0: src(c,MAG); c.arc(cx,cy,R,ang(20),ang(20+10*p)); c.stroke()
    for h in range(0,24,2):
        a=ang(h); s.text(cx+(R+95)*math.cos(a),cy+(R+95)*math.sin(a),str(h),34,NAVY,.8,True)
    s.text(cx,cy-30,str(int(round(10*p))),250,NAVY); s.text(cx,cy+140,'ore di stacco',48,NAVY)
    s.text(540,420,'Smonti alle 20.',86,NAVY,seg(t,.1)); s.text(540,525,'Rientri alle 6.',86,MAG,seg(t,.5))
    s.text(540,1560,'Bastano? Il reel alle 10:00',50,NAVY,seg(t,4.0))
    return s.done(y=1660,w=420)

# caselle: (giorno, ora inizio, durata)
SH=[(0,6,8),(1,6,8),(2,12,8),(3,6,8),(4,12,8),(5,6,6)]
def c_t2(A):
    for i in range(6): A.put(.8+i*.55+.35, A.tone([262,294,330,349,392,440][i],.25,.08,((1,1),(2,.5),(3,.25))),.7); A.put(.8+i*.55+.35,A.noise(.1,30,.03),.8)
    A.put(5.0,A.sweep(900,300,.5,.25),.6)
@story(8.0,c_t2)
def t2(t):
    s=Scene((24,20,46)); c=s.c; X,Y,cw,hh=90,620,150,38
    for d,n in enumerate('LMMGVS'):
        box(c,X+d*cw+6,Y,cw-12,24*hh,16,WHITE,.06); s.text(X+d*cw+cw/2,Y-40,n,46,WHITE)
    cols=[(72,219,190),(255,190,70),(150,130,255),(72,219,190),(255,190,70),(72,219,190)]
    for i,(d,st,du) in enumerate(SH):
        p=clamp((t-.8-i*.55)/.4)
        if p<=0: continue
        y=Y+st*hh-(1-p*p)*900
        box(c,X+d*cw+12,y,cw-24,du*hh,18,cols[i]); s.text(X+d*cw+cw/2,y+du*hh/2,'%d-%d'%(st,st+du),32,(24,20,46),1,True)
    if t>5.0:
        a=seg(t,5.0); rrect(c,X+2*cw,Y+5*hh,2*cw,16*hh,26); src(c,MAG,a); c.set_line_width(10); c.stroke()
    s.text(540,390,'Incastri di turni',80,WHITE,seg(t,.1)); s.text(540,490,'contano anche le ore in mezzo',44,(72,219,190),seg(t,.6))
    s.text(540,1620,'Tra le 20 e le 6 sono 10 ore',46,WHITE,seg(t,5.3))
    return s.done(light=True,y=1700,w=380)

CARDS=[('11','ore di riposo','consecutivo ogni 24'),('48','ore medie a settimana,','straordinario compreso'),('24','ore di riposo settimanale,','oltre alle 11 giornaliere')]
def c_t3(A):
    for i in range(3):
        for k in range(12): A.put(.6+i*1.6+k*.06, A.noise(.03,5,.006),1.0); 
        A.put(.6+i*1.6+.75, A.sweep(220,110,.12,.05),.9)
@story(8.0,c_t3)
def t3(t):
    s=Scene((18,18,20)); c=s.c
    for i,(num,l1,l2) in enumerate(CARDS):
        y=430+i*390; u=t-.6-i*1.6
        box(c,90,y,370,320,26,(40,40,46)); 
        if u>0:
            shown=num if u>.72 else '%02d'%((int(u/.06)*17+i*13)%100)
            s.text(275,y+160,shown,230,(255,214,10))
            s.text(510,y+130,l1,40,WHITE,seg(u,.7),False,'lm'); s.text(510,y+195,l2,40,WHITE,seg(u,.85),False,'lm')
        box(c,90,y+157,370,6,0,(18,18,20))
    s.text(540,350,'D.Lgs. 66/2003: 3 numeri',58,WHITE)
    s.text(540,1620,'I contratti possono prevedere deroghe',36,(170,170,180),seg(t,5.6))
    return s.done(light=True,y=1700,w=380)

# MERCOLEDI
def c_w1(A):
    for k in range(20): A.put(.6+k*.13, A.tone(220*2**(k/12),.09,.04,((1,1),(3,.33),(5,.2))),.5)
    A.put(3.5,A.sweep(400,120,.6,.3),.8)
@story(7.0,c_w1)
def w1(t):
    s=Scene((0,24,18)); c=s.c; G=(80,255,150)
    for y in range(0,H,8): box(c,0,y,W,2,0,(0,0,0),.35)
    p=min(.75,clamp((t-.6)/2.6))
    rrect(c,120,900,840,110,12); src(c,G); c.set_line_width(8); c.stroke()
    for i in range(int(p*20)): box(c,138+i*40.5,918,32,74,4,G)
    s.text(540,620,'CONTRATTO SANITÀ',66,G,1,True); s.text(540,710,'2025-2027',66,G,seg(t,.3),True)
    s.text(540,1090,'caricamento...' if t<3.5 else 'manca ancora un passaggio',44,G,1,True)
    s.text(540,1400,'A che punto è?',84,WHITE,seg(t,4.2)); s.text(540,1500,'Il reel alle 10:00',46,G,seg(t,4.7),True)
    return s.done(light=True)

def c_w2(A):
    for k in range(30): A.put(.5+2.6*(k/30)**1.7, A.tone(3100+(k%3)*200,.06,.012),.5)
    for i,fr in enumerate((1318,1760,2093)): A.put(3.2+i*.07, A.tone(fr,1.2,.35,((1,1),(2.4,.3))),.5)
@story(7.5,c_w2)
def w2(t):
    s=Scene(MAG); c=s.c
    for i in range(16):
        x=(i*281)%1000+40; y=((t*(140+i*9)+i*240)%2100)-100
        src(c,(255,190,60),.95); c.save(); c.translate(x,y); c.scale(abs(math.cos(t*3+i))*.9+.1,1); c.arc(0,0,42,0,7); c.fill(); c.restore()
    box(c,70,560,940,780,50,WHITE)
    v=int(round(209*out3((t-.5)/2.7)))
    s.text(540,690,'Aumento medio previsto',54,NAVY); s.text(540,920,'%d €'%v,290,NAVY)
    s.text(540,1130,'lordi al mese, dal 2027',56,MAG,seg(t,3.2))
    s.text(540,1240,'comparto Sanità pubblica',38,NAVY,seg(t,3.5),True)
    s.text(540,1460,'Vale dopo la firma definitiva',48,WHITE,seg(t,4.4))
    return s.done(light=True,y=1640)

ROWS=['Stipendio tabellare','Indennità','Arretrati']
def c_w3(A):
    for i in range(3): A.put(1.2+i*1.1, A.noise(.5,12,.3)*np.sin(np.linspace(0,3.14,int(SR*.5))),1.0); A.put(1.65+i*1.1,A.tone(1500+i*200,.1,.02),.4)
    A.put(4.8,A.tone(660,.3,.1),.6); A.put(5.0,A.tone(880,.6,.2),.6)
@story(7.5,c_w3)
def w3(t):
    s=Scene((214,226,240)); c=s.c
    box(c,112,532,880,900,20,NAVY,.15); box(c,100,520,880,900,20,WHITE)
    s.text(160,610,'CEDOLINO',52,NAVY,1,True,'lm'); box(c,160,660,760,6,0,NAVY)
    for i,r in enumerate(ROWS):
        y=800+i*190; p=clamp((t-1.2-i*1.1)/.5)
        box(c,150,y-48,720*p,96,14,(255,230,70))
        s.text(170,y,r,56,NAVY,1,False,'lm'); box(c,170,y+80,740,3,0,NAVY,.15)
    s.text(540,330,'Quale voce controlli',68,NAVY,seg(t,.1)); s.text(540,420,'per prima?',68,MAG,seg(t,.5))
    s.text(540,1540,'Rispondi a questa storia',52,NAVY,seg(t,4.8))
    return s.done(y=1650)
