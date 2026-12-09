---
title: Gewässerverwaltung
order: 5
roles:
  - LANDA Member
  - LANDA Catch Log User
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Local Water Body Management
  - LANDA Regional Organization Management
  - LANDA Regional Water Body Management
  - LANDA State Organization Employee
  - System Manager
---

Die Gewässerverwaltung bündelt alles rund um die Gewässer eines Landesverbands. Sie öffnen sie über den Arbeitsbereich _Gewässerverwaltung_ mit den Karten _Stammdaten_, _Berichte_ und _Importe_ (siehe [Grundlagen](../grundlagen/index.md)).

## Wer arbeitet hier?

- **Mitarbeiter des Landesverbands** pflegen Regionen, Fischarten, Sonderbestimmungen, Gewässerordnung und Symbole. Sie sehen alle Regionalverbände.
- **Die Gewässerverwaltung des Regionalverbands** pflegt Gewässer, betreuende Vereine, Pachtverträge, Termine und Besatz im eigenen Regionalverband. Sie prüft und genehmigt die Fangbucheinträge.
- **Die Gewässerverwaltung der Vereine und Ortsgruppen** sieht die Gewässer, den eigenen Besatz und die eigene Gewässerbetreuung.
- **Fangbuch-Erfasser und Mitgliederverwaltung** erfassen Fangbucheinträge ihres Vereins.
- **Alle Mitglieder mit Zugang** sehen Gewässer, Regionen, Fischarten und Gewässerordnung.

Rollen beschreibt [Zugriff](../zugriff/index.md). Vereine und ihre Struktur beschreibt [Organisationen](../organisation/index.md).

## Seiten dieses Bereichs

- [Gewässer](gewaesser.md): Stammdaten, Status, betreuende Vereine, Anhänge
- [Regionen](fischereigebiete.md): Fischereigebiete und ihr Regionalverband
- [Gewässerordnung und Sonderbestimmungen](regeln-und-sonderbestimmungen.md)
- [Pacht](pacht.md): Verpächter, Pachtverträge, Bericht "Pachtzahlungen"
- [Termine und Veranstaltungen](veranstaltungen.md)
- [Angelatlas](angel-app.md): was Angler sehen, Verbergen, Push-Mitteilungen
- [Fangmeldungen](fangmeldungen.md): Fangbucheinträge erfassen und genehmigen
- [Besatz](besatz.md): Besatzplanung, Besatzmaßnahmen, Besatzorte
- [Besatz erfassen](besatz-import.md): mehrere Besatzmaßnahmen in einem Formular
- [Berichte](berichte.md)
- [Fischarten](fischarten.md)
- [Karte und Symbole](karte.md)

```mermaid
flowchart LR
    R[Region] --> G[Gewässer]
    G --> F[Fangbucheintrag]
    G --> B[Besatz]
    G --> P[Pachtvertrag]
    G --> A[Angelatlas]
```
