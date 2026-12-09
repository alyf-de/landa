---
title: Berichte der Gewässerverwaltung
order: 20
roles:
  - LANDA Catch Log User
  - LANDA Local Organization Management
  - LANDA Local Water Body Management
  - LANDA Regional Organization Management
  - LANDA Regional Water Body Management
  - LANDA State Organization Employee
  - System Manager
---

Die Berichte beantworten Fragen zu Fang, Angeltagen, Besatz und Gewässerbetreuung. Sie öffnen sie im Arbeitsbereich _Gewässerverwaltung_ in der Karte _Berichte_. Filter, Spalten und Export beschreiben die [Grundlagen](../grundlagen/index.md).

## Wer darf was?

| Bericht | Rollen |
|---|---|
| _Fangmengenstatistik_ | Fangbuch-Erfasser, Vereinsverwaltung, Gewässerverwaltung (Verein und Regionalverband), Regionalverbandsverwaltung, Landesverband |
| _Angeltage_ | wie _Fangmengenstatistik_ |
| _Angeltage nach Verein_ | Regionalverbandsverwaltung, Gewässerverwaltung Regionalverband, Landesverband |
| _Besatzmaßnahmen in betreuten Gewässern_ | Gewässerverwaltung Verein |
| _Gewässerentwicklung_ | Gewässerverwaltung Regionalverband, Landesverband |
| _Export Gewässerverzeichnis_ | Gewässerverwaltung Regionalverband, Landesverband |
| _Mitglieder in der Gewässerbetreuung_ | Gewässerverwaltung Verein und Regionalverband |
| _Pachtzahlungen_ | Gewässerverwaltung Regionalverband, Landesverband |

> [!IMPORTANT]
> Berichte zu Fang und Angeltagen zählen nur **genehmigte** Fangbucheinträge (siehe [Fangmeldungen](fangmeldungen.md)). Berichte zu Besatz zählen nur **abgeschlossene** Besatzmaßnahmen (siehe [Besatz](besatz.md)).

## Fangmengenstatistik

Wie viele Fische und wie viel Gewicht wurden gefangen? Je Gewässer und Fischart gibt es eine Zeile, addiert über alle gewählten Jahre.

**Filter**

- _Von Jahr_ und _Bis Jahr_: vorbelegt mit Vorjahr und laufendem Jahr.
- _Gewässer_, _Fischart_ und _Region_: Mehrfachauswahl.
- _Verein_: Ist der Filter mit Ihrem Verein vorbelegt, leeren Sie ihn, um alle sichtbaren Vereine zu sehen.
- _Nach Fischart gruppieren_: eine Zeile je Fischart über alle Gewässer, ohne Gewässerspalten.
- _Zusätzliche Spalten_: blendet weitere Spalten ein.

**Spalten:** _Gewässer_, _Gewässername_, _Fischart_, _Anzahl Fische_ und _Gewicht in Kg_. Mit _Zusätzliche Spalten_ kommen dazu _Name der Region_, _Gewässergröße_ mit _Einheit_, der Gewässerstatus sowie _Anteil AVL_, _Anteil AVS_ und _Anteil AVE_. Die Anteile zeigen, wie viel Prozent des Gewichts die Vereine dieses Regionalverbands gefangen haben. Nur Regionalverbandsverwaltung, Gewässerverwaltung des Regionalverbands und Landesverband sehen sie.

**Sichtbarkeit:** Der Landesverband sieht alle Meldungen. Regionalverbände sehen die Meldungen zu ihren Gewässern und ihrer Vereine. Vereine sehen ihre eigenen Meldungen und die Meldungen zu Gewässern, die sie betreuen.

## Angeltage

Wie viele Angeltage wurden an einem Gewässer in einem Jahr gemeldet? Je Jahr und Gewässer gibt es eine Zeile.

**Filter**

- _Jahr_: vorbelegt mit dem Vorjahr.
- _Gewässer_ und _Region_: Mehrfachauswahl. Die Gewässerliste richtet sich nach den Regionen.
- _Verein_: wie in der Fangmengenstatistik.
- _Herkunft des Fangbucheintrags_: "Verein" oder "Regionalverband", je nachdem, wer die Meldung erfasst hat.
- _Zusätzliche Spalten_: wie in der Fangmengenstatistik. Die Anteile beziehen sich hier auf die Angeltage.

**Spalten:** _Jahr_, _Gewässer_, _Gewässername_ und _Angeltage_. Die Sichtbarkeit entspricht der Fangmengenstatistik.

## Angeltage nach Verein

Welcher Verein befischt ein Gewässer wie stark? Regionalverbände entscheiden damit, welcher Verein ein Gewässer betreut.

**Filter**

- _Gewässer_: Pflicht. Ohne Gewässer meldet LANDA, dass es ein Pflichtfeld ist.
- _Von Jahr_ und _Bis Jahr_: vorbelegt mit Vorjahr und laufendem Jahr.
- _Verein_: optional, schließt die Ortsgruppen ein.

**Spalten:** _Verein_, _Vereinsname_ und _Angeltage_, absteigend sortiert.

**Sichtbarkeit:** Der Landesverband sieht alle Vereine. Ein Regionalverband sieht nur die Vereine des eigenen Regionalverbands, auch wenn andere am Gewässer angeln. Andere Rollen erhalten "Nicht gestattet".

## Besatzmaßnahmen in betreuten Gewässern

Was wurde in den Gewässern eingesetzt, die mein Verein betreut? Der Bericht listet abgeschlossene Besatzmaßnahmen. Die Gewässer legt die Gewässerverwaltung unter _Gewässerbetreuung Verein_ fest.

**Filter:** _Jahr_ (vorbelegt mit dem Vorjahr, leer = alle), _Gewässer_, _Fischart_ und _Fischklasse_.

**Spalten:** _Datum_, _Jahr_, _Gewässer_, _Fischart_, _Fischklasse_, _Gewicht in Kg_, _Menge_, die Werte pro Fläche oder Länge, die _Gewässergröße_ mit Einheit und die _Besatzplanung_.

## Gewässerentwicklung

Wie entwickeln sich Fang und Besatz je Gewässer und Fischart? Der Bericht stellt beides gegenüber.

**Filter:** _Von Jahr_ und _Bis Jahr_ (vorbelegt mit Vorjahr und laufendem Jahr), _Gewässer_ (nur Gewässer Ihres Regionalverbands) und _Fischart_.

| Spalte | Bedeutung |
|---|---|
| _Gewässer_, _Gewässername_ | Steht nur in der ersten Zeile des Gewässers. |
| _Fischart_ | Nur Arten mit Fang oder Besatz im Zeitraum. |
| _Fangmenge_, _Fanggewicht_ | Aus genehmigten Fangbucheinträgen. |
| _Besatzmenge_, _Besatzgewicht_ | Aus abgeschlossenen Besatzmaßnahmen mit Datum im Zeitraum. |
| _Angeltage_ | Angeltage des Gewässers im Zeitraum, nur in der ersten Zeile. |

Regionalverbände sehen nur ihre Gewässer. Der Landesverband sieht alle.

## Export Gewässerverzeichnis

Der Bericht ist die Grundlage für das gedruckte Gewässerverzeichnis. Er hat keine Filter und eine Zeile je Gewässer.

**Spalten:** _Kürzel_ (die Gewässernummer), _Titel_, _Name der Region_, _Gewässergröße_, _Einheit der Gewässergröße_, _Ist aktiv_, _Hat Schließanlage_, _Gastkarten verfügbar_, _Bemerkungen (öffentlich)_, _Status_, _Fischart Kürzel_, _Fischart_ und _Gewässer Sonderbestimmungen_. Fischarten und Sonderbestimmungen stehen je Gewässer in einer Zeile, durch Komma getrennt.

Der Bericht fehlt in der Karte _Berichte_. Öffnen Sie ihn über die Suche oben in LANDA.

## Mitglieder in der Gewässerbetreuung

Welche Mitglieder betreuen welche Gewässer, und wie erreiche ich sie? Der Bericht liest die Mitglieder aus der _Gewässerbetreuung Verein_ und zeigt keine deaktivierten Einträge.

**Filter:** _Gewässer_, _Verein_ (oft mit Ihrem Verein vorbelegt, leeren Sie ihn bei Bedarf) und _Region_.

**Spalten:** _Mitglied_, _Vorname_, _Familienname_, _Verein_, _Vereinsname_, _Gewässer_, _Gewässername_, _Primäre Emailadresse_, _Primäre Festnetznummer_, _Primäre Mobilnummer_, die vollständige Adresse, Straße, _PLZ_ und _Ort_. Die Kontaktdaten stammen aus dem Mitglied.

**Sichtbarkeit:** Sie sehen die Gewässerbetreuer Ihres Regionalverbands.

## Pachtzahlungen

Filter, Spalten und Hinweise stehen in [Pacht](pacht.md).
