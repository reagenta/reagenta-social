import pathlib, html, sys
from playwright.sync_api import sync_playwright
F="file:///tmp/claude-0/-home-claude-reagenta-social/085096d1-3079-54f0-8c57-99a737e8c28a/scratchpad/build/node_modules/@fontsource"
P="file:///tmp/claude-0/-home-claude-reagenta-social/085096d1-3079-54f0-8c57-99a737e8c28a/scratchpad/prod"
OUT=pathlib.Path("/home/claude/reagenta-social/img/2026-12-13"); OUT.mkdir(parents=True,exist_ok=True)
TMP=pathlib.Path("/tmp/claude-0/-home-claude-reagenta-social/085096d1-3079-54f0-8c57-99a737e8c28a/scratchpad/out"); TMP.mkdir(exist_ok=True)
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
.nav,.cardx,h1,p,.num,.eye,.head{{flex:none}}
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



# ---------- helper settimana 14-18 dicembre ----------
def chips(lst,bg='#0C1633',fg='#fff'):
    return '<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:26px">'+''.join(f'<span class="chip" style="background:{bg};color:{fg}">{t}</span>' for t in lst)+'</div>'
def pill(t,c=''): return f'<div style="flex:1 0 28px"></div><div class="pill {c}" style="flex:none">{t}</div>'
def big(t,sz=110,mt=40): return f'<h1 style="font-size:{sz}px;margin-top:{mt}px">{t}</h1>'
def txt(t,sz=38,mt=28,extra=''): return f'<p style="font-size:{sz}px;margin-top:{mt}px;{extra}">{t}</p>'
def ph(n,w,h,bg='#fff',pad=16,mt=30):
    w=min(w,920)
    return f'<div style="position:relative;width:{w}px;flex:0 1 {h}px;min-height:0;background:{bg};margin-top:{mt}px;align-self:center;border-radius:34px;overflow:hidden"><img src="{P}/{n}.png" style="position:absolute;left:{pad}px;top:{pad}px;width:{w-2*pad}px;height:calc(100% - {2*pad}px);object-fit:contain"></div>'
def cover(n,w,h,pos='center',r=34,mt=30):
    w=min(w,920)
    return f'<div style="position:relative;width:{w}px;flex:0 1 {h}px;min-height:0;margin-top:{mt}px;align-self:center;border-radius:{r}px;overflow:hidden"><img src="{P}/{n}.png" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def numrow(k,t,bg='#fff',fg='#0C1633',sz=46,mt=18):
    return f'<div style="display:flex;align-items:center;gap:28px;background:{bg};border-radius:30px;padding:22px 32px;margin-top:{mt}px"><div style="width:74px;height:74px;border-radius:22px;background:#FF2E5B;color:#fff;font-family:SG;font-weight:700;font-size:40px;display:flex;align-items:center;justify-content:center;flex:none">{k}</div><div style="font-family:SG;font-weight:700;font-size:{sz}px;color:{fg};line-height:1.08">{t}</div></div>'
def stripes(mt=30,h=44): return f'<div style="height:{h}px;margin-top:{mt}px;flex:none;border-radius:12px;background:repeating-linear-gradient(to bottom,#FF2E5B 0 5px,transparent 5px 11px)"></div>'
def card(label,t,sz=38,mt=26,bg='#fff'):
    return f'<div class="cardx" style="margin-top:{mt}px;background:{bg};padding:34px 44px"><small>{label}</small><p style="font-size:{sz}px">{t}</p></div>'
def tl(n,t,d,last=False,fg='#0C1633',sub='#4A5478',line='#EEF0F8'):
    l='' if last else f'<div style="position:absolute;left:44px;top:90px;bottom:-30px;width:6px;background:{line}"></div>'
    return f'<div style="position:relative;display:flex;gap:30px;margin-top:30px">{l}<div style="width:94px;height:94px;border-radius:50%;background:#FF2E5B;color:#fff;font-family:SG;font-weight:700;font-size:50px;display:flex;align-items:center;justify-content:center;flex:none;position:relative">{n}</div><div><div style="font-family:SG;font-weight:700;font-size:54px;color:{fg};line-height:1.05">{t}</div><div style="font-size:31px;line-height:1.32;margin-top:8px;color:{sub}">{d}</div></div></div>'
def navbox(t,sz=40,mt=30):
    return f'<div class="nav" style="margin-top:{mt}px"><p style="margin:0;color:#fff;font-weight:600;font-size:{sz}px;line-height:1.38;padding-right:44px">{t}</p></div>'

POST=(1080,1350,72,72); STORY=(1080,1920,250,250)
items={}
def add(name,theme,inner,size=POST): items[name]=(size,theme,inner)
def S(name,theme,inner): add(name,theme,inner,STORY)
def SW(n,i,tot,theme,inner): add(f'{n}-{i}',theme,head(f"{i}/{tot}")+inner)

# ================= FEED =================
# LUN 10 - carosello checklist urine (soft)
n='feed-lun-10-campione-urine'
SW(n,1,6,'soft',eye("Preanalitica · Urine")+big('<em>4 errori</em> da evitare con il campione di urine',100,30)+ph('urine',560,560,'#fff',20,34)+pill('SCORRI'+ARROW))
for i,(e,t,d,extra) in enumerate([
 ("Errore 1","Contenitore <em>non sterile.</em>","Per gli esami colturali usa un contenitore sterile, da aprire solo al momento della raccolta.","Il primo controllo è il contenitore"),
 ("Errore 2","Etichetta sul <em>tappo.</em>","Identifica il contenitore, non il tappo: il tappo si separa e il campione resta senza nome.","Nome e dati restano sul contenitore"),
 ("Errore 3","Tappo <em>chiuso male.</em>","Avvita fino in fondo e controlla prima del trasporto: perdite e contaminazioni costringono a rifare la raccolta.","Controllo visivo prima di consegnare"),
 ("Errore 4","Campione <em>in attesa.</em>","Consegna e conserva il campione nei tempi e alle temperature previsti dalla procedura del laboratorio.","La procedura del laboratorio fa fede")],2):
    SW(n,i,6,'soft',eye(e)+f'<div class="num" style="font-size:260px;margin-top:40px">0{i-1}</div>'+big(t,104,30)+card("Cosa fare",d,40,50)+stripes(50,56)+f'<div style="margin-top:auto;font-family:SG;font-weight:700;font-size:40px;color:#0C1633">{extra}</div>')
SW(n,6,6,'soft',eye("Contenitore per urina 120 ml")+big('Sterile, con tappo <em>a vite.</em>',96,26)+ph('urine',480,480,'#fff',16,30)+chips(["Polipropilene","Confezione singola","Etichetta applicata","Conf. 250 pz"])+pill('SALVA IL POST PER DOPO','m'))
# LUN 18 - domanda grande, navy, URIT
add('feed-lun-18-sedimento-urit','navy',head()+eye("Domanda di mestiere")+big('Quanto tempo vi porta via il <em>sedimento urinario?</em>',94,28)+ph('urit',936,540,'#fff',18,32)+txt('<b style="color:#fff">URIT US-1680</b>: chimica, fisica e sedimento in un flusso unico, con immagini che l\'operatore può rivedere.',34,28)+pill('RACCONTACELO NEI COMMENTI','m'))
# MAR 10 - numero eroe, bianco, H8
add('feed-mar-10-hba1c-h8','white',head()+eye("Emoglobina glicata · HPLC")+'<div style="display:flex;align-items:baseline;gap:26px;margin-top:30px"><div class="num" style="font-size:270px">130</div><div style="font-family:SG;font-weight:700;font-size:70px;color:#0C1633;line-height:1">secondi<br>per test</div></div>'+big('HbA1c senza preparazione manuale del campione.',50,6)+ph('h8',936,500,'#F4F6FC',14,28)+txt('<b style="color:#0C1633">Lifotronic H8</b> · modalità Variant · 10 campioni a bordo',32,22)+pill('RICHIEDI UNA QUOTAZIONE SU REAGENTA.IT'))
# MAR 18 - magenta, foto grande con callout, celiachia
add('feed-mar-18-celiachia-farmacia','mag',head()+eye("Per la farmacia dei servizi")+big('Celiachia: un test rapido <em>in 10 minuti.</em>',98,30)+ph('celiac',936,540,'#fff',10,34)+'<div style="display:flex;gap:16px;margin-top:20px">'+''.join(f'<div style="flex:1;background:#0C1633;border-radius:28px;padding:24px 22px"><div style="font-family:SG;font-weight:700;font-size:44px;color:#fff;line-height:1.05">{a}</div><div style="font-size:26px;color:#C9D0EC;margin-top:8px;line-height:1.3">{b}</div></div>' for a,b in [("IgA","anti-tTG, qualitativo"),("3 campioni","sangue intero, siero, plasma"),("25 test","per confezione")])+'</div>'+txt('Test CE-IVD per uso professionale. L\'interpretazione spetta al medico.',29,22,'color:#0C1633;font-weight:600')+pill('SCRIVICI IN DM'))
# MER 10 - carosello installazioni GastroPanel (bianco)
n='feed-mer-10-gastropanel-campania'
SW(n,1,5,'white',eye("Sul campo · Campania")+big('GastroPanel: <em>due installazioni</em> raccontate.',104,30)+cover('p8223',936,600,'center',34,34)+pill('SCORRI'+ARROW))
SW(n,2,5,'white',eye("Installazione 1 · Caserta")+big('Casa di Cura <em>San Michele.</em>',96,26)+cover('p8225',936,520,'center',34,30)+card("Case study 2026","Installazione e formazione del personale sul sistema GastroPanel con GP Reader.",36,30,'#F4F6FC'))
SW(n,3,5,'white',eye("Installazione 2 · Soccavo")+big('Istituto Diagnostico <em>Varelli.</em>',96,26)+cover('p8223',936,520,'center',34,30)+card("Case study 2026","Installazione e corso di formazione del sistema GastroPanel GP Reader.",36,30,'#F4F6FC'))
SW(n,4,5,'white',eye("Lo strumento")+big('GP Reader NT: <em>4 biomarcatori.</em>',88,24)+ph('gpreader',936,520,'#F4F6FC',14,28)+''.join(numrow(k,t,'#F4F6FC','#0C1633',36,12) for k,t in [("1","Pepsinogeno I e II"),("2","Gastrina-17"),("3","Anticorpi anti-Helicobacter pylori")]))
SW(n,5,5,'white',eye("Per il tuo laboratorio")+big('Vuoi vederlo <em>al lavoro?</em>',112,30)+ph('gpreader',800,520,'#F4F6FC',14,30)+navbox('Parliamo del tuo flusso gastroenterologico.<br><span style="color:#FF6E8E">081 8045042 · ordini@reagenta.it</span>',38,32)+pill('CHIAMA LO 081 8045042','m'))
# MER 18 - foto a tutta pagina + pannello navy, Gammacord
items['feed-mer-18-gammacord-benevento']=(POST,'raw',
 f'<div style="position:absolute;left:0;right:0;top:0;height:190px;background:#fff;{";".join(f"--{k}:{v}" for k,v in TH["white"].items())}"><div class="wrap" style="top:52px">{head()}</div></div>'
 f'<img src="{P}/p8204.png" style="position:absolute;left:0;top:190px;width:1080px;height:640px;object-fit:cover;object-position:center 30%">'
 f'<div style="position:absolute;left:0;right:0;top:830px;bottom:0;background:#0C1633;{";".join(f"--{k}:{v}" for k,v in TH["navy"].items())}"><div class="wrap" style="top:40px;bottom:44px"><div class="lab" style="color:#FF6E8E">Sul campo · Benevento</div>'
 +big('Centro Gammacord: <em>Reagenta Pro</em> è operativo.',72,18)+txt('Installazione, validazione e formazione degli operatori.',34,20,'color:#C9D0EC')+'</div></div>')
# GIO 10 - carosello breath test (soft)
n='feed-gio-10-breath-test'
SW(n,1,6,'soft',eye("Domande frequenti")+big('Breath test: <em>cosa si misura</em> nel respiro?',104,30)+ph('wld',936,580,'#fff',30,34)+pill('SCORRI'+ARROW))
SW(n,2,6,'soft',eye("Helicobacter pylori")+'<div class="num" style="font-size:250px;margin-top:30px"><sup style="font-size:.55em;vertical-align:.55em;line-height:0">13</sup>CO<sub style="font-size:.55em;vertical-align:baseline;line-height:0">2</sub></div>'+big('Urea Breath Test.',80,50)+ph('wld',936,450,'#fff',20,26)+card("WLD500","Spettroscopia a infrarossi NDIR, analisi dichiarata in 140 secondi.",34,24))
SW(n,3,6,'soft',eye("Lattosio e SIBO")+'<div class="num" style="font-size:250px;margin-top:30px">H<sub style="font-size:.55em;vertical-align:baseline;line-height:0">2</sub></div>'+big('Idrogeno espirato.',80,50)+ph('lactofan',936,450,'#fff',16,26)+card("LactoFAN 2","Analizzatore portatile con sensore elettrochimico, alimentato a batterie.",34,24))
SW(n,4,6,'soft',eye("Idrogeno e metano")+'<div class="num" style="font-size:250px;margin-top:30px;white-space:nowrap">H<sub style="font-size:.55em;vertical-align:baseline;line-height:0">2</sub>+CH<sub style="font-size:.55em;vertical-align:baseline;line-height:0">4</sub></div>'+big('Idrogeno e metano insieme.',62,50)+ph('gastroch',936,420,'#fff',26,30)+card("GastroCH4ECK · Bedfont","Misura H₂, CH₄ e O₂, con tempo di risposta fino a 45 secondi.",34,30))
SW(n,5,6,'soft',eye("Come funziona")+big('Il percorso <em>in 3 passi.</em>',108,30)+'<div style="margin-top:24px">'+tl(1,'Preparazione','Si seguono il protocollo del test e il substrato previsto.',line='#D9DEF0')+tl(2,'Campionamento','Il paziente soffia: campioni prima e dopo il substrato.',line='#D9DEF0')+tl(3,'Misura','Lo strumento analizza i gas. L\'interpretazione spetta al medico.',True)+'</div>'+stripes(60,66))
SW(n,6,6,'soft',eye("Per il tuo ambulatorio o laboratorio")+big('Quale breath test <em>ti serve?</em>',96,24)+'<div style="margin-top:30px">'+numrow("A","¹³C per H. pylori",sz=50)+numrow("B","H₂ per lattosio e SIBO",sz=50)+numrow("C","H₂ + CH₄",sz=50)+'</div>'+navbox('Scrivici: ti aiutiamo a scegliere la configurazione.',34,26)+pill('SALVA IL POST PER DOPO','m'))
# GIO 18 - timeline dietro le quinte (magenta)
add('feed-gio-18-dopo-la-consegna','mag',head()+eye("Dietro le quinte")+big('Lo strumento arriva. <em>E poi?</em>',68,20)+cover('p8208',936,400,'center 60%',34,26)+'<div class="cardx" style="margin-top:24px;padding:0 40px 30px">'+tl(1,'Installazione','Avvio seguito dal nostro team.')+tl(2,'Validazione','Le verifiche prima del lavoro di routine.')+tl(3,'Formazione','Il personale impara a usarlo.',True)+'</div>'+pill('SCRIVICI IN DM'))
# VEN 10 - webinar in arrivo (navy, citazione grande)
add('feed-ven-10-webinar-poct','navy',head()+eye("Webinar · Prossimamente")+big('Test rapidi al punto di cura: <em>appropriatezza e limiti.</em>',80,30)+ph('fob',936,480,'#fff',10,36)+txt('Un tema per farmacie e laboratori: quando usare un test rapido e cosa non può dire da solo.',34,28)+pill('DETTAGLI SU REAGENTA.IT/NEWS','m'))
# VEN 18 - griglia 2x2, mezzo navy / bianco
def tile(k,a,b): return f'<div style="background:#F4F6FC;border-radius:30px;padding:30px 32px;height:262px"><div style="font-family:SG;font-weight:700;font-size:56px;color:#FF2E5B;line-height:1">{k}</div><div style="font-family:SG;font-weight:700;font-size:40px;color:#0C1633;line-height:1.08;margin-top:14px">{a}</div><div style="font-size:26px;line-height:1.3;color:#4A5478;margin-top:8px">{b}</div></div>'
items['feed-ven-18-scorte-prima-delle-feste']=(POST,'raw',
 f'<div style="position:absolute;left:0;right:0;top:0;height:560px;background:#0C1633;{";".join(f"--{k}:{v}" for k,v in TH["navy"].items())}"><div class="wrap" style="top:72px">{head()}{eye("Per chi gestisce gli acquisti")}'+big('Prima delle feste, <em>controlla le scorte.</em>',94,26)+'</div></div>'
 f'<div style="position:absolute;left:0;right:0;top:560px;bottom:0;background:#fff"><div class="wrap" style="top:44px;bottom:60px"><div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">'
 +tile("01","Reagenti","Quantità e scadenze dei lotti in uso.")+tile("02","Controlli e calibratori","Abbinati ai reagenti che hai.")+tile("03","Monouso","Provette, puntali, contenitori.")+tile("04","Ordini","Cosa riordinare e per quando.")
 +'</div>'+pill('RICHIEDI UNA QUOTAZIONE SU REAGENTA.IT','m')+'</div></div>')

# ================= STORIES =================
# LUN: la raccolta del campione
S('story-lun-0850','soft',head()+eye("Domanda del giorno")+big('Quante volte chiedete di <em>rifare la raccolta</em> delle urine?',100,40)+ph('urine',760,700,'#fff',20,44)+txt('Alle 10:00: i 4 errori da evitare.',46,40,'color:#0C1633;font-weight:600')+pill('DETTAGLI NEL POST','m'))
S('story-lun-1310','navy',head()+eye("Consiglio rapido")+big('Etichetta il contenitore, <em>non il tappo.</em>',116,60)+ph('urine',800,780,'#fff',20,56)+pill('DETTAGLI SU REAGENTA.IT','w'))
S('story-lun-1730','mag',head()+eye("Alle 18:00")+big('Sedimento urinario: <em>quanto tempo</em> vi porta via?',108,50)+ph('urit',920,720,'#fff',24,50)+pill('RISPONDI NEL POST'))
# MAR: glicata e farmacia
S('story-mar-0850','white',head()+eye("Teaser delle 10:00")+big('Emoglobina glicata: <em>quanto dura</em> un test?',112,50)+ph('h8',920,780,'#F4F6FC',20,50)+pill('LA RISPOSTA NEL POST'))
S('story-mar-1310','navy',head()+eye("Servizio")+'<div class="num" style="font-size:250px;margin-top:40px;white-space:nowrap">24–48</div>'+big('ore per l\'<em>assistenza tecnica.</em>',80,20)+txt('Con installazione e formazione del personale.',46,40)+ph('pro',800,520,'#fff',16,60)+pill('SCRIVICI IN DM','m'))
S('story-mar-1730','soft',head()+eye("Alle 18:00 · Farmacie")+big('Test rapido celiachia <em>al banco.</em>',116,50)+ph('celiac',920,660,'#fff',12,60)+txt('CE-IVD, uso professionale. Interpretazione al medico.',38,40)+pill('DETTAGLI NEL POST'))
# MER: sul campo
S('story-mer-0850','mag',head()+eye("Sul campo")+big('Caserta e Soccavo: <em style="color:#fff">GastroPanel al lavoro.</em>',90,30)+cover('p8225',920,500,'center',34,50)+cover('p8223',920,420,'center',34,24)+pill('LE FOTO NEL POST'))
S('story-mer-1310','white',head()+eye("Numero del giorno")+'<div class="num" style="font-size:520px;margin-top:40px">4</div>'+big('biomarcatori in un <em>pannello gastrico.</em>',96,0)+ph('gpcass',920,560,'#F4F6FC',10,50)+pill('DETTAGLI SU REAGENTA.IT'))
S('story-mer-1730','navy',head()+eye("Alle 18:00 · Benevento")+big('Reagenta Pro al <em>Centro Gammacord.</em>',100,40)+cover('p8204',920,900,'center 30%',34,50)+pill('DETTAGLI NEL POST','m'))
# GIO: breath test e installazione
S('story-gio-0850','soft',head()+eye("Domanda frequente")+big('Breath test: <em>idrogeno</em> o <em>carbonio-13?</em>',116,50)+ph('lactofan',920,760,'#fff',20,54)+txt('Dipende da cosa devi indagare. Alle 10:00 la guida.',42,40,'color:#0C1633;font-weight:600')+pill('DETTAGLI NEL POST','m'))
S('story-gio-1310','navy',head()+eye("Numero del giorno")+'<div class="num" style="font-size:420px;margin-top:60px">140</div>'+big('secondi di analisi <em>dichiarati.</em>',96,10)+ph('wld',920,600,'#fff',24,50)+txt('WLD500 · ¹³C Urea Breath Test',38,30)+pill('DETTAGLI SU REAGENTA.IT','w'))
S('story-gio-1730','white',head()+eye("Alle 18:00")+big('Lo strumento arriva. <em>E poi?</em>',120,50)+'<div style="margin-top:30px">'+numrow("1","Installazione",'#F4F6FC',sz=58)+numrow("2","Validazione",'#F4F6FC',sz=58)+numrow("3","Formazione",'#F4F6FC',sz=58)+'</div>'+cover('p8208',920,520,'center 60%',34,44)+pill('DETTAGLI NEL POST'))
# VEN: webinar, prodotto, scorte
S('story-ven-0850','navy',head()+eye("Webinar in arrivo")+big('Test rapidi: <em>quando</em> usarli e quali limiti hanno?',104,50)+ph('fob',920,620,'#fff',10,60)+txt('Alle 10:00 il tema del webinar.',44,44)+pill('DETTAGLI NEL POST','m'))
S('story-ven-1310','mag',head()+eye("Reagenta Pro")+'<div class="num" style="font-size:460px;margin-top:50px;color:#fff">12</div>'+big('canali indipendenti, <em>a 37 °C.</em>',100,0)+ph('pro',920,660,'#fff',16,50)+pill('DETTAGLI SU REAGENTA.IT'))
S('story-ven-1730','soft',head()+eye("Prima del weekend")+big('Scorte per le feste: <em>controllate?</em>',92,30)+'<div style="margin-top:24px">'+numrow("✓","Reagenti e scadenze")+numrow("✓","Controlli e calibratori")+numrow("✓","Monouso e prelievi")+'</div><div class="nav" style="margin-top:30px"><div class="lab" style="color:#FF6E8E">Lun–Ven · 8:30–18:00</div><div style="font-family:SG;font-weight:700;font-size:100px;color:#fff;margin-top:16px;line-height:1">081 8045042</div></div>'+txt('Alle 18:00 la checklist completa.',38,26)+pill('BUON WEEKEND DA REAGENTA','m'))

def page(size,theme,inner):
    w,h,t,b=size
    th=TH['white' if theme=='raw' else theme]
    v=';'.join(f'--{k}:{x}' for k,x in th.items())
    body=inner if theme=='raw' else f'<div class="wrap">{inner}</div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{width:{w}px;height:{h}px;{v}}} .wrap{{top:{t}px;bottom:{b}px}}</style></head><body>{body}</body></html>'
only=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,(size,theme,inner) in items.items():
        if only and not any(name.startswith(o) for o in only): continue
        w,h=size[0],size[1]
        pg=b.new_page(viewport={"width":w,"height":h})
        fn=TMP/f"{name}.html"; fn.write_text(page(size,theme,inner))
        pg.goto("file://"+str(fn)); pg.wait_for_load_state('load'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        # controllo ingombri: elementi oltre il margine inferiore
        over=pg.evaluate("""(lim)=>{let m=[];document.querySelectorAll('.wrap').forEach(w=>{const lb=w.getBoundingClientRect().bottom;let x=0;[...w.children].forEach(c=>x=Math.max(x,c.getBoundingClientRect().bottom));if(x>lb+1)m.push(Math.round(x-lb));if(w.scrollWidth>w.clientWidth+1)m.push('W'+(w.scrollWidth-w.clientWidth))});return m}""",0)
        if over: print('OVER',name,over)
        pg.screenshot(path=str(OUT/f"{name}.png")); pg.close()
    b.close()
print(len(items))
