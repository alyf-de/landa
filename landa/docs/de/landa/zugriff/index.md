---
title: Zugriff und Rollen
order: 2
roles:
  - LANDA Member
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - LANDA Local Water Body Management
  - LANDA Regional Water Body Management
  - LANDA Catch Log User
  - LANDA Magazine Manager
  - System Manager
---

LANDA bildet Landesverband, Regionalverbände, Vereine und Ortsgruppen in einer Datenbank ab. Jede Person sieht nur die Daten, die sie für ihre Aufgabe braucht. Das Nutzerkonto gehört zu einem **Mitglied**. Mehr Zugriff und zusätzliche Rollen kommen nur über eine **Mitgliedsfunktion**. Neu bei LANDA? Lesen Sie zuerst die [Grundlagen](../grundlagen/index.md).

```mermaid
flowchart LR
    O["Organisation<br/>(Verein, Ortsgruppe)"] --> M["Mitglied"]
    M --> N["Nutzerkonto"]
    M --> F["Mitgliedsfunktion<br/>(mit Zeitraum)"]
    F --> K["Mitgliedsfunktionskategorie<br/>(Rollen und Reichweite)"]
    K -->|"Rollen und Zugriff"| N
```

- [Organisationsebenen und Nummern](ebenen.md)
- [Warum Sie nur Ihre Daten sehen](datenzugriff.md)
- [Rollen im Überblick](rollen.md)
- [Mitgliedsfunktionen](mitgliedsfunktionen.md)
- [Mitgliedsfunktionskategorien](mitgliedsfunktionskategorien.md)
- [Nutzerkonten](nutzerkonten.md)
- [Bericht Power-Nutzer](power-nutzer.md)
