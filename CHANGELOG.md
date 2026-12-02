## 0.4.1 — 2026-12-02

- Hall of Fame: data originale d’ingresso visibile sulle card, nelle Storie e nell’amministrazione, in DE/EN/FR. Giorno calcolato nel fuso svizzero, senza cambiare dati storici o priorità. Per date assenti o non valide viene mostrata una dicitura, senza inventare un giorno.
- Aggiornamento applicativo firmato per Mint 0.3.3 e Raspberry 0.4.0, con pacchetti distinti e backup prima dell’installazione. Nessuna migrazione del database e nessuna sostituzione automatica del servizio root.
- Incluse le funzioni di predisposizione delle nuove filiali dell’anteprima 0.4.0. Il comando opzionale per la priorità LAN/Wi-Fi resta separato e non viene attivato dall’aggiornamento. Il personaggio Luigi resta escluso.

## 0.4.0 — anteprima Raspberry pubblicata il 2026-11-25

- Installer da terminale con download GitHub verificato, configurazione automatica della TV e riavvio opzionale; candidato Raspberry separato dalla release stabile.

- Installer Raspberry Pi OS Desktop Trixie ARM64, PHP 8.4, profilo a un worker e diagnostica USB.
- Aggiornamenti firmati GitHub distinti per Raspberry/Mint, con backup e ripristino.
- Predisposizione esplicita delle nuove filiali senza codice al primo setup; chiusura automatica dopo il primo amministratore.
- Schermata TV con un solo indirizzo della rete locale e passaggio automatico alla Dashboard dopo il setup.
- Guide EN/DE/FR e istruzioni di installazione aggiornate. Collaudo Raspberry fisico ancora necessario.

## 0.3.3 — 2026-11-20

- Nuova scena natalizia con cinque illustrazioni trasparenti locali: Babbo Natale su slitta, renna, schiaccianoci, Zuckerstangen e alberi con regali; ghirlanda illuminata, campanelle, stelle, palline e neve.
- Renna e schiaccianoci entrano ed escono da lati casuali: salti, marcia o capolino. Percorsi e altezze cambiano a ogni apparizione, con intervalli invisibili di 5–15 secondi.
- Babbo Natale saluta durante il volo lungo il bordo inferiore; gambe, testa e bastoncini hanno movimenti più evidenti. Le animazioni concluse vengono rilasciate prima del passaggio successivo.
- Pausa, scheda nascosta, movimento ridotto e disattivazione degli effetti rispettati. Decorazioni assenti su countdown e archivi. Calendario invariato: 1 dicembre–6 gennaio compresi, Europe/Zurich.
- PNG inclusi senza alterazioni nel pacchetto firmato; guida EN/DE/FR e Docs aggiornati. Schema, servizio aggiornamenti, utenti, foto e storico invariati.

## 0.3.2 — 2026-11-13

- Nuovo menu Countdowns per creare e modificare fino a 20 countdown personali con immagine, titolo (100 caratteri), didascalia (280), data e ora facoltativa, nel fuso Europe/Zurich.
- Comandi indipendenti per mostrare/nascondere sulla TV ed eliminare. Gli scaduti spariscono dalla TV e dai controlli di visibilità; restano consultabili e modificabili nell’amministrazione.
- Immagini JPEG/PNG/WebP caricate con la normalizzazione esistente, sfondo a schermo intero, tema blu e testo adattabile; supporto a conteggi fino a cinque cifre per i giorni.
- Valori inseriti conservati quando la validazione fallisce. Date inesistenti, passate o saltate dal cambio d’ora rifiutate. Una vecchia pagina Impostazioni non disattiva countdown creati nel frattempo.
- Foto precedenti conservate per storico e backup; salvataggi atomici e pulizia delle nuove immagini in caso di errore. Test di backup e ripristino con metadata, immagini, utenti e team.
- Schema database invariato; countdown GTA VI e Doomsday e preferenze esistenti preservati. Guide EN/DE/FR e Docs aggiornati.

## 0.3.1 — 2026-11-13

- Countdown temporanei GTA VI (19 novembre 2026) e Avengers: Doomsday (16 dicembre 2026, uscita svizzera).
- 23 sfondi GTA VI e 6 Doomsday forniti dal proprietario del progetto, ottimizzati fino a 1920 × 1080 senza ritoccare l’illustrazione. Selezione casuale senza ripetizioni immediate quando possibile.
- Temi rosa/viola e verde scuro, giorni/ore/minuti/secondi e data in EN/DE/FR. Nessun caricamento di immagini da servizi esterni.
- Due interruttori indipendenti in Impostazioni. Alla mezzanotte Europe/Zurich del giorno d’uscita spariscono pagina e controllo; nessuna ricorrenza annuale, nessun countdown negli archivi.
- Scadenza controllata anche dalla TV aperta, in pausa o senza rete; rimozione al ritorno da una scheda sospesa. Le decorazioni stagionali non coprono le pagine countdown.
- Packaging JPEG binario con checksum, senza modificare il validatore dei sistemi già installati. Database, utenti, foto e storico invariati.
- Guide e documentazione aggiornate.

## 0.2.9 — 2026-11-02
- Corretto il pacchetto 0.2.8: il launcher nella radice non era ammesso dal validatore dei servizi già installati. Il pacchetto torna a usare deploy/upgrade-mint.sh, senza allargare i percorsi autorizzati.
- La creazione dello ZIP ora esegue anche il validatore di estrazione dell’updater: un pacchetto rifiutato non viene prodotto come release installabile.
- Documentata l’abilitazione una tantum del servizio v4 per il pulsante Scarica e installa ora, mantenendo GitHub e senza reinstallare l’applicazione.
- Conservate le correzioni dei decimali Service/Ticket e le decorazioni precedenti. Nessuna migrazione dei dati.

## 0.3.0 — 2026-11-03

- Hall of Fame: scelta alla rimozione di un Mitarbeiter, conservazione della foto e dedica DE/EN/FR modificabile (500 caratteri per lingua).
- Due pagine TV: card con titolo e stemma dorato, fino a sei per schermata; ritratto con dedica selezionato casualmente senza ripetizioni consecutive quando possibile.
- Priorità di sette giorni ai nuovi inserimenti, con alternanza tra nuovi membri. Le modifiche non rinnovano la priorità.
- Fino a due Mitarbeiter del mese, foto intere affiancate e messaggio condiviso; compatibilità con i premi già salvati.
- Carnevale: maschere, coriandoli e nastri. Periodo automatico Schmutziger Donnerstag–Güdisdienstag, con intervallo locale personalizzabile per anno.
- Natale con luci, neve, regali e slitta; Pasqua con conigli, uova, petali e farfalle. Pause, movimento ridotto e disattivazione rispettati.
- Halloween dal 20 ottobre al 5 novembre compreso, Europe/Zurich.
- Guide EN/DE/FR e Docs aggiornati. Schema SQLite invariato: dati, utenti, foto e storico mantenuti.

## 0.2.8 — 2026-11-02
- Team Targets: obiettivo e risultato corrente Service/Ticket accettano decimali sotto 1 con punto o virgola (0.6 / 0,6); visualizzazione TV senza arrotondamento a interi. Zero, valori mancanti, mesi e storico restano distinti.
- Comando Scarica e installa ora con conferma della versione mostrata; richieste obsolete o durante download/installazione rifiutate. Il servizio v4 installa anche fuori dalla finestra notturna dopo il backup verificato.
- Nuovo avvio immediato `sudo bash aggiorna-ora.sh --channel blog|github` dalla release estratta per aggiornare anche i servizi precedenti. Non richiede una nuova configurazione dell'applicazione.
- Docs, guida DE/EN/FR e pacchetto blog con entrambi i manifest firmati aggiornati. Nessuna migrazione del database; conservate le decorazioni distribuite nella 0.2.7.

## 0.2.7 — 2026-10-30
- Pipistrelli con percorsi casuali su tutto lo schermo, ragnatele laterali e ragni che scendono. Rispetto di pausa, schede nascoste, movimento ridotto e impostazioni degli effetti. Halloween resta attivo fino al 15 novembre incluso.

## 0.2.6 — 2026-10-29
- Halloween prolungato fino al 15 novembre compreso: le decorazioni rimangono attive dal 20 ottobre e scompaiono il 16 novembre alle 00:00, fuso Europe/Zurich.
- Test delle date di inizio/fine, impostazioni e guida DE/EN/FR aggiornati. Dati e altre festività invariati.

## 0.2.5 — 2026-10-29
- Decorazioni TV animate automatiche: Halloween dal 20 ottobre al 1 novembre, Natale dal 1 dicembre al 6 gennaio, Pasqua dalla Domenica delle Palme al lunedì di Pasqua.
- Calcolo annuale della Pasqua e fuso Europe/Zurich; decorazioni disattivabili e rispetto del movimento ridotto. Scadenza locale anche senza rete.
- Nuova pagina Motto della settimana con testi DE/EN/FR, autore facoltativo, selezione settimana ISO e adattamento del testo. Le settimane vuote vengono saltate senza riproporre il motto precedente.
- Guida aggiornata nelle tre lingue. Nessuna modifica distruttiva allo schema o ai dati esistenti.
- Include il protocollo aggiornamenti v4, progresso, note, installazione immediata e annullamento. Le funzioni operative v4 richiedono l'aggiornamento manuale iniziale del servizio root; il normale ZIP automatico conserva servizio e canale esistenti.
- Pubblicazione blog con stable.json (servizi precedenti) e update.json (v4), entrambi firmati. Backup verificato e recupero di directory release inattive nell'updater v4.

## 0.2.4 — 2026-10-19
- Service Podium: decimali sotto 1 accettati, conservati e visualizzati; separatore punto o virgola.
- Servizio v3 per aggiornamenti GitHub pubblici senza token, con backup, verifica firme e finestra notturna.
- Relay pubblico per il vecchio canale blog, senza credenziali sul hosting.
- Comando di rilascio per test, pacchetti firmati, push normale e pubblicazione di Release complete.
- Dati esistenti conservati. I valori già troncati da vecchie versioni richiedono reinserimento.

## 0.2.3 — 2026-10-18
- Firma “By Luigi Juan Pranzo” con link al blog su TV, amministrazione, accesso, setup e guida.
- Pacchetto e manifest firmato compatibili con il servizio blog v1 già installato.
- Relay PHP CLI per pubblicare sul blog le release GitHub private, configurabile sul hosting senza interventi sul Mint.
- Indicazione della fonte aggiornamenti in base al servizio realmente configurato.
- Nessuna modifica allo schema SQLite o alla chiave di firma; dati e valori manuali conservati.

## 0.2.2 — 2026-10-18
- Aggiornamenti dalla repository privata ITALIANJOB97/Pulse tramite GitHub Releases.
- Credenziale di sola lettura su Mint, configurazione guidata e nessuna credenziale inviata al CDN.
- Manifest Ed25519, pacchetti verificati, backup e installazione notturna conservati.
- Servizio aggiornamenti v2: migrazione manuale una tantum dalla fonte blog.
- Repository e pacchetti privi di dati del negozio e della chiave privata di firma.

## 0.2.1 — 2026-10-17
- Team Targets: obiettivo e risultato corrente Service/Ticket entrambi manuali, indipendenti dal podio.
- Campi modificabili per mese, valori sconosciuti lasciati vuoti e zero conservato come risultato valido.
- Guida e aiuti EN/DE/FR aggiornati. Nessuna modifica allo schema o ai dati esistenti.

## 0.2.0 — 2026-10-17
- Guida locale e pubblicabile separatamente sul blog in DE/EN/FR.
- Transfer Tracker: domenica configurabile, dati conservati e totale visibile coerente.
- Team Targets: Service/Ticket mensile del team, obiettivo manuale e risultato aggregato dal podio.
- TV blu Digitec #00559D e bianco; foto complete, team in una pagina, galleria senza didascalie tagliate.
- Anteprima foto prima del caricamento e accesso diretto alla guida.
- Bootstrap di aggiornamento Mint non distruttivo, report USB, backup protetto prima delle modifiche.
- Servizio separato: canale Ed25519, controlli ogni 30 minuti, finestra notturna configurabile, pausa/rinvio/riprova, rollback e recupero prima dell'avvio PHP.
- Chiave privata esclusa dai pacchetti; strumenti per produrre ZIP e canale firmato.

# PULSE · Dietikon

## 0.1.2 — 15 ottobre 2026

- Rapporti automatici dell'installer Mint, anche in caso di errore, con esito preservato.
- Diagnosi offline separata per il supporto tramite USB delle installazioni esistenti.
- Raccolta di stato servizi, permessi, risposta HTTP e log con oscuramento delle credenziali riconoscibili.
- Pacchetto ZIP di sola diagnosi; nessuna modifica allo schema o ai contenuti dell'applicazione.
## 0.1.1 — 15 ottobre 2026

- Installazione dedicata a Linux Mint 22.x amd64 con PHP 8.3 dai repository.
- Compatibilità applicativa con PHP 8.3 e versioni successive.
- Avvio TV nella sessione Cinnamon, MATE o Xfce, profilo Chromium dedicato,
  supervisione del browser e comandi di arresto e disabilitazione autostart.
- Guida Mint completa e pacchetto ZIP privo di dati e credenziali.
- Nessuna migrazione dello schema: i backup PULSE 0.1.0 restano compatibili.

## 0.1.0

Prima base PHP per Raspberry Pi: amministrazione, nove pagine TV,
EN/DE/FR, gestione immagini, archivio, backup e avvisi aggiornamenti.
