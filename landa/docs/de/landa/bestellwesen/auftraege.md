---
title: Bestellungen
order: 2
roles:
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - Sales User
  - Accounts User
  - System Manager
---

Mit einer Bestellung meldet ein Verein bei seinem Regionalverband an, was er für das Jahr braucht. Der Regionalverband erstellt daraus den Lieferschein. LANDA füllt die Liste der bestellbaren Artikel vor.

## Wer darf was?

| | Verein | Regionalverband |
| --- | --- | --- |
| Anlegen, bearbeiten, löschen (Entwurf), buchen, drucken | ja | ja |
| Preise, Adresse und Kontakte ändern | nein | ja |
| Gebuchte Bestellung stornieren oder verbessern | nein | ja |

## Eine Bestellung anlegen

1. Wählen Sie in der Liste _Bestellungen_ den Eintrag _Neu_. Ein Regionalverband kann auch in einem Verein das Menü _Erstellen_ öffnen und _Bestellung_ wählen. Dann ist der Verein schon eingetragen.
2. Prüfen Sie Verein und Regionalverband. Der Verein muss zum Regionalverband gehören.
3. Prüfen Sie das [Abrechnungsjahr](abrechnungsjahr.md).
4. LANDA füllt die Tabelle _Artikel_ mit allen Artikeln, die in diesem Jahr gültig und bestellbar sind. Jede Zeile hat Menge 0 und den Preis aus der Preisliste, sortiert nach Artikelnummer.
5. Tragen Sie bei den gewünschten Artikeln die _Menge_ ein.
6. Speichern Sie. LANDA entfernt dabei Zeilen mit Menge 0.
7. Wählen Sie _Buchen_.

Erst mit dem Buchen reichen Sie die Bestellung ein.

> [!WARNING]
> Ändern Sie das _Abrechnungsjahr_ nur am Anfang. LANDA ersetzt dabei die Artikeltabelle, und eingetragene Mengen gehen verloren. Ein Wechsel von Verein oder Regionalverband lässt die Artikel stehen.

## Preisliste, Adresse und Kontakte

- Die _Preisliste_ stammt aus dem Bestellwesenkonto Verein. Zur Wahl stehen nur Verkaufspreislisten des eigenen Regionalverbands.
- Der _Preis_ der Zeilen ist für Vereine schreibgeschützt.
- _Rechnungsadresse_, Rechnungskontakt, _Lieferadresse_ und Versandkontakt kommen aus den Standardeinstellungen des Bestellwesenkontos Verein. Für Vereine sind sie gesperrt, damit Lieferung und Rechnung beim richtigen Empfänger ankommen.
- Das Lieferdatum setzt LANDA selbst.

## Nach dem Buchen

Die Bestellnummer hat die Form "BEST-AVL-2026-0001". Listen zeigen sie ohne "BEST-". Unter _Verknüpfungen_ sehen Sie später Lieferschein und Rechnung. Der Regionalverband erstellt über _Erstellen_ den [Lieferschein](lieferscheine-und-rechnungen.md). Aus einer Bestellung lässt sich keine Zahlung erstellen.

Das Druckformat "Bestellung" nutzt den Briefkopf des Regionalverbands und den Text "Hiermit bestätigen wir Ihnen den folgenden Auftrag".

## Typische Probleme

- **"Bestellwesenkonto Verein … ist nicht gültig für das Bestellwesenkonto RV …".** Der Verein gehört nicht zum Regionalverband. Korrigieren Sie einen der beiden Einträge.
- **"Zeile …: Artikel … ist nicht gültig für das Abrechnungsjahr …".** Entfernen Sie die Zeile oder ändern Sie das Abrechnungsjahr.
- **Die Artikeltabelle ist leer.** Es fehlen Verein, Regionalverband oder Abrechnungsjahr, oder der Regionalverband hat für das Jahr keine bestellbaren Artikel (siehe [Artikel und Preise](artikel-und-preise.md)).
- **Die Preisliste ist leer.** Der Regionalverband hat dem Verein keine Verkaufspreisliste zugewiesen. Bitten Sie ihn darum.
