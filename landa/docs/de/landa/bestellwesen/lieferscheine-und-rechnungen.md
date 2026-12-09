---
title: Lieferscheine und Rechnungen
order: 3
roles:
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - Sales User
  - Accounts User
  - System Manager
---

Mit dem **Lieferschein** bestätigt der Regionalverband, was er dem Verein geliefert hat. Die **Rechnung** berechnet die Lieferung und ist die Grundlage der Buchhaltung. Beide Belege erstellt der Regionalverband. Vereine sehen und drucken sie nur.

## Lieferschein erstellen

Der Lieferschein entsteht aus einer gebuchten Bestellung. So sind Bestellung, Lieferung und Berichte verbunden.

1. Öffnen Sie die gebuchte [Bestellung](auftraege.md).
2. Wählen Sie _Erstellen_ und dann _Lieferschein_.
3. LANDA übernimmt Verein, Abrechnungsjahr, Artikel und Preise. Passen Sie die Mengen an die tatsächliche Lieferung an.
4. Prüfen Sie _Lieferadresse_ und Versandkontakt. Beide sind Pflicht.
5. Tragen Sie bei Marken oder Erlaubnisscheinen in der Spalte _Seriennummer_ die gelieferten Nummernbereiche ein. Das Feld ist reiner Text.
6. Speichern Sie und wählen Sie _Buchen_. Erst jetzt gilt die Lieferung als erfolgt.

Die Nummer hat die Form "LIEF-AVL-2026-0001". LANDA entfernt beim Speichern Zeilen mit Menge 0.

Sie können einen Lieferschein auch ohne Bestellung anlegen, über _Neu_ in der Liste _Lieferungen_ oder im Menü _Erstellen_ eines Vereins. Dann wählen Sie Abrechnungsjahr und Artikel selbst. Wir empfehlen den Weg über die Bestellung.

Das Kontrollkästchen _Ausgangsrechnung erstellen_ ist gesperrt und ohne Wirkung.

## Rechnung erstellen

1. Öffnen Sie den gebuchten Lieferschein.
2. Wählen Sie _Erstellen_ und dann _Rechnung_.
3. LANDA übernimmt Verein, Abrechnungsjahr, Zeilen, Seriennummern und Adressen.
4. Prüfen Sie _Rechnungsadresse_ und Rechnungskontakt. Beide sind Pflicht. Bei Rechnungen der Landesverbands-Organisation entfällt der Rechnungskontakt.
5. Speichern Sie und wählen Sie _Buchen_.

Die Nummer hat die Form "RECH-AVL-2026-0001". Eine Rechnung kann mehrere Lieferscheine zusammenfassen (Sammelrechnung). Gleiche Artikel stehen dann in getrennten Zeilen. Der Ausdruck nennt alle zugrunde liegenden Lieferscheine.

> [!WARNING]
> Ändern Sie in einer neuen Rechnung Verein oder Abrechnungsjahr von Hand, ersetzt LANDA die Zeilen. Setzen Sie beides zuerst, dann tragen Sie die Zeilen ein.

Nur der Regionalverband darf eine gebuchte Rechnung stornieren oder löschen. Zahlungen buchen Sie auf der Seite [Zahlungen](zahlungen.md).

## Drucken und versenden

| Beleg | Druckformat | Hinweis |
| --- | --- | --- |
| Lieferschein | "DIN Lieferschein" | Die Spalte _Seriennr._ erscheint nur, wenn eine Zeile einen Wert hat. |
| Rechnung | "DIN Rechnung" | Überschrift "Rechnung", bei Gutschriften "Retoure". |
| Rechnung | "DIN Beitragsrechnung" | Für Beiträge. Überschrift "Beitragsrechnung", ohne Einleitungssatz. |
| Rechnung | "LVSA DIN-Rechnung" | Variante des Landesverbands. |

Alle Formate nutzen den Briefkopf der Organisation. Am Ende steht der Informationstext aus dem Bestellwesenkonto Regionalverband: _Informationstext Lieferschein_, _Informationstext Rechnung_ oder _Informationstext Retoure_. Zum Versenden wählen Sie _E-Mail_ und hängen den Ausdruck als PDF an.

## Typische Probleme

- **"Bitte setzen Sie vor dem Buchen des Lieferscheins eine Lieferadresse"** oder **"…einen Lieferkontakt".** Tragen Sie Adresse und Versandkontakt ein, oder pflegen Sie die Standardwerte im Bestellwesenkonto Verein.
- **"Bitte tragen Sie vor dem Buchen der Rechnung eine Rechnungsadresse ein"** oder **"…einen Rechnungskontakt".** Dasselbe gilt für die Rechnung.
- **Die Steuer ist 0 %.** Der Artikel hat keine Artikelsteuervorlage (siehe [Artikel und Preise](artikel-und-preise.md)).
