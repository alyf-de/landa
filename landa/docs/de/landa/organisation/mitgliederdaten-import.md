---
title: Mitgliedsdatenimport
order: 9
roles:
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - System Manager
---

Der Mitgliedsdatenimport spart Tipparbeit. Statt jedes Mitglied einzeln zu öffnen, pflegen Sie die Daten in einer Excel-Tabelle. Vereine nutzen ihn zum Beispiel bei der Ausgabe der Erlaubnisscheine: Sie exportieren die aktuellen Daten, ergänzen sie bei der Veranstaltung und laden die Tabelle wieder hoch. LANDA vergleicht die Tabelle mit den vorhandenen Daten und ändert nur, was sich unterscheidet.

Der Import legt neue Mitglieder an, ändert Name, Geburtsdatum und Adresse bestehender Mitglieder und erzeugt Erlaubnisscheine, Fördermitgliedschaften und Erlaubnisscheine Gewässerfonds.

## Wer darf was?

| Rolle | Import |
| --- | --- |
| Mitgliederverwaltung Ortsgruppe, Verein, Regionalverband | ja |

Sie sehen nur Ihre eigenen Importe und bearbeiten nur Mitglieder und Adressen Ihres Vereins. Wie ein Datenimport allgemein abläuft, steht unter [Grundlagen](../grundlagen/index.md).

## Datei vorbereiten

1. Öffnen Sie in der Vereinsverwaltung im Bereich _Importe_ den Eintrag _Vorlage Mitgliedsdatenimport_. Das ist der Bericht _Aktuelle Mitgliedsdaten_ (siehe [Berichte](berichte.md)).
2. Wählen Sie Ihren _Verein_.
3. Exportieren Sie den Bericht als Excel-Datei.
4. Bearbeiten Sie die Datei und speichern Sie sie.

Die Spaltenüberschriften müssen unverändert bleiben. Die Datei kennt diese Spalten:

| Spalte | Bedeutung |
| --- | --- |
| _Mitgliedsnummer_ | Leer für ein neues Mitglied. Für ein vorhandenes Mitglied tragen Sie die Nummer ein, zum Beispiel "AVL-001-0001". |
| _Familienname_, _Vorname_, _Geburtsdatum_ | Stammdaten des Mitglieds. |
| _Eindeutige Adress-Identifikation_ | Leer für eine neue Adresse. Für eine vorhandene Adresse die Nummer aus dem Export. |
| _Adresse Zeile 1 (Straße + Hausnummer)_, _PLZ_, _Ort_ | Anschrift. Für eine neue Adresse sind alle drei nötig. |
| _Besitzt Schlüssel_, _Jugendmitgliedschaft_ | Häkchen. "1" oder "ja" setzt es, "0" entfernt es. |
| _Verein_ | Nötig für neue Mitglieder, Adressen, Erlaubnisscheine und Fördermitgliedschaften. |
| _Eindeutige Erlaubnisschein Identifikation_ | Nummer eines vorhandenen Erlaubnisscheins. Leer für einen neuen. |
| _Gültigkeitsjahr Erlaubnisschein_, _Erlaubnisscheinart_ | Jahr und Art eines neuen Erlaubnisscheins. Ohne Art nimmt LANDA "ALLG". |
| _Fördermitgliedschaft im Jahr_ | Jahr einer neuen Fördermitgliedschaft. |
| Spalten _… Erlaubnisschein im Jahr_ | Je eine Spalte für Sachsen-Anhalt, Brandenburg, Berlin, Mecklenburg-Vorpommern, Saalekaskade, LAVT und VANT. Das Jahr legt einen Erlaubnisschein Gewässerfonds an. |

> [!IMPORTANT]
> Leere Zellen ändern nichts. Der Import überschreibt vorhandene Werte nur mit Werten aus der Datei. Der Verein eines vorhandenen Mitglieds lässt sich nicht ändern.

Jahresspalten müssen leer sein oder ein Jahr zwischen 2000 und 2100 enthalten. Hat ein Mitglied mehrere Adressen, enthält der Export mehrere Zeilen. Ändern Sie Mitgliedsdaten dann in allen Zeilen gleich.

## Import durchführen

1. Öffnen Sie in der Vereinsverwaltung im Bereich _Importe_ den Eintrag _Datenimport von (Excel-) Tabellen_ und legen Sie einen neuen _Datenimport_ an.
2. Wählen Sie als _Dokumententyp_ "Mitgliedsdatenimport". Der _Importtyp_ steht fest auf "Fügen Sie neue Datensätze ein". Das ist richtig: LANDA legt Mitglieder neu an oder ändert vorhandene selbst.
3. Laden Sie die Datei hoch.
4. Prüfen Sie die _Vorschau importieren_ und beheben Sie Warnungen.
5. Klicken Sie auf _Starten Sie den Import_.

LANDA verarbeitet jede Zeile so:

1. Es legt das Mitglied an oder aktualisiert es. Ohne Mitgliedsnummer legt es ein neues Mitglied an und braucht dafür _Familienname_ und _Verein_.
2. Es legt die Adresse an oder aktualisiert sie. Eine neue Adresse verknüpft es mit dem Mitglied.
3. Es legt Erlaubnisschein, Fördermitgliedschaft und Erlaubnisscheine Gewässerfonds an, wenn Jahre eingetragen sind. Gibt es genau diesen Eintrag schon, überspringt LANDA ihn.

LANDA bucht einen neuen Erlaubnisschein automatisch.

## Einzelnes Mitglied erfassen

Klicken Sie in der Vereinsverwaltung auf _Neues Mitglied anlegen_. Das Formular _Mitgliedsdatenimport_ hat dieselben Felder wie die Tabelle, mit Ihrem Verein vorbelegt. Nach dem Speichern meldet LANDA, dass es das Mitglied erstellt oder aktualisiert hat, und öffnet ein neues leeres Formular.

## Fehler beheben

Nach dem Import zeigt der Datenimport ein Importprotokoll. LANDA importiert Zeilen mit Fehlern nicht. Exportieren und korrigieren Sie diese Zeilen und laden Sie sie erneut hoch. Die fehlerfreien Zeilen müssen Sie nicht wiederholen.

| Meldung | Ursache und Lösung |
| --- | --- |
| "Es müssen entweder die Felder "Familienname" und "Verein" ausgefüllt sein, um ein neues Mitglied zu erstellen oder es muss eine Mitgliedsnummer angegeben werden …" | Die Zeile hat weder Mitgliedsnummer noch Familienname und Verein. Ergänzen Sie sie. |
| Mitglied nicht gefunden | Die Mitgliedsnummer gibt es nicht oder Sie dürfen das Mitglied nicht bearbeiten. Prüfen Sie Tippfehler. |
| "Bitte tragen Sie das entsprechende Mitglied ein" | Die Zeile hat eine Adress-Identifikation, aber keine Mitgliedsnummer. |
| "Die ausgewählte Adresse gehört nicht zum ausgewählten Mitglied" | Adress-Identifikation und Mitgliedsnummer passen nicht zusammen. Nutzen Sie die Werte aus dem Export. |
| "… muss ein Jahr zwischen 2000 und 2100 sein, nicht …" | Eine Jahresspalte enthält einen Tippfehler. |
| "Sie können den Typ / das Jahr / das Mitglied eines Erlaubnisscheins nicht über den Mitgliedsdatenimport ändern. Um einen neuen Erlaubnisschein zu erstellen, entfernen Sie bitte die ID des bestehenden Erlaubnisscheins aus dem Import." | Die Zeile nennt einen vorhandenen Erlaubnisschein mit anderen Werten. Leeren Sie die Erlaubnisschein-Identifikation, um einen neuen anzulegen. |
| "Jahr muss entweder das aktuelle Jahr oder das nächste Jahr sein." | Erlaubnisscheine gibt es nur für das laufende und das nächste Jahr. |
| "Mitglied … hat eine aktive Fördermitgliedschaft …" oder "… einen aktiven Erlaubnisschein …" | Fördermitgliedschaft und Erlaubnisschein schließen sich im selben Jahr aus. Siehe [Fördermitgliedschaften](foerdermitgliedschaften.md). |
| "Erlaubnisschein für Mitglied … und Jahr … existiert bereits …" | Das Mitglied hat für das Jahr schon einen Erlaubnisschein. Lassen Sie die Spalten leer. |

> [!TIP]
> Probieren Sie den Import zuerst mit wenigen Zeilen aus.
