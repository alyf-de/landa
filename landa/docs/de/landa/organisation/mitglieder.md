---
title: Mitglieder
order: 2
roles:
  - LANDA Member
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - LANDA Magazine Manager
  - System Manager
---

Ein **Mitglied** ist eine Angelfreundin oder ein Angelfreund in einem Verein oder einer Ortsgruppe. Der Datensatz enthält die persönlichen Daten und ist der Ausgangspunkt für Adresse, Kontakt, Funktionen, Erlaubnisscheine und das Nutzerkonto.

## Wer darf was?

| Rolle | Mitglieder |
| --- | --- |
| Mitarbeiter Landesverband, Mitgliederverwaltung Regionalverband, Verein, Ortsgruppe | ansehen, anlegen, ändern, löschen, exportieren |
| Zeitschrift Verwalter | nur ansehen und exportieren |
| Mitglied | nur den eigenen Datensatz ansehen und drucken |

Welche Mitglieder Sie sehen, steht unter [Warum Sie nur Ihre Daten sehen](../zugriff/datenzugriff.md). Mitglieder können ihren Datensatz nicht ändern. Sie wenden sich an die Mitgliederverwaltung.

## Ein Mitglied anlegen

Es gibt zwei Wege.

**Mit dem Mitgliedsdatenimport:**

1. Klicken Sie in der **Vereinsverwaltung** auf _Neues Mitglied anlegen_.
2. Tragen Sie mindestens _Familienname_ und _Verein_ ein. Der _Verein_ ist mit Ihrer Organisation vorbelegt.
3. Ergänzen Sie nach Bedarf _Vorname_, _Geburtsdatum_, Adresse und Erlaubnisschein.
4. Speichern Sie.

LANDA legt Mitglied, Adresse und Erlaubnisschein in einem Schritt an und öffnet ein leeres Formular für das nächste Mitglied. Mehr dazu unter [Mitgliedsdatenimport](mitgliederdaten-import.md).

**Direkt in der Liste:**

1. Öffnen Sie die Liste **Mitglied** und klicken Sie auf _Neu_.
2. Wählen Sie den _Verein_. Zur Auswahl stehen nur Vereine und Ortsgruppen, die Mitglieder haben dürfen.
3. Tragen Sie _Vorname_, _Familienname_ und weitere Angaben ein.
4. Speichern Sie.

Danach erscheinen im Formular die Abschnitte für Adresse und Kontakt.

## Die Mitgliedsnummer

LANDA vergibt die Mitgliedsnummer beim Speichern. Sie besteht aus der Nummer der Organisation und einer vierstelligen Zahl, zum Beispiel "AVL-001-0001". Sie können sie nicht ändern. Mehr dazu unter [Organisationsebenen und Nummern](../zugriff/ebenen.md).

## Angaben im Formular

Pflicht ist nur der _Verein_. Tragen Sie trotzdem immer _Vorname_ und _Familienname_ ein. Sonst bleiben Listen und Berichte leer.

| Angabe | Bedeutung |
| --- | --- |
| _Vollständiger Name_ | Setzt LANDA aus Vor- und Familienname zusammen. |
| _Staatsangehörigkeit_ | Vorgabe ist "Deutsch". |
| _Verein_ | Nach dem Speichern nicht mehr änderbar. |
| _Mitglied seit_ | Vorgabe ist das heutige Datum. |
| _Ist Zeitschrift Empfänger_ | Das Mitglied erhält die Verbandszeitschrift. Vorgabe: angehakt. Siehe [Verbandszeitschrift](verbandszeitschrift.md). |
| _Jugendmitgliedschaft_ | Reine Kennzeichnung. LANDA ändert sie nie von selbst, auch nicht nach Alter. |
| _Hat Fischereischein_ | Blendet die Felder _Fischereischein Nummer_, _Ausstellende Behörde_, _Ausgabedatum Fischereischein_ und _Ablaufdatum des Fischereischeins_ ein. Bei lebenslanger Gültigkeit haken Sie _Lebenslange Gültigkeit des Fischereischeins_ an. |

## Verknüpfungen

Im Bereich _Verknüpfungen_ oben im Formular sehen Sie, was zum Mitglied gehört, und legen Neues an:

- _Konto_: das **Nutzer**-Konto
- _Mitgliedschaft_: Fördermitgliedschaften, Mitgliedsfunktionen, Auszeichnungen, Arbeitseinsätze
- _Angelberechtigung_: Erlaubnisscheine und Erlaubnisscheine Gewässerfonds

Über _Erstellen_ legen Sie einen **Arbeitseinsatz** an. Ein **Nutzer**-Konto legen Sie hier an, wenn noch keines existiert und Sie es dürfen, siehe [Nutzerkonten](../zugriff/nutzerkonten.md).

Erlaubnisscheine und Fördermitgliedschaften erzeugen Sie auch gesammelt: Haken Sie in der Liste mehrere Mitglieder an und wählen Sie im Menü _Aktionen_ den Eintrag, zum Beispiel _Erlaubnisschein erstellen_. Siehe [Erlaubnisscheine](../bestellwesen/erlaubnisscheine.md) und [Fördermitgliedschaften](foerdermitgliedschaften.md).

## Ein Mitglied wechselt den Verein

Der _Verein_ eines Mitglieds ist festgelegt. Legen Sie im neuen Verein ein neues Mitglied an. Das alte Mitglied behält seine Nummer und seine Daten.

## Austritt und Löschen

LANDA hat kein Austrittsdatum und keine Deaktivierung für Mitglieder. Soll ein Mitglied nicht mehr in Listen erscheinen, löschen Sie es.

> [!WARNING]
> Löschen ist endgültig. LANDA löscht mit dem Mitglied sein Nutzerkonto, seine Adressen und Kontakte, Funktionen, Auszeichnungen und Fördermitgliedschaften. Gebuchte Belege bleiben bestehen, verlieren aber die Verknüpfung zum Mitglied. Adressen, die noch zu einem anderen Mitglied gehören, bleiben erhalten.

Mehrere Mitglieder löschen Sie in der Liste über _Aktionen_ und _Löschen_. LANDA fragt dazu Ihr Passwort ab. Ihren eigenen Mitgliedsdatensatz können Sie nicht löschen: "Sie können Ihren eigenen Mitgliedsdatensatz nicht löschen."

Das Ende einer Funktion, etwa nach dem Ausscheiden aus dem Vorstand, regeln Sie über das _Enddatum_ der [Mitgliedsfunktion](../zugriff/mitgliedsfunktionen.md).

## Typische Probleme

| Meldung oder Problem | Lösung |
| --- | --- |
| "Kann kein Mitglied von Verein/Verband {} sein …" | Die gewählte Organisation hat Untergliederungen. Wählen Sie die Ortsgruppe oder einen Verein ohne Ortsgruppen. |
| Das Mitglied fehlt in der Liste. | Es gehört zu einer Organisation außerhalb Ihres Zugriffs, oder ein Filter ist gesetzt. |
| Die Nummernfolge springt. | Das ist normal. LANDA vergibt Nummern gelöschter Mitglieder nicht erneut. |
