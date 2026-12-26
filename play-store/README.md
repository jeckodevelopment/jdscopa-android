# Preparazione Google Play

## Già predisposto nel progetto

- Package ID: `com.jecko.jdscopa`; prima di creare l’app in Play Console controlla che non sia già stato registrato.
- Target Android 16 / API 36, richiesto per le nuove app inviate dal 31 agosto 2026.
- Icona store 512 × 512 px, icona di avvio Android e feature graphic 1024 × 500 px.
- Testi italiani della scheda in `it-IT/`.
- Privacy policy collegata dalle impostazioni dell’app: https://jeckodevelopment.com/privacy/
- Nessuna pubblicità, account, analytics o permesso Internet richiesto dal gioco.
- Build debug e acquisizione di schermate Android tramite GitHub Actions.
- Build AAB firmata disponibile tramite workflow manuale, dopo aver configurato la chiave upload.

## Da completare in Play Console

1. Creare la scheda usando titolo, descrizione e asset in questa cartella.
2. Caricare almeno due schermate del telefono generate dal workflow Android e controllarle sul dispositivo. Il pacchetto del workflow le include.
3. Compilare Data safety e il questionario di classificazione dei contenuti. Le risposte proposte sono in `console-checklist.md`; verificare che corrispondano alla build pubblicata.
4. Scegliere il pubblico di destinazione. La scelta se l’app sia diretta a bambini va confermata dal titolare.
5. Selezionare categoria Gioco / Carte e completare i contatti sviluppatore.
6. Creare la chiave upload, aggiungerla ai secret GitHub indicati sotto e abilitare Play App Signing in Play Console.
7. Caricare il file AAB del workflow sul track di test.

## Chiave di caricamento

Non salvare il file keystore nel repository. Genera una chiave upload in un posto sicuro:

```bash
keytool -genkeypair -v -keystore jdscopa-upload-key.jks -alias jdscopa-upload -keyalg RSA -keysize 2048 -validity 10000
```

Aggiungi questi GitHub Actions secrets alla repository:

- `PLAY_UPLOAD_KEYSTORE_BASE64`: file JKS codificato Base64 su una sola riga.
- `PLAY_UPLOAD_STORE_PASSWORD`
- `PLAY_UPLOAD_KEY_ALIAS`: normalmente `jdscopa-upload`.
- `PLAY_UPLOAD_KEY_PASSWORD`

macOS: `base64 -i jdscopa-upload-key.jks | tr -d '\\n'`
Linux: `base64 -w 0 jdscopa-upload-key.jks`

Il workflow `Play Store release` controlla i secret, firma un Android App Bundle e lo espone come artefatto. La chiave privata non viene inclusa nel pacchetto né nel repository.

## Account e test

Per gli account personali creati dopo il 13 novembre 2023, Google richiede un test chiuso con almeno 12 tester iscritti senza interruzioni per 14 giorni prima di poter richiedere l’accesso alla produzione. Verificare anche la verifica del dispositivo Android richiesta all’account personale.

## Schermate

Gli screenshot devono provenire dalla build Android e rappresentare l’esperienza reale. Non usare immagini promozionali o mockup al posto delle schermate di gioco. Il workflow produce screenshot 1080 × 1920 del menu iniziale e della partita; rivederli prima di caricarli.
