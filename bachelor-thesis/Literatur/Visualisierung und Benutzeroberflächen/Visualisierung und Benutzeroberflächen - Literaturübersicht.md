# Visualisierung und Benutzeroberflächen · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/Visualisierung%20und%20Benutzeroberfl%C3%A4chen)

Wie werden aus Annahmen über Nutzer konkrete Bedienaufgaben?

## Zum Einstieg
- [[Xu (2018) - Bedienoberflächen für das Energiemanagement im Haushalt|Bedienoberflächen für das Energiemanagement im Haushalt]] – Welche Anzeige zeigt einen Messwert und welches Bedienelement verändert eine Vorgabe?
- [[Baumgartner (2023) - Nutzeranforderungen beim intelligenten Laden|Nutzeranforderungen beim intelligenten Laden]] – Woran erkennt ein Nutzer, ob sein Ladeziel noch erreichbar ist?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Visualisierung und Benutzeroberflächen")'
    - 'file.ext == "md"'
    - 'note.QuellenID != null'
properties:
  file.name:
    displayName: Quelle
views:
  - type: table
    name: Quellen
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

**Bezug zur Arbeit:** [[Systemanforderungen]] · [[Technologie- und Versionsübersicht]]
