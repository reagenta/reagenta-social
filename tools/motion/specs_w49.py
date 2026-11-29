V = '/home/claude/work/voice/'
SPECS = {}
def sp(i, theme, foot, scenes): SPECS[i] = dict(theme=theme, id=i, voice=V + i + '.mp3', asr=V + i + '.json', foot=foot, scenes=scenes)

SCRIPTS = {}
SCRIPTS['lun10'] = "Quanto tempo perde il tuo laboratorio sull'esame delle feci. Ave cinquecentosessantadue riunisce tutto nello stesso flusso. Primo, valutazione fisica del campione. Secondo, microscopia digitale con elaborazione delle immagini. Terzo, test chimici e immunologici compatibili. Quarto, revisione dell'operatore in base alla procedura del laboratorio. Installazione e formazione con il nostro team. Salva il video per dopo. Reagenta soluzioni cliniche per il laboratorio."
sp('lun10', 'ecm', ['AVE-562 · Strumento per uso professionale', "La revisione dei risultati resta all'operatore"], [
    dict(at='', items=[dict(t='chip', text='AVE-562 · ESAME DELLE FECI'), dict(t='gap', h=20),
        dict(t='title', text='Esame delle feci|in *un solo flusso*', size=108), dict(t='gap', h=10),
        dict(t='photo', name='ave562', h=430, at='ave')]),
    dict(at='primo', items=[dict(t='chip', text='COME FUNZIONA'), dict(t='gap', h=20),
        dict(t='title', text='*4* passaggi,|un solo sistema', size=100), dict(t='gap', h=20),
        dict(t='row', n='1', text='Valutazione fisica', at='primo'),
        dict(t='row', n='2', text='Microscopia digitale', at='secondo'),
        dict(t='row', n='3', text='Test chimici e immunologici', at='terzo'),
        dict(t='row', n='4', text="Revisione dell'operatore", at='quarto')]),
    dict(at='installazione', items=[dict(t='chip', text='CON IL NOSTRO TEAM'), dict(t='gap', h=30),
        dict(t='title', text='Installazione|e *formazione*', size=112), dict(t='gap', h=10),
        dict(t='sub', text='dalla consegna al primo referto', size=42, at='formazione')]),
    dict(at='salva', items=[dict(t='gap', h=100), dict(t='stamp', text='Salva il video per dopo', size=44), dict(t='gap', h=20),
        dict(t='sub', text='ordini@reagenta.it', size=52, col='white', w='x', at='dopo')]),
])

SCRIPTS['lun18'] = "Quale passaggio dell'esame delle feci vi porta via più tempo. Preparazione del campione. Microscopia. Test immunologici. Refertazione. Raccontacelo nei commenti. Ci interessa capire come lavorano i laboratori della Campania e del Sud. Grazie a tutti per le vostre risposte."
sp('lun18', 'assist', ['Indagine tra i laboratori · Reagenta', 'Rispondi nei commenti'], [
    dict(at='', items=[dict(t='chip', text='DOMANDA AI LABORATORI'), dict(t='gap', h=40),
        dict(t='title', text='Quale passaggio|ti porta via|*più tempo?*', size=112)]),
    dict(at='preparazione', items=[dict(t='chip', text="ESAME DELLE FECI"), dict(t='gap', h=20),
        dict(t='title', text='Scegli *uno*', size=104), dict(t='gap', h=20),
        dict(t='row', n='1', text='Preparazione del campione', at='preparazione'),
        dict(t='row', n='2', text='Microscopia', at='microscopia'),
        dict(t='row', n='3', text='Test immunologici', at='test'),
        dict(t='row', n='4', text='Refertazione', at='refertazione')]),
    dict(at='raccontacelo', items=[dict(t='gap', h=100), dict(t='stamp', text='Scrivilo nei commenti', size=46), dict(t='gap', h=20),
        dict(t='sub', text='Come lavorano i laboratori della Campania e del Sud', size=40, at='campania')]),
])

SCRIPTS['mar10'] = "Tampone faringeo, risultato in cinque minuti. Il test rapido Strep A rileva gli antigeni dello streptococco di gruppo A. Venti test per confezione. Formato a cassetta. Lettura visiva. Marcatura CE. Dispositivo per uso professionale, il risultato lo interpreta il medico. Richiedi una quotazione su reagenta punto it. Reagenta soluzioni cliniche per il laboratorio."
sp('mar10', 'resp', ['Test rapido Strep A (CiTest) · Dispositivo CE per uso professionale', 'Prestazioni e limiti: istruzioni per l\'uso'], [
    dict(at='', items=[dict(t='chip', text='TEST RAPIDO · STREP A'), dict(t='gap', h=20),
        dict(t='title', text='Tampone faringeo:|risultato in *5 minuti*', size=100), dict(t='gap', h=10),
        dict(t='photo', name='strep', h=430, at='rileva')]),
    dict(at='venti', items=[dict(t='chip', text='IN SINTESI'), dict(t='gap', h=20),
        dict(t='title', text='Rileva gli *antigeni*|dello streptococco A', size=78), dict(t='gap', h=20),
        dict(t='row', n='1', text='20 test per confezione', at='venti'),
        dict(t='row', n='2', text='Formato a cassetta', at='formato'),
        dict(t='row', n='3', text='Lettura visiva', at='lettura'),
        dict(t='row', n='4', text='Marcatura CE', at='marcatura')]),
    dict(at='dispositivo', items=[dict(t='chip', text='USO PROFESSIONALE'), dict(t='gap', h=30),
        dict(t='title', text='Il risultato lo|*interpreta il medico*', size=88)]),
    dict(at='richiedi', items=[dict(t='gap', h=100), dict(t='stamp', text='Richiedi una quotazione', size=44), dict(t='gap', h=20),
        dict(t='sub', text='reagenta.it', size=52, col='white', w='x', at='reagenta')]),
])

SCRIPTS['mer10'] = "Civitavecchia, Laboratorio Buonarroti. Installazione del Lumicision CLI mille, analizzatore a chemiluminescenza. Tre passaggi. Installazione. Validazione. Corso di formazione. Dalla consegna al primo referto, con il nostro team. Vuoi un progetto su misura. Scrivici. Reagenta soluzioni cliniche per il laboratorio."
sp('mer10', 'campania', ['Laboratorio Buonarroti · Civitavecchia · 2026', 'Lumicision CLI1000 (Assure Tech) · uso professionale'], [
    dict(at='', items=[dict(t='chip', text='CASE STUDY · CIVITAVECCHIA'), dict(t='gap', h=20),
        dict(t='title', text='Laboratorio *Buonarroti*', size=104), dict(t='gap', h=10),
        dict(t='photo', name='buonarroti_real', h=620, at='civitavecchia')]),
    dict(at='installazione', items=[dict(t='chip', text='LUMICISION CLI1000'), dict(t='gap', h=20),
        dict(t='title', text='Analizzatore a|*chemiluminescenza*', size=82), dict(t='gap', h=20),
        dict(t='row', n='1', text='Installazione', at='installazione'),
        dict(t='row', n='2', text='Validazione', at='validazione'),
        dict(t='row', n='3', text='Corso di formazione', at='corso')]),
    dict(at='dalla', items=[dict(t='chip', text='CON IL NOSTRO TEAM'), dict(t='gap', h=30),
        dict(t='title', text='Dalla consegna|al *primo referto*', size=96)]),
    dict(at='vuoi', items=[dict(t='gap', h=100), dict(t='stamp', text='Vuoi un progetto su misura?', size=44), dict(t='gap', h=20),
        dict(t='sub', text='Scrivici: ordini@reagenta.it', size=44, col='white', w='x', at='scrivici')]),
])

SCRIPTS['gio10'] = "Per leggere un test rapido serve sempre uno strumento. Dipende dal test. Il test rapido H pylori antigene su feci si legge a vista. Lettura in cinque minuti. Venticinque test per kit. Conservazione da due a trenta gradi. Shelf life ventiquattro mesi, dati da scheda prodotto. Dispositivo CE per uso professionale, il risultato lo interpreta il medico. Salva il video per dopo. Reagenta soluzioni cliniche per il laboratorio."
sp('gio10', 'hp', ['Test rapido H. pylori antigene su feci (CiTest) · dati da scheda prodotto', 'Dispositivo CE per uso professionale'], [
    dict(at='', items=[dict(t='chip', text='MITO O FATTO'), dict(t='gap', h=40),
        dict(t='title', text='Un test rapido|serve sempre|*uno strumento?*', size=104)]),
    dict(at='dipende', items=[dict(t='chip', text='FATTO'), dict(t='gap', h=20),
        dict(t='title', text='H. pylori su feci:|*si legge a vista*', size=92), dict(t='gap', h=10),
        dict(t='photo', name='hpylori', h=430, at='pylori')]),
    dict(at='lettura', items=[dict(t='chip', text='I DATI DEL KIT'), dict(t='gap', h=20),
        dict(t='row', n='1', text='Lettura in 5 minuti', at='lettura'),
        dict(t='row', n='2', text='25 test per kit', at='venticinque'),
        dict(t='row', n='3', text='Conservazione 2–30 °C', at='conservazione'),
        dict(t='row', n='4', text='Shelf life 24 mesi', at='shelf')]),
    dict(at='dispositivo', items=[dict(t='chip', text='USO PROFESSIONALE'), dict(t='gap', h=30),
        dict(t='title', text='Il risultato lo|*interpreta il medico*', size=88)]),
    dict(at='salva', items=[dict(t='gap', h=100), dict(t='stamp', text='Salva il video per dopo', size=44)]),
])

SCRIPTS['gio18'] = "Cosa trovi dentro la confezione del test FOB. Venticinque dispositivi test. Provette con tampone per la raccolta. Flaconcini con tampone reagente. Istruzioni per l'uso. Ogni test è monouso e confezionato singolarmente. Il test rileva il sangue occulto nelle feci. Da solo non indica la causa. Uso professionale, risultato da interpretare nel contesto clinico. Salva il video per dopo. Reagenta soluzioni cliniche per il laboratorio."
sp('gio18', 'ves', ['Test rapido sangue occulto fecale (FOB) · uso professionale', 'Risultato da interpretare nel contesto clinico'], [
    dict(at='', items=[dict(t='chip', text='TEST FOB'), dict(t='gap', h=20),
        dict(t='title', text='Cosa trovi nella|*confezione?*', size=104), dict(t='gap', h=10),
        dict(t='photo', name='fob', h=430, at='dentro')]),
    dict(at='venticinque', items=[dict(t='chip', text='NELLA SCATOLA'), dict(t='gap', h=20),
        dict(t='row', n='1', text='25 dispositivi test', at='venticinque'),
        dict(t='row', n='2', text='Provette con tampone', at='provette'),
        dict(t='row', n='3', text='Flaconcini con reagente', at='flaconcini'),
        dict(t='row', n='4', text="Istruzioni per l'uso", at='istruzioni')]),
    dict(at='rileva', items=[dict(t='chip', text='COSA RILEVA'), dict(t='gap', h=30),
        dict(t='title', text='Sangue occulto|*nelle feci*', size=100), dict(t='gap', h=10),
        dict(t='sub', text='da solo non indica la causa', size=42, at='solo')]),
    dict(at='salva', items=[dict(t='gap', h=100), dict(t='stamp', text='Salva il video per dopo', size=44)]),
])

SCRIPTS['ven10'] = "Calprotectina fecale, risultato in cinque minuti. Il test rapido CiTest da dieci test offre lettura visiva. Non richiede strumentazione aggiuntiva. Per soglie e modalità di lettura fai riferimento alle istruzioni per l'uso. Uso professionale, i risultati si interpretano nel contesto clinico. Richiedi una quotazione su reagenta punto it. Reagenta soluzioni cliniche per il laboratorio."
sp('ven10', 'prean', ['Test rapido calprotectina fecale (CiTest) · uso professionale', "Soglie e lettura: istruzioni per l'uso"], [
    dict(at='', items=[dict(t='chip', text='CALPROTECTINA FECALE'), dict(t='gap', h=20),
        dict(t='title', text='Risultato|in *5 minuti*', size=116), dict(t='gap', h=10),
        dict(t='photo', name='calpro', h=430, at='citest')]),
    dict(at='offre', items=[dict(t='chip', text='TEST RAPIDO CITEST'), dict(t='gap', h=20),
        dict(t='row', n='1', text='10 test per confezione', at='offre'),
        dict(t='row', n='2', text='Lettura visiva', at='lettura'),
        dict(t='row', n='3', text='Nessuno strumento aggiuntivo', at='strumentazione')]),
    dict(at='per', items=[dict(t='chip', text='SOGLIE E LETTURA'), dict(t='gap', h=30),
        dict(t='title', text="Fai riferimento|alle *istruzioni*|per l'uso", size=92)]),
    dict(at='richiedi', items=[dict(t='gap', h=100), dict(t='stamp', text='Richiedi una quotazione', size=44), dict(t='gap', h=20),
        dict(t='sub', text='reagenta.it', size=52, col='white', w='x', at='reagenta')]),
])

SCRIPTS['ven18'] = "Hai un laboratorio o una farmacia. Raccontaci come lavori. Chi risponde ha lavorato in laboratorio. Un interlocutore unico, dal preventivo all'assistenza tecnica in ventiquattro quarantotto ore. Telefono, email e sito. Scrivici in DM. Buon weekend dal team Reagenta."
sp('ven18', 's900', ['Reagenta · Via Panoramica 8, Monte di Procida', 'Lun–ven 8:30–18:00'], [
    dict(at='', items=[dict(t='chip', text='LABORATORIO O FARMACIA?'), dict(t='gap', h=40),
        dict(t='title', text='Raccontaci|*come lavori*', size=112)]),
    dict(at='chi', items=[dict(t='chip', text='UN INTERLOCUTORE UNICO'), dict(t='gap', h=30),
        dict(t='title', text='Chi risponde ha|*lavorato in laboratorio*', size=80), dict(t='gap', h=10),
        dict(t='sub', text="dal preventivo all'assistenza in 24–48 ore", size=38, at='assistenza')]),
    dict(at='telefono', items=[dict(t='chip', text='CONTATTI'), dict(t='gap', h=20),
        dict(t='row', n='1', text='081 8045042', at='telefono'),
        dict(t='row', n='2', text='ordini@reagenta.it', at='email'),
        dict(t='row', n='3', text='reagenta.it', at='sito')]),
    dict(at='buon', items=[dict(t='gap', h=100), dict(t='stamp', text='Buon weekend dal team', size=44), dict(t='gap', h=20),
        dict(t='sub', text='Scrivici in DM', size=52, col='white', w='x', at='team')]),
])

STORIES = [
 ('st-lun-0850','resp','DOMANDA DEL GIORNO',"Quanto tempo vi|porta via|*l'esame delle feci?*",None,'Alle 10:00 il flusso in 4 passaggi'),
 ('st-lun-1310','ves','AVE-562','*3 in 1*','ave562','Valutazione fisica, microscopia e test integrati'),
 ('st-lun-1730','assist','RISPONDI','Quale passaggio|vi fa perdere|*più tempo?*',None,'Rispondi nel post delle 18:00'),
 ('st-mar-0850','prean','TAMPONE FARINGEO','Quanto aspettate|il *risultato?*',None,'Alle 10:00 un test rapido da 5 minuti'),
 ('st-mar-1310','s900','STREP A','*20 test*|per confezione','strep','Formato a cassetta, lettura visiva'),
 ('st-mar-1730','ecm','PREANALITICA','Quale errore|preanalitico vedete|*più spesso?*',None,'Alle 18:00 il video sul percorso del campione'),
 ('st-mer-0850','campania','CASE STUDY','Civitavecchia,|Laboratorio *Buonarroti*','buonarroti_real','Alle 10:00 l\'installazione del CLI1000'),
 ('st-mer-1730','rischio','31 DICEMBRE 2026','Il tuo laboratorio|ha già|*un piano?*',None,'Alle 18:00 il video sulle aggregazioni'),
 ('st-mer-1310','turni','LUMICISION CLI1000','*3 passaggi,*|un solo percorso',None,'Installazione, validazione, formazione'),
 ('st-gio-0850','hp','MITO O FATTO','Serve sempre|*uno strumento?*','hpylori','Alle 10:00 il test rapido H. pylori'),
 ('st-gio-1310','rischio','FAQ','Come si|*conserva?*',None,'H. pylori: 2–30 °C, shelf life 24 mesi'),
 ('st-gio-1730','ves','TEST FOB',"Cosa c'è nella|*scatola?*",'fob','Alle 18:00 il contenuto della confezione'),
 ('st-ven-0850','prean','CALPROTECTINA','Risultato in|*5 minuti?*','calpro','Alle 10:00 il test rapido'),
 ('st-ven-1310','assist','CHI RISPONDE','Chi ti risponde|ha lavorato|*in laboratorio*',None,'081 8045042 · lun–ven 8:30–18:00'),
 ('st-ven-1730','s900','BUON WEEKEND','Laboratorio|o farmacia?|*Parliamone*',None,'081 8045042 · ordini@reagenta.it'),
]
import re as _re
def _plain(t): return _re.sub(r'[*|]', ' ', t)
for sid, th, chip, title, photo, line in STORIES:
    SCRIPTS[sid] = _plain(title) + '. ' + _plain(line).replace('·', ' ').replace('–', ' ') + '. Reagenta soluzioni cliniche per il laboratorio. Reagenta.'
    it0 = [dict(t='chip', text=chip), dict(t='gap', h=20), dict(t='title', text=title, size=96 if photo else 112)]
    if photo: it0 += [dict(t='gap', h=10), dict(t='photo', name=photo, h=500 if photo == 'buonarroti_real' else 420)]
    it0 += [dict(t='gap', h=30), dict(t='stamp', text=line, size=34)]
    sp(sid, th, ['Reagenta · Soluzioni per la diagnostica di laboratorio', 'Prodotti per uso professionale'], [dict(at='', items=it0)])

sp('mar18', 'turni', ['Fonte: SIBioC – Società Italiana di Biochimica Clinica', 'Valgono sempre le procedure del tuo laboratorio'], [
    dict(at='', items=[dict(t='chip', text='PREANALITICA'), dict(t='gap', h=40),
        dict(t='title', text='Il campione si può|*rovinare* prima|di arrivare|in laboratorio', size=100)]),
    dict(at='secondo', items=[dict(t='chip', text='FASE PREANALITICA'), dict(t='gap', h=30),
        dict(t='card', num='60–70%', label='degli errori di laboratorio|nasce prima dell\'analisi', size=150),
        dict(t='sub', text='società italiana di biochimica clinica', size=36, at='biochimica')]),
    dict(at='quando', items=[dict(t='chip', text='QUANDO IL PAZIENTE ENTRA'), dict(t='gap', h=20),
        dict(t='title', text="Si parte dall'*identificazione*", size=80), dict(t='gap', h=20),
        dict(t='row', n='1', text='Nome e cognome', at='nome'),
        dict(t='row', n='2', text='Un secondo dato', at='secondo'),
        dict(t='row', n='3', text='Confronto con la richiesta', at='confrontati')]),
    dict(at='poi', items=[dict(t='chip', text='DAL PRELIEVO AL TRASPORTO'), dict(t='gap', h=20),
        dict(t='row', n='1', text='Provetta giusta', at='provetta'),
        dict(t='row', n='2', text='Etichetta davanti al paziente', at='etichetta'),
        dict(t='row', n='3', text='Provette in verticale', at='verticale'),
        dict(t='row', n='4', text='Senza urti, con i tempi previsti', at='urti')]),
    dict(at='un errore', items=[dict(t='chip', text='IN LABORATORIO NON SI RECUPERA'), dict(t='gap', h=30),
        dict(t='title', text='Un errore|*preanalitico*|non si corregge|in laboratorio', size=96)]),
    dict(at='dove', items=[dict(t='gap', h=100), dict(t='stamp', text='Dove perdete più campioni?', size=44), dict(t='gap', h=20),
        dict(t='sub', text='Scrivilo nei commenti', size=52, col='white', w='x', at='scrivetelo')]),
])

sp('mer18', 'rischio', ['Fonti: Accordo Stato-Regioni 23/3/2011 · Regione Campania · proroga nazionale dei termini (FNOB)', 'Verifica i provvedimenti vigenti con la tua associazione di categoria'], [
    dict(at='', items=[dict(t='chip', text='LABORATORI ACCREDITATI'), dict(t='gap', h=40),
        dict(t='title', text='Il *31 dicembre*|2026 è vicino', size=116)]),
    dict(at='accordo', items=[dict(t='chip', text='ACCORDO STATO-REGIONI 2011'), dict(t='gap', h=30),
        dict(t='card', num='200.000', label="esami l'anno|soglia minima di efficienza", size=140),
        dict(t='sub', text='chi non la raggiunge da solo deve aggregarsi', size=38, at='chi')]),
    dict(at='in campania', items=[dict(t='chip', text='IN CAMPANIA'), dict(t='gap', h=30),
        dict(t='title', text='Prestazioni a carico|del servizio regionale|*solo da aggregazioni*', size=76), dict(t='gap', h=10),
        dict(t='sub', text='che garantiscono la soglia', size=44, at='garantiscono')]),
    dict(at='il termine', items=[dict(t='chip', text='TERMINE NAZIONALE'), dict(t='gap', h=30),
        dict(t='card', num='31/12/2026', label="termine prorogato|per l'adeguamento", size=112, accent='sky')]),
    dict(at='verificate', items=[dict(t='gap', h=100), dict(t='stamp', text='Verifica la tua posizione', size=44), dict(t='gap', h=20),
        dict(t='sub', text='con la tua associazione di categoria', size=40, at='associazione')]),
    dict(at='il vostro', items=[dict(t='gap', h=100), dict(t='stamp', text='Il tuo laboratorio ha già un piano?', size=40), dict(t='gap', h=20),
        dict(t='sub', text='Scrivilo nei commenti', size=52, col='white', w='x', at='scrivetelo')]),
])
