# Literaturübersicht
[[Bachelor Thesis]] · [[Schreibplan Alex]] · [[Technologie- und Versionsübersicht]]

**Lesestand:** Haken gesetzt = gelesen. **Favorit:** Leseempfehlung, unabhängig von Lesestand und Verwendung. Die Ansichten „Alle“ und „Favoriten“ gelten jeweils nur für ein Thema.

## OCPP
[[OCPP - Literaturübersicht|Zum Lesepfad]] · [[Open Charge Point Protocol|Kapitelentwurf]]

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
    name: Alle
    order:
      - file.name
      - Lesestand
      - Favorit
      - Verwendung
    sort:
      - property: Favorit
        direction: DESC
      - property: file.name
        direction: ASC
  - type: table
    name: Favoriten
    filters:
      and:
        - 'note.Favorit == true'
    order:
      - file.name
      - Lesestand
      - Verwendung
```

## OpenEMS
[[OpenEMS - Literaturübersicht|Zum Lesepfad]] · [[OpenEMS|Technologiereferenz]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/OpenEMS") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Docker und Containerisierung
[[Docker und Containerisierung - Literaturübersicht|Zum Lesepfad]] · [[Containervirtualisierung|Kapitelentwurf]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Docker und Containerisierung") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Elektromobilität und Ladeinfrastruktur
[[Elektromobilität und Ladeinfrastruktur - Literaturübersicht|Zum Lesepfad]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Elektromobilität und Ladeinfrastruktur") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Lademanagement
[[Lademanagement - Literaturübersicht|Zum Lesepfad]] · [[Lademanagement und Regelung|Kapitelentwurf]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Lademanagement") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Energiemanagementsysteme
[[Energiemanagementsysteme - Literaturübersicht|Zum Lesepfad]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Energiemanagementsysteme") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Photovoltaik
[[Photovoltaik - Literaturübersicht|Zum Lesepfad]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Photovoltaik") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Fronius Wattpilot
[[Fronius Wattpilot - Literaturübersicht|Zum Lesepfad]] · [[Hardware-Setup und Inbetriebnahme der Wattpilot|Kapitelentwurf]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Fronius Wattpilot") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Simulation und Testverfahren
[[Simulation und Testverfahren - Literaturübersicht|Zum Lesepfad]] · [[Funktionaler Test des Lademanagements|Kapitelentwurf]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Simulation und Testverfahren") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Visualisierung und Benutzeroberflächen
[[Visualisierung und Benutzeroberflächen - Literaturübersicht|Zum Lesepfad]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Visualisierung und Benutzeroberflächen") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Programmiersprachen und Bibliotheken
[[Programmiersprachen und Bibliotheken - Literaturübersicht|Zum Lesepfad]] · [[Python und Bibliotheken|Technologiereferenz]] · [[Programmiersprache Python|Kapitelentwurf]]

```base
filters: 'file.inFolder("bachelor-thesis/Literatur/Programmiersprachen und Bibliotheken") && note.QuellenID != null'
properties: {file.name: {displayName: Quelle}}
views:
  - {type: table, name: Alle, order: [file.name, Lesestand, Favorit, Verwendung], sort: [{property: Favorit, direction: DESC}, {property: file.name, direction: ASC}]}
  - {type: table, name: Favoriten, filters: 'note.Favorit == true', order: [file.name, Lesestand, Verwendung]}
```

## Recherche und Nachweise
[[Rechercheverlauf]] · [[Belegstellen]]
[[Lesepfad OCPP und OpenEMS]] · [[Argumentationsmatrix|Argumentationsmatrix]] · [[Suchprotokoll und FH-Leseliste]]
