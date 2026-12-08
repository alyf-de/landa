---
title: Warum Sie nur Ihre Daten sehen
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

LANDA zeigt Ihnen nur Daten Ihrer Organisation und zu Ihrer Person. Das schützt personenbezogene Daten: Ein Verein soll die Mitglieder eines anderen Vereins nicht sehen.

## Die Grundregel

Ein Nutzerkonto, das mit einem **Mitglied** verknüpft ist, sieht:

- den eigenen Verein (oder die eigene Ortsgruppe) und alles darunter,
- von den Mitgliedern nur den eigenen Mitgliedsdatensatz.

Das gilt für alle Dokumente, die mit einem Verein oder Mitglied verknüpft sind, zum Beispiel Adressen, Kontakte, Bestellungen, Rechnungen und Erlaubnisscheine. Listen und Berichte zeigen deshalb automatisch nur Ihre Daten.

## Was den Zugriff erweitert

Eine **Mitgliedsfunktion** erweitert die Grundregel, wenn ihre [Mitgliedsfunktionskategorie](mitgliedsfunktionskategorien.md) die _Mitgliedsdatenverwaltung_ enthält. Dann sehen Sie auch die Mitglieder **anderer** Organisationen bis zum _Zugangs Level_ der Kategorie. Das _Zugangs Level_ allein ändert den Datenzugriff nicht.

Haben Sie mehrere aktive Funktionen, gilt die größte Reichweite.

Beispiel: Mitglied "AVL-001-0001" gehört zum Verein "AVL-001".

| Aktive Funktionen | Sichtbare Daten |
| --- | --- |
| keine | Verein "AVL-001" und eigener Mitgliedsdatensatz |
| Kategorie mit _Zugangs Level_ "Regionalverband" und _Mitgliedsdatenverwaltung_ | alle Vereine und Mitglieder im Regionalverband "AVL" |
| Kategorie mit _Zugangs Level_ "Regionalverband" ohne _Mitgliedsdatenverwaltung_ | wie ohne Funktion |

## Weitere Regeln

- **Schlagworte:** Sie sehen nur Schlagworte, die jemand aus Ihrer Organisation angelegt hat.
- **Berichte:** Sie sehen die Standardberichte und Ihre eigenen Berichte.
- **Suche:** Die globale Suche findet Namen und E-Mail-Adressen aus Kontakten nicht.

## Typische Probleme

**"Ich sehe die Mitglieder meines Vereins nicht."** Ihre Funktion enthält vermutlich keine _Mitgliedsdatenverwaltung_, oder sie hat noch nicht begonnen. Prüfen Sie Ihre [Mitgliedsfunktion](mitgliedsfunktionen.md) und deren Startdatum.

**"Ich bekomme einen Fehler, dass ich keine Berechtigung habe."** Der Datensatz gehört zu einer Organisation außerhalb Ihres Zugriffs. Das ist gewollt.

**"Ich habe Rechte, sehe aber nichts."** Die Rolle erlaubt die Aufgabe, die Datenzugriffsregel bestimmt die sichtbaren Datensätze. Mehr zu Rollen unter [Rollen im Überblick](rollen.md).
