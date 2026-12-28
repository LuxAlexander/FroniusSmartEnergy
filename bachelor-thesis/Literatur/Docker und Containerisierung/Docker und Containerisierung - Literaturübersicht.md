# Docker und Containerisierung · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/Docker%20und%20Containerisierung)

Wie lässt sich eine Softwareumgebung beschreiben und später wiederherstellen?

## Zum Einstieg
- [[Boettiger (2014) - Reproduzierbare Forschungsumgebungen mit Docker|Reproduzierbare Forschungsumgebungen mit Docker]] – Welche Eingaben sind neben dem Dockerfile für einen erneuten Build nötig?
- [[Emsley (2017) - Docker-Umgebungen langfristig rekonstruieren|Docker-Umgebungen langfristig rekonstruieren]] – Welche Änderung an einem Basisimage könnte das Ergebnis eines späteren Builds verändern?
- [[Bernstein (2014) - Container und virtuelle Maschinen im Vergleich|Container und virtuelle Maschinen im Vergleich]] – Welche Bestandteile des Betriebssystems teilen sich die Dienste?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Docker und Containerisierung")'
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

**Bezug zur Arbeit:** [[Containervirtualisierung]] · [[Bewertung der Containerisierung und Deployment]]
