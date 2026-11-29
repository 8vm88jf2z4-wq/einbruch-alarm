# Einbruch-Alarm Windberg

Automatisches Frühwarnsystem für die Siedlung in Mönchengladbach-Windberg.

- `alarm.py` prüft stündlich die Polizeimeldungen (Mönchengladbach, Viersen) und das Meldeformular, danach prüft `ampel.py pruefen`, ob die Ampel durch ein neues Ereignis auf Gelb-Rot oder Rot steigt.
- `ampel.py` berechnet die Risikoampel (Rot, Gelb-Rot, Gelb, Grün) und sendet sonntags ca. 17–18 Uhr den Wochenausblick.
- `meldungen.csv` enthält von Hand nachgetragene Meldungen aus der Nachbarschaft (Datum;Art;Ort).
- `state.json` ist der automatisch gepflegte Speicher (nur Datum und Art, keine Orte aus dem Formular).

Benachrichtigungen kommen über ntfy. Störungen (Feed-Ausfall, Alarm läuft nicht) gehen an einen eigenen Admin-Kanal. Kanal-Name und Formular-Link sind als GitHub-Secrets hinterlegt.
