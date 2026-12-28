# OCPP · Literaturübersicht
[[Literaturübersicht]] · [[Open Charge Point Protocol|Kapitelentwurf]] · [[OCPP|Technologiereferenz]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/OCPP)

## Welche Quelle hilft bei welcher Frage?
- **Was kostet eine kürzere Wartezeit beim Polling?** [[Loreto (2011) - Polling zwischen Wartezeit und Kommunikationsaufwand|RFC 6202, S. 4]] erklärt den Konflikt zwischen Aktualität und Server- bzw. Netzwerklast. [[Bergner (2025) - Regelverzögerungen beim PV-Überschussladen|Bergner et al., S. 3]] behandeln die davon zu unterscheidende Regelverzögerung.
- **Warum WebSocket statt periodischer Abfragen?** [[Fielding (2022) - HTTP und das Anfrage-Antwort-Prinzip|RFC 9110, S. 19]] beschreibt die Rollen bei HTTP. [[Fette (2011) - WebSocket und bidirektionale Kommunikation|RFC 6455, S. 4–5 und 11]] erklärt, warum beide Seiten unabhängig senden können. Für die dynamische Ladeleistung die Wartezeit bis zur nächsten Abfrage von der Reaktionszeit der Station unterscheiden.
- **Wer spricht mit wem?** [[Open Charge Alliance (2017) - OCPP 1.6 – Rollen, Ladeprofile und Messwerte|OCPP 1.6, S. 4–5]] für die Rollen, [[Kirchner (2024) - Interoperabilität an den Grenzen von OCPP|Kirchner]] für die Abgrenzung zu anderen Standards.
- **Wie gehört eine Antwort zur Anfrage?** [[Open Charge Alliance (2015) - OCPP-J – Nachrichten über WebSocket|OCPP-J, S. 11–13]] zeigt die Kennung. [[Priyasta (2023) - Konformität von OCPP-Nachrichten testen|Priyasta et al., Tabelle 2]] liefert ein Beispiel für die Auswertung von Testfällen.
- **Wann wirkt eine Vorgabe?** [[Open Charge Alliance (2017) - OCPP 1.6 – Rollen, Ladeprofile und Messwerte|Profilantwort und Messgrößen, S. 70 und 86]] gemeinsam mit [[Aji (2024) - Heimladestationen – Messintervalle und Kommunikation|Messintervallen bei Aji et al.]] betrachten. Vor dem Versuch festlegen, welche Beobachtung als Nachweis zählt.
- **Was lässt sich simulieren?** [[Mattepu (2022) - Mehrere Ladestationen mit OCSS simulieren|Mattepu et al.]] bilden mehrere Stationen nach. [[Galkin (2023) - Digitaler Zwilling einer Ladestation|Galkin et al.]] trennen Kommunikation und physikalisches Modell.
- **Wo beginnt die eigene Regelstrategie?** [[Hsaini (2022) - Ladeplanung mit Photovoltaik und OCPP|Hsaini et al.]] schlagen eine Erweiterung vor. Sie ist keine allgemeine OCPP-Anforderung.

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/OCPP")'
    - 'file.ext == "md"'
    - 'note.QuellenID != null'
properties:
  file.name:
    displayName: Quelle
views:
  - type: table
    name: OCPP
    order:
      - file.name
      - Favorit
      - Recherche
      - Lesestand
      - Verwendung
    sort:
      - property: Favorit
        direction: DESC
      - property: file.name
        direction: ASC
```

**Ergänzend aus anderen Themen:** [[Belegstellen#A074|Feldbetrieb]] · [[Belegstellen#A164|Messzeitpunkte]] · [[Technische Grundlagen#OpenEMS|OpenEMS-Anbindung]].
