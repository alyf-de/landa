---
title: Berichte im Bestellwesen
order: 9
roles:
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - LANDA Local Organization Management
  - LANDA Local Group Management
  - Sales User
  - Accounts User
  - System Manager
---

Die Berichte beantworten: Was hat ein Verein im Jahr bestellt und geliefert bekommen? Was hat er bezahlt? Was ist offen? Regionalverbände finden damit offene Beträge. Vereine prüfen, ob ihre Zahlungen angekommen sind. Die Berichte stehen im Arbeitsbereich _Bestellwesen_ in der Karte _Berichte_, die _Beitragsabrechnung_ in der Karte _Transaktionen_. Wie Sie Berichte öffnen, filtern und exportieren, steht in den [Grundlagen](../grundlagen/berichte.md).

## Wer darf was?

| Bericht | Landesverband | Regionalverband | Verein | Ortsgruppe |
|---|---|---|---|---|
| Kostenübersicht | ja | ja | ja | ja |
| Kostenübersicht Zusammenfassung | ja | ja | ja | ja |
| Kostenübersicht (Lieferungen) | ja | ja | nein | nein |
| Ausgabestatistik | nein | ja (mit Buchhaltungsrechten) | ja | ja |
| Beitragsabrechnung | nein | anlegen, buchen und drucken | lesen und drucken | nein |

Jeder sieht nur Daten seiner Organisation. Ein Verein sieht nur sich selbst, ein Regionalverband alle seine Vereine.

## So lesen Sie die Beträge

- Ein **positiver** Betrag erhöht, was der Verein dem Regionalverband schuldet: Rechnungen und Lieferungen.
- Ein **negativer** Betrag verringert die Schuld: Zahlungen des Vereins, Gutschriften und Retouren.
- Die Summenzeile ist der Saldo. Positiv heißt: Der Verein muss noch zahlen. Negativ heißt: Der Verein hat ein Guthaben.
- Nur gebuchte Belege zählen.
- Ein Bericht für ein [Abrechnungsjahr](abrechnungsjahr.md) zeigt nur Belege dieses Jahres.

## Kostenübersicht

Der Bericht listet die gebuchten Rechnungen, Gutschriften und Zahlungen eines Vereins in einem Abrechnungsjahr nach Datum.

| Filter | Bedeutung |
|---|---|
| _Verein_ | Pflichtfeld. Vorbelegt mit Ihrem Verein. Ein Regionalverband wählt einen seiner Vereine. |
| _Abrechnungsjahr_ | Vorbelegt mit dem laufenden Jahr. Leeren Sie das Feld für alle Jahre. |

Spalten: _Buchungsdatum_, _Belegtyp_, _Belegnummer_ (ein Klick öffnet den Beleg) und _Gesamtbetrag_. Zahlungseingänge stehen mit negativem Betrag, Auszahlungen an den Verein mit positivem.

LANDA erstellt den Bericht im Hintergrund. Warten Sie nach der Filterwahl kurz oder wählen Sie _Neuen Bericht erstellen_.

## Kostenübersicht Zusammenfassung

Der Bericht zeigt, welcher Verein noch Geld schuldet, mit einem Betrag pro Verein und Jahr.

| Filter | Bedeutung |
|---|---|
| _Verein_ | Freiwillig. Ohne Auswahl zeigt der Bericht alle Vereine Ihres Regionalverbands. |
| _Abrechnungsjahr_ | Vorbelegt mit dem laufenden Jahr. Ohne Jahr zeigt er alle Jahre seit 2021, eine Zeile pro Verein und Jahr. |

Spalten: _Verein_, _Abrechnungsjahr_ und _Ausstehender Betrag_. Der _Ausstehende Betrag_ ist die Summe der gebuchten Rechnungen und Gutschriften, abzüglich der erhaltenen Zahlungen und zuzüglich der geleisteten Auszahlungen des Jahres. Bei vielen Vereinen kann die Erstellung dauern.

> [!TIP]
> Offene Beträge finden Sie so: Öffnen Sie die Zusammenfassung ohne Verein und mit dem Abrechnungsjahr. Öffnen Sie dann für auffällige Vereine die _Kostenübersicht_.

## Kostenübersicht (Lieferungen)

Der Bericht zeigt, was geliefert, aber noch nicht berechnet wurde. Nur Landesverband und Regionalverband sehen ihn.

| Filter | Bedeutung |
|---|---|
| _Verein_ | Vorbelegt mit Ihrem Verein. Ohne Verein bleibt der Bericht leer. |
| _Abrechnungsjahr_ | Vorbelegt mit dem laufenden Jahr. |

Spalten: _Buchungsdatum_, _Belegtyp_ (ein Link zum Beleg) und _Gesamtbetrag_. Die Zeilen sind:

- „Lieferschein“: gebuchte Lieferungen, positiv
- „Retoure“: gebuchte Rückgaben, negativ
- „Eingehende Zahlung“: Zahlungen des Vereins, negativ
- „Ausgehende Zahlung“: Auszahlungen an den Verein, positiv

Weicht der Saldo von dem der _Kostenübersicht_ ab, prüfen Sie, ob alle Lieferungen berechnet sind (siehe [Lieferscheine und Rechnungen](lieferscheine-und-rechnungen.md)).

## Ausgabestatistik

Der Bericht zeigt, wie viele Stück eines Artikels geliefert wurden, zum Beispiel Erlaubnisscheine und Beitragsmarken. Er rechnet [Retouren](retouren.md) gegen. Nur gebuchte Lieferungen zählen. Ein Verein sieht nur seine Lieferungen.

Die Filter _Abrechnungsjahr_, _Artikel_ und _Bestellwesenkonto Verein_ sind freiwillig.

Spalten: _Artikel-Code_, _Artikelname_, _Anzahl geliefert_, _Betrag geliefert_, _Stück retourniert_, _Betrag retourniert_, _Stück gesamt_, _Betrag gesamt_ und _Durchschn. Einzelpreis_. _Stück gesamt_ ist geliefert minus retourniert. _Betrag gesamt_ ist netto ohne Steuer. _Durchschn. Einzelpreis_ ist _Betrag gesamt_ geteilt durch _Stück gesamt_.

## Beitragsabrechnung

Die **Beitragsabrechnung** ist ein Beleg, kein Bericht. Sie fasst für einen Verein und ein Abrechnungsjahr zusammen, welche Artikel berechnet und gutgeschrieben wurden und welche Zahlungen eingegangen sind. Der Regionalverband legt sie an, bucht, druckt und bricht sie ab und schickt sie dem Verein als Jahresübersicht. Der Verein sieht, druckt und exportiert seine Abrechnungen.

1. Wählen Sie in der Karte _Transaktionen_ bei _Beitragsabrechnung_ den Eintrag _Neu_.
2. Wählen Sie das _Bestellwesenkonto Regionalverband_ und das _Bestellwesenkonto Verein_.
3. Prüfen Sie das _Abrechnungsjahr_. LANDA schlägt das Vorjahr vor.
4. Wählen Sie bei Bedarf _Rechnungsadresse_, _Rechnungskontakt_ und _RV-Adresse_. Mit _Rechnungskontakt_ adressiert der Ausdruck die Person, sonst steht der Vereinsname im Adressfeld.
5. Speichern Sie. LANDA füllt die Tabellen.
6. Prüfen Sie die Tabellen und wählen Sie _Buchen_.
7. Wählen Sie _Drucken_ mit dem Druckformat „Beitragsabrechnung“.

Die Tabellen enthalten:

- Rechnungen: Je Artikel _Abgerechnet_, _Gutgeschrieben_, _Netto abgerechnet_, _Preis_ und _Betrag_. _Rechnungssumme_ umfasst alle gebuchten Rechnungen und Gutschriften des Jahres.
- Zahlungen: Alle gebuchten Zahlungen des Jahres mit _Referenzdatum_, Zahlungsart und _Betrag_. Eingänge sind positiv, Auszahlungen negativ. Die Summe steht in _Zahlungssumme_.

Der Unterschied zwischen _Rechnungssumme_ und _Zahlungssumme_ ist der offene Betrag.

- Jedes Speichern aktualisiert die Tabellen aus den aktuellen Rechnungen und Zahlungen. Nach dem Buchen bleibt der Stand fest.
- Die Nummer folgt dem Muster „BA-AVL-2025-0001“.
- Pro Verein, Jahr und Datum gibt es nur eine Beitragsabrechnung. Sonst meldet LANDA „Diese Beitragsabrechnung existiert bereits“. An verschiedenen Tagen sind mehrere möglich, zum Beispiel wenn Rechnungen oder Zahlungen später dazukommen.
- Ohne Verein meldet LANDA „Diese Beitragsabrechnung muss mit einem Verein verknüpft sein“.

## Artikelbezogene Berichte

Zwei Standardberichte in der Karte _Berichte_ sind für Regionalverbände mit Buchhaltungsrechten gedacht. Beide haben Filter, zum Beispiel nach Datum und Artikel.

- _Artikelbezogene Verkaufshistorie_ wertet **Bestellungen** je Artikel aus.
- _Artikelbezogene Übersicht der Verkäufe_ wertet **Rechnungen** je Artikel aus.

## Typische Probleme

| Problem | Lösung |
|---|---|
| Der Bericht ist leer. | Prüfen Sie _Verein_ und _Abrechnungsjahr_. Entwürfe zählen nicht. Buchen Sie die Belege. |
| Ein Beleg fehlt. | Er ist nicht gebucht, hat ein anderes _Abrechnungsjahr_ oder gehört zu einem anderen Verein. |
| Ein Verein fehlt in der Auswahl. | Sie sehen nur Vereine Ihres Regionalverbands. |
| Der Bericht zeigt eine Meldung zur Erstellung. | Der Bericht entsteht im Hintergrund. Warten Sie oder wählen Sie _Neuen Bericht erstellen_. |
