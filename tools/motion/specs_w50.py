V = '/home/claude/work/voice/'
SPECS = {}
SCRIPTS = {}
def sp(i, theme, foot, scenes): SPECS[i] = dict(theme=theme, id=i, voice=V + i + '.mp3', asr=V + i + '.json', foot=foot, scenes=scenes)

def cta(at, stamp, sub, subat, h=100):
    return dict(at=at, items=[dict(t='gap', h=h), dict(t='stamp', text=stamp, size=44), dict(t='gap', h=20),
        dict(t='sub', text=sub, size=52, col='white', w='x', at=subat)])

# ---------- Mar 8/12 · combo respiratorio (solo per le storie di oggi) ----------
SCRIPTS['mar10'] = "Un tampone, più patogeni respiratori. Il test rapido combo rileva da tampone nasofaringeo. Sars-Cov-2. Influenza A e B. RSV. Adenovirus. Mycoplasma pneumoniae. Esito in quindici minuti. Formato a cassetta, senza strumentazione aggiuntiva. Dispositivo CE-IVD per uso professionale, il risultato lo interpreta il medico. Dettagli su reagenta punto it."
sp('mar10', 'resp', ['Test rapido antigenico combo · Dispositivo CE-IVD per uso professionale', "L'interpretazione del risultato spetta al medico"], [
    dict(at='', items=[dict(t='chip', text='TEST RAPIDO · COMBO RESPIRATORIO'), dict(t='gap', h=20),
        dict(t='title', text='Un tampone,|più *patogeni*|respiratori', size=104), dict(t='gap', h=10),
        dict(t='photo', name='combo', h=430, at='rileva')]),
    dict(at='sars-cov-2', items=[dict(t='chip', text='DA TAMPONE NASOFARINGEO'), dict(t='gap', h=10),
        dict(t='row', n='1', text='SARS-CoV-2', at='sars-cov-2'),
        dict(t='row', n='2', text='Influenza A e B', at='influenza'),
        dict(t='row', n='3', text='RSV', at='rsv'),
        dict(t='row', n='4', text='Adenovirus', at='adenovirus'),
        dict(t='row', n='5', text='Mycoplasma pneumoniae', at='mycoplasma')]),
    dict(at='esito', items=[dict(t='chip', text='FORMATO A CASSETTA'), dict(t='gap', h=20),
        dict(t='card', num='15 min', label="per l'esito|senza strumentazione aggiuntiva", size=150, at='quindici')]),
    dict(at='dispositivo', items=[dict(t='chip', text='USO PROFESSIONALE'), dict(t='gap', h=30),
        dict(t='title', text='Il risultato lo|*interpreta il medico*', size=88)]),
    cta('dettagli', 'Dettagli su reagenta.it', 'reagenta.it', 'reagenta'),
])

# ---------- Mar 8/12 18:00 · KUNIV PLUS ----------
SCRIPTS['mar18'] = "Il campo operatorio in un'unica confezione sterile. Il kit chirurgico universale KUNIV PLUS di MABE Medical è un set sterile monouso. Teli chirurgici con bordo adesivo. Accessori in TNT. Sterilizzato a ossido di etilene. Meno componenti da predisporre uno a uno, più ordine in sala. Per ospedali, cliniche e centri chirurgici. Richiedi una quotazione su reagenta punto it."
sp('mar18', 'ves', ['Kit chirurgico universale KUNIV PLUS (MABE Medical) · set sterile monouso', 'Sterilizzato a ossido di etilene'], [
    dict(at='', items=[dict(t='chip', text='KIT CHIRURGICO · KUNIV PLUS'), dict(t='gap', h=20),
        dict(t='title', text="Il campo operatorio|in *un'unica confezione*|sterile", size=92), dict(t='gap', h=10),
        dict(t='photo', name='kit', h=400, at='kit')]),
    dict(at='teli', items=[dict(t='chip', text='SET STERILE MONOUSO'), dict(t='gap', h=20),
        dict(t='title', text='Cosa *contiene*', size=96), dict(t='gap', h=20),
        dict(t='row', n='1', text='Teli con bordo adesivo', at='teli'),
        dict(t='row', n='2', text='Accessori in TNT', at='accessori'),
        dict(t='row', n='3', text='Sterilizzato a ossido di etilene', at='sterilizzato')]),
    dict(at='meno', items=[dict(t='chip', text='IN SALA OPERATORIA'), dict(t='gap', h=30),
        dict(t='title', text='Meno componenti|da predisporre,|*più ordine in sala*', size=92)]),
    dict(at='per ospedali', items=[dict(t='chip', text='OSPEDALI · CLINICHE · CENTRI CHIRURGICI'), dict(t='gap', h=70),
        dict(t='stamp', text='Richiedi una quotazione', size=44), dict(t='gap', h=20),
        dict(t='sub', text='reagenta.it', size=52, col='white', w='x', at='reagenta')]),
])

# ---------- Mer 9/12 10:00 · LIR Pagani ----------
SCRIPTS['mer10'] = "Pagani, Gruppo LIR. Due sistemi, un unico progetto. Abbiamo installato e validato AVE cinquecentosessantadue, per l'automazione della parassitologia su vetrino con intelligenza artificiale. E Reagenta Pro, il laboratorio da banco per l'immunofluorescenza quantitativa. Tre tappe. Installazione. Corso di formazione. Validazione. Vuoi un progetto su misura per il tuo laboratorio? Richiedi una quotazione su reagenta punto it."
sp('mer10', 'campania', ['Gruppo LIR (Laboratori Italiani Riuniti) · Pagani', 'AVE-562 e Reagenta Pro · strumenti per uso professionale'], [
    dict(at='', items=[dict(t='chip', text='CASE STUDY · PAGANI'), dict(t='gap', h=40),
        dict(t='title', text='Gruppo *LIR*|due sistemi,|un unico progetto', size=100)]),
    dict(at='abbiamo installato', items=[dict(t='chip', text='AVE-562'), dict(t='gap', h=20),
        dict(t='title', text='Parassitologia su vetrino|con *intelligenza artificiale*', size=72), dict(t='gap', h=10),
        dict(t='photo', name='ave562', h=420, at='ave')]),
    dict(at='e reagenta', items=[dict(t='chip', text='REAGENTA PRO'), dict(t='gap', h=20),
        dict(t='title', text='Immunofluorescenza|*quantitativa* da banco', size=76), dict(t='gap', h=10),
        dict(t='photo', name='pro', h=420, at='laboratorio')]),
    dict(at='tre tappe', items=[dict(t='chip', text='IL PERCORSO'), dict(t='gap', h=20),
        dict(t='title', text='Tre *tappe*', size=104), dict(t='gap', h=20),
        dict(t='row', n='1', text='Installazione', at='installazione'),
        dict(t='row', n='2', text='Corso di formazione', at='corso'),
        dict(t='row', n='3', text='Validazione', at='validazione')]),
    dict(at='vuoi', items=[dict(t='gap', h=100), dict(t='stamp', text='Vuoi un progetto su misura?', size=44), dict(t='gap', h=20),
        dict(t='sub', text='reagenta.it', size=52, col='white', w='x', at='reagenta')]),
])

# ---------- Mer 9/12 18:00 · Arenella ----------
SCRIPTS['mer18'] = "Quattro test su un solo banco: il caso del Laboratorio Arenella. A Napoli abbiamo installato e validato Reagenta Pro. Poi abbiamo formato il personale per l'uso di quattro test. Tetano. Sangue occulto fecale. Calprotectina. Helicobacter pylori. Un laboratorio da banco, con installazione, validazione e formazione. Scrivici."
sp('mer18', 'prean', ['Laboratorio Arenella · Napoli · Reagenta Pro', 'Dispositivi per uso professionale'], [
    dict(at='', items=[dict(t='chip', text='CASE STUDY · NAPOLI'), dict(t='gap', h=20),
        dict(t='title', text='*Quattro test*|su un solo banco', size=104), dict(t='gap', h=10),
        dict(t='photo', name='pro', h=430, at='laboratorio arenella')]),
    dict(at='a napoli', items=[dict(t='chip', text='LABORATORIO ARENELLA'), dict(t='gap', h=30),
        dict(t='title', text='Reagenta Pro|installato e *validato*', size=92), dict(t='gap', h=10),
        dict(t='sub', text='poi la formazione del personale', size=44, at='poi')]),
    dict(at='tetano', items=[dict(t='chip', text='I QUATTRO TEST'), dict(t='gap', h=20),
        dict(t='row', n='1', text='Tetano', at='tetano'),
        dict(t='row', n='2', text='FOB · sangue occulto fecale', at='sangue'),
        dict(t='row', n='3', text='Calprotectina', at='calprotectina'),
        dict(t='row', n='4', text='Helicobacter pylori', at='helicobacter')]),
    dict(at='un laboratorio', items=[dict(t='chip', text='CON IL NOSTRO TEAM'), dict(t='gap', h=30),
        dict(t='title', text='Un laboratorio|*da banco*', size=104), dict(t='gap', h=10),
        dict(t='sub', text='installazione · validazione · formazione', size=40, at='installazione'), dict(t='gap', h=60),
        dict(t='stamp', text='Scrivici in DM', size=44, at='scrivici')]),
])

# ---------- Gio 10/12 10:00 · AutoLumo S900 ----------
SCRIPTS['gio10'] = "Dal campione al risultato in quattro passi. Così lavora AutoLumo S novecento. Primo, carichi campioni e reagenti. Secondo, parte la reazione di chemiluminescenza. Terzo, il segnale viene letto. Quarto, il risultato è pronto. Fino a centottanta test all'ora. Diciannove minuti al primo risultato. Tre posizioni STAT indipendenti. Menu e analiti vanno verificati nei reagenti compatibili. Richiedi una quotazione su reagenta punto it."
sp('gio10', 's900', ['AutoLumo S900 · analizzatore automatico per immunodosaggi in chemiluminescenza', 'Menu e analiti da verificare nei reagenti compatibili'], [
    dict(at='', items=[dict(t='chip', text='AUTOLUMO S900 · CLIA'), dict(t='gap', h=20),
        dict(t='title', text='Dal campione|al risultato|in *4 passi*', size=100), dict(t='gap', h=10),
        dict(t='photo', name='s900', h=420, at='lavora')]),
    dict(at='primo', items=[dict(t='chip', text='COME LAVORA'), dict(t='gap', h=20),
        dict(t='row', n='1', text='Carichi campioni e reagenti', at='primo'),
        dict(t='row', n='2', text='Parte la reazione CLIA', at='secondo'),
        dict(t='row', n='3', text='Il segnale viene letto', at='terzo'),
        dict(t='row', n='4', text='Il risultato è pronto', at='quarto')]),
    dict(at='fino a', items=[dict(t='chip', text='I NUMERI'), dict(t='gap', h=20),
        dict(t='card', num='180', label="test all'ora|capacità massima", size=150, at='centottanta'),
        dict(t='card', num='19 min', label='al primo risultato', size=130, accent='sky', at='diciannove')]),
    dict(at='tre posizioni', items=[dict(t='chip', text='URGENZE'), dict(t='gap', h=20),
        dict(t='card', num='3', label='posizioni STAT|indipendenti', size=170, at='tre'), dict(t='gap', h=30),
        dict(t='sub', text='Menu e analiti da verificare|nei reagenti compatibili', size=38, at='menu')]),
    cta('richiedi', 'Richiedi una quotazione', 'reagenta.it', 'reagenta'),
])

# ---------- Gio 10/12 18:00 · assistenza ----------
SCRIPTS['gio18'] = "Se lo strumento si ferma, a chi telefoni? Con Reagenta hai un referente tecnico fin dall'installazione. Installazione seguita dal nostro team. Formazione del personale. Assistenza tecnica in ventiquattro, quarantotto ore. Scrivici in DM."
sp('gio18', 'assist', ['Reagenta · installazione, formazione e assistenza tecnica', 'Tempi di assistenza: 24–48 ore'], [
    dict(at='', items=[dict(t='chip', text='ASSISTENZA TECNICA'), dict(t='gap', h=40),
        dict(t='title', text='Se lo strumento|si ferma,|*a chi telefoni?*', size=108)]),
    dict(at='un referente', items=[dict(t='chip', text='CON REAGENTA'), dict(t='gap', h=30),
        dict(t='title', text='Un *referente tecnico*|fin dall\'installazione', size=84)]),
    dict(at='installazione seguita', items=[dict(t='chip', text='COSA INCLUDE'), dict(t='gap', h=20),
        dict(t='row', n='1', text='Installazione seguita dal team', at='installazione seguita'),
        dict(t='row', n='2', text='Formazione del personale', at='formazione'),
        dict(t='row', n='3', text='Assistenza in 24–48 ore', at='assistenza')]),
    cta('scrivici', 'Scrivici in DM', 'ordini@reagenta.it', 'scrivici', h=100),
])

# ---------- Ven 11/12 10:00 · webinar ----------
SCRIPTS['ven10'] = "Dal campione al referto, in pratica: un webinar in arrivo. Un percorso pratico sulle metodiche CLIA e sui flussi di lavoro del laboratorio moderno. Con sessione di domande dal vivo. Le iscrizioni sono in apertura. Data e dettagli su reagenta punto it barra news."
sp('ven10', 'turni', ['Webinar: data e orario non ancora comunicati', 'Dettagli su reagenta.it/news'], [
    dict(at='', items=[dict(t='chip', text='WEBINAR · PROSSIMAMENTE'), dict(t='gap', h=40),
        dict(t='title', text='Dal campione|*al referto*,|in pratica', size=108)]),
    dict(at='un percorso', items=[dict(t='chip', text='IL PERCORSO'), dict(t='gap', h=20),
        dict(t='title', text='Un percorso *pratico*', size=84), dict(t='gap', h=20),
        dict(t='row', n='1', text='Metodiche CLIA', at='metodiche'),
        dict(t='row', n='2', text='Flussi di lavoro del laboratorio', at='flussi'),
        dict(t='row', n='3', text='Domande dal vivo', at='domande')]),
    dict(at='le iscrizioni', items=[dict(t='gap', h=100), dict(t='stamp', text='Iscrizioni in apertura', size=44), dict(t='gap', h=20),
        dict(t='sub', text='reagenta.it/news', size=52, col='white', w='x', at='data')]),
])

# ---------- Ven 11/12 18:00 · richiesta e consegna ----------
SCRIPTS['ven18'] = "Dalla richiesta alla consegna: come funziona in tre passi. Primo, richiedi una quotazione su reagenta punto it. Secondo, un referente ti risponde: interlocutore unico, dal preventivo all'assistenza. Terzo, spedizione tracciata in ventiquattro, quarantotto ore, secondo disponibilità. Per chi gestisce gli acquisti di laboratori, farmacie ed enti. Chiama lo zero otto uno, otto zero quattro cinque zero quattro due. Lunedì, venerdì, dalle otto e trenta alle diciotto."
sp('ven18', 'ecm', ['Spedizione tracciata in 24/48 ore, secondo disponibilità', 'Tel. 081 8045042 · ordini@reagenta.it'], [
    dict(at='', items=[dict(t='chip', text='ACQUISTI · LABORATORI E FARMACIE'), dict(t='gap', h=40),
        dict(t='title', text='Dalla richiesta|*alla consegna*|in 3 passi', size=104)]),
    dict(at='primo', items=[dict(t='chip', text='COME FUNZIONA'), dict(t='gap', h=20),
        dict(t='row', n='1', text='Richiedi una quotazione', at='primo'),
        dict(t='row', n='2', text='Un referente unico ti risponde', at='secondo'),
        dict(t='row', n='3', text='Spedizione tracciata 24/48 ore', at='terzo')]),
    dict(at='per chi', items=[dict(t='chip', text='PER CHI GESTISCE GLI ACQUISTI'), dict(t='gap', h=30),
        dict(t='title', text='Laboratori,|farmacie, *enti*', size=100)]),
    dict(at='chiama', items=[dict(t='gap', h=80), dict(t='stamp', text='Chiamaci: 081 8045042', size=46), dict(t='gap', h=20),
        dict(t='sub', text='Lunedì–venerdì · 8:30–18:00', size=46, col='white', w='x', at='lunedi')]),
])
