# OpenEMS · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/OpenEMS)

Welche Aufgaben übernimmt Edge selbst, und welche Geräte werden nur nachgebildet?

## Zum Einstieg
- [[Fekih Hassen (2024) - Speicherregelung mit OpenEMS an Ladestationen|Speicherregelung mit OpenEMS an Ladestationen]] – Welche Komponenten von OpenEMS übernehmen wir unverändert?
- [[Sachian (2026) - OpenEMS Edge im simulierten Haushalt|OpenEMS Edge im simulierten Haushalt]] – Welche Datenquellen würden beim Wechsel in den Echtbetrieb ersetzt?
- [[Reiners (2019) - Generator und Regler in OpenEMS emulieren|Generator und Regler in OpenEMS emulieren]] – Welche Komponenten werden innerhalb des EMS simuliert und welche außerhalb?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/OpenEMS")'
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

**Bezug zur Arbeit:** [[OpenEMS]] · [[Systemanforderungen]]
