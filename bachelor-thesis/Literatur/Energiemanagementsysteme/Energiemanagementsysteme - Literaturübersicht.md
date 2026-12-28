# Energiemanagementsysteme · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/Energiemanagementsysteme)

Welche Aufgaben liegen beim Energiemanagement und welche bei den angeschlossenen Diensten?

## Zum Einstieg
- [[Chlosta (2022) - Optimierungsverfahren über Adapter anbinden|Optimierungsverfahren über Adapter anbinden]] – Welche Schnittstelle bliebe bei einem Wechsel der Ladestrategie gleich?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Energiemanagementsysteme")'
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

**Bezug zur Arbeit:** [[Systemanforderungen]] · [[OpenEMS]]
