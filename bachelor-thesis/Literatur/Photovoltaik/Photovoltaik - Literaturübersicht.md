# Photovoltaik · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/Photovoltaik)

Wie lassen sich Eigenverbrauch, Autarkie und Ladeziel gleichzeitig bewerten?

## Zum Einstieg
- [[Bergner (2025) - Regelverzögerungen beim PV-Überschussladen|Bergner et al., S. 3 und 11–12]] – Wie wirken sich wechselnde Bewölkung, Wartezeiten und Totzeiten auf das Überschussladen aus?
- [[Fachrizal (2022) - Eigenverbrauch und Autarkie am Ladeplatz|Eigenverbrauch und Autarkie am Ladeplatz]] – Was geschieht mit beiden Kennzahlen bei unverändertem Verbrauch und höherer PV-Erzeugung?
- [[van der Meer (2018) - PV-Prognosen für das Laden am Arbeitsplatz|PV-Prognosen für das Laden am Arbeitsplatz]] – Welche Entscheidung könnte eine Prognose gegenüber der Momentanregelung verändern?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Photovoltaik")'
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

**Bezug zur Arbeit:** [[Lademanagement und Regelung]]
