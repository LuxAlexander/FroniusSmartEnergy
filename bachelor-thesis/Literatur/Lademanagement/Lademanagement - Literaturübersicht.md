# Lademanagement · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/Lademanagement)

Wie unterscheiden sich Ladefreigabe, Stromvorgabe und tatsächlicher Energiebezug?

## Zum Einstieg
- [[Brinkel (2024) - Ladepausen und verzögerten Start getrennt prüfen|Ladepausen und verzögerten Start getrennt prüfen]] – Welche zwei Versuche braucht man, um eine Freigabe nach einer Pause zu prüfen?
- [[Fleck (2023) - Ladeprofile in der Flottensteuerung|Ladeprofile in der Flottensteuerung]] – Welches Ereignis soll als Ende der Stellzeit gelten?
- [[Bjørndal (2023) - Ladepläne und Haushaltsbezug vergleichen|Ladepläne und Haushaltsbezug vergleichen]] – Wird bei beiden Strategien bis zur Abfahrt gleich viel Energie geladen?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Lademanagement")'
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

**Bezug zur Arbeit:** [[Lademanagement und Regelung]] · [[Funktionaler Test des Lademanagements]]
