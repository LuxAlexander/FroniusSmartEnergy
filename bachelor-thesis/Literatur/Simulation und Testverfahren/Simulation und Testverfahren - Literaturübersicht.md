# Simulation und Testverfahren · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/Simulation%20und%20Testverfahren)

Was ist im Prüfstand real, was simuliert und was wird unabhängig gemessen?

## Zum Einstieg
- [[Yu (2024) - Ladesollwerte im Hardware-in-the-Loop-Versuch|Ladesollwerte im Hardware-in-the-Loop-Versuch]] – Wie lässt sich die Ausführung unabhängig von der Befehlsantwort beobachten?
- [[Ucer (2024) - Reale Lasten im simulierten Verteilnetz|Reale Lasten im simulierten Verteilnetz]] – Wo endet die Simulation und wo beginnt der reale Leistungsfluss?
- [[Van Kriekinge (2023) - Synthetische Ladevorgänge validieren|Synthetische Ladevorgänge validieren]] – Wie würde ein Modell auffallen, das die richtige Zahl zu kurzer Sitzungen erzeugt?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Simulation und Testverfahren")'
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

**Bezug zur Arbeit:** [[Funktionaler Test des Lademanagements]] · [[Systemanforderungen]]
