---
title: Abrechnungsjahr
order: 5
roles:
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - Sales User
  - Accounts User
  - System Manager
---

Das Abrechnungsjahr sagt, zu welchem Jahr ein Beleg gehört. Eine Bestellung für Marken 2027 hat das Abrechnungsjahr 2027, auch wenn Sie sie im Dezember 2026 schreiben. Berichte fassen alle Belege eines Jahres zusammen. Deshalb ist das Feld _Abrechnungsjahr_ in **Bestellung**, **Lieferschein** (auch Retoure), **Rechnung** (auch Gutschrift) und **Zahlung** ein Pflichtfeld. In Listen können Sie danach filtern.

## Vorbelegung

| Beleg | Vorbelegung |
| --- | --- |
| Bestellung | Bis Oktober das laufende Jahr, ab November das Folgejahr. Im Herbst bestellen Vereine für das nächste Jahr. |
| Lieferschein, Rechnung | Aus dem Beleg, aus dem Sie ihn erstellen. Ohne Vorbeleg tragen Sie das Jahr selbst ein. |
| Zahlung | Aus der Rechnung. Fehlt es, setzt LANDA beim Speichern das laufende Jahr. |

Ändern Sie ein abweichendes Jahr sofort nach dem Öffnen des Belegs.

## Was das Jahr bewirkt

- **Artikelauswahl.** Bestellung, Lieferschein und Rechnung zeigen nur Artikel, die im Abrechnungsjahr gültig sind (siehe [Artikel und Preise](artikel-und-preise.md)).
- **Artikelliste der Bestellung.** Abrechnungsjahr, Verein und Regionalverband bestimmen, welche Artikel LANDA einträgt. Ändern Sie das Jahr, ersetzt LANDA die Liste. Eingetragene Mengen gehen verloren.
- **Lieferdatum.** Das Lieferdatum der Bestellung ist der 31. Dezember des Abrechnungsjahrs.
- **Belegnummer.** Das Jahr steht in der Nummer, zum Beispiel "BEST-AVL-2026-0001", "LIEF-AVL-2026-0001", "RECH-AVL-2026-0001" und "ZAHL-AVL-2026-0001". Retouren heißen "RET-…", Gutschriften "GUTS-…". Eine Mahnung trägt das Jahr ihres Datums.
- **Berichte.** Sie filtern nach dem Abrechnungsjahr (siehe [Berichte](berichte.md)).

Beim Speichern prüft LANDA jede Zeile. Ist ein Artikel im Jahr nicht gültig, erscheint "Zeile …: Artikel … ist nicht gültig für das Abrechnungsjahr …". Entfernen Sie die Zeile oder korrigieren Sie das Jahr.

## Der Weg durch die Belege

```mermaid
flowchart LR
    B["Bestellung 2027"] --> L["Lieferschein 2027"] --> R["Rechnung 2027"] --> Z["Zahlung 2027"]
```

Jeder Beleg übernimmt das Jahr des vorherigen Belegs. Eine Zahlung hat das Jahr ihrer Rechnung, nicht das Jahr des Geldeingangs. Beim Abrufen offener Rechnungen zeigt LANDA nur gebuchte Rechnungen mit demselben Abrechnungsjahr.

## Jahreswechsel

1. Legen Sie ab Herbst die Artikel für das neue Jahr an und tragen Sie die Preise ein.
2. Vereine bestellen ab November für das Folgejahr.
3. Bearbeiten Sie Rechnungen, Zahlungen und Nachlieferungen des alten Jahres weiter mit dem alten Jahr.
4. Prüfen Sie am Jahresende in der Kostenübersicht, ob alle Rechnungen bezahlt sind. Offene Beträge zeigt die Übersicht als Übertrag.

## Typische Probleme

- **Ein Artikel erscheint nicht.** Sein Gültigkeitsbereich passt nicht zum Abrechnungsjahr.
- **Die Zahlung findet die Rechnung nicht.** Das Abrechnungsjahr weicht ab, oder die Rechnung ist nicht gebucht.
