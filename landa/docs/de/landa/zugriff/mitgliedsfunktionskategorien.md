---
title: Mitgliedsfunktionskategorien
order: 5
roles:
  - LANDA State Organization Employee
  - LANDA Regional Organization Management
  - LANDA Local Organization Management
  - LANDA Local Group Management
  - System Manager
---

Eine **Mitgliedsfunktionskategorie** beschreibt eine Funktion, zum Beispiel "Schatzmeister" oder "Mitgliederverwaltung Verein". Der Landesverband pflegt die Kategorien zentral, damit alle Vereine dieselben Funktionen mit denselben Rechten nutzen. Die Vereine wählen nur aus, wie unter [Mitgliedsfunktionen](mitgliedsfunktionen.md) beschrieben.

## Wer darf was?

| Rolle | Kategorien |
| --- | --- |
| Mitarbeiter Landesverband | anlegen, ändern, löschen |
| Mitgliederverwaltung Regionalverband | ansehen |
| Mitgliederverwaltung Verein und Ortsgruppe | nur wählen |
| Support des Systems | zusätzlich die Rollen einer Kategorie festlegen |

## Was eine Kategorie festlegt

| Feld | Bedeutung |
| --- | --- |
| _Rollen_ | Die Rollen, die ein Nutzerkonto mit dieser Funktion bekommt. Nur der Support pflegt sie. |
| _Zugangs Level_ | Die Organisationsebene der Funktion: "Landesverband", "Regionalverband", "Verein" oder "Ortsgruppe". |
| _Mitgliedsdatenverwaltung_ | Hebt die Beschränkung auf den eigenen Mitgliedsdatensatz auf, siehe [Warum Sie nur Ihre Daten sehen](datenzugriff.md). |
| _Nur einmal pro Verein erlaubt_ | Die Kategorie darf in einem Verein höchstens einmal gleichzeitig aktiv sein. |

Das _Zugangs Level_ bestimmt, **wer die Kategorie vergeben darf**:

- "Ortsgruppe": jeder, der Funktionen anlegen kann.
- "Verein": Mitgliederverwaltung Verein oder höher.
- "Regionalverband": Mitgliederverwaltung Regionalverband oder höher.
- "Landesverband": nur Mitarbeiter Landesverband.

Außerdem bestimmt es zusammen mit der _Mitgliedsdatenverwaltung_, wie viele Organisationen jemand sieht.

> [!IMPORTANT]
> Eine Kategorie der Ebene "Regionalverband" ohne _Mitgliedsdatenverwaltung_ gibt die Rollen, aber keinen Blick auf andere Mitglieder.

## Mehrere Funktionen gleichzeitig

Bei mehreren aktiven Funktionen zählt LANDA zusammen:

- alle Rollen aller Kategorien,
- die _Mitgliedsdatenverwaltung_, wenn mindestens eine Kategorie sie enthält,
- die größte Reichweite unter den Kategorien mit _Mitgliedsdatenverwaltung_.

Beispiel: Mitglied "AVL-001-0001" hat eine Vereins-Kategorie mit und eine Regionalverbands-Kategorie ohne _Mitgliedsdatenverwaltung_. Es sieht die Daten des Vereins "AVL-001". Die Rollen beider Kategorien gelten.

## Änderungen an einer Kategorie

Änderungen an _Rollen_, _Mitgliedsdatenverwaltung_ oder _Zugangs Level_ wirken sofort auf alle Mitglieder mit dieser aktiven Funktion. Prüfen Sie vor dem Speichern im Bericht _Mitglieder mit Mitgliedsfunktion_, wie viele Personen betroffen sind.

## Typische Probleme

**"Ich finde die Kategorie nicht in der Auswahl."** Ihre Rolle darf Kategorien dieser Ebene nicht vergeben. Bitten Sie den Regionalverband oder den Landesverband.

**"Eine Funktion fehlt ganz."** Neue Kategorien legt nur der Landesverband an.
