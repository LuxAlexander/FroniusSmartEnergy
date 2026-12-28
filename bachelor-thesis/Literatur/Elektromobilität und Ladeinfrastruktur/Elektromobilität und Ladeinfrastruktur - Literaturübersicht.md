# Elektromobilität und Ladeinfrastruktur · Literaturübersicht
[[Literaturübersicht]] · [PDF-Ordner](../../../Quellenarchiv/Bachelorarbeit/Elektromobilit%C3%A4t%20und%20Ladeinfrastruktur)

Welche Kommunikation endet am Fahrzeug, welche an der Ladestation?

## Zum Einstieg
- [[IEC (2017) - Konduktives Laden und Control Pilot|IEC 61851-1:2017]] und [[Seifert (2023) - PWM-Signale und Fahrzeugtoleranzen beim Laden|Seifert et al. (2023)]] – Welche Anforderungen gelten an der Fahrzeugschnittstelle und wie lassen sie sich prüfen? Bisher liegen nur die Normenübersicht bzw. das Abstract vor.
- [[Santos (2024) - Kommunikation mit dem Fahrzeug nach ISO 15118|Kommunikation mit dem Fahrzeug nach ISO 15118]] – Welche Informationen liefert die Fahrzeugseite und welche die Ladestation?
- [[Riza (2023) - Ladeverwaltung mit elektrischer Leistungsmessung verbinden|Ladeverwaltung mit elektrischer Leistungsmessung verbinden]] – An welcher Stelle fließt die verfügbare Anschlussleistung in die Ladeentscheidung ein?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Elektromobilität und Ladeinfrastruktur")'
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

**Bezug zur Arbeit:** [[Systemanforderungen]] · [[Wahl der OCPP-Version]]
