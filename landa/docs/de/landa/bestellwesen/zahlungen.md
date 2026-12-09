---
title: Zahlungen
order: 6
roles:
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - LANDA Local Organization Management
  - Sales User
  - Accounts User
  - System Manager
---

Eine **Zahlung** hält fest, dass ein Verein einem Regionalverband Geld überwiesen oder bar gegeben hat. Sie kann auch eine Auszahlung des Regionalverbands an den Verein erfassen, zum Beispiel eine Erstattung. Gebuchte Zahlungen verringern den offenen Betrag der Rechnungen und fließen in die [Berichte](berichte.md) ein.

## Wer darf was?

| Wer | Darf |
|---|---|
| Regionalverband und Landesverband (Mitarbeiter mit Buchhaltungsrechten, Rolle „Rechnungswesen Benutzer“) | Zahlungen der eigenen Vereine anlegen, ändern, buchen, abbrechen und verbessern |
| Verein | die eigenen Zahlungen lesen, drucken und in Berichten auswerten |
| Ortsgruppe | kein Zugriff |

Vereine legen keine Zahlungen an. Welche Rechte ein Mitarbeiter hat, legt die Mitgliedsfunktion fest (siehe [Zugriff](../zugriff/index.md)). Bank- und Barkonto des Regionalverbands entstehen mit dem Regionalverband. Sie wählen keine Konten aus.

## Zahlung aus einer Rechnung erstellen

Dieser Weg ist der einfachste. LANDA übernimmt Verein, Abrechnungsjahr und Rechnung. Die [Rechnung](lieferscheine-und-rechnungen.md) muss gebucht sein.

1. Öffnen Sie in der Liste _Rechnungen & Gutschriften_ die gebuchte Rechnung, die der Verein bezahlt hat.
2. Wählen Sie _Erstellen_ und dann _Zahlung_.
3. Prüfen Sie _Buchungsdatum_ und _Zahlungsart_ („Banküberweisung“ oder „Bar“).
4. Ändern Sie den vorgeschlagenen offenen Betrag, wenn der Verein weniger oder mehr gezahlt hat.
5. Speichern Sie und wählen Sie _Buchen_.

## Zahlung ohne Rechnung erstellen

Nutzen Sie diesen Weg, wenn ein Verein mehrere Rechnungen mit einer Überweisung bezahlt oder im Voraus überweist.

1. Wählen Sie in der Liste _Zahlungen_ den Eintrag _Neu_.
2. Wählen Sie bei _Zahlungsart_ „Empfangen“ für einen Zahlungseingang oder „Zahlen“ für eine Auszahlung an den Verein.
3. Tragen Sie das _Abrechnungsjahr_ ein.
4. Wählen Sie das _Bestellwesenkonto Regionalverband_. Es ist meist Ihr Regionalverband.
5. Wählen Sie die zweite _Zahlungsart_ „Banküberweisung“ oder „Bar“.
6. Wählen Sie bei _Bestellkonto Verein_ den Verein, zum Beispiel „AVL-001“. Das Feld zur Art des Zahlenden ist vorbelegt. Ändern Sie es nicht.
7. Tragen Sie den Betrag bei _Gezahlter Betrag_ ein. _Erhaltener Betrag_ übernimmt ihn.
8. Ordnen Sie den Betrag den Rechnungen zu.
9. Speichern Sie und wählen Sie _Buchen_.

_Referenznummer_ und _Referenzdatum_ sind ausgeblendet. LANDA füllt sie selbst.

## Abrechnungsjahr

Das [Abrechnungsjahr](abrechnungsjahr.md) bestimmt, in welchem Jahr die Zahlung in Berichten und in der Beitragsabrechnung zählt. Eine Überweisung im Januar 2027 für Rechnungen aus 2026 erhält das Jahr „2026“. Ist eine Rechnung zugewiesen und das Feld leer, übernimmt LANDA das Jahr aus der ersten Rechnung. Ordnen Sie einer Zahlung nur Rechnungen desselben Jahres zu.

## Zahlung einer Rechnung zuordnen

In der Tabelle _Bezahlung Referenzen_ steht, welche Rechnungen die Zahlung bezahlt.

1. Tragen Sie zuerst den Betrag ein.
2. Wählen Sie _Ausstehende Rechnungen aufrufen_. LANDA listet die gebuchten Rechnungen des Vereins mit offenem Betrag und gleichem Abrechnungsjahr.
3. LANDA verteilt den Betrag auf die Rechnungen, beginnend mit dem frühesten Fälligkeitsdatum. Passen Sie die Beträge an, wenn der Verein etwas anderes angegeben hat.

Ein Teil des Betrags darf unzugewiesen bleiben. Er steht dann als _Nicht zugewiesener Betrag_ in der Zahlung und zählt trotzdem als Zahlung des Vereins.

## Was automatisch passiert

- Beim Speichern setzt LANDA den Verein aus dem _Bestellkonto Verein_. Fehlt er, erscheint „Zahlung muss mit einem Verein verknüpft sein.“
- Die Nummer folgt dem Muster „ZAHL-AVL-2026-0001“.
- Nach dem Buchen sinkt der _Ausstehende Betrag_ der zugewiesenen Rechnungen.
- „Banküberweisung“ bucht auf das Bankkonto, „Bar“ auf das Barkonto.

## Ausdruck

Das Druckformat „Zahlungsbeleg“ bestätigt den Erhalt einer Barzahlung mit Betrag und zugehörigen Rechnungen. Bei Überweisungen bestätigt der Kontoauszug die Zahlung.

## Zahlung korrigieren

Wählen Sie bei einer gebuchten Zahlung _Abbrechen_ und dann _Verbessern_ (siehe [Dokumentenstatus](../grundlagen/dokumentenstatus.md)). Beim Abbrechen werden die Rechnungen wieder offen. Die abgebrochene Zahlung zählt in keinem Bericht.

## Zahlungsabgleich

Der _Zahlungsabgleich_ steht in der Karte _Transaktionen_ des Arbeitsbereichs _Bestellwesen_. Mit ihm ordnen Sie gebuchte Zahlungen nachträglich offenen Rechnungen zu, zum Beispiel wenn Sie eine Zahlung zuerst ohne Rechnung gebucht haben.

## Typische Probleme

| Problem | Lösung |
|---|---|
| Der Verein fehlt in der Auswahl. | Prüfen Sie, ob der Verein zu Ihrem Regionalverband gehört und ob Sie das _Bestellwesenkonto Regionalverband_ richtig gewählt haben. |
| _Ausstehende Rechnungen aufrufen_ zeigt keine Rechnung. | Das _Abrechnungsjahr_ muss zur Rechnung passen. Die Rechnung muss gebucht und offen sein. |
| Die Zahlung lässt sich nicht buchen. | Ihre Mitgliedsfunktion braucht Buchhaltungsrechte. |
| Der Betrag fehlt in der _Kostenübersicht_. | Nur gebuchte Zahlungen zählen. Prüfen Sie Status und _Abrechnungsjahr_. |
