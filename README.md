# Score Apps für Tennis

Zähl-Apps für den Tennisplatz als Web-Apps (PWA): kostenlos, ohne Werbung, ohne Anmeldung.

Startseite: <https://markbele83.github.io/sport-apps/>

## Apps

| App | Stand | iPhone und iPad | Android |
| --- | --- | --- | --- |
| U9 Kleinfeld (BTV/DTB) | Version 1.8 | [öffnen](https://markbele83.github.io/sport-apps/tennis-score/ios/) | [öffnen](https://markbele83.github.io/sport-apps/tennis-score/android/) |
| Erwachsene | Version 1.2 | [öffnen](https://markbele83.github.io/sport-apps/tennis-score-adult/ios/) | [öffnen](https://markbele83.github.io/sport-apps/tennis-score-adult/android/) |
| U10 | in Arbeit | – | – |
| Padel | vielleicht später | – | – |

Beide fertigen Apps zählen Einzel und Doppel, zeigen Aufschlag und Seitenwechsel, haben einen Regelguide und geben das Ergebnis über den Druckdialog als PDF aus.

## Installation

- **iPhone und iPad:** App in Safari öffnen, „Teilen“, dann „Zum Home-Bildschirm“.
- **Android:** App in Chrome öffnen, Menü ⋮, dann „App installieren“ oder „Zum Startbildschirm hinzufügen“.

Die Apps laufen auch ohne Netz. Am besten jede vor dem Spieltag einmal mit Netz öffnen.

## Daten

- Namen und Spielstand werden nicht übertragen, aber auch nicht gespeichert: Wird die App neu geladen oder beendet, ist der Stand weg.
- Keine Konten, Cookies oder Messung.
- Die Apps laden ihre Schriften von Google Fonts. Die Startseite lädt nichts von Dritten.

## Aufbau

```text
index.html             Startseite
seite/                 Stile, Schrift, Bildschirmfotos und QR-Code der Startseite
skripte/ball.py       rechnet den Tennisball der Startseite (Blender)
shared/design.css      gemeinsames Design der Apps
tennis-score/          U9 (ios/, android/)
tennis-score-adult/    Erwachsene (ios/, android/)
icon.png               App-Symbol
```

GitHub Pages liefert den Stand von `main` direkt aus, es gibt keinen Build. Zum Ansehen am Rechner:

```bash
python3 -m http.server
```

## Neue App ergänzen

1. Ordner anlegen (zum Beispiel `tennis-score-u10/`) mit `ios/` und `android/`, je `index.html`, `manifest.json` und `service-worker.js`.
2. Im Service Worker einen eigenen Namensanfang für `CACHE_NAME` vergeben und beim Aktivieren nur Caches mit diesem Anfang löschen, sonst verlieren die anderen Apps ihren Offline-Speicher.
3. In `index.html` die Karte im Abschnitt „Welche App?“ von `bald` auf zwei Knöpfe umstellen, Fragen und Marken prüfen, Bildschirmfotos in `seite/medien/` ergänzen (nur mit erfundenen Namen).
4. Die Tabelle oben anpassen.

Bei neuen Versionen die Nummer in der App, im `CACHE_NAME`, auf der Startseite und hier ändern.

## KI-Nutzung

Die Apps, die Startseite, die Grafiken und die Texte (auch die Regeltexte) sind mit Unterstützung von KI entstanden. Sie können Fehler enthalten; verbindlich ist die aktuelle Ausschreibung.

## Lizenz

Kostenlos für private, nicht-kommerzielle Nutzung. Nutzung ohne Gewähr. Kein offizielles Angebot von BTV oder DTB. Die Schrift Bebas Neue in `seite/schrift/` steht unter der [SIL Open Font License](seite/schrift/OFL.txt).

© 2026 Markus Ströbele

## Rückmeldung

Fehler und Wünsche gern als [GitHub Issue](https://github.com/MarkBele83/sport-apps/issues).
