---
title: Fangmeldungen
order: 8
roles:
  - LANDA Catch Log User
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Local Water Body Management
  - LANDA Regional Organization Management
  - LANDA Regional Water Body Management
  - LANDA State Organization Employee
  - System Manager
---

Ein **Fangbucheintrag** hält fest, wie viele Fische ein Verein in einem Jahr an einem Gewässer gefangen hat. Der Verein legt eine Meldung je Gewässer und Jahr an. Der Regionalverband prüft und genehmigt sie. Nur genehmigte Einträge fließen in die Berichte ein, zum Beispiel in die Fangmengenstatistik.

## Wer darf was?

Jeder Status hat genau eine Rolle, die den Eintrag ändern, löschen oder weitergeben darf.

| Status | Wer darf bearbeiten und weitergeben? |
|---|---|
| "In Bearbeitung" | Fangbuch-Erfasser (Rolle _LANDA Fangmengen Nutzer_), nur eigene Einträge. Er reicht den Eintrag ein. |
| "Eingereicht" | Mitarbeiter der Regionalverbandsverwaltung. Sie genehmigen den Eintrag oder weisen ihn zurück. |
| "Genehmigt" | Gewässerverwaltung des Regionalverbands. Sie setzt den Eintrag bei Bedarf auf "In Bearbeitung" zurück. |

Alle Rollen oben, auch der Landesverband, legen Einträge an und lesen sie. Vereinsverwaltung und Gewässerverwaltung sehen die Einträge ihrer Organisation. Ändern dürfen sie nur mit der Rolle für den aktuellen Status.

Fangbuch-Erfasser sind Mitglieder mit einer Mitgliedsfunktion wie "Fangmengenerfassung Verein" oder "Fangmengenerfassung Ortsgruppe" (siehe [Zugriff](../zugriff/index.md)).

## Fangbucheintrag anlegen

1. Klicken Sie im Arbeitsbereich _Gewässerverwaltung_ unter _Schnellzugriff_ auf _Neuen Fangbucheintrag anlegen_ (siehe [Grundlagen](../grundlagen/index.md)).
2. Prüfen Sie das _Jahr_. LANDA füllt es vor: von Januar bis Juni das Vorjahr, von Juli bis Dezember das laufende Jahr.
3. Wählen Sie _Gewässer_ und _Verein_. LANDA merkt sich Ihre letzte Vereinsauswahl.
4. Tragen Sie die _Angeltage_ ein, die der Verein an diesem Gewässer gemeldet hat. Das Feld ist Pflicht.
5. Fügen Sie unter _Gefangene Fische_ je Fischart eine Zeile hinzu: _Fischart_, _Anzahl Fische_ und _Gewicht in Kg_. Die Tabelle darf leer bleiben, wenn nichts gefangen wurde.
6. Tragen Sie bei Bedarf eine _Notiz_ ein und speichern Sie.

LANDA ergänzt _Region_, _Regionalverband_ und Vereinsnamen aus dem Gewässer. Die _Herkunft des Fangbucheintrags_ setzt LANDA selbst: "Regionalverband", wenn ein Mitarbeiter eines Regionalverbands oder des Landesverbands den Eintrag anlegt, sonst "Verein". Sie ändern dieses Feld nicht.

> [!IMPORTANT]
> Nach dem Speichern ändern Sie das _Gewässer_ nicht mehr. So überschreiben Sie keinen fertigen Eintrag mit den Zahlen eines anderen Gewässers. Für das nächste Gewässer klicken Sie oben auf _Neuen Fangbucheintrag anlegen_. Die Schaltfläche übernimmt _Verein_ und _Jahr_.

## Prüfungen beim Speichern

LANDA prüft jede Zeile der Tabelle _Gefangene Fische_.

- **Ausgeschlossene Fischart.** Steht die Art in der Liste _Ausgeschlossene Fischarten_ des Gewässers, lehnt LANDA das Speichern ab: "Ungültige Fischart": "Zeile 1: Fischart … kann nicht in … vorkommen". Löschen Sie die Zeile oder korrigieren Sie die Fischart.
- **Gewicht unplausibel.** LANDA teilt das Gewicht durch die Anzahl der Fische. Weicht der Durchschnitt um mehr als 40 % vom _Typischen Gewicht in Kg_ der Fischart ab, zeigt LANDA eine orange Warnung und einen orangen Punkt an der Zeile. Sie können trotzdem speichern. Prüfen Sie, ob Sie sich vertippt haben. Hat die Fischart kein typisches Gewicht, entfällt die Prüfung.

Beispiel: Typisches Gewicht 25 kg, Meldung 5 Karpfen mit 150 kg. Der Durchschnitt ist 30 kg und liegt im Rahmen.

## Eintrag einreichen und genehmigen

```mermaid
flowchart LR
    A[In Bearbeitung] -->|Fangbuch-Erfasser reicht ein| B[Eingereicht]
    B -->|Regionalverband genehmigt| C[Genehmigt]
    B -->|Regionalverband weist zurück| A
    C -->|Gewässerverwaltung setzt zurück| A
```

1. Wählen Sie im vollständigen Eintrag die Aktion _Eintrag einreichen_. Der Status wechselt auf "Eingereicht". Sie ändern den Eintrag dann nicht mehr.
2. Der Regionalverband genehmigt den Eintrag. Er steht dann auf "Genehmigt" und zählt in den [Berichten](berichte.md).
3. Findet der Regionalverband einen Fehler, weist er den Eintrag zurück. Er steht wieder auf "In Bearbeitung".

Der Status ersetzt das Buchen.

## Eintrag korrigieren oder löschen

- Auf "In Bearbeitung" ändern Sie den Eintrag direkt oder klicken auf _Löschen_.
- Auf "Eingereicht" oder "Genehmigt" sind die Felder gesperrt. Bitten Sie die zuständige Stelle (Regionalverband beziehungsweise Gewässerverwaltung), den Eintrag zurückzusetzen. Danach korrigieren Sie ihn und reichen ihn erneut ein.
- _Löschen_ erscheint nur, wenn Ihre Rolle im aktuellen Status den Eintrag bearbeiten darf.

## Typische Probleme

| Problem | Lösung |
|---|---|
| Der Eintrag ist schreibgeschützt. | Der Status erlaubt Ihrer Rolle keine Änderung. Lassen Sie den Eintrag zurücksetzen. |
| Meldung "Ungültige Fischart". | Die Fischart ist für das Gewässer ausgeschlossen. Entfernen Sie die Zeile. Ist die Sperre falsch, wenden Sie sich an die Gewässerverwaltung. |
| Das _Gewässer_ lässt sich nicht ändern. | Das ist Absicht. Legen Sie einen neuen Eintrag an und löschen Sie den alten. |
| Die Zahlen fehlen im Bericht. | Der Eintrag ist noch nicht "Genehmigt". |
