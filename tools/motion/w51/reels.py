from kit import *
R={}
# --- martedi: chat del turno
MSG=[(.4,0,'Domani chi apre alle 6?',None),(2.4,1,'Io stasera stacco alle 20.',None),(4.6,1,'Vengo comunque?',None),
 (6.6,0,'Sono 10 ore di stacco.',None),(9.0,2,'D.Lgs. 66/2003: 11 ore di riposo','consecutivo ogni 24.'),
 (13.0,2,'I contratti collettivi possono','prevedere deroghe: controlla il tuo.'),(17.0,1,'E a settimana?',None),
 (18.8,2,'In media non oltre 48 ore,','straordinario compreso.'),(22.4,0,'Lo giro a chi fa i turni.',None)]
def bubble_h(m): return 190 if m[3] else 130
def chat(t):
    s=Scene((13,17,23)); c=s.c
    for i in range(160): src(c,WHITE,.04); c.arc((i*467)%1080,(i*829)%1920,4,0,7); c.fill()
    shown=[m for m in MSG if t>=m[0]]
    total=sum(bubble_h(m)+34 for m in shown)
    y=560-max(0,total-1060)
    if len(shown)>1:
        last=bubble_h(shown[-1])+34; y+= (1-out3((t-shown[-1][0])/.3))*min(last,max(0,total-1060))
    for at,who,l1,l2 in shown:
        h=190 if l2 else 130; p=back((t-at)/.35); w=max(f(44).getlength(l1),f(44).getlength(l2 or ''))+90
        x={0:70,1:1010-w,2:70}[who]; col={0:(38,46,58),1:(28,102,90),2:WHITE}[who]
        c.save(); c.translate(x+w/2,y+h/2); c.scale(.85+.15*p,.85+.15*p); c.translate(-x-w/2,-y-h/2); box(c,x,y,w,h,40,col); c.restore()
        ink=NAVY if who==2 else WHITE
        if y<505: y+=h+34; continue
        s.text(x+45,y+(65 if not l2 else 64),l1,44,ink,p,False,'lm')
        if l2: s.text(x+45,y+128,l2,44,ink,p,False,'lm')
        y+=h+34
    nxt=next((m for m in MSG if m[0]>t),None)
    if nxt and nxt[0]-t<1.1:
        x=70 if nxt[1]!=1 else 850; box(c,x,min(y,1620),160,80,40,(38,46,58))
        for k in range(3): src(c,WHITE,.35+.65*max(0,math.sin(t*9-k))); c.arc(x+45+k*35,min(y,1620)+40,10,0,7); c.fill()
    box(c,0,0,W,500,0,(20,27,36)); box(c,0,500,W,3,0,(72,219,190),.6)
    s.text(540,385,'Turni in laboratorio',60,WHITE); s.text(540,455,'chat del reparto',34,(72,219,190),1,True)
    if t>24.0:
        a=seg=out3((t-24)/.4); box(c,0,503,W,H,0,(13,17,23),a)
        s.T=s.T[:2]
        s.text(540,850,'Il riposo',110,WHITE,a); s.text(540,985,'non è un favore.',92,(72,219,190),a)
        s.text(540,1200,'Mandalo al collega',54,WHITE,out3((t-25)/.4)); s.text(540,1275,'che fa i turni.',54,WHITE,out3((t-25)/.4))
        s.text(540,1450,'Fonte: D.Lgs. 66/2003',36,(150,160,175),a,True)
    return s.done(light=True,y=170)
A=Audio(27.5,5)
for at,who,l1,l2 in MSG:
    if at>1: 
        for k in range(int(9)): A.put(at-.95+k*.1+A.r.random()*.03, A.noise(.02,3,.004),.35)
    fr={0:587,1:784,2:440}[who]
    A.put(at,A.sweep(fr,fr*1.5,.09,.04),.8); A.put(at+.08,A.tone(fr*1.5,.3,.08,((1,1),(2,.25))),.5)
for i,fr in enumerate((392,494,587,784)): A.put(24+i*.14,A.tone(fr,2.2,.7,((1,1),(2,.3),(4,.1))),.4)
R['reel_turni']=(27.5,chat,A)

# --- mercoledi: tracciamento del contratto
STOPS=[(2.0,'29 LUGLIO','Ipotesi firmata','ARAN e sindacati','ok'),(6.0,'3 DICEMBRE','Ok del Governo','parere favorevole, con condizioni','ok'),
 (10.0,'ADESSO','Corte dei conti','manca la certificazione','now'),(14.0,'POI','Firma definitiva','all\'ARAN','no'),(18.0,'DOPO','Arretrati in busta','data non ancora certa','no')]
SY=[600,810,1020,1230,1440]
def track(t):
    s=Scene(NAVY); c=s.c
    for i in range(14): src(c,WHITE,.05); c.set_line_width(26); c.move_to(-50,i*190+40); c.curve_to(300,i*190-120,700,i*190+200,1130,i*190); c.stroke()
    pos=SY[0]-150
    for i,st in enumerate(STOPS[:3]):
        k=out3((t-st[0]+1.2)/1.2); prev=SY[i-1] if i else SY[0]-90
        if k>0: pos=prev+(SY[i]-prev)*k
    box(c,146,560,8,880,4,WHITE,.2); box(c,143,560,14,max(0,pos-560),7,MAG)
    for i,(at,tag,l1,l2,state) in enumerate(STOPS):
        a=out3((t-at)/.4); y=SY[i]; on=t>=at
        col={'ok':(46,204,140),'now':(246,190,60),'no':(110,125,180)}[state] if on else (60,74,130)
        if state=='now' and on:
            ph=(t*1.1)%1; src(c,col,1-ph); c.set_line_width(8); c.arc(150,y,40+50*ph,0,7); c.stroke()
        src(c,col); c.arc(150,y,38,0,7); c.fill()
        if state=='ok' and on: src(c,NAVY); c.set_line_width(10); c.move_to(132,y); c.line_to(146,y+14); c.line_to(170,y-13); c.stroke()
        if a>0:
            box(c,235+(1-a)*300,y-85,775,170,28,WHITE,a*(1 if state!='no' else .9))
            s.text(275,y-48,tag,30,MAG,a,True,'lm'); s.text(275,y+4,l1,54,NAVY,a,False,'lm'); s.text(275,y+54,l2,34,(80,90,130),a,False,'lm')
    if t<22:   # pacco
        c.save(); c.translate(150,pos-2+6*math.sin(t*8)); c.rotate(.08*math.sin(t*5))
        box(c,-52,-48,104,96,14,(214,160,96)); box(c,-10,-48,20,96,0,MAG); c.restore()
    s.text(540,370,'Il tuo contratto',76,WHITE); s.text(540,455,'è in viaggio',76,(246,190,60))
    s.text(540,1600,'Comparto Sanità pubblica 2025-2027',36,(190,200,240),1,True); s.text(540,1655,'aggiornato al 13 dicembre 2026',30,(190,200,240),1,True)
    if t>22.5:
        a=out3((t-22.5)/.4); box(c,0,0,W,H,0,NAVY,a*.97); s.T=[]
        s.text(540,760,'La firma',116,WHITE,a); s.text(540,895,'non c\'è ancora.',96,(246,190,60),a)
        s.text(540,1120,'Cosa vuoi che controlliamo?',54,WHITE,out3((t-23.3)/.4)); s.text(540,1200,'Scrivilo nei commenti.',54,WHITE,out3((t-23.3)/.4))
    return s.done(light=True,y=180)
B=Audio(26.5,9)
for st in STOPS:
    at=st[0]
    for k in range(18): B.put(at-1.1+k*.06, B.sweep(70+k*5,60+k*5,.06,.05),.45)
    if st[4]=='ok': B.put(at,B.tone(988,.5,.14,((1,1),(2,.3))),.6); B.put(at+.14,B.tone(1319,.8,.22),.6)
    elif st[4]=='now':
        for k in range(3): B.put(at+k*.9,B.tone(698,.4,.1,((1,1),(3,.4))),.6); B.put(at+k*.9+.18,B.tone(698,.4,.1),.35)
    else: B.put(at,B.tone(294,.5,.12,((1,1),(2,.5))),.8)
    B.put(at,B.noise(.25,9,.05),.6)
B.put(22.5,B.sweep(500,80,1.0,.45),.8); B.put(23.3,B.tone(523,2,.6,((1,1),(2,.3))),.6)
R['reel_contratto']=(26.5,track,B)
