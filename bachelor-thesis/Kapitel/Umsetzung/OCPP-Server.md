---
status: Gliederung
autor: Alex
seitenziel: 6
---
# OCPP-Server
[[Schreibplan Alex]] · [[OCPP]] · [[OpenEMS]] · [[Python und Bibliotheken]]

## Ziel und Abgrenzung
Was geschieht zwischen eingehender Verbindung und gespeichertem Ladevorgang? Regelstrategie separat behandeln.

## Gliederung und Stichpunkte
- Verbindungsannahme und Subprotokoll
- Nachrichtenbehandlung und Sitzungszustand
- Messwerte mit Einheit und Phase erfassen
- Profil versenden und Antwort zuordnen
- Abbruch, Wiederverbindung und Persistenz

## Quellen und Projektbezug
`OCPP.py`, `charging_sessions.py`, `docs/ARCHITECTURE_UML.md` und [[Studiennotizen#Priyasta 2023|Priyasta 2023 - OCPP-Nachrichten testen]].

## Abbildung oder Tabelle
Sequenz einer Transaktion mit alternativem Fehlerpfad.

## Textentwurf
<!-- Hier beginnt der eigenständige Kapiteltext. -->

## Offene Fragen
- [ ] Wie wird eine verspätete Antwort einer Vorgabe zugeordnet?
