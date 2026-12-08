---
title: Pacht
order: 5
roles:
  - LANDA Regional Water Body Management
  - LANDA State Organization Employee
  - System Manager
---

Viele Gewässer pachtet der Verband von Eigentümern, etwa Personen, Firmen oder Gemeinden. In LANDA erfassen Sie dazu **Verpächter** und **Pachtverträge**. Der Bericht "Pachtzahlungen" listet alle Pachtzahlungen eines Jahres, zum Beispiel für den Zahlungslauf.

## Wer darf was?

| Rolle | Pachtvertrag | Verpächter | Pachtgegenstand |
|---|---|---|---|
| Mitarbeiter Landesverband | alle anlegen, ändern, löschen | alle anlegen, ändern, löschen | anlegen, ändern, löschen |
| Gewässerverwaltung Regionalverband | nur eigene | nur eigene | nur auswählen |
| Vereine und Mitglieder | kein Zugriff | kein Zugriff | kein Zugriff |

Vereine sehen Pachtverträge nicht, auch nicht für Gewässer, die sie betreuen.

```mermaid
flowchart LR
    A[Verpächter anlegen] --> B[Pachtvertrag anlegen]
    B --> C[Pachtzins-Zeiträume eintragen]
    C --> D[Bericht Pachtzahlungen]
```

## Verpächter anlegen

Ein **Verpächter** ist nur ein Name mit Bankverbindung.

1. Klicken Sie im Arbeitsbereich _Gewässerverwaltung_ unter _Stammdaten_ auf _Verpächter_ und dann auf _Neu_ (siehe [Grundlagen](../grundlagen/index.md)).
2. Tragen Sie den _Verpächter_ (Name der Person, Firma oder Gemeinde), die _IBAN_ und den _Regionalverband_ ein.
3. Speichern Sie.

## Pachtvertrag anlegen

1. Klicken Sie unter _Stammdaten_ auf _Pachtvertrag_ und dann auf _Neu_.
2. Wählen Sie den _Regionalverband_ und danach das _Gewässer_. Die Auswahl zeigt nur Gewässer dieses Regionalverbands.
3. Wählen Sie den _Pachtgegenstand_. Die Liste pflegt der Landesverband.
4. Tragen Sie _Startdatum_ und, falls bekannt, _Enddatum_ ein.
5. Tragen Sie im Abschnitt _Pachtzins_ die _Zahlungsreferenz_ (Verwendungszweck), die _Zahlungsart_ ("Überweisung" oder "Lastschrift") und den _Zahlungsstichtag_ ein. Der Stichtag ist das jährliche Zahlungsdatum. Der Bericht setzt das Jahr selbst.
6. Fügen Sie in der Tabelle _Pachtzins-Zeiträume_ je Zeitraum eine Zeile hinzu: _Von-Datum_, _Bis-Datum_ und _Pachtzins pro Jahr_ in Euro. Mehrere Zeiträume brauchen Sie, wenn sich der Pachtzins ändert.
7. Wählen Sie im Abschnitt _Verpächter_ den **Verpächter** und speichern Sie.

Scans und andere Dokumente hängen Sie über die Seitenleiste an den Pachtvertrag.

### Status

Der _Status_ ist "Geplant", "Aktiv" oder "Inaktiv". Sie ändern ihn nicht. LANDA setzt ihn beim Speichern und jede Nacht aus _Startdatum_ und _Enddatum_:

- Das Startdatum liegt in der Zukunft: "Geplant".
- Das Enddatum liegt in der Vergangenheit: "Inaktiv".
- Sonst: "Aktiv".

### Prüfungen

LANDA lehnt das Speichern ab, wenn

- der Regionalverband nicht zum Gewässer passt: "Der Pachtvertrag muss zum selben Regionalverband gehören wie das im Pachtvertrag eingetragene Gewässer."
- ein _Pachtzins-Zeitraum_ vor dem Startdatum beginnt oder nach dem Enddatum endet
- sich zwei _Pachtzins-Zeiträume_ überlappen: "Pachtzins-Zeitraum Zeile 2 überlappt mit Zeile 1."
- ein Enddatum vor dem zugehörigen Startdatum liegt

## Bericht "Pachtzahlungen"

Der Bericht steht im Arbeitsbereich unter _Berichte_ (siehe [Berichte](berichte.md)).

1. Öffnen Sie den Bericht und tragen Sie das _Jahr_ ein. Es ist Pflicht und mit dem laufenden Jahr vorbelegt.
2. Grenzen Sie bei Bedarf nach _Gewässer_, _Region_, _Pachtgegenstand_ oder _Verpächter_ ein.

Jede Zeile ist ein Pachtzins-Zeitraum mit Gewässer, Region, Pachtgegenstand, Zahlungsempfänger, IBAN, Pachtzins, Zahlungsreferenz, Zahlungsart, Zahlungsstichtag und Pachtvertrag. Sie sehen nur Verträge, die Sie auch in der Liste sehen. Die Zeilen sind nach Zahlungsstichtag sortiert. Für den Zahlungslauf exportieren Sie den Bericht nach Excel oder CSV (siehe [Grundlagen](../grundlagen/index.md)).

- Das Jahr des _Zahlungsstichtags_ ist das Berichtsjahr.
- Deckt ein Zeitraum nicht das ganze Jahr ab, berechnet LANDA den Pachtzins anteilig nach Tagen, gerundet auf volle Prozent. Beispiel: 1.000 Euro pro Jahr, Zeitraum 1. Juli bis 31. Dezember 2026. Das sind 184 von 365 Tagen, gerundet 50 %, also 500 Euro.
- Ein Vertrag mit mehreren Zeiträumen erscheint mehrfach.
- Verträge ohne Enddatum erscheinen, bis Sie ein Enddatum eintragen.
- Verträge und Zeiträume, die vor dem Berichtsjahr endeten, erscheinen nicht. Ein Vertrag ohne _Pachtzins-Zeiträume_ auch nicht.

## Typische Probleme

- **Ein Vertrag fehlt im Bericht.** Prüfen Sie, ob er mindestens einen Pachtzins-Zeitraum hat und ob sein Startdatum nach dem Berichtsjahr liegt.
- **Der Pachtzins ist zu niedrig.** Der Zeitraum deckt nur einen Teil des Jahres ab.
- **Zahlungsempfänger und IBAN sind leer.** Beim Pachtvertrag fehlt der Verpächter.
