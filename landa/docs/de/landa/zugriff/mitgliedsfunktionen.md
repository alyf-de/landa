---
title: Mitgliedsfunktionen
order: 4
roles:
  - LANDA Member
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - LANDA Regional Water Body Management
  - System Manager
---

Eine **Mitgliedsfunktion** gibt einem Mitglied für einen Zeitraum eine Aufgabe im Verein, zum Beispiel "Schatzmeister". Das Nutzerkonto des Mitglieds bekommt dafür automatisch die [Rollen](rollen.md) der Kategorie und gegebenenfalls mehr [Datenzugriff](datenzugriff.md). Endet die Funktion, endet auch der Zugriff.

## Wer darf was?

| Rolle | Funktionen ansehen | Funktionen anlegen, ändern, löschen |
| --- | --- | --- |
| Mitglied | eigene | nein |
| Gewässerverwaltung Regionalverband | ja | nein |
| Mitgliederverwaltung Ortsgruppe | ja | Kategorien der Ebene "Ortsgruppe" |
| Mitgliederverwaltung Verein | ja | Kategorien der Ebenen "Ortsgruppe" und "Verein" |
| Mitgliederverwaltung Regionalverband | ja | Ebenen "Ortsgruppe", "Verein" und "Regionalverband" |
| Mitarbeiter Landesverband | ja | alle Ebenen |

Die Auswahl zeigt nur Kategorien, die Sie vergeben dürfen. Andernfalls meldet LANDA: "Sie haben nicht die nötigen Rechte, um eine Mitgliedsfunktion der Kategorie {0} zu vergeben". Die Ebene einer Kategorie steht im _Zugangs Level_, siehe [Mitgliedsfunktionskategorien](mitgliedsfunktionskategorien.md).

## Eine Funktion zuweisen

Voraussetzung: Das Mitglied existiert und steht in Ihrer Mitgliederliste.

1. Öffnen Sie den Arbeitsbereich **Vereinsverwaltung** und klicken Sie auf _Neue Mitgliedsfunktion anlegen_.
2. Wählen Sie die _Mitgliedsfunktionskategorie_ und das _Mitglied_.
3. Tragen Sie das _Startdatum_ ein. Vorgeschlagen ist das heutige Datum.
4. Tragen Sie das _Enddatum_ ein, wenn es feststeht. Sonst lassen Sie das Feld leer.
5. Speichern Sie.

LANDA füllt _Verein_ und _Status_ selbst aus. _Mitgliedsfunktionskategorie_ und _Mitglied_ ändern Sie nach dem Speichern nicht mehr. Bei einem Fehler löschen Sie die Funktion und legen sie neu an.

## Der Status

| Status | Bedeutung |
| --- | --- |
| Geplant | Das _Startdatum_ liegt in der Zukunft. Die Funktion gibt noch keine Rechte. |
| Aktiv | Die Funktion gibt Rollen und Zugriff. Ohne _Startdatum_ und _Enddatum_ ist sie dauerhaft aktiv. |
| Inaktiv | Das _Enddatum_ liegt in der Vergangenheit. Die Rechte sind entzogen. |

Am _Enddatum_ selbst ist die Funktion noch aktiv. Liegt das _Enddatum_ vor dem _Startdatum_, zeigt LANDA: "Das Enddatum darf nicht vor dem Startdatum liegen."

## Was automatisch passiert

- **Beim Speichern** erhält das Nutzerkonto die Rollen der Kategorie, und der Datenzugriff wird angepasst. Hat das Mitglied noch kein Konto, gilt die Funktion ab dem Moment, in dem Sie es [anlegen](nutzerkonten.md).
- **Einmal täglich** prüft LANDA alle Funktionen. Abgelaufene Funktionen werden "Inaktiv". Geplante Funktionen mit erreichtem _Startdatum_ werden "Aktiv". Eine Änderung zum Stichtag wirkt deshalb meist erst am Tag danach.
- **Wenn eine Funktion endet** oder Sie sie löschen, verliert das Konto die Rollen dieser Kategorie. Rollen, die eine andere aktive Funktion gibt, bleiben, ebenso die Rolle "Mitglied". Der Datenzugriff fällt auf die Reichweite der übrigen aktiven Funktionen zurück, sonst auf die [Grundregel](datenzugriff.md).
- **Während ein Nutzerkonto deaktiviert ist**, wirken Änderungen an Funktionen nicht auf das Konto. Speichern Sie nach der Reaktivierung die Funktionen des Mitglieds erneut.

## Nur einmal pro Verein

Manche Kategorien, zum Beispiel "1. Vorsitzender", sind _Nur einmal pro Verein erlaubt_. Gibt es im Verein schon eine aktive Funktion dieser Kategorie, zeigt LANDA: "Die Mitgliedsfunktionskategorie {0} kann nur einmal je Verein vergeben werden."

So wechseln Sie einen Vorstandsposten:

1. Tragen Sie bei der alten Funktion ein _Enddatum_ ein.
2. Legen Sie die neue Funktion mit einem _Startdatum_ nach dem _Enddatum_ an. Sie bleibt "Geplant", bis der Tag da ist.

## Aktive Funktionen ansehen

- Im **Verein** unter _Mitgliedsfunktionen_: Tabelle mit _Funktion_, _Mitglied_ und _Seit_.
- Im Bericht _Mitglieder mit Mitgliedsfunktion_, siehe [Berichte](../organisation/berichte.md).
