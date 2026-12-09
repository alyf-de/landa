---
title: Besatz erfassen
order: 10
roles:
  - LANDA Regional Water Body Management
  - LANDA State Organization Employee
  - System Manager
---

Verbände setzen oft mehrere Fischarten gleichzeitig in dasselbe Gewässer ein. Mit dem Formular _Besatzmaßnahmen Import_ erfassen Sie alle in einem Schritt. LANDA legt für jede Zeile eine **Besatzmaßnahme** an. Sie laden keine Datei hoch, sondern tragen die Daten in eine Tabelle ein.

Das Formular dürfen die Gewässerverwaltung des Regionalverbands und Mitarbeiter des Landesverbands nutzen (siehe [Zugriff](../zugriff/index.md)). Sie erfassen nur Besatz für Gewässer Ihres Regionalverbands.

## Besatz erfassen

1. Öffnen Sie den Arbeitsbereich _Gewässerverwaltung_ und klicken Sie unter _Stammdaten_ auf _Besatzmaßnahmen Import_ (siehe [Grundlagen](../grundlagen/index.md)).
2. Prüfen Sie die Kopfdaten. LANDA trägt Ihren Regionalverband, das heutige _Datum_ und das laufende _Jahr_ ein.
3. Wählen Sie das _Gewässer_.
4. Klicken Sie unter _Fischbesatz_ auf _Zeile hinzufügen_. Tragen Sie je Fischart eine Zeile ein: _Fischart_, _Fischklasse_ und _Gewicht in Kg_ sind Pflicht. _Menge_ (Stückzahl) und _Lieferant_ (externer Kontakt) sind freiwillig.
5. Speichern Sie mit **Strg + S**.

## Was automatisch passiert

- LANDA legt für jede Zeile eine **Besatzmaßnahme** mit _Status_ "In Bearbeitung" an. _Datum_ und _Jahr_ stammen aus den Kopfdaten. Eine grüne Meldung nennt die Zahl, zum Beispiel "3 Besatzmaßnahme(n) erstellt".
- LANDA leert die Tabelle _Fischbesatz_ und lässt die Kopfdaten stehen. Für ein weiteres Gewässer ändern Sie nur das _Gewässer_.
- Die neuen Maßnahmen sind normale **Besatzmaßnahmen**. Besatzorte und Besatzplanung wählt das Formular nicht. Das holen Sie danach in der Maßnahme nach (siehe [Besatz](besatz.md)).

> [!WARNING]
> Die Tabelle ist nach dem Speichern leer. Speichern Sie nicht noch einmal mit denselben Daten, sonst entstehen die Maßnahmen doppelt.

## Verlauf prüfen

Der Abschnitt _Verlauf_ listet alle Besatzmaßnahmen der letzten 24 Stunden, die Sie angelegt haben, auch aus anderen Formularen. Mit einem Klick auf die Nummer öffnen Sie die Maßnahme.

## Fehler beheben

Findet LANDA in einer Zeile einen Fehler, bricht es das ganze Speichern ab. Es entsteht keine Maßnahme, und die Zeilen bleiben stehen. Beheben Sie den Fehler und speichern Sie erneut.

| Problem | Lösung |
|---|---|
| "Bitte wählen Sie ein Gewässer, das zu Ihrem eigenen Regionalverband gehört!" | Wählen Sie ein Gewässer Ihres Regionalverbands. |
| "Bitte wählen Sie Ihren eigenen Regionalverband aus!" | Laden Sie das Formular neu. Das Feld _Regionalverband_ muss Ihren Verband zeigen. |
| "Jahr muss zwischen 2000 und 2100 liegen." | Korrigieren Sie das _Jahr_. |
| Eine Maßnahme ist falsch angelegt. | Öffnen Sie sie über den Verlauf. Korrigieren oder löschen Sie sie. |
