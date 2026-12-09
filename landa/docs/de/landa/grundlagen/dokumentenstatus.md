---
title: Dokumentenstatus
order: 6
---

Buchhalterische Belege wie **Bestellung**, **Lieferschein**, **Rechnung** und **Zahlung** müssen nachvollziehbar bleiben. Deshalb durchlaufen sie einen festen Ablauf, und nach dem Buchen lassen sie sich nicht mehr beliebig ändern.

| Status in LANDA | Bedeutung | Bearbeiten? |
| --- | --- | --- |
| _Entwurf_ | Gespeichert, aber noch nicht gültig. | Ja |
| _Gebucht_ | Gültig. Zählt in Berichten und Abrechnungen. | Nein |
| _Abgesagt_ | Storniert. Zählt nicht mehr. | Nein |

Der Status steht oben im Formular und in der Liste. Er heißt _Abgesagt_, den Vorgang nennt diese Dokumentation „stornieren", und die Schaltfläche heißt _Abbrechen_.

```mermaid
flowchart LR
  A[Entwurf] -->|Buchen| B[Gebucht]
  B -->|Abbrechen| C[Abgesagt]
  C -->|Verbessern| D[Neuer Entwurf]
  D -->|Buchen| B
```

## Dokument buchen

1. Speichern Sie das Dokument und prüfen Sie die Angaben.
2. Klicken Sie auf _Buchen_ und bestätigen Sie.

LANDA meldet „… wurde erfolgreich gebucht". _Buchen_ erscheint nur für gespeicherte Dokumente und nur, wenn Ihre Rolle buchen darf. Bei manchen Dokumenten fehlen Angaben, zum Beispiel die Rechnungsadresse. LANDA meldet dann „Bitte setzen Sie vor dem Buchen der Rechnung eine Rechnungsadresse". Tragen Sie die Angabe nach und buchen Sie erneut.

Einige Dokumente bucht LANDA selbst. Ein **Erlaubnisschein** ist nach dem Speichern sofort _Gebucht_. Dadurch lässt er sich nicht versehentlich löschen. Für ausgestellte Erlaubnisscheine gilt eine Aufbewahrungsfrist. Mehrere Dokumente buchen Sie über _Aktionen_ in der [Liste](listen.md).

## Gebuchte Dokumente sind gesperrt

Rechnungen, Zahlungen und Berichte beruhen auf dem Beleg. Eine stille Änderung ließe die Summen falsch werden. Deshalb sind alle Felder gesperrt, und Löschen ist nicht möglich. Ist ein gebuchtes Dokument falsch, stornieren Sie es und erstellen es neu.

## Dokument stornieren

1. Öffnen Sie das gebuchte Dokument.
2. Klicken Sie auf _Abbrechen_ und bestätigen Sie.

Das Dokument bleibt sichtbar, zählt aber nicht mehr. Ist es mit anderen gebuchten Dokumenten verknüpft, stornieren Sie zuerst die abhängigen Dokumente, zum Beispiel einen **Lieferschein** vor seiner **Bestellung**. Bietet LANDA „Alle Dokumente abbrechen" an, storniert _Alle stornieren_ alle verknüpften Dokumente, wenn Ihre Rolle das erlaubt.

> [!WARNING]
> Stornieren wirkt sofort auf Berichte und Abrechnungen. Stornieren Sie nur ungültige Belege.

## Dokument verbessern

Ein stornierter Beleg lässt sich nicht wieder öffnen. Mit _Verbessern_ entsteht daraus ein neuer Entwurf.

1. Öffnen Sie das stornierte Dokument und klicken Sie auf _Verbessern_.
2. Ändern Sie die Angaben im neuen Entwurf.
3. Speichern und buchen Sie ihn.

Das Feld _Berichtigung von_ zeigt das Original. Ein Dokument lässt sich nur einmal verbessern, sonst meldet LANDA „Bereits geändert als …".

## Dokumente ohne Buchen

**Mitglieder**, **Vereine**, **Adressen** und **Gewässer** speichern Sie nur und ändern sie jederzeit. Den Ablauf erkennen Sie an der Schaltfläche _Buchen_ und der Statusanzeige. Einzelne Datensätze haben einen eigenen Ablauf. Ein **Fangbucheintrag** hat die Status „In Bearbeitung", „Eingereicht" und „Genehmigt". Siehe [Gewässerverwaltung](../gewaesser/index.md).

## Typische Probleme

| Problem | Lösung |
| --- | --- |
| Es gibt kein _Buchen_. | Speichern Sie zuerst und prüfen Sie Ihre Rolle. Ist das Dokument schon _Gebucht_, sehen Sie _Abbrechen_. |
| Ein Feld lässt sich nicht ändern. | Das Dokument ist _Gebucht_. Stornieren und verbessern Sie es. |
| „Kann nicht gelöscht oder abgebrochen werden, weil … verknüpft ist" | Stornieren oder löschen Sie zuerst die verknüpften Dokumente. |
