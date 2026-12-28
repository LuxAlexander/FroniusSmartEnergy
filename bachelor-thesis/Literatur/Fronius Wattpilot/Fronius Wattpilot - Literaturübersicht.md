# Fronius Wattpilot · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/Fronius%20Wattpilot)

Welche Aussagen zur Verbindung und zum Gerät lassen sich mit der Anleitung belegen?

## Zum Einstieg
- [[Fronius (2026) - Wattpilot Flex einrichten und OCPP aktivieren|Wattpilot Flex einrichten und OCPP aktivieren]] – Welcher Status bestätigt die Verbindung und welcher eine akzeptierte Registrierung?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Fronius Wattpilot")'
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

**Bezug zur Arbeit:** [[Hardware-Setup und Inbetriebnahme der Wattpilot]] · [[Wahl der OCPP-Version]]
