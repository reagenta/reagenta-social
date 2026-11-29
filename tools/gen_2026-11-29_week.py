import pathlib, html, sys
from playwright.sync_api import sync_playwright
F="file:///home/claude/social-build/node_modules/@fontsource"
P="file:///home/claude/social-build/prod"
OUT=pathlib.Path("/home/claude/reagenta-social/img/2026-11-29"); OUT.mkdir(parents=True,exist_ok=True)
TMP=pathlib.Path("/home/claude/social-build/out"); TMP.mkdir(exist_ok=True)
TH={
 'white':dict(bg='#fff',fg='#4A5478',h='#0C1633',em='#FF2E5B',eye='#4A5478',wm='#0C1633',sub='#FF2E5B',line='#EEF0F8',cnt='#7079A0',card='#F4F6FC',cardfg='#0C1633'),
 'soft':dict(bg='#F4F6FC',fg='#4A5478',h='#0C1633',em='#FF2E5B',eye='#4A5478',wm='#0C1633',sub='#FF2E5B',line='#E1E5F3',cnt='#7079A0',card='#fff',cardfg='#0C1633'),
 'navy':dict(bg='#0C1633',fg='#C9D0EC',h='#fff',em='#FF2E5B',eye='#C9D0EC',wm='#fff',sub='#FF6E8E',line='rgba(255,255,255,.18)',cnt='#C9D0EC',card='#fff',cardfg='#0C1633'),
 'mag':dict(bg='#FF2E5B',fg='#0C1633',h='#fff',em='#0C1633',eye='#0C1633',wm='#0C1633',sub='#0C1633',line='rgba(12,22,51,.25)',cnt='#0C1633',card='#fff',cardfg='#0C1633'),
}
CSS=f"""
@font-face{{font-family:'SG';font-weight:700;src:url('{F}/space-grotesk/files/space-grotesk-latin-700-normal.woff2')}}
@font-face{{font-family:'PS';font-weight:400;src:url('{F}/ibm-plex-sans/files/ibm-plex-sans-latin-400-normal.woff2')}}
@font-face{{font-family:'PS';font-weight:600;src:url('{F}/ibm-plex-sans/files/ibm-plex-sans-latin-600-normal.woff2')}}
@font-face{{font-family:'PM';font-weight:600;src:url('{F}/ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2')}}
*{{box-sizing:border-box;margin:0}}
body{{background:var(--bg);font-family:'PS';color:var(--fg);position:relative;overflow:hidden}}
.wrap{{position:absolute;left:80px;right:80px;display:flex;flex-direction:column}}
.head{{display:flex;align-items:center;gap:20px;padding-bottom:26px;border-bottom:2px solid var(--line)}}
.mark{{width:76px;height:76px}}
.wm{{font-family:'SG';font-weight:700;font-size:56px;color:var(--wm);line-height:1}}
.sub{{font-family:'PM';font-weight:600;font-size:15px;letter-spacing:.32em;color:var(--sub);margin-top:8px}}
.cnt{{margin-left:auto;font-family:'PM';font-weight:600;font-size:24px;letter-spacing:.2em;color:var(--cnt)}}
.eye{{display:flex;align-items:center;gap:18px;margin-top:50px;font-family:'PM';font-weight:600;font-size:24px;letter-spacing:.3em;color:var(--eye);text-transform:uppercase}}
.eye i{{display:block;width:48px;height:4px;background:var(--em)}}
h1{{font-family:'SG';font-weight:700;letter-spacing:-.02em;color:var(--h);margin-top:26px;line-height:1.04}}
h1 em{{font-style:normal;color:var(--em)}}
p{{font-size:38px;line-height:1.42;margin-top:26px}}
.num{{font-family:'SG';font-weight:700;line-height:.9;color:var(--em);letter-spacing:-.04em}}
.cardx{{background:var(--card);border-radius:34px;padding:42px 50px;color:var(--cardfg)}}
.cardx small{{display:block;font-family:'PM';font-weight:600;font-size:20px;letter-spacing:.25em;color:#FF2E5B;margin-bottom:14px;text-transform:uppercase}}
.cardx p{{margin-top:0;font-size:38px;font-weight:600;line-height:1.38;color:var(--cardfg)}}
.ph{{background:#fff;border-radius:34px;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.ph img{{max-width:100%;max-height:100%;object-fit:contain}}
.nav{{border-radius:34px;background:#0C1633;position:relative;overflow:hidden;padding:42px 56px;color:#C9D0EC}}
.nav:after{{content:'';position:absolute;right:0;top:0;bottom:0;width:70px;background:repeating-linear-gradient(to bottom,rgba(255,46,91,.28) 0 3px,transparent 3px 8px)}}
.pill{{align-self:flex-start;background:#0C1633;color:#fff;font-family:'PM';font-weight:600;font-size:26px;letter-spacing:.24em;padding:28px 44px;border-radius:100px;text-transform:uppercase}}
.pill.w{{background:#fff;color:#0C1633}} .pill.m{{background:#FF2E5B;color:#fff}}
.chip{{display:inline-block;border-radius:100px;padding:18px 28px;font-family:'PM';font-weight:600;font-size:23px;letter-spacing:.1em;text-transform:uppercase}}
.lab{{font-family:'PM';font-weight:600;font-size:22px;letter-spacing:.28em;text-transform:uppercase;color:var(--eye)}}
"""
def mark():
    s=''.join(f'<rect y="{i*10}" width="100" height="5" fill="#FF2E5B"/>' for i in range(10))
    return f'<svg class="mark" viewBox="0 0 100 100"><defs><clipPath id="c"><rect width="100" height="100" rx="30"/></clipPath></defs><g clip-path="url(#c)"><rect width="100" height="100" fill="#0E2156"/>{s}</g></svg>'
def head(cnt=""):
    return f'<div class="head">{mark()}<div><div class="wm">Reagenta</div><div class="sub">CLINICAL SOLUTIONS</div></div><div class="cnt">{cnt}</div></div>'
def eye(t): return f'<div class="eye"><i></i>{t}</div>'
ARROW='<svg width="34" height="26" viewBox="0 0 34 26" style="margin-left:14px;vertical-align:-3px"><path d="M2 13h28M20 3l10 10-10 10" fill="none" stroke="#FF2E5B" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def scorri(cls=''): return f'<div class="pill {cls}" style="margin-top:auto">SCORRI{ARROW}</div>'
def ph(n,w,h,bg='#fff',pad=14,extra=''):
    return f'<div class="ph" style="width:{w}px;height:{h}px;background:{bg};{extra}"><img src="{P}/{n}.png" style="padding:{pad}px"></div>'
def big(t,sz=140,mt=60): return f'<h1 style="font-size:{sz}px;margin-top:{mt}px">{t}</h1>'
POST=(1080,1350,72,72); STORY=(1080,1920,250,250)
items={}
def add(name,size,theme,inner): items[name]=(size,theme,inner)
def S(name,theme,inner): add(name,STORY,theme,inner)


def vv(t): return ';'.join(f'--{k}:{x}' for k,x in TH[t].items())
def chips(lst,bg='#0C1633',fg='#fff'):
    return ''.join(f'<span class="chip" style="background:{bg};color:{fg}">{t}</span>' for t in lst)
def flow(k,steps):
    r=''
    for j,(t,d) in enumerate(steps):
        if j==k:
            r+=f'<div style="display:flex;align-items:stretch;margin-top:20px;border-radius:30px;overflow:hidden;background:#0E2156;border:2px solid rgba(255,255,255,.18)"><div style="width:22px;background:#FF2E5B"></div><div style="padding:30px 36px"><div class="lab" style="color:#FF6E8E">Passaggio {j+1}</div><div style="font-family:SG;font-weight:700;font-size:62px;color:#fff;line-height:1.05;margin-top:8px">{t}</div></div></div>'
        else:
            r+=f'<div style="display:flex;align-items:center;gap:22px;margin-top:20px;padding:20px 36px;border-radius:30px;background:rgba(255,255,255,.06)"><div style="font-family:SG;font-weight:700;font-size:44px;color:#7079A0">0{j+1}</div><div style="font-family:SG;font-weight:700;font-size:44px;color:#7079A0">{t}</div></div>'
    return r
# ================= FEED =================
POSTS=[]
# F1 Lun 10 carosello 6 navy - flusso in passi
n='feed-lun-10-esame-feci'
st=[("Valutazione fisica","Il sistema integra la valutazione fisica del campione."),("Microscopia digitale","Gli elementi corpuscolati vengono riconosciuti e classificati con l'elaborazione delle immagini."),("Test chimici e immunologici","Test compatibili nello stesso flusso, secondo la configurazione disponibile."),("Revisione dell'operatore","Preparazione, acquisizione e gestione dei risultati sono automatizzate. La revisione resta all'operatore.")]
add(f'{n}-1',POST,'navy',head("1/6")+eye("Per il laboratorio")+'<h1 style="font-size:132px;margin-top:34px">Esame delle feci in <em>un solo flusso.</em></h1><div style="display:flex;justify-content:center;margin-top:34px">'+ph('ave562',440,440,'#fff',10)+'</div>'+scorri('m'))
for i,k in enumerate(range(4),2):
    add(f'{n}-{i}',POST,'navy',head(f"{i}/6")+eye("Come funziona in 4 passi")+f'<h1 style="font-size:88px;margin-top:22px">{["Si parte dalla <em>valutazione fisica.</em>","Poi la <em>microscopia digitale.</em>","Poi i <em>test chimici e immunologici.</em>","Infine <em>decide l\'operatore.</em>"][k]}</h1><div style="margin-top:10px">{flow(k,st)}</div><p style="font-size:40px;line-height:1.35;margin-top:auto;color:#fff">{st[k][1]}</p>')
add(f'{n}-6',POST,'navy',head("6/6")+eye("AVE-562")+'<h1 style="font-size:100px;margin-top:30px">Installazione e formazione <em>con il nostro team.</em></h1><div class="nav" style="margin-top:30px;background:#0E2156;display:flex;align-items:center;gap:30px;padding:30px 90px 30px 30px">'+ph('ave562',300,300,'#fff',8)+'<p style="margin:0;color:#fff;font-weight:600;font-size:36px;line-height:1.35">Analizzatore automatico per l\'esame delle feci. Prodotto per uso professionale.</p></div><div class="pill m" style="margin-top:auto">SALVA IL POST PER DOPO</div>')

# F2 Lun 18 white - domanda + griglia 2x2
g=''.join(f'<div style="flex:1 1 44%;background:#F4F6FC;border-radius:30px;padding:26px 30px"><div style="font-family:SG;font-weight:700;font-size:52px;color:#FF2E5B;line-height:1">{a}</div><div style="font-family:SG;font-weight:700;font-size:40px;color:#0C1633;line-height:1.08;margin-top:8px">{b}</div></div>' for a,b in [("01","Preparazione del campione"),("02","Microscopia"),("03","Test immunologici"),("04","Refertazione")])
add('feed-lun-18-domanda-feci',POST,'white',head()+eye("Domanda di mestiere")+'<h1 style="font-size:104px;margin-top:34px">Quale passaggio dell\'esame delle feci vi <em>porta via più tempo?</em></h1><div style="display:flex;flex-wrap:wrap;gap:20px;margin-top:36px">'+g+'</div><div class="pill" style="margin-top:auto">RISPONDI NEI COMMENTI</div>')

# F3 Mar 10 magenta - foto grande + callout
add('feed-mar-10-strep-a',POST,'mag',head()+eye("Per farmacia e ambulatorio")+'<h1 style="font-size:96px;margin-top:24px">Tampone faringeo: risultato <em style="color:#fff">in 5 minuti.</em></h1><div style="display:flex;justify-content:center;margin-top:30px">'+ph('strep',800,420,'#fff',8)+'</div><div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:28px">'+chips(["20 test","Lettura visiva","CE","Uso prof."],'#fff','#0C1633')+'</div><p style="font-size:28px;margin-top:18px;color:#0C1633;font-weight:600">Prestazioni e limiti: vedi le istruzioni per l\'uso. Interpretazione al medico.</p><div class="pill" style="margin-top:auto">DETTAGLI SU REAGENTA.IT</div>')

# F4 Mar 18 split verticale navy | bianco
def page_split_v():
    vn=vv('navy'); vw=vv('white')
    L=f'<div style="position:absolute;left:0;top:0;bottom:150px;width:680px;background:#0C1633;{vn}"><div style="position:absolute;left:64px;right:40px;top:72px;bottom:40px;display:flex;flex-direction:column"><div class="head" style="border-bottom:2px solid rgba(255,255,255,.18)">{mark()}<div><div class="wm" style="font-size:46px">Reagenta</div><div class="sub" style="font-size:12px">CLINICAL SOLUTIONS</div></div></div>{eye("Ospedali")}<h1 style="font-size:80px;margin-top:20px">Siringa monouso, <em>sterile</em> e senza lattice.</h1><div style="display:flex;flex-direction:column;gap:12px;margin-top:34px;align-items:flex-start"><span class="chip" style="background:#fff;color:#0C1633">5 ml · conf. 100 pezzi</span><span class="chip" style="background:#fff;color:#0C1633">BD Emerald · con ago</span><span class="chip" style="background:#FF2E5B;color:#fff">30% di materiale in meno*</span></div><p style="font-size:24px;margin-top:auto;color:#C9D0EC">*rispetto ad altre siringhe, come da scheda prodotto.</p></div></div>'
    R=f'<div style="position:absolute;left:680px;right:0;top:0;bottom:150px;background:#F4F6FC;display:flex;align-items:center;justify-content:center"><img src="{P}/siringa.png" style="width:340px;border-radius:30px"></div>'
    B='<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:#FF2E5B;display:flex;align-items:center;justify-content:center;font-family:PM;font-weight:600;font-size:30px;letter-spacing:.2em;color:#fff">RICHIEDI UNA QUOTAZIONE SU REAGENTA.IT</div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{width:1080px;height:1350px;background:#fff}}</style></head><body>{L}{R}{B}</body></html>'
add('feed-mar-18-siringa-emerald',POST,'splitv','')

# F5 Mer 10 carosello 6 white - case study Campanialab
n='feed-mer-10-campanialab'
add(f'{n}-1',POST,'white',head("1/6")+eye("Case study · Camposano")+'<h1 style="font-size:112px;margin-top:30px">Un centro d\'eccellenza, <em>due sistemi complementari.</em></h1><div style="display:flex;gap:26px;justify-content:center;margin-top:34px">'+ph('ave562',420,420,'#F4F6FC',10)+ph('reagentapro',420,420,'#F4F6FC',10)+'</div>'+scorri())
add(f'{n}-2',POST,'white',head("2/6")+eye("Il centro")+'<h1 style="font-size:104px;margin-top:30px">Consorzio <em>Campanialab,</em> Camposano.</h1><div class="cardx" style="margin-top:auto"><small>Case study 2026</small><p style="font-size:42px">Installazione, validazione, corso di formazione e conferenza presso il centro d\'eccellenza Campanialab.</p></div>')
add(f'{n}-3',POST,'white',head("3/6")+eye("Sistema 1")+'<h1 style="font-size:96px;margin-top:26px">AVE-562 per l\'<em>automazione</em> e la parassitologia.</h1><div style="display:flex;justify-content:center;margin-top:26px">'+ph('ave562',440,440,'#F4F6FC',10)+'</div><div class="cardx" style="margin-top:auto"><p style="font-size:36px">Analizzatore automatico per l\'esame delle feci: microscopia digitale ed elaborazione delle immagini.</p></div>')
add(f'{n}-4',POST,'white',head("4/6")+eye("Sistema 2")+'<h1 style="font-size:96px;margin-top:26px">Reagenta Pro: letture <em>quantitative</em> da banco.</h1><div style="display:flex;justify-content:center;margin-top:26px">'+ph('reagentapro',440,440,'#F4F6FC',10)+'</div><div class="cardx" style="margin-top:auto"><p style="font-size:36px">Soluzioni quantitative automatiche per la lettura di FOB, calprotectina e H. pylori.</p></div>')
rows=''.join(f'<div style="display:flex;align-items:center;gap:26px;margin-top:22px;background:#F4F6FC;border-radius:30px;padding:26px 36px"><div style="width:76px;height:76px;border-radius:50%;background:#FF2E5B;flex:none;display:flex;align-items:center;justify-content:center"><svg width="40" height="40" viewBox="0 0 40 40"><path d="M8 21l8 8 16-17" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div style="font-family:SG;font-weight:700;font-size:58px;color:#0C1633;line-height:1">{t}</div></div>' for t in ["Installazione","Validazione","Corso di formazione","Conferenza"])
add(f'{n}-5',POST,'white',head("5/6")+eye("Il percorso")+'<h1 style="font-size:98px;margin-top:26px">Dall\'installazione <em>alla conferenza.</em></h1><div style="margin-top:16px">'+rows+'</div>')
add(f'{n}-6',POST,'white',head("6/6")+eye("Per il tuo laboratorio")+'<h1 style="font-size:112px;margin-top:30px">Vuoi un progetto <em>su misura?</em></h1><div class="nav" style="margin-top:34px"><p style="margin:0;color:#fff;font-weight:600;font-size:40px;line-height:1.4;padding-right:50px">Raccontaci le esigenze del tuo laboratorio.<br><span style="color:#FF6E8E">081 8045042 · ordini@reagenta.it</span></p></div><div class="pill m" style="margin-top:auto">RICHIEDI UNA QUOTAZIONE SU REAGENTA.IT</div>')

# F6 Mer 18 soft - nav card con foto a destra
add('feed-mer-18-open-day-salerno',POST,'soft',head()+eye("Per la farmacia · Salerno")+'<h1 style="font-size:88px;margin-top:22px">Open day in farmacia: <em>una giornata intera di test.</em></h1><div class="nav" style="margin-top:36px;display:flex;align-items:center;gap:30px;padding:30px 84px 30px 44px"><div style="color:#fff;flex:1"><div class="lab" style="color:#FF6E8E;font-size:18px">Farmacia Verdi Mercatale</div><div style="font-size:30px;line-height:1.36;color:#fff;font-weight:600;margin-top:14px">Dimostrazione dal vivo di Reagenta Pro, con formazione del personale e assistenza tecnica in 24–48 ore.</div></div>'+ph('reagentapro',300,300,'#fff',8)+'</div><div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:26px">'+chips(["Salerno 2026","Formazione","Assistenza 24–48 h"])+'</div><div class="pill m" style="margin-top:auto">CHIAMA LO 081 8045042</div>')

# F7 Gio 10 carosello 5 mito/fatto - metà navy / metà magenta
n='feed-gio-10-mito-hpylori'
def mito(i,m,f):
    top=f'<div style="position:absolute;left:0;right:0;top:0;height:690px;background:#0C1633;{vv("navy")}"><div class="wrap" style="top:72px;bottom:0">{head(f"{i}/5")}<div class="lab" style="color:#FF6E8E;margin-top:44px">Mito</div><div style="font-family:SG;font-weight:700;font-size:100px;line-height:1.05;color:#fff;margin-top:14px">{m}</div></div></div>'
    bot=f'<div style="position:absolute;left:0;right:0;top:690px;bottom:0;background:#FF2E5B"><div class="wrap" style="top:64px;bottom:72px"><div class="lab" style="color:#0C1633">Fatto</div><div style="font-family:SG;font-weight:700;font-size:80px;line-height:1.08;color:#fff;margin-top:14px">{f}</div></div></div>'
    return top+bot
add(f'{n}-1',POST,'navy',head("1/5")+eye("Mito o fatto?")+'<h1 style="font-size:104px;margin-top:30px">«Per leggere un test rapido serve <em>sempre uno strumento.»</em></h1><div style="display:flex;justify-content:center;margin-top:34px">'+ph('hpylori',780,500,'#fff',14)+'</div>'+scorri('m'))
for i,(m,f) in enumerate([("Serve sempre uno strumento di lettura.","Il test H. pylori antigene su feci si legge a vista: nessuna strumentazione richiesta."),("Il risultato arriva dopo ore.","Lettura in 5 minuti, secondo le istruzioni per l'uso."),("Va tenuto in frigorifero.","Per questo test: conservazione a 2–30 °C, shelf life 24 mesi.")],2):
    add(f'{n}-{i}',POST,'raw','RAW'+mito(i,m,f))
add(f'{n}-5',POST,'navy',head("5/5")+eye("Da ricordare")+'<h1 style="font-size:100px;margin-top:30px">Il risultato si legge <em>insieme al medico.</em></h1><div class="nav" style="margin-top:30px;background:#0E2156"><p style="margin:0;color:#fff;font-weight:600;font-size:36px;line-height:1.4;padding-right:50px">Test rapido H. pylori antigene su feci · 25 test per kit · CE · uso professionale.</p></div><div class="pill m" style="margin-top:auto">SALVA IL POST PER DOPO</div>')

# F8 Gio 18 mag - griglia contenuti FOB
cg=''.join(f'<div style="flex:1 1 44%;background:#fff;border-radius:28px;padding:24px 28px;display:flex;gap:18px;align-items:center"><div style="font-family:SG;font-weight:700;font-size:58px;color:#FF2E5B;line-height:1">{a}</div><div style="font-family:SG;font-weight:700;font-size:32px;color:#0C1633;line-height:1.1">{b}</div></div>' for a,b in [("25","dispositivi test"),("2","provette con tampone"),("3","flaconcini con tampone reagente"),("4","istruzioni per l'uso")])
add('feed-gio-18-scatola-fob',POST,'mag',head()+eye("Dentro la confezione")+'<h1 style="font-size:88px;margin-top:22px">Cosa c\'è nella scatola del <em style="color:#fff">test FOB?</em></h1><div style="display:flex;justify-content:center;margin-top:22px">'+ph('fob',700,320,'#fff',8)+'</div><div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:22px">'+cg+'</div><div class="pill" style="margin-top:auto;padding:22px 40px;font-size:24px">SALVA IL POST PER DOPO</div>')

# F9 Ven 10 soft - numero eroe + foto
add('feed-ven-10-calprotectina-5min',POST,'soft',head()+eye("Per il laboratorio")+'<div class="num" style="font-size:270px;margin-top:30px">5 min</div><h1 style="font-size:84px;margin-top:12px">Calprotectina fecale, <em>lettura visiva.</em></h1><div style="display:flex;gap:28px;align-items:center;margin-top:26px">'+ph('calpro',520,340,'#fff',6)+'<div style="display:flex;flex-direction:column;gap:12px;align-items:flex-start">'+chips(["10 test","Lettura visiva","CE · uso prof."])+'</div></div><div class="pill m" style="margin-top:auto">RICHIEDI UNA QUOTAZIONE SU REAGENTA.IT</div>')

# F10 Ven 18 navy - contatti
def ic(k):
    s={'tel':'<path d="M14 10l8 2-3 9c4 8 10 14 18 18l9-3 2 8c-14 6-34-14-34-34z" fill="none" stroke="#FF2E5B" stroke-width="5" stroke-linejoin="round"/>',
       'mail':'<rect x="6" y="14" width="52" height="36" rx="6" fill="none" stroke="#FF2E5B" stroke-width="5"/><path d="M8 18l24 20 24-20" fill="none" stroke="#FF2E5B" stroke-width="5" stroke-linejoin="round"/>',
       'web':'<circle cx="32" cy="32" r="24" fill="none" stroke="#FF2E5B" stroke-width="5"/><path d="M8 32h48M32 8c-12 14-12 34 0 48M32 8c12 14 12 34 0 48" fill="none" stroke="#FF2E5B" stroke-width="4"/>'}[k]
    return f'<svg width="76" height="76" viewBox="0 0 64 64">{s}</svg>'
def crow(k,a,b): return f'<div style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:30px;padding:20px 38px;margin-top:16px">{ic(k)}<div><div class="lab" style="color:#7079A0">{a}</div><div style="font-family:SG;font-weight:700;font-size:54px;color:#0C1633;line-height:1.1;margin-top:6px">{b}</div></div></div>'
add('feed-ven-18-parliamone',POST,'navy',head()+eye("Parliamone")+'<h1 style="font-size:90px;margin-top:24px">Hai un laboratorio o <em>una farmacia?</em> Raccontaci come lavori.</h1><div style="margin-top:18px">'+crow('tel','Telefono · lun–ven 8:30–18:00','081 8045042')+crow('mail','Email','ordini@reagenta.it')+crow('web','Sito e quotazioni','reagenta.it')+'</div><div class="pill m" style="margin-top:auto">SCRIVICI IN DM</div>')

# ================= STORIES =================
SPILL=lambda t,c='m':f'<div class="pill {c}" style="margin-top:auto">{t}</div>'
# LUN
S('story-lun-0850','soft',head()+eye("Domanda del giorno")+big('Quanto tempo vi porta via <em>l\'esame delle feci?</em>',120,60)+'<p style="font-size:46px;margin-top:40px">Alle 10:00: il flusso in 4 passaggi.</p>'+SPILL('DETTAGLI NEL POST'))
S('story-lun-1310','navy',head()+eye("Numero del giorno")+'<div class="num" style="font-size:300px;margin-top:40px;white-space:nowrap">3 in 1</div>'+big('AVE-562: valutazione fisica, microscopia, <em>test integrati.</em>',84,10)+'<div style="display:flex;justify-content:center;margin-top:34px">'+ph('ave562',480,480,'#fff',10)+'</div>'+SPILL('DETTAGLI SU REAGENTA.IT'))
S('story-lun-1730','mag',head()+eye("Alle 18:00")+big('Quale passaggio vi fa <em>perdere più tempo?</em>',124,70)+'<p style="font-size:46px;font-weight:600">Preparazione, microscopia, test o refertazione? Rispondi nel post.</p>'+SPILL('RISPONDI NEL POST','')) 
# MAR
S('story-mar-0850','white',head()+eye("Domanda del giorno")+big('Tampone faringeo: quanto aspettate <em>il risultato?</em>',112,70)+'<p style="font-size:46px;margin-top:40px">Alle 10:00: un test rapido da 5 minuti.</p>'+SPILL('DETTAGLI NEL POST'))
S('story-mar-1310','navy',head()+eye("Numero del giorno")+'<div class="num" style="font-size:230px;margin-top:30px">20</div>'+big('test per confezione <em>Strep A.</em>',96,4)+'<div style="display:flex;justify-content:center;margin-top:28px">'+ph('strep',460,460,'#fff',8)+'</div><p style="font-size:36px;margin-top:22px">Lettura visiva · CE · uso professionale.</p>'+SPILL('DETTAGLI SU REAGENTA.IT'))
S('story-mar-1730','soft',head()+eye("Alle 18:00")+big('Una siringa con <em>30% di materiale in meno.</em>',100,30)+'<div style="display:flex;justify-content:center;margin-top:30px">'+ph('siringa',520,600,'#fff',14)+'</div><p style="font-size:36px;margin-top:26px">BD Emerald, monouso, sterile. Dato da scheda prodotto.</p>'+SPILL('DETTAGLI NEL POST'))
# MER
S('story-mer-0850','mag',head()+eye("Caso sul campo")+big('Un centro d\'eccellenza, <em style="color:#fff">due sistemi.</em>',116,50)+'<div style="display:flex;gap:24px;justify-content:center;margin-top:36px">'+ph('ave562',440,440,'#fff',8)+ph('reagentapro',440,440,'#fff',8)+'</div><p style="font-size:44px;font-weight:600;margin-top:34px">Campanialab, Camposano. Alle 10:00 il caso.</p>'+SPILL('DETTAGLI NEL POST',''))
def lrow(t): return f'<div style="display:flex;align-items:center;gap:26px;background:#F4F6FC;border-radius:30px;padding:22px 34px;margin-top:16px"><div style="width:20px;height:20px;border-radius:50%;background:#FF2E5B;flex:none"></div><div style="font-family:SG;font-weight:700;font-size:50px;color:#0C1633">{t}</div></div>'
S('story-mer-1310','white',head()+eye("Dietro le quinte")+big('Quattro tappe, <em>un solo percorso.</em>',108,30)+'<div style="margin-top:14px">'+''.join(lrow(t) for t in ["Installazione","Validazione","Corso di formazione","Conferenza"])+'</div><div style="display:flex;justify-content:center;margin-top:26px">'+ph('reagentapro',360,360,'#F4F6FC',8)+'</div>'+SPILL('DETTAGLI NEL POST'))
S('story-mer-1730','navy',head()+eye("Alle 18:00")+big('Open day in farmacia, <em>a Salerno.</em>',112,34)+'<div style="display:flex;justify-content:center;margin-top:34px">'+ph('reagentapro',580,580,'#fff',8)+'</div><p style="font-size:42px;margin-top:30px">Farmacia Verdi Mercatale: dimostrazione dal vivo di Reagenta Pro.</p>'+SPILL('DETTAGLI NEL POST'))
# GIO
S('story-gio-0850','soft',head()+eye("Mito o fatto?")+big('Un test rapido richiede <em>sempre uno strumento?</em>',108,34)+'<div style="display:flex;justify-content:center;margin-top:34px">'+ph('hpylori',860,560,'#fff',16)+'</div><p style="font-size:44px;margin-top:34px">La risposta alle 10:00.</p>'+SPILL('DETTAGLI NEL POST'))
S('story-gio-1310','white',head()+eye("FAQ")+big('A che temperatura si conserva il test <em>H. pylori?</em>',96,24)+'<div class="num" style="font-size:210px;margin-top:30px;white-space:nowrap">2–30 °C</div><p style="font-size:38px;margin-top:20px">Shelf life 24 mesi, come da scheda prodotto.</p><div style="display:flex;justify-content:center;margin-top:26px">'+ph('hpylori',480,330,'#F4F6FC',10)+'</div>'+SPILL('SALVA PER DOPO'))
S('story-gio-1730','navy',head()+eye("Alle 18:00")+big('Cosa c\'è nella <em>scatola del test FOB?</em>',110,34)+'<div style="display:flex;justify-content:center;margin-top:34px">'+ph('fob',860,640,'#fff',16)+'</div><p style="font-size:42px;margin-top:30px">25 test, provette con tampone, flaconcini, istruzioni.</p>'+SPILL('DETTAGLI NEL POST'))
# VEN
S('story-ven-0850','soft',head()+eye("Domanda del giorno")+big('Calprotectina fecale: <em>risultato in 5 minuti?</em>',108,34)+'<div style="display:flex;justify-content:center;margin-top:34px">'+ph('calpro',600,600,'#fff',8)+'</div><p style="font-size:44px;margin-top:34px">Alle 10:00 il test rapido.</p>'+SPILL('DETTAGLI NEL POST'))
S('story-ven-1310','white',head()+eye("Supporto diretto")+big('Chi ti risponde ha <em>lavorato in laboratorio.</em>',112,50)+'<p style="font-size:44px;margin-top:36px">Un interlocutore unico dal preventivo all\'assistenza.</p><div class="nav" style="margin-top:44px"><div class="lab" style="color:#FF6E8E">Lun–Ven · 8:30–18:00</div><div style="font-family:SG;font-weight:700;font-size:96px;color:#fff;margin-top:14px;line-height:1">081 8045042</div></div>'+SPILL('CHIAMA LO 081 8045042'))
S('story-ven-1730','mag',head()+eye("Alle 18:00")+big('Hai un laboratorio <em style="color:#fff">o una farmacia?</em>',120,60)+'<p style="font-size:46px;font-weight:600;margin-top:40px">Parliamone: 081 8045042 · ordini@reagenta.it</p>'+SPILL('BUON WEEKEND DAL TEAM REAGENTA',''))

def page(size,theme,inner):
    w,h,t,b=size
    th=TH[theme]
    v=';'.join(f'--{k}:{x}' for k,x in th.items())
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{width:{w}px;height:{h}px;{v}}} .wrap{{top:{t}px;bottom:{b}px}}</style></head><body><div class="wrap">{inner}</div></body></html>'
def rawpage(size,inner):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{width:{size[0]}px;height:{size[1]}px;background:#fff}}</style></head><body>{inner}</body></html>'
only=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,(size,theme,inner) in items.items():
        if only and not any(name.startswith(o) for o in only): continue
        w,h=size[0],size[1]
        pg=b.new_page(viewport={"width":w,"height":h})
        fn=TMP/f"{name}.html"
        html_=page_split_v() if theme=='splitv' else rawpage(size,inner[3:]) if theme=='raw' else page(size,theme,inner)
        fn.write_text(html_)
        pg.goto("file://"+str(fn)); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT/f"{name}.png")); pg.close()
    b.close()
print(len(items))
