---
title: Organisationen
order: 1
roles:
  - LANDA Member
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - System Manager
---

Eine Organisation ist ein Landesverband, ein Regionalverband, ein Verein oder eine Ortsgruppe. In LANDA heißt der Dokumenttyp **Verein**. Er enthält alle vier Ebenen. Hier pflegen Sie Name, Webseite, öffentliche Kontaktdaten und Region. Von hier aus sehen Sie auch Mitglieder, Funktionen und Bestellvorgänge der Organisation.

Wie die Ebenen aufgebaut sind und wie die Nummern entstehen, steht unter [Organisationsebenen und Nummern](../zugriff/ebenen.md).

## Wer darf was?

| Rolle | Organisationen |
| --- | --- |
| Mitarbeiter Landesverband, Mitgliederverwaltung Regionalverband | ansehen, anlegen, ändern, löschen, auch _Standort_, _Region_ und _Deaktiviert_ |
| Mitgliederverwaltung Verein, Ortsgruppe | ansehen und ändern, aber nicht _Standort_, _Region_ und _Deaktiviert_ |
| Mitglied | die eigene Organisation ansehen |

## Organisationen ansehen

1. Klicken Sie in der **Vereinsverwaltung** auf _Vereins- und Verbandsliste anzeigen_. Sie sehen nur Ihre Organisation und die darunter.
2. Öffnen Sie einen Eintrag.

Die _Baumansicht_ zeigt die Organisationen als Baum. Wählen Sie sie links in der Seitenleiste der Liste.

## Einen Verein oder eine Ortsgruppe anlegen

Voraussetzung: Sie sind Mitgliederverwaltung Regionalverband oder Mitarbeiter Landesverband.

1. Öffnen Sie die Liste und klicken Sie auf _Neu_.
2. Tragen Sie den _Vereinsname_ ein, zum Beispiel "Angelverein Musterstadt e. V.".
3. Wählen Sie den _Übergeordneter Verband_: den Regionalverband für einen Verein, den Verein für eine Ortsgruppe.
4. Speichern Sie.

LANDA vergibt die Nummer selbst, zum Beispiel "AVL-001" oder "AVL-001-01".

> [!IMPORTANT]
> Soll ein Verein Ortsgruppen bekommen, haken Sie beim Anlegen _Ist Gruppe (kann Unterobjekte haben)_ an. Ein solcher Verein nimmt keine Mitglieder direkt auf. Das Häkchen und der _Übergeordneter Verband_ lassen sich später nicht mehr ändern.

Ortsgruppen legen Sie am einfachsten in der Baumansicht an: Wählen Sie den übergeordneten Eintrag und klicken Sie auf _Unterpunkt hinzufügen_. Einen neuen Regionalverband legen Sie dort unter dem Landesverband an. Setzen Sie _Ist Gruppe (kann Unterobjekte haben)_ und tragen Sie die _Abkürzung_ ein, zum Beispiel "AVL". Die Abkürzung wird die Nummer und lässt sich nicht mehr ändern.

## Was beim Anlegen automatisch passiert

- **Verein:** LANDA legt im Hintergrund ein _Bestellwesenkonto Verein_ mit derselben Nummer an. Ohne dieses Konto kann der Verein nicht bestellen. Es kann einen Moment dauern, bis es erscheint.
- **Regionalverband:** LANDA legt ein _Bestellwesenkonto Regionalverband_ mit Konten und Zahlungsarten an.
- **Ortsgruppe:** Sie bekommt kein eigenes Bestellwesenkonto und übernimmt die _Region_ ihres Vereins.

## Angaben im Formular

| Angabe | Bedeutung |
| --- | --- |
| _Abkürzung_ | Nur bei Gruppen, also Landesverband und Regionalverbänden. |
| _Region_ | Fischereigebiet des Vereins. Nur Regionen des eigenen Regionalverbands sind wählbar. Nur Regionalverband und Landesverband ändern sie. |
| _Standort_ | Markierung auf der Karte. Nur Regionalverband und Landesverband ändern sie. |
| _Öffentlicher Kontakt_, _Öffentliche Adresse_ | Erscheinen auf Webseiten und in der Angel-App. |
| _Deaktiviert_ | Nimmt die Organisation aus der öffentlichen Vereinsliste. Siehe unten. |
| _Erwartete Arbeitsstunden pro Jahr_ | Pflichtstunden je Mitglied, siehe [Arbeitseinsätze](arbeitseinsaetze.md). |

Alle Angaben im Abschnitt _Standort und öffentliche Kontaktdaten_ können auf den Webseiten des Landesverbands, der Regionalverbände und Vereine erscheinen. Unter _Adressen und Kontakte_ legen Sie Anschrift und Ansprechpartner an, siehe [Adressen und Kontakte](adressen-und-kontakte.md).

## Verknüpfungen und Funktionen

Der Bereich _Verknüpfungen_ oben im Formular zeigt Mitglieder, Funktionen, Auszeichnungen, Arbeitseinsätze und Fördermitgliedschaften sowie Bestellungen, Lieferungen, Zahlungen und Rechnungen der Organisation, gruppiert nach Arbeitsbereich. Von dort öffnen Sie die Einträge oder legen neue an.

Der Abschnitt _Mitgliedsfunktionen_ listet die aktiven Funktionen mit _Funktion_, _Mitglied_ und _Seit_. Die Schaltfläche _Kostenübersicht_ öffnet die Abrechnungshistorie, wenn Sie Rechnungen sehen dürfen.

### Ein Mitglied als Kontakt verknüpfen

Mit dieser Funktion machen Sie ein Mitglied zum Ansprechpartner des Vereins, zum Beispiel für Rechnungen.

1. Speichern Sie ungespeicherte Änderungen am Verein.
2. Wählen Sie im Menü _Mitglied als Kontakt verknüpfen_.
3. Wählen Sie das _Mitglied_. Zur Auswahl stehen nur Mitglieder des Vereins mit Kontakt und aktiver Adresse.
4. Kontrollieren Sie _Kontakt_ und _Adresse_. Gibt es mehrere, wählen Sie selbst.
5. Haken Sie bei Bedarf _Ist Standard-Rechnungskontakt_ oder _Ist Standard-Lieferkontakt_ an.
6. Bestätigen Sie.

LANDA verknüpft Kontakt und Adresse mit dem Verein und dem Bestellwesenkonto.

## Eine Organisation deaktivieren

Setzen Sie _Deaktiviert_ für Vereine, die nicht mehr öffentlich erscheinen sollen. Das wirkt auf die öffentliche Vereinsliste, zum Beispiel in der Angel-App, und kann bis zu einer Stunde dauern. In LANDA bleibt die Organisation mit allen Daten bestehen. Nur Regionalverband und Landesverband setzen das Häkchen.

## Eine Organisation löschen

Nur Regionalverband und Landesverband dürfen löschen. Dabei verschwinden auch Adressen und Kontakte der Organisation. Löschen Sie nur Organisationen, die Sie versehentlich angelegt haben.

## Typische Probleme

| Meldung oder Problem | Lösung |
| --- | --- |
| "Bitte tragen Sie einen übergeordneten Verein ein." | Wählen Sie den _Übergeordneter Verband_. |
| "Kann Elternverein nicht auf eine Ortsgruppe setzen." | Unter einer Ortsgruppe können Sie keine weitere Organisation anlegen. |
| Eine Nummer ist falsch oder doppelt. | Wenden Sie sich an den Support. Er kann den Nummernkreis korrigieren. |
