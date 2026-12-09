---
title: Adressen und Kontakte
order: 3
roles:
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - System Manager
---

LANDA trennt die **Adresse** vom **Kontakt**. Die Adresse ist ein Ort ohne Namen: Straße, Hausnummer, Postleitzahl und Ort. Der **Kontakt** ist die Person mit Name, E-Mail-Adresse und Telefonnummer. Beim Adressieren, etwa auf einem Lieferschein, fügt LANDA beides zusammen. So pflegen Sie dieselbe Adresse nur einmal, auch wenn sie zu einem Mitglied und zu einem Verein gehört.

## Wer darf was?

| Rolle | Adressen und Kontakte |
| --- | --- |
| Mitgliederverwaltung Ortsgruppe, Verein, Regionalverband | ansehen, anlegen, ändern, löschen |
| Mitglied | kein Zugriff |

Sie sehen nur Adressen und Kontakte von Mitgliedern und Organisationen in Ihrem Zugriff. Mitarbeiter des Landesverbands erhalten ihn über zusätzliche Rollen ihrer Mitgliedsfunktion.

## Eine Adresse für ein Mitglied anlegen

1. Öffnen Sie das **Mitglied**.
2. Klicken Sie im Abschnitt _Adresse und Kontakt_ auf _Neue Adresse_.
3. Tragen Sie _Adresse Zeile 1 (Straße + Hausnummer)_, _PLZ_ und _Ort_ ein und speichern Sie.

LANDA verknüpft die Adresse selbst mit dem Mitglied. Der _Adresstyp_ ist mit "Persönlich" vorbelegt.

Legen Sie eine Adresse über die Liste **Adresse** an, ergänzen Sie unter _Verknüpfungen_ das Mitglied oder die Organisation. Ohne Verknüpfung speichert LANDA nicht.

## Einen Kontakt anlegen

1. Öffnen Sie das **Mitglied** oder den **Verein**.
2. Klicken Sie im Abschnitt _Adresse und Kontakt_ auf _Neuer Kontakt_.
3. Tragen Sie _Vorname_ und _Familienname_ ein.
4. Tragen Sie in die Tabellen _E-Mail-Adressen_ und _Telefonnummern_ die Daten ein und speichern Sie.

## Primäre E-Mail und Telefonnummer

Listen und Berichte zeigen je Kontakt eine E-Mail-Adresse und eine Telefonnummer. Setzen Sie keine als primär, wählt LANDA beim Speichern:

- die erste E-Mail-Adresse als primäre E-Mail,
- die erste Nummer, die mit "01", "+491" oder "00491" beginnt, als _Ist primär mobil_,
- die erste andere Nummer als _Ist das Haupttelefon_.

Sie können die Auswahl ändern.

Hat ein Mitglied mehrere aktive Adressen, zeigen Listen nur eine davon. Sie können nicht festlegen, welche. Setzen Sie nicht mehr gültige Adressen auf _Deaktiviert_. Deaktivierte Adressen erscheinen nicht in Listen.

## Wie Adressen benannt werden

LANDA benennt eine Adresse nach der verknüpften Person oder Organisation und deren Nummer, zum Beispiel "Max Mustermann - AVL-001-0001". Gibt es den Namen schon, hängt LANDA eine Zahl an. Das Feld _Adressen-Bezeichnung_ dient nur der Suche und steht nicht auf dem Brief. Sie dürfen es ändern, zum Beispiel in "Büro im Vereinshaus". Einen Kontakt benennt LANDA nach Name und verknüpftem Datensatz.

## Adressen und Kontakte von Organisationen

Eine Organisation hat eigene Adressen und Kontakte, zum Beispiel für die Geschäftsstelle. Legen Sie sie im Formular der Organisation unter _Adressen und Kontakte_ an. Ein Mitglied als Ansprechpartner verknüpfen Sie mit _Mitglied als Kontakt verknüpfen_, siehe [Organisationen](organisationen.md).

Ist eine Adresse oder ein Kontakt mit dem Bestellwesenkonto des Vereins verknüpft, ändert nur der Regionalverband sie. LANDA meldet sonst: "Diese Adresse / dieser Kontakt ist mit einem Bestellwesenkonto verknüpft und kann nur von ihrem Regionalverband geändert werden."

Für Personen außerhalb des Verbands gibt es [Externe Kontakte](externe-kontakte.md).

## Was automatisch gilt

- Jede Adresse und jeder Kontakt braucht mindestens eine Verknüpfung zu einem Mitglied, einer Organisation, einem Bestellwesenkonto, einem Lieferanten oder einem Externen Kontakt.
- LANDA ergänzt die zugehörige Organisation selbst.
- Kontakte von Nutzerkonten sind immer mit dem Mitglied verknüpft.
- Löschen Sie ein Mitglied, löscht LANDA seine Adressen und Kontakte mit.

## Typische Probleme

| Meldung oder Problem | Lösung |
| --- | --- |
| "Die E-Mail-Adresse {0} ist bereits mit einem anderen Mitglied verknüpft." | Eine E-Mail-Adresse darf nur zu einem Mitglied mit Nutzerkonto gehören. Verwenden Sie eine andere Adresse. |
| "Adressbezeichnung und Verknüpfungen sind zwingend erforderlich." | Ergänzen Sie unter _Verknüpfungen_ ein Mitglied oder eine Organisation. |
| Sie dürfen eine Adresse nicht ändern. | Sie gehört zu einer Organisation oder einem Mitglied außerhalb Ihres Zugriffs, oder zu einem Bestellwesenkonto. |
