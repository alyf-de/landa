---
title: Besatz
order: 9
roles:
  - LANDA Local Water Body Management
  - LANDA Regional Water Body Management
  - LANDA State Organization Employee
  - System Manager
---

Regionalverbände planen und melden hier, wie viele Fische sie in welche Gewässer einsetzen. Die **Besatzplanung** legt das Ziel für ein Jahr fest. Die **Besatzmaßnahme** hält fest, was eingesetzt wird oder wurde. Mit **Besatzorten** planen Sie Touren zu den Einsatzstellen.

## Wer darf was?

| Dokument | Landesverband | Gewässerverwaltung Regionalverband | Gewässerverwaltung Verein |
|---|---|---|---|
| **Besatzmaßnahme** | anlegen, ändern, löschen | anlegen, ändern, löschen | kein Zugriff |
| **Besatzplanung** | anlegen, ändern, löschen | anlegen, ändern, löschen | nur lesen |
| **Besatzort** | kein Zugriff | anlegen, ändern, löschen | anlegen, ändern, löschen |
| **Fischklasse** | anlegen, ändern | nur lesen | nur lesen |

Besatzmaßnahmen und Besatzplanungen gehören zu einem Regionalverband. Sie wählen nur Ihren eigenen Regionalverband und dessen Gewässer. Sonst zeigt LANDA "Bitte wählen Sie Ihren eigenen Regionalverband aus!" oder "Bitte wählen Sie ein Gewässer, das zu Ihrem eigenen Regionalverband gehört!". Das _Jahr_ muss zwischen 2000 und 2100 liegen.

Die Gewässerverwaltung im Verein sieht abgeschlossene Besatzmaßnahmen ihrer Gewässer im Bericht _Besatzmaßnahmen in betreuten Gewässern_ (siehe [Berichte](berichte.md)).

## Fischklassen

Eine **Fischklasse** beschreibt die Art des Besatzes, zum Beispiel "einjährig" oder "Brut". Sie hat eine _Bezeichnung_ und eine _Abkürzung_. Mitarbeiter des Landesverbands pflegen sie. Sie finden die **Fischklasse** über die Suche oben in LANDA. Die Fischarten stehen auf der Seite [Fischarten](fischarten.md).

## Besatzplanung anlegen

Eine Besatzplanung legt fest, wie viel von einer Fischart und Fischklasse in einem Jahr in ein Gewässer kommt.

1. Öffnen Sie im Arbeitsbereich _Gewässerverwaltung_ die _Besatzplanung_ und klicken Sie auf _Neu_.
2. Tragen Sie _Jahr_, _Regionalverband_, _Gewässer_, _Fischart_, _Fischklasse_ und das geplante _Gewicht in Kg_ ein. Die _Menge_ (Stückzahl) ist freiwillig.
3. Speichern Sie.

Für dieselbe Kombination aus Jahr, Gewässer, Fischart und Fischklasse gibt es nur eine Planung. Gibt es sie schon, zeigt LANDA einen Link auf den Eintrag. Hat das Gewässer eine Größe, rechnet LANDA Gewicht und Menge auf die Fläche oder Länge um, zum Beispiel "Kg / ha".

Das passiert automatisch:

- Der _Status_ ergibt sich aus den zugeordneten Besatzmaßnahmen. "Entwurf" heißt: noch keine Maßnahme. "In Bearbeitung" heißt: Maßnahmen sind vorhanden. "Abgeschlossen" heißt: Die abgeschlossenen Maßnahmen erreichen das geplante Gewicht. _% in Bearbeitung_ und _% Abgeschlossen_ zeigen den Fortschritt, in der Liste als Balken.
- Jedes Jahr am 1. Oktober kopiert LANDA alle Planungen des laufenden Jahres ins nächste Jahr. Gewässer, die nicht mehr aktiv sind, überspringt LANDA. Deaktivierte Lieferanten entfernt LANDA aus der Kopie.

## Besatzmaßnahme anlegen

- **Aus einer Besatzplanung:** Öffnen Sie die Planung und klicken Sie auf _Neue Besatzmaßnahme_. LANDA übernimmt Gewässer, Fischart, Fischklasse, Gewicht und Menge. Prüfen Sie das _Datum_ und speichern Sie.
- **Direkt:** Öffnen Sie die _Besatzmaßnahme_ im Arbeitsbereich und klicken Sie auf _Neu_.
- **Mehrere auf einmal:** Nutzen Sie das Formular _Besatzmaßnahmen Import_ (siehe [Besatz erfassen](besatz-import.md)).

LANDA vergibt die Nummer selbst, zum Beispiel "BM-AVL-2026-0001". Setzen Sie den _Status_ erst auf "Abgeschlossen", wenn der Besatz stattgefunden hat. Die Berichte zählen nur abgeschlossene Maßnahmen. Jede Änderung oder Löschung einer Maßnahme aktualisiert die zugehörige _Besatzplanung_.

### Folgejahr planen

1. Haken Sie in der Liste der Besatzmaßnahmen die gewünschten Zeilen an.
2. Wählen Sie im Menü _Aktionen_ den Eintrag _Besatzplanungen erstellen_.
3. Tragen Sie das _Jahr_ ein und klicken Sie auf _Erstellen_.

LANDA fasst Maßnahmen mit gleichem Gewässer, gleicher Fischart und gleicher Fischklasse zusammen und addiert Gewicht und Menge. Danach öffnet sich die Liste der Besatzplanungen. Gibt es für das Jahr schon eine passende Planung, legt LANDA nichts an und meldet "Bitte aktualisieren Sie stattdessen den bestehenden Eintrag".

## Besatzorte

Ein **Besatzort** ist eine Stelle an einem Gewässer, an der Fische eingesetzt werden.

1. Öffnen Sie im Arbeitsbereich den _Besatzort_ und klicken Sie auf _Neu_.
2. Tragen Sie die _Bezeichnung_ ein und wählen Sie das _Gewässer_.
3. Setzen Sie unter _Standort_ einen Marker an die Einsatzstelle. Wählen Sie dafür zuerst das Gewässer.
4. Beschreiben Sie bei Bedarf die Stelle, zum Beispiel die Zufahrt. Tragen Sie unter _Fischart_ ein, welche Arten und Klassen hier empfohlen sind.
5. Speichern Sie.

Sie setzen genau einen Marker. Er liegt höchstens 500 m vom Gewässer entfernt, und das Gewässer braucht eine Karte. Sonst verweigert LANDA das Speichern.

LANDA füllt _Breite_ und _Längengrad_ aus dem Marker. Sie ändern diese Felder nicht von Hand. Mit _Deaktiviert_ kennzeichnen Sie Orte, die Sie nicht mehr nutzen. Beim Gewässer öffnet _Karte der Besatzorte öffnen_ eine Karte aller Besatzorte mit Marker.

Im Feld _Besatzorte_ einer Besatzmaßnahme wählen Sie einen oder mehrere Orte des Gewässers. Orte mit passender Empfehlung stehen oben. Gehört ein Ort zu einem anderen Gewässer, lehnt LANDA das Speichern ab. Ist die Fischart nicht empfohlen, zeigt LANDA nur eine orange Warnung.

## Druckformat "Besatz"

Die Besatzmaßnahme hat ein Druckformat, das als Tourenplan dient (siehe [Grundlagen](../grundlagen/index.md)). Es zeigt Datum, Gewässer, Gewässergröße, Fischart, Fischklasse, Menge, Gewicht, Lieferant und weitere Informationen. Für jeden Besatzort zeigt es Bezeichnung, Beschreibung, Koordinaten und einen Kartenausschnitt von OpenStreetMap. Erreicht LANDA den Kartendienst nicht, bleibt nur der Ausschnitt leer.

## Typische Probleme

| Problem | Lösung |
|---|---|
| "Bitte aktualisieren Sie stattdessen den bestehenden Eintrag" | Die Planung gibt es schon. Öffnen Sie den Link und ändern Sie sie dort. |
| "Der Standort-Marker muss sich innerhalb von 500 m des Gewässers befinden." | Setzen Sie den Marker näher ans Gewässer. |
| Die Besatzmaßnahme fehlt im Bericht. | Setzen Sie den _Status_ auf "Abgeschlossen". |
