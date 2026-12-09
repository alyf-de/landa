---
title: Regionen (Fischereigebiete)
order: 3
roles:
  - LANDA Member
  - LANDA State Organization Employee
  - System Manager
---

Eine **Region** ist ein Fischereigebiet innerhalb eines Regionalverbands. Jedes Gewässer und jeder Verein gehört zu einer Region. Über die Region weiß LANDA, welcher Regionalverband für ein Gewässer zuständig ist. Berichte und Listen lassen sich nach Region filtern.

## Wer darf was?

Mitarbeiter des Landesverbands legen Regionen an, ändern und löschen sie. Alle anderen Nutzer lesen sie und wählen sie aus. Die Gewässerverwaltung eines Regionalverbands legt keine Regionen an. Wenden Sie sich an den Landesverband.

## Wie hängt alles zusammen?

```mermaid
flowchart TD
    A[Landesverband] --> B[Regionalverband]
    B --> C[Region]
    C --> D[Gewässer]
    C --> E[Verein]
```

- Eine Region gehört zu genau einem Regionalverband.
- Ein Gewässer gehört zu genau einer Region. LANDA übernimmt den Regionalverband aus der Region. Nur dieser Regionalverband darf das Gewässer bearbeiten (siehe [Gewässer](gewaesser.md)).
- Ein Verein gehört zu einer Region. Ortsgruppen übernehmen die Region ihres Vereins, wenn sie keine eigene haben.

## Region anlegen

Das tun nur Mitarbeiter des Landesverbands.

1. Klicken Sie im Arbeitsbereich _Gewässerverwaltung_ unter _Stammdaten_ auf _Region_ und dann auf _Neu_ (siehe [Grundlagen](../grundlagen/index.md)).
2. Tragen Sie das eindeutige _Kürzel Region_ ein, zum Beispiel "L01". Es ist der erste Teil der Kennung jedes Gewässers dieser Region, zum Beispiel "L01-0815".
3. Tragen Sie den _Namen der Region_ ein, zum Beispiel "Musterstadt".
4. Wählen Sie den _Regionalverband_ und speichern Sie.

## Region eines Vereins festlegen

Mitarbeiter des Landesverbands und die Mitgliederverwaltung des Regionalverbands stellen die Region im Formular des **Vereins** ein (siehe [Organisationen](../organisation/organisationen.md)). Das Feld _Region_ erscheint nur für Vereine und Ortsgruppen. Die Mitgliederverwaltung sieht nur Regionen ihres Regionalverbands. Der Verein selbst ändert sie nicht.

## Nach Regionalverband filtern

In den Listen der Gewässerverwaltung grenzen Mitarbeiter des Landesverbands mit dem Filter _Regionalverband_ die Liste auf einen Regionalverband ein.

## Typische Probleme

- **Region lässt sich nicht löschen.** Gewässer oder Vereine verweisen noch darauf. Ordnen Sie sie zuerst einer anderen Region zu.
- **Ein Regionalverband sieht ein Gewässer, kann es aber nicht ändern.** Das Gewässer gehört über seine Region zu einem anderen Regionalverband.
