import pathlib, html, sys
from playwright.sync_api import sync_playwright
F="file:///home/claude/social-build/node_modules/@fontsource"
P="file:///home/claude/social-build/prod"
OUT=pathlib.Path("/home/claude/reagenta-social/img/2026-12-06"); OUT.mkdir(parents=True,exist_ok=True)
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

SPILL=lambda t,c='m':f'<div class="pill {c}" style="margin-top:auto">{t}</div>'
def card(inner,extra=''): return f'<div class="cardx" style="{extra}">{inner}</div>'
def dot(): return '<div style="width:20px;height:20px;border-radius:50%;background:#FF2E5B;flex:none"></div>'
def lrow(t,bg='#F4F6FC',fg='#0C1633',sz=50): return f'<div style="display:flex;align-items:center;gap:26px;background:{bg};border-radius:30px;padding:22px 34px;margin-top:16px">{dot()}<div style="font-family:SG;font-weight:700;font-size:{sz}px;color:{fg};line-height:1.05">{t}</div></div>'
def check(t,sz=58,bg='#F4F6FC'): return f'<div style="display:flex;align-items:center;gap:26px;margin-top:22px;background:{bg};border-radius:30px;padding:26px 36px"><div style="width:76px;height:76px;border-radius:50%;background:#FF2E5B;flex:none;display:flex;align-items:center;justify-content:center"><svg width="40" height="40" viewBox="0 0 40 40"><path d="M8 21l8 8 16-17" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div style="font-family:SG;font-weight:700;font-size:{sz}px;color:#0C1633;line-height:1">{t}</div></div>'
def flowL(k,steps):
    r=''
    for j,(t,d) in enumerate(steps):
        if j==k:
            r+=f'<div style="display:flex;align-items:stretch;margin-top:18px;border-radius:30px;overflow:hidden;background:#0C1633"><div style="width:22px;background:#FF2E5B"></div><div style="padding:28px 36px"><div class="lab" style="color:#FF6E8E">Passo {j+1}</div><div style="font-family:SG;font-weight:700;font-size:58px;color:#fff;line-height:1.05;margin-top:8px">{t}</div></div></div>'
        else:
            r+=f'<div style="display:flex;align-items:center;gap:22px;margin-top:18px;padding:18px 36px;border-radius:30px;background:#F4F6FC"><div style="font-family:SG;font-weight:700;font-size:40px;color:#7079A0">0{j+1}</div><div style="font-family:SG;font-weight:700;font-size:40px;color:#7079A0">{t}</div></div>'
    return r
def ico(k):
    s={'tool':'<path d="M40 12a14 14 0 0 0-17 18L8 45l8 8 15-15a14 14 0 0 0 18-17l-8 8-7-2-2-7z" fill="none" stroke="#FF2E5B" stroke-width="5" stroke-linejoin="round"/>',
       'team':'<circle cx="22" cy="22" r="9" fill="none" stroke="#FF2E5B" stroke-width="5"/><circle cx="46" cy="26" r="7" fill="none" stroke="#FF2E5B" stroke-width="5"/><path d="M6 54c0-12 8-18 16-18s16 6 16 18M40 40c8-2 18 2 18 14" fill="none" stroke="#FF2E5B" stroke-width="5" stroke-linecap="round"/>',
       'clock':'<circle cx="32" cy="32" r="24" fill="none" stroke="#FF2E5B" stroke-width="5"/><path d="M32 18v15l10 6" fill="none" stroke="#FF2E5B" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'}[k]
    return f'<svg width="92" height="92" viewBox="0 0 64 64">{s}</svg>'
def tile(k,a,b): return f'<div style="display:flex;align-items:center;gap:32px;background:#fff;border-radius:30px;padding:26px 38px;margin-top:20px">{ico(k)}<div><div style="font-family:SG;font-weight:700;font-size:56px;color:#0C1633;line-height:1.05">{a}</div><div style="font-size:30px;line-height:1.3;color:#4A5478;margin-top:6px">{b}</div></div></div>'
# ================= FEED =================
# F1 Lun 10 carosello 6 navy - checklist numerata
n='feed-lun-10-edta-checklist'
ck=[("Etichetta chiara, dati verificati.","L'identificazione corretta del campione viene prima di tutto."),("Rispetta il livello di riempimento.","Il rapporto tra sangue e anticoagulante dipende dal volume corretto."),("Mescola subito, con delicatezza.","Inverti la provetta senza agitarla: meno emolisi, meno coaguli."),("Trasporta secondo le procedure.","Tempi e temperature sono quelli del tuo laboratorio e del produttore.")]
add(f'{n}-1',POST,'navy',head("1/6")+eye("Per il laboratorio")+'<h1 style="font-size:124px;margin-top:30px"><em>4 controlli</em> sulla provetta EDTA prima del laboratorio.</h1><div style="display:flex;justify-content:center;margin-top:26px">'+ph('vacumed',420,340,'#fff',0)+'</div>'+scorri('m'))
for i,(t,d) in enumerate(ck,2):
    add(f'{n}-{i}',POST,'navy',head(f"{i}/6")+eye(f"Checklist · {i-1} di 4")+f'<div class="num" style="font-size:230px;margin-top:34px">0{i-1}</div><h1 style="font-size:96px;margin-top:14px">{t}</h1><div class="cardx" style="margin-top:auto"><p style="font-size:40px">{d}</p></div>')
add(f'{n}-6',POST,'navy',head("6/6")+eye("Vacumed · K3 EDTA")+'<h1 style="font-size:96px;margin-top:26px">Provetta sottovuoto, <em>tappo viola,</em> sterile.</h1><div class="nav" style="margin-top:28px;background:#0E2156;display:flex;align-items:center;gap:30px;padding:26px 90px 26px 30px">'+ph('vacumed',250,330,'#fff',0)+'<p style="margin:0;color:#fff;font-weight:600;font-size:34px;line-height:1.35">Provetta K3 EDTA di F.L. Medical, per analisi ematologiche. Confezione da 100 pezzi.</p></div><div class="pill m" style="margin-top:auto">SALVA IL POST PER DOPO</div>')
# F2 Lun 18 soft - domanda grande
add('feed-lun-18-domanda-preanalitica',POST,'soft',head()+eye("Domanda di mestiere")+'<h1 style="font-size:118px;margin-top:40px">Quale errore preanalitico vi fa <em>ripetere più prelievi?</em></h1><div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:44px">'+chips(["Etichettatura","Riempimento","Emolisi","Trasporto"],'#0C1633','#fff')+'</div><p style="font-size:38px;margin-top:40px;color:#0C1633;font-weight:600">Dal prelievo al laboratorio, ogni passaggio conta.</p><div class="pill m" style="margin-top:auto">RISPONDI NEI COMMENTI</div>')
# F3 Mar 10 magenta - combo respiratorio
add('feed-mar-10-combo-respiratorio',POST,'mag',head()+eye("Per farmacia e ambulatorio")+'<h1 style="font-size:92px;margin-top:20px">Un tampone, <em style="color:#fff">più patogeni respiratori.</em></h1><div style="display:flex;justify-content:center;margin-top:26px">'+ph('combo',700,350,'#fff',6)+'</div><div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:26px">'+chips(["15 minuti","Senza strumentazione","CE-IVD · Uso prof."],'#fff','#0C1633')+'</div><p style="font-size:27px;margin-top:18px;color:#0C1633;font-weight:600;line-height:1.35">SARS-CoV-2, Influenza A e B, RSV, Adenovirus, Mycoplasma pneumoniae. Interpretazione al medico.</p><div class="pill" style="margin-top:auto">DETTAGLI SU REAGENTA.IT</div>')
# F4 Mar 18 split orizzontale bianco / navy - KUNIV PLUS
def page_split_h():
    top=f'<div style="position:absolute;left:0;right:0;top:0;height:640px;background:#fff;{vv("white")}"><div class="wrap" style="top:72px;bottom:0">{head()}<div style="display:flex;justify-content:center;margin-top:18px"><img src="{P}/kit.png" style="height:390px;border-radius:24px"></div></div></div>'
    bot=f'<div style="position:absolute;left:0;right:0;top:640px;bottom:140px;background:#0C1633;{vv("navy")}"><div class="wrap" style="top:44px;bottom:20px">{eye("Per ospedali e cliniche").replace("margin-top:50px","margin-top:0")}<h1 style="font-size:78px;margin-top:16px">Il campo operatorio in <em>un\'unica confezione sterile.</em></h1><div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:24px">{chips(["Sterile (EO)","Monouso","Teli con bordo adesivo"],"#fff","#0C1633")}</div></div></div>'
    ft='<div style="position:absolute;left:0;right:0;bottom:0;height:140px;background:#FF2E5B;display:flex;align-items:center;justify-content:center;font-family:PM;font-weight:600;font-size:30px;letter-spacing:.2em;color:#fff">RICHIEDI UNA QUOTAZIONE SU REAGENTA.IT</div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{width:1080px;height:1350px;background:#fff}}</style></head><body>{top}{bot}{ft}</body></html>'
add('feed-mar-18-kit-kuniv-plus',POST,'splith','')
# F5 Mer 10 carosello 6 soft - case study LIR
n='feed-mer-10-lir-pagani'
add(f'{n}-1',POST,'soft',head("1/6")+eye("Case study · Pagani")+'<h1 style="font-size:116px;margin-top:30px">Gruppo LIR: <em>due sistemi,</em> un unico progetto.</h1><div style="display:flex;gap:26px;justify-content:center;margin-top:34px">'+ph('ave562',420,420,'#fff',20)+ph('pro',420,420,'#fff',10)+'</div>'+scorri('m'))
add(f'{n}-2',POST,'soft',head("2/6")+eye("Il caso")+'<h1 style="font-size:100px;margin-top:30px">Laboratori Italiani Riuniti, <em>Pagani.</em></h1><div class="cardx" style="margin-top:auto"><small>Case study 2026</small><p style="font-size:42px">Installazione, corso di formazione e validazione dei sistemi combinati AVE562 e Reagenta Pro presso il Gruppo LIR.</p></div>')
add(f'{n}-3',POST,'soft',head("3/6")+eye("Sistema 1")+'<h1 style="font-size:92px;margin-top:26px">AVE-562: parassitologia su vetrino <em>automatizzata.</em></h1><div style="display:flex;justify-content:center;margin-top:24px">'+ph('ave562',440,400,'#fff',20)+'</div><div class="cardx" style="margin-top:auto"><p style="font-size:36px">Automazione per la parassitologia su vetrino, con intelligenza artificiale.</p></div>')
add(f'{n}-4',POST,'soft',head("4/6")+eye("Sistema 2")+'<h1 style="font-size:92px;margin-top:26px">Reagenta Pro: <em>immunofluorescenza</em> quantitativa da banco.</h1><div style="display:flex;justify-content:center;margin-top:24px">'+ph('pro',440,400,'#fff',10)+'</div><div class="cardx" style="margin-top:auto"><p style="font-size:36px">Piattaforma da banco che affianca la strumentazione già presente in laboratorio.</p></div>')
add(f'{n}-5',POST,'soft',head("5/6")+eye("Il percorso")+'<h1 style="font-size:98px;margin-top:26px">Tre tappe, <em>un solo team.</em></h1><div style="margin-top:16px">'+''.join(check(t,60,'#fff') for t in ["Installazione","Corso di formazione","Validazione"])+'</div>')
add(f'{n}-6',POST,'soft',head("6/6")+eye("Per il tuo laboratorio")+'<h1 style="font-size:112px;margin-top:30px">Vuoi un progetto <em>su misura?</em></h1><div class="nav" style="margin-top:34px"><p style="margin:0;color:#fff;font-weight:600;font-size:40px;line-height:1.4;padding-right:50px">Raccontaci le esigenze del tuo laboratorio.<br><span style="color:#FF6E8E">081 8045042 · ordini@reagenta.it</span></p></div><div class="pill m" style="margin-top:auto">RICHIEDI UNA QUOTAZIONE SU REAGENTA.IT</div>')
# F6 Mer 18 navy - Arenella
t4=''.join(f'<div style="flex:1 1 44%;background:#fff;border-radius:28px;padding:22px 28px;display:flex;gap:16px;align-items:center"><div style="font-family:SG;font-weight:700;font-size:54px;color:#FF2E5B;line-height:1">{a}</div><div style="font-family:SG;font-weight:700;font-size:38px;color:#0C1633;line-height:1.05">{b}</div></div>' for a,b in [("01","Tetano"),("02","FOB"),("03","Calprotectina"),("04","H. pylori")])
add('feed-mer-18-arenella-napoli',POST,'navy',head()+eye("Sul campo · Napoli")+'<h1 style="font-size:90px;margin-top:22px">Laboratorio Arenella: <em>quattro test</em> su un solo banco.</h1><div style="display:flex;justify-content:center;margin-top:24px">'+ph('pro',400,320,'#fff',10)+'</div><div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:20px">'+t4+'</div><p style="font-size:28px;margin-top:20px;color:#C9D0EC">Installazione, validazione e corso di formazione di Reagenta Pro.</p><div class="pill m" style="margin-top:auto;padding:22px 40px;font-size:24px">SCRIVICI IN DM</div>')
# F7 Gio 10 carosello 6 white - AutoLumo S900 in 4 passi
n='feed-gio-10-autolumo-4-passi'
st=[("Carica","Fino a 51 posizioni campione e reagenti pronti all'uso nello strumento compatto."),("Reazione CLIA","Lo strumento esegue in automatico l'immunodosaggio in chemiluminescenza."),("Lettura","Il segnale luminoso viene misurato e convertito in concentrazione."),("Risultati","Fino a 180 test/ora, a schermo e trasmissibili al LIS.")]
add(f'{n}-1',POST,'white',head("1/6")+eye("Per il laboratorio")+'<h1 style="font-size:116px;margin-top:30px">AutoLumo S900: dal campione al risultato <em>in 4 passi.</em></h1><div style="display:flex;justify-content:center;margin-top:20px">'+ph('autolumo',480,420,'#F4F6FC',10)+'</div>'+scorri())
for k in range(4):
    add(f'{n}-{k+2}',POST,'white',head(f"{k+2}/6")+eye("Come funziona")+f'<h1 style="font-size:84px;margin-top:20px">{["Carichi <em>campioni e reagenti.</em>","Parte la <em>reazione CLIA.</em>","Il segnale viene <em>letto.</em>","Il risultato è <em>pronto.</em>"][k]}</h1><div style="margin-top:8px">{flowL(k,st)}</div><p style="font-size:38px;line-height:1.35;margin-top:auto;color:#0C1633;font-weight:600">{st[k][1]}</p>')
add(f'{n}-6',POST,'white',head("6/6")+eye("Per laboratori medio-piccoli")+'<h1 style="font-size:96px;margin-top:26px">Compatto, <em>random access.</em></h1><div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:26px">'+chips(["180 test/ora","19 min al primo risultato","3 posizioni STAT"])+'</div><div class="nav" style="margin-top:30px;display:flex;align-items:center;gap:30px;padding:26px 84px 26px 30px">'+ph('autolumo',270,270,'#fff',8)+'<p style="margin:0;color:#fff;font-weight:600;font-size:30px;line-height:1.35">Menu e analiti vanno verificati nei reagenti compatibili e nella configurazione proposta.</p></div><div class="pill m" style="margin-top:auto">RICHIEDI UNA QUOTAZIONE SU REAGENTA.IT</div>')
# F8 Gio 18 mag - griglia 3 servizi
add('feed-gio-18-assistenza-3-servizi',POST,'mag',head()+eye("Domanda frequente")+'<h1 style="font-size:92px;margin-top:22px">Se lo strumento si ferma, <em style="color:#fff">a chi telefoni?</em></h1><div style="margin-top:12px">'+tile('tool','Installazione','Avvio seguito dal nostro team.')+tile('team','Formazione','Il personale impara a usare lo strumento.')+tile('clock','Assistenza 24–48 ore','Un referente tecnico, tempi chiari.')+'</div><div class="pill" style="margin-top:auto">SCRIVICI IN DM</div>')
# F9 Ven 10 navy - webinar
add('feed-ven-10-webinar-immunodiagnostica',POST,'navy',head()+eye("Webinar · In arrivo")+'<h1 style="font-size:132px;margin-top:34px">Dal campione <em>al referto,</em> in pratica.</h1><div class="nav" style="margin-top:36px;background:#0E2156"><div class="lab" style="color:#FF6E8E">Immunodiagnostica rapida</div><p style="margin:14px 0 0;color:#fff;font-weight:600;font-size:36px;line-height:1.38;padding-right:50px">Un percorso pratico sulle metodiche CLIA e sui flussi di lavoro del laboratorio moderno, con sessione di domande dal vivo.</p></div><div style="display:flex;gap:12px;margin-top:26px;flex-wrap:wrap">'+chips(["Prossimamente","Iscrizioni in apertura"],'#FF2E5B','#fff')+'</div><div class="pill m" style="margin-top:auto">DETTAGLI SU REAGENTA.IT/NEWS</div>')
# F10 Ven 18 white - timeline 3 passi
def tl(n_,t,d,last=False):
    line='' if last else '<div style="position:absolute;left:49px;top:100px;bottom:-30px;width:6px;background:#EEF0F8"></div>'
    return f'<div style="position:relative;display:flex;gap:34px;margin-top:30px">{line}<div style="width:104px;height:104px;border-radius:50%;background:#FF2E5B;color:#fff;font-family:SG;font-weight:700;font-size:56px;display:flex;align-items:center;justify-content:center;flex:none;position:relative">{n_}</div><div><div style="font-family:SG;font-weight:700;font-size:56px;color:#0C1633;line-height:1.05">{t}</div><div style="font-size:32px;line-height:1.3;margin-top:8px">{d}</div></div></div>'
add('feed-ven-18-richiesta-consegna',POST,'white',head()+eye("Per chi gestisce gli acquisti")+'<h1 style="font-size:96px;margin-top:22px">Dalla richiesta alla consegna, <em>in 3 passi.</em></h1><div style="margin-top:14px">'+tl(1,'Richiedi una quotazione','Su reagenta.it, indicando prodotti e quantità.')+tl(2,'Un referente ti risponde','Un interlocutore unico, dal preventivo all\'assistenza.')+tl(3,'Spedizione tracciata','Consegna in 24/48 ore, secondo disponibilità.',True)+'</div><div class="pill" style="margin-top:auto">CHIAMA LO 081 8045042</div>')
# ================= STORIES =================
S('story-lun-0850','soft',head()+eye("Domanda del giorno")+big('Quale errore in fase di prelievo vi fa <em>ripetere più campioni?</em>',112,60)+'<p style="font-size:46px;margin-top:40px">Alle 10:00: la checklist per la provetta EDTA.</p>'+SPILL('DETTAGLI NEL POST'))
S('story-lun-1310','navy',head()+eye("Dietro la provetta")+'<div class="num" style="font-size:230px;margin-top:30px;white-space:nowrap">K3 EDTA</div>'+big('Tappo viola, sterile, <em>sottovuoto.</em>',92,10)+'<div style="display:flex;justify-content:center;margin-top:26px">'+ph('vacumed',440,500,'#fff',0)+'</div><p style="font-size:36px;margin-top:20px">Vacumed · conf. 100 pezzi</p>'+SPILL('DETTAGLI SU REAGENTA.IT'))
S('story-lun-1730','mag',head()+eye("Alle 18:00")+big('Quale errore preanalitico <em>vedete più spesso?</em>',116,70)+'<p style="font-size:46px;font-weight:600;margin-top:40px">Etichettatura, riempimento, emolisi o trasporto? Rispondi nel post.</p>'+SPILL('RISPONDI NEL POST',''))
S('story-mar-0850','white',head()+eye("Test rapidi")+big('Un tampone, <em>più patogeni respiratori.</em>',112,40)+'<div style="display:flex;justify-content:center;margin-top:34px">'+ph('combo',900,640,'#F4F6FC',10)+'</div><p style="font-size:44px;margin-top:34px">Alle 10:00 il dettaglio.</p>'+SPILL('DETTAGLI NEL POST'))
S('story-mar-1310','navy',head()+eye("Numero del giorno")+'<div class="num" style="font-size:270px;margin-top:30px;white-space:nowrap">15 min</div>'+big('Esito del test combo <em>respiratorio.</em>',92,6)+'<div style="display:flex;justify-content:center;margin-top:28px">'+ph('combo',640,420,'#fff',8)+'</div><p style="font-size:34px;margin-top:20px">Cassetta · senza strumentazione · uso professionale</p>'+SPILL('DETTAGLI SU REAGENTA.IT'))
S('story-mar-1730','soft',head()+eye("Alle 18:00")+big('Il campo operatorio in <em>una confezione sterile.</em>',100,30)+'<div style="display:flex;justify-content:center;margin-top:30px">'+ph('kit',900,560,'#fff',14)+'</div><p style="font-size:38px;margin-top:26px">KUNIV PLUS · sterile · monouso</p>'+SPILL('DETTAGLI NEL POST'))
S('story-mer-0850','mag',head()+eye("Sul campo")+big('Gruppo LIR, Pagani: <em style="color:#fff">due sistemi installati.</em>',108,40)+'<div style="display:flex;gap:24px;justify-content:center;margin-top:36px">'+ph('ave562',440,440,'#fff',20)+ph('pro',440,440,'#fff',8)+'</div><p style="font-size:44px;font-weight:600;margin-top:34px">Alle 10:00 il caso completo.</p>'+SPILL('DETTAGLI NEL POST',''))
S('story-mer-1310','white',head()+eye("Dietro le quinte")+big('Tre tappe, <em>un solo team.</em>',116,30)+'<div style="margin-top:14px">'+''.join(lrow(t) for t in ["Installazione","Corso di formazione","Validazione"])+'</div><div style="display:flex;justify-content:center;margin-top:26px">'+ph('pro',420,420,'#F4F6FC',8)+'</div>'+SPILL('DETTAGLI NEL POST'))
S('story-mer-1730','navy',head()+eye("Alle 18:00")+big('Laboratorio Arenella: <em>4 test su un banco.</em>',104,34)+'<div style="display:flex;justify-content:center;margin-top:30px">'+ph('pro',600,560,'#fff',8)+'</div><div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:26px">'+chips(["Tetano","FOB","Calprotectina","H. pylori"],'#fff','#0C1633')+'</div>'+SPILL('DETTAGLI NEL POST'))
S('story-gio-0850','soft',head()+eye("Domanda del giorno")+big('Quanti test all\'ora gestisce un analizzatore <em>compatto?</em>',104,34)+'<div style="display:flex;justify-content:center;margin-top:34px">'+ph('autolumo',620,480,'#fff',10)+'</div><p style="font-size:44px;margin-top:34px">La risposta alle 10:00: AutoLumo S900.</p>'+SPILL('DETTAGLI NEL POST'))
S('story-gio-1310','white',head()+eye("Fino a")+'<div class="num" style="font-size:330px;margin-top:30px">180</div>'+big('test <em>all\'ora.</em>',130,0)+'<div style="display:flex;justify-content:center;margin-top:26px">'+ph('autolumo',520,460,'#F4F6FC',10)+'</div><p style="font-size:34px;margin-top:20px">AutoLumo S900 · 19 minuti al primo risultato</p>'+SPILL('DETTAGLI SU REAGENTA.IT'))
S('story-gio-1730','mag',head()+eye("Alle 18:00")+big('Se lo strumento si ferma, <em style="color:#fff">a chi telefoni?</em>',112,60)+'<p style="font-size:48px;font-weight:600;margin-top:40px">Assistenza tecnica in 24–48 ore.</p>'+SPILL('SCRIVICI IN DM',''))
S('story-ven-0850','navy',head()+eye("Webinar in arrivo")+big('Immunodiagnostica rapida: <em>dal campione al referto.</em>',104,50)+'<p style="font-size:46px;margin-top:40px">Alle 10:00 i dettagli. Iscrizioni in apertura.</p>'+SPILL('DETTAGLI NEL POST'))
S('story-ven-1310','soft',head()+eye("Servizio")+'<div class="num" style="font-size:240px;margin-top:30px;white-space:nowrap">24/48 h</div>'+big('Spedizione <em>tracciata.</em>',112,6)+'<p style="font-size:44px;margin-top:36px">Un referente unico, dal preventivo all\'assistenza.</p>'+SPILL('RICHIEDI UNA QUOTAZIONE'))
S('story-ven-1730','white',head()+eye("Alle 18:00")+big('Dalla richiesta alla consegna, <em>in 3 passi.</em>',108,40)+'<div class="nav" style="margin-top:50px"><div class="lab" style="color:#FF6E8E">Lun–Ven · 8:30–18:00</div><div style="font-family:SG;font-weight:700;font-size:96px;color:#fff;margin-top:14px;line-height:1">081 8045042</div></div>'+SPILL('BUON WEEKEND DAL TEAM REAGENTA'))

def page(size,theme,inner):
    w,h,t,b=size
    v=';'.join(f'--{k}:{x}' for k,x in TH[theme].items())
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{width:{w}px;height:{h}px;{v}}} .wrap{{top:{t}px;bottom:{b}px}}</style></head><body><div class="wrap">{inner}</div></body></html>'
only=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,(size,theme,inner) in items.items():
        if only and not any(name.startswith(o) for o in only): continue
        w,h=size[0],size[1]
        pg=b.new_page(viewport={"width":w,"height":h})
        fn=TMP/f"{name}.html"
        html_=page_split_h() if theme=='splith' else page(size,theme,inner)
        fn.write_text(html_)
        pg.goto("file://"+str(fn)); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT/f"{name}.png")); pg.close()
    b.close()
print(len(items))
