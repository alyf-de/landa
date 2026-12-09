---
title: Mahnungen
order: 7
roles:
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - Sales User
  - Accounts User
  - System Manager
---

Eine **Mahnung** erinnert einen Verein an Rechnungen, die über das Zahlungsziel hinaus offen sind. Sie ist ein Brief, den LANDA aus den offenen Rechnungen erstellt. Sie sperrt den Verein nicht und verhindert keine neuen Bestellungen.

## Wer darf was?

Mitarbeiter von Regionalverband und Landesverband mit Buchhaltungsrechten (Rolle „Rechnungswesen Benutzer“) legen Mahnungen an, buchen, drucken und brechen sie ab. Verein und Ortsgruppe haben keinen Zugriff. Der Verein erhält den Ausdruck. Welche Rechte ein Mitarbeiter hat, legt die Mitgliedsfunktion fest (siehe [Zugriff](../zugriff/index.md)).

## Voraussetzungen

- Die [Rechnung](lieferscheine-und-rechnungen.md) ist gebucht, das Zahlungsziel liegt in der Vergangenheit und sie ist nicht vollständig bezahlt.
- Es gibt eine _Mahnart_ für Ihren Regionalverband. Ist eine als Standard markiert, wählt LANDA sie automatisch.

## Mahnart anlegen

Die _Mahnart_ legt Text, Mahngebühr und Zinssatz fest. Üblich ist eine Mahnart je Mahnstufe, zum Beispiel „1. Mahnung“ und „2. Mahnung“. Die Liste _Mahnart_ steht nicht im Arbeitsbereich _Bestellwesen_. Öffnen Sie sie über die Suche.

1. Wählen Sie in der Liste _Mahnart_ den Eintrag _Neu_.
2. Tragen Sie unter _Mahnart_ den Namen ein. Er erscheint als Überschrift im Ausdruck.
3. Wählen Sie das _Bestellwesenkonto Regionalverband_.
4. Tragen Sie bei Bedarf _Mahngebühr_ und _Zinssatz (%) Jahres_ ein. Sonst lassen Sie beide Felder leer.
5. Tragen Sie in der Tabelle für den Mahnbrief eine Zeile mit Haupttext und Schlusstext ein. Markieren Sie sie als Standardsprache.
6. Markieren Sie Ihre häufigste Mahnart als Standard.
7. Tragen Sie bei Gebühr oder Zinsen das _Ertragskonto_ ein.
8. Speichern Sie.

## Mahnung erstellen

1. Öffnen Sie in der Liste _Rechnungen & Gutschriften_ die überfällige, gebuchte Rechnung.
2. Wählen Sie _Erstellen_ und dann _Mahnung_. Die Schaltfläche erscheint nur bei überfälligen Rechnungen.
3. LANDA legt die Mahnung an. Die Tabelle _Überfällige Zahlungen_ nennt Rechnung, Fälligkeitsdatum, überfällige Tage und offenen Betrag.
4. Wählen Sie bei Bedarf eine andere _Mahnart_. Texte, Gebühr und Zinssatz ändern sich mit ihr.
5. Prüfen Sie Texte, _Mahngebühr_ und Zinsen.
6. Speichern Sie und wählen Sie _Buchen_.
7. Wählen Sie _Drucken_ und senden Sie den Brief an den Verein.

Die Nummer folgt dem Muster „MAHN-AVL-2026-0001“. Das Jahr stammt aus dem _Buchungsdatum_ der Mahnung.

LANDA zählt mit, wie oft eine Rechnung gemahnt wurde. Es zählt nur gebuchte Mahnungen. Die Überschrift im Ausdruck stammt aber aus der _Mahnart_. Wählen Sie für eine zweite Mahnung deshalb zum Beispiel „2. Mahnung“.

## Ausdruck

Das Druckformat „Mahnung“ ist voreingestellt. Der Brief enthält:

- Briefkopf des Regionalverbands und Anschrift des Vereins, bei einer Kontaktperson mit deren Namen
- Vereinsnr. und Datum
- Überschrift der Mahnart und Nummer der Mahnung, zum Beispiel „1. Mahnung MAHN-AVL-2026-0001“
- Haupttext der Mahnart
- Tabelle der überfälligen Rechnungen und die Summe der offenen Beträge
- Zinsen und Mahngebühr in eigenen Zeilen, nur wenn sie größer als 0 sind, dann der Gesamtbetrag
- Schlusstext der Mahnart

## Status und Korrektur

Eine gebuchte Mahnung hat den Status „Ungeklärt“. Sie wechselt auf „Geklärt“, wenn der Verein die Rechnung bezahlt hat. Eine abgebrochene Mahnung zeigt „Abgesagt“. Zum Korrigieren wählen Sie _Abbrechen_ und dann _Verbessern_ (siehe [Dokumentenstatus](../grundlagen/dokumentenstatus.md)).

## Typische Probleme

| Problem | Lösung |
|---|---|
| Die Schaltfläche _Mahnung_ fehlt in der Rechnung. | Die Rechnung ist nicht gebucht oder nicht überfällig, oder Ihnen fehlen Buchhaltungsrechte. |
| Die Mahnung lässt sich nicht buchen. | Bei Gebühr oder Zinsen fehlt das _Ertragskonto_. Tragen Sie es in Mahnung oder Mahnart ein. |
| Haupttext oder Schlusstext fehlen im Ausdruck. | Die _Mahnart_ hat keinen Mahnbrieftext in der gewünschten Sprache. |
