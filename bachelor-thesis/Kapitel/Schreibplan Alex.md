# Schreibplan Alex
[[Bachelor Thesis]] · [[Technologie- und Versionsübersicht]] · [[Argumentationsmatrix]]

Grundlage: `Aufteilung.docx` → „Aufteilung mit Hardware-Setup“. Seitenziele sind Richtwerte. Die Reihenfolge bleibt offen. Erst beim Zusammenführen in Word werden die Kapitel nummeriert. Für die Übernahme nur den geprüften Textentwurf mit seinen Originalbelegen verwenden.

## Nächste Schreibsitzung
[[Open Charge Point Protocol#Offene Fragen|OCPP – Frage 6]]: Woran erkennt das zentrale System, zu welcher Anfrage eine Antwort der Ladestation gehört? Erst Alex’ Erklärung abwarten, dann mit [[Open Charge Alliance (2015) - OCPP-J – Nachrichten über WebSocket|OCPP-J 1.6, S. 10–13]] abgleichen. Anschließend den Transaktionsablauf erarbeiten und die Stromvorgabe bis zur Messung verfolgen.

**Stand:** Fragen 5–5c sind eingearbeitet. Beim späteren Kürzen das Beispiel der vorüberziehenden Wolke erhalten. Das Diagramm zur Reaktionskette ist zurückgestellt; vorher Messpfad und Steuerpfad mit dem Aufbau abgleichen. Keine Messwerte aus dem Gedankenexperiment ableiten.

**Offene Quellen:** [[Seifert (2023) - PWM-Signale und Fahrzeugtoleranzen beim Laden|Seifert et al. (2023)]] und [[IEC (2017) - Konduktives Laden und Control Pilot|IEC 61851-1:2017]] über die FH im Volltext prüfen, bevor konkrete Reaktionszeiten zitiert werden. Neue Literatur erst mit dem Bestand vergleichen und besprechen. Präzise Seitenbereiche und gezielte direkte Zitate verwenden.

Nach dem OCPP-Grundlagenkapitel in [[Wahl der OCPP-Version]] begründen, warum die Variante zum Gerät passt. [[OpenEMS]] dient der Abstimmung mit Susi, nicht als zweiter Theorieentwurf.

## Eigene Kapitel

### Theoretischer Hintergrund
- [[Open Charge Point Protocol]] · ca. 4 S.
- [[Containervirtualisierung]] · ca. 3 S.

### Methoden
- [[Systemanforderungen]] · ca. 3 S.

### Werkzeuge und Technologie
- [[Wahl der OCPP-Version]] · ca. 1 S.
- [[Docker als Werkzeug]] · ca. 1 S.
- [[Programmiersprache Python]] · ca. 1 S.

### Umsetzung
- [[Hardware-Setup und Inbetriebnahme der Wattpilot]] · ca. 3 S.
- [[OCPP-Server]] · ca. 6 S.
- [[Lademanagement und Regelung]] · ca. 5 S.

### Ergebnisse
- [[Funktionaler Test des Lademanagements]] · ca. 4 S.
- [[Bewertung der Containerisierung und Deployment]] · ca. 3 S.

## Technologiereferenz
[[OCPP]] · [[OpenEMS]] · [[Docker und Docker Compose]] · [[Python und Bibliotheken]] · [[Fronius Wattpilot Flex]] · [[Technologie- und Versionsübersicht]]

## Gemeinsam abschließen
Abstract, Einleitung, Diskussion, Fazit und KI-Dokumentation gemeinsam abstimmen. [[Lesepfad OCPP und OpenEMS]] führt zu den Quellen. Die Entwürfe sind Arbeitsfassungen, keine geprüften Zitate. Messpläne sind keine Ergebnisse.
