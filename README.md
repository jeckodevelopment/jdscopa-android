# JD Scopa per Android

Progetto Android di JD Scopa, basato sul motore JavaScript e sulle carte dell’app iPhone. Il gioco è locale e non richiede una connessione.

## Aprire in Android Studio

Apri questa cartella in Android Studio e attendi la sincronizzazione Gradle. Il progetto include il Gradle Wrapper: usa `./gradlew` su macOS/Linux o `gradlew.bat` su Windows.

- Android Gradle Plugin 8.9.1
- Gradle 8.11.1
- JDK 17
- Android SDK 36
- Android minimo: API 24

## Google Play

Materiali e checklist per la scheda, l’informativa, la firma e il test sono in [play-store](play-store/README.md). Il bundle Play è prodotto dal workflow manuale `Play Store release` dopo aver aggiunto i secret della chiave upload; la chiave privata non va committata.

La build GitHub Actions crea un APK debug e, usando un emulatore Android 16, cattura schermate autentiche del menu, della partita e delle regole. Queste schermate vengono caricate come artefatto della build.
