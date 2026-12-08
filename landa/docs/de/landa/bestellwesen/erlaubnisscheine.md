---
title: Erlaubnisscheine
order: 8
roles:
  - LANDA Local Organization Management
  - LANDA Local Group Management
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - Sales User
  - Accounts User
  - System Manager
---

Ein **Erlaubnisschein** hält fest, dass ein Mitglied für ein Jahr einen Erlaubnisschein erhalten hat. Der Verein trägt jeden ausgegebenen Schein ein, damit der Verband weiß, wer im Jahr angeln darf. Die Scheine selbst bestellt der Verein als Artikel beim Regionalverband (siehe [Bestellungen](auftraege.md)). Der Eintrag hier ist der Nachweis pro Mitglied.

Die Dokumente stehen im Arbeitsbereich _Vereinsverwaltung_:

- _Erlaubnisschein_ und _Erlaubnisschein Gewässerfonds_ in der Karte _Stammdaten_
- _Erlaubnisscheinart_ in der Karte _Einrichtung_, auch im Arbeitsbereich _Bestellwesen_
- der Bericht _Vergebene Erlaubnisscheine_ in der Karte _Berichte_. Er listet alle gebuchten Erlaubnisscheine mit Nummer, Mitglied, Verein, Jahr und Typ.

## Wer darf was?

| Wer | Erlaubnisschein | Erlaubnisscheinart | Erlaubnisschein Gewässerfonds |
|---|---|---|---|
| Verein, Ortsgruppe | anlegen, buchen, abbrechen, verbessern, löschen | – | anlegen, ändern, löschen |
| Regionalverband | wie Verein | nur lesen | wie Verein, zusätzlich importieren |
| Landesverband (_LANDA Mitarbeiter Landesverband_) | lesen, exportieren, drucken | anlegen, buchen, ändern | anlegen, ändern, löschen |
| Mitglied | den eigenen Schein lesen und drucken | lesen | den eigenen Eintrag lesen |

Jeder sieht nur die Daten seiner Organisation und der darunterliegenden Organisationen (siehe [Zugriff](../zugriff/index.md)).

## Erlaubnisscheinart anlegen

Die Art unterscheidet die Scheine, zum Beispiel „ALLG“ (Allgemein), „SALMO“ (Salmoniden) und „KOMBI“. Der Landesverband legt die Arten an.

1. Wählen Sie in der Liste _Erlaubnisscheinart_ den Eintrag _Neu_.
2. Tragen Sie das Kürzel ein, zum Beispiel „ALLG“. LANDA schreibt es in Großbuchstaben. Es lässt sich später nicht ändern.
3. Tragen Sie die _Bezeichnung_ ein.
4. Lassen Sie das _Artikelattribut_ auf „Erlaubnisscheinart“.
5. Speichern Sie und wählen Sie _Buchen_.

Erst die gebuchte Art lässt sich in Erlaubnisscheinen wählen. Beim Buchen trägt LANDA die Art als Wert in das Artikelattribut ein. Dann können Sie Artikel für diese Art anlegen (siehe [Artikel und Preise](artikel-und-preise.md)). Existiert die Bezeichnung oder das Kürzel schon im Attribut, meldet LANDA „Wert … existiert bereits in Attribut …“ oder „Kürzel … existiert bereits in Attribut …“. Wählen Sie dann eine andere Bezeichnung oder ein anderes Kürzel.

## Erlaubnisschein anlegen

1. Wählen Sie in der Liste _Erlaubnisschein_ den Eintrag _Neu_.
2. Wählen Sie das _Mitglied_.
3. Prüfen Sie das _Jahr_.
4. Wählen Sie die _Erlaubnisscheinart_ (_Typ_).
5. Tragen Sie das _Ausstellungsdatum_ ein, wenn es nicht der heutige Tag ist.
6. Speichern Sie.

| Feld | Bedeutung |
|---|---|
| _Mitglied_ | Pflichtfeld. Vorname, Nachname und Verein übernimmt LANDA aus dem Mitglied. |
| _Jahr_ | Pflichtfeld. Erlaubt sind das laufende Jahr und das Folgejahr. Vorbelegt ist bis 31. Oktober das laufende Jahr, ab 1. November das Folgejahr. |
| _Typ_ | Nur gebuchte Arten stehen zur Auswahl. Vorbelegt ist „ALLG“. |
| _Ausstellungsdatum_ | Vorbelegt mit dem heutigen Tag. |
| _Nummer_ | Schreibgeschützt. LANDA bildet sie beim ersten Speichern aus Mitgliedsnummer und Jahr, zum Beispiel „AVL-001-0001-2026“. |

LANDA bucht den Erlaubnisschein kurz nach dem Speichern selbst, auch bei Mehrfachanlage und Import.

## Ein Schein pro Mitglied und Jahr

LANDA verhindert doppelte Scheine, auch bei Entwürfen. Abgebrochene Scheine zählen nicht.

- Ein Mitglied erhält im selben Jahr nicht zweimal dieselbe Art.
- „SALMO“ und „ALLG“ dürfen nebeneinander bestehen. „KOMBI“ schließt beide aus.
- Keine andere Art lässt sich zusätzlich zu „SALMO“, „ALLG“ oder „KOMBI“ anlegen.
- Mit einer Fördermitgliedschaft für das Jahr lässt sich kein Erlaubnisschein anlegen (siehe [Fördermitgliedschaften](../organisation/foerdermitgliedschaften.md)).

Bei einem doppelten Schein meldet LANDA: „Erlaubnisschein für Mitglied … und Jahr … existiert bereits. Bitte löschen oder stornieren Sie den bestehenden Erlaubnisschein, bevor Sie einen neuen erstellen.“

## Mehrere Erlaubnisscheine auf einmal anlegen

1. Markieren Sie in der Liste _Mitglied_ (siehe [Mitglieder](../organisation/mitglieder.md)) die Mitglieder.
2. Wählen Sie _Aktionen_ und dann _Erlaubnisschein erstellen_.
3. Wählen Sie _Typ_ und _Jahr_ und bestätigen Sie.

LANDA legt für jedes Mitglied einen Schein an. Wer für Jahr und Art schon einen hat, wird übersprungen. Am Ende steht zum Beispiel „Erlaubnisscheine für 25 Mitglieder wurden erstellt und für 2 Mitglieder übersprungen.“ Verhindert ein anderer Grund den Schein, zum Beispiel eine Fördermitgliedschaft, bricht LANDA mit einer Meldung ab. Entfernen Sie das Mitglied aus der Auswahl und starten Sie erneut.

Die Aktion erscheint nur, wenn Sie Erlaubnisscheine anlegen dürfen. Alternativ gibt es den Excel-Import (siehe [Mitgliederdaten-Import](../organisation/mitgliederdaten-import.md)).

## Erlaubnisschein korrigieren

Ein gebuchter Schein lässt sich nicht ändern. Brechen Sie ihn ab und wählen Sie _Verbessern_ oder legen Sie einen neuen Schein an (siehe [Dokumentenstatus](../grundlagen/dokumentenstatus.md)). Löschen Sie den abgebrochenen Schein nur, wenn er nicht mehr als Nachweis dienen muss. Einen versehentlich entstandenen Schein brechen Sie ebenfalls ab.

## Erlaubnisschein Gewässerfonds

Der Landesverband hat Gewässerfondsverträge mit anderen Bundesländern und Verbänden. Mitglieder können dafür Austauschmarken erwerben. Ein **Erlaubnisschein Gewässerfonds** hält fest, dass ein Mitglied für ein Jahr eine solche Marke hat. Er ist unabhängig vom Erlaubnisschein.

1. Wählen Sie in der Liste _Erlaubnisschein Gewässerfonds_ den Eintrag _Neu_.
2. Wählen Sie das _Mitglied_.
3. Wählen Sie _Verband / Bundesland_: „Sachsen-Anhalt“, „Brandenburg“, „Berlin“, „Mecklenburg-Vorpommern“, „Saalekaskade“, „LAVT“ oder „VANT“.
4. Tragen Sie das _Jahr_ ein.
5. Tragen Sie bei Bedarf die _Nummer_ der Marke ein.
6. Speichern Sie.

Der Eintrag wird nicht gebucht und gilt sofort. Mitglied, Jahr und Verband / Bundesland lassen sich danach nicht mehr ändern. Löschen Sie bei einer falschen Angabe den Eintrag und legen Sie ihn neu an. Die _Nummer_ lässt sich jederzeit ändern.

Pro Mitglied, Jahr und Verband / Bundesland gibt es nur einen Eintrag. Sonst meldet LANDA „… hat bereits einen … Erlaubnisschein für ….“ Der Eintrag zählt automatisch als „Geplant“, „Aktiv“ oder „Inaktiv“, je nachdem, ob das Jahr in der Zukunft, Gegenwart oder Vergangenheit liegt.

Für viele Mitglieder markieren Sie sie in der Liste _Mitglied_ und wählen _Aktionen_ und _Erlaubnisschein Gewässerfonds erstellen_. Wählen Sie dann _Verband / Bundesland_ und _Jahr_. Bestehende Einträge überspringt LANDA. Die _Nummer_ bleibt leer.

## Typische Probleme

| Problem | Lösung |
|---|---|
| „Jahr muss entweder das aktuelle Jahr oder das nächste Jahr sein.“ | Wählen Sie ein erlaubtes Jahr. |
| „Mitglied … hat eine aktive Fördermitgliedschaft …“ | Ein Mitglied kann im selben Jahr nicht Fördermitglied sein und einen Erlaubnisschein haben. Prüfen Sie die Fördermitgliedschaft. |
| „Bitte tragen Sie das entsprechende Mitglied ein“ | Wählen Sie ein Mitglied aus. |
| Die Art fehlt in der Auswahl. | Die Art ist nicht angelegt oder nicht gebucht. Bitten Sie den Landesverband. |
| Die Aktion _Erlaubnisschein erstellen_ fehlt in der Liste. | Ihre Rolle darf keine Erlaubnisscheine anlegen, oder Sie haben kein Mitglied markiert. |
