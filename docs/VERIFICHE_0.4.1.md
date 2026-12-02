# Verifiche PULSE 0.4.1 — 2 dicembre 2026

Aggiornamento applicativo: mostrare la data originale della Hall of Fame sulle
card TV, nelle Storie e nell’amministrazione, senza modificare lo storico.
Pacchetti distinti Mint e Raspberry; stessa chiave pubblica di fiducia.
Nessuna migrazione SQLite o sostituzione automatica del servizio root.

## Prove eseguite sul codice di rilascio

- Tutte le 13 suite PHP applicative superate con PHP 8.3.36: core, onboarding,
  funzioni 0.2.0, decimali podio/target, Hall, countdown temporanei e personalizzati,
  stagioni, protocollo, relay, firme e ripristino.
- 65 controlli Hall: data originale, giorno svizzero, ora legale, dati mancanti,
  modifica senza cambio della data, priorità dei nuovi membri e foto nei backup.
- JavaScript persone superato con fuso del processo Pacific/Honolulu; suite
  stagioni e countdown superate. Sintassi screen.js e publisher Python verificata.
- Flusso HTTP di onboarding superato: protezione normale, preparazione esplicita,
  primo admin, rifiuto CSRF/origine/proxy e chiusura definitiva del setup.
- Ubuntu WSL: 41 test updater, 27 protocollo, 7 diagnostica, 16 bootstrap Raspberry,
  17 LAN/Wi-Fi e suite chiosco superati. Backup/ripristino usano SQLite e file
  temporanei reali; systemd, browser e collegamenti di rete sono simulati.
- Publisher reale in fixture isolata: firme Ed25519 e pacchetti separati.
  Il collaudo usa una chiave temporanea e non accede alla chiave di produzione.
- Migrazione applicativa reale da 0.3.3 e 0.4.0 con PHP: tabelle, account/password,
  immagini, archivi, impostazioni e chiave TV conservati.
- Pacchetti accettati dai validatori originali degli updater Mint 0.3.3 e
  Raspberry 0.4.0; archivi alterati e percorsi inattesi rifiutati.

La verifica visiva della funzione del 1 dicembre resta valida: Full HD con sei
card, Storie, etichette EN/DE/FR e amministrazione a 390 px, senza tagli.
La preparazione del rilascio non modifica il rendering verificato.
Un controllo aggiuntivo non necessario alla modifica, `targets-decimals.cjs`,
non è partito perché Playwright non è installato nel checkout; i 46 controlli
PHP sui decimali sono superati. Non viene dichiarato come test browser eseguito.

## Controlli degli artefatti e pubblicazione

Il builder controlla CRC, inventario e checksum di ogni file e rifiuta dati
locali, chiavi private e percorsi inattesi. Il publisher verifica firme,
piattaforme, versioni, dimensioni e SHA256; carica prima una bozza e la rende
visibile agli updater solo dopo la verifica degli allegati. Non sovrascrive
release esistenti. La verifica dei download pubblici viene conservata con
gli artefatti locali in `dist/GitHub/v0.4.1/verification-public.json`.

## Esito della pubblicazione

Pubblicata il 2 dicembre come [release stabile v0.4.1](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.4.1),
dal commit `02c1ff820a2a041abf409b2d2a407a84d49cdf5e`. Il canale latest punta
alla 0.4.1. Verificati tutti i 14 download anonimi, le quattro firme con la
chiave già distribuita e il CRC di entrambi gli ZIP applicativi.

| Pacchetto | Byte | SHA256 |
|---|---:|---|
| pulse-0.4.1.zip | 19075139 | `216ad84342944d922a6fc43c7cb22d528fa048d15d391314824367793541db6f` |
| pulse-raspberry-0.4.1.zip | 19071975 | `c13118da4347c263f6dcf1b9c99af1bb7bc6a73319450025641da6b73bc62e8c` |

Il primo comando di pubblicazione si è fermato dopo il caricamento in bozza:
GitHub non esponeva ancora il tag tramite l’endpoint `/releases/tags`.
La pubblicazione è stata completata usando l’ID della stessa bozza, dopo nuova
verifica del commit, dei 14 digest lato GitHub e delle quattro firme. Nessun
allegato è stato sostituito. Il publisher per i rilasci successivi cerca la bozza
nell’elenco delle release; due test di regressione verificano il caso senza tag
e il blocco in caso di risultato assente/ambiguo. Questa correzione dello
strumento di sviluppo e il presente esito sono successivi al tag 0.4.1;
gli archivi pubblicati restano immutati.

## Limiti

L’aggiornamento è destinato alle applicazioni già installate. Il collaudo fisico
dell’installer Raspberry (apt, PHP 8.4 ARM64, desktop, reboot e prestazioni su
Pi 3B+) non è stato eseguito dall’agente. Il bootstrap iniziale resta fissato
all’anteprima 0.4.0. La release non attiva il comando opzionale LAN/Wi-Fi, non
riapre il setup dei server esistenti e non contiene il personaggio Luigi.

Non è stato eseguito un aggiornamento sui server delle filiali; l’esito sul
dispositivo va verificato in Amministrazione → Updates dopo l’installazione.
