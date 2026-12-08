---
title: Arbeitseinsätze
order: 8
roles:
  - LANDA Local Water Body Management
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - System Manager
---

Vereine organisieren Arbeitseinsätze, zum Beispiel am Gewässer oder auf dem Vereinsgelände. Jedes Mitglied hat ein Stundenkonto. Der Verein legt fest, wie viele Stunden ein Mitglied pro Jahr leisten soll. LANDA rechnet die geleisteten Stunden dagegen und zeigt den Saldo.

## Wer darf was?

Diese Rollen dürfen Arbeitseinsätze und Arbeitsbucheinträge ansehen, anlegen, ändern und löschen. Sie dürfen Arbeitseinsätze auch buchen und abbrechen:

- Gewässerverwaltung Verein
- Mitgliederverwaltung Verein
- Mitgliederverwaltung Regionalverband
- Mitarbeiter Landesverband

Vereinsnutzer arbeiten nur für den eigenen Verein. LANDA trägt ihn ein und lässt keinen anderen zu. Regionalverband und Landesverband wählen den Verein selbst. Die Mitgliederverwaltung Ortsgruppe hat keinen Zugriff.

## Ablauf

```mermaid
flowchart LR
  A[Verein trägt erwartete<br/>Stunden ein] --> B[1. Januar: LANDA bucht<br/>Sollstunden je Mitglied]
  C[Arbeitseinsatz mit<br/>Teilnehmern anlegen] --> D[Buchen]
  D --> E[LANDA schreibt Stunden<br/>auf die Stundenkonten]
  B --> F[Berichte: Saldo]
  E --> F
```

## Erwartete Stunden festlegen

1. Öffnen Sie Ihren Verein (siehe [Organisationen](organisationen.md)).
2. Tragen Sie im Abschnitt _Arbeitsstundenkonto_ die _Erwartete Arbeitsstunden pro Jahr_ ein.
3. Speichern Sie und bestätigen Sie die Rückfrage von LANDA.

Danach gilt automatisch:

- **Am 1. Januar** bucht LANDA für jedes Mitglied des Vereins einen negativen Arbeitsbucheintrag in Höhe der erwarteten Stunden. Das ist das Soll des Jahres. Der Wert bleibt jedes Jahr erhalten, bis Sie ihn ändern.
- **Bei einer Änderung im Jahr** erzeugt LANDA für jedes Mitglied einen Ausgleichseintrag mit dem heutigen Datum. Erhöhen Sie die Stunden von 10 auf 12, erhält jedes Mitglied zusätzlich minus 2 Stunden. Senken Sie sie, schreibt LANDA Stunden gut.

> [!NOTE]
> Mitglieder, die im Laufe des Jahres eintreten, bekommen kein automatisches Soll für dieses Jahr. Tragen Sie bei Bedarf einen Arbeitsbucheintrag von Hand ein.

## Arbeitseinsatz planen und erfassen

1. Klicken Sie in der Vereinsverwaltung auf _Neuer Arbeitseinsatz_. Oder öffnen Sie ein Mitglied und wählen Sie _Erstellen_ und dann _Arbeitseinsatz_. LANDA trägt dann Verein und Mitglied ein.
2. Prüfen Sie den _Verein_ und tragen Sie _Datum_, _Bezeichnung der Tätigkeit_ (zum Beispiel "Uferpflege am Vereinsteich") und _Geplante Dauer (Stunden)_ ein.
3. Wählen Sie optional ein _Gewässer_ und tragen Sie _Standort_ und _Beschreibung_ ein.
4. Fügen Sie im Abschnitt _Teilnehmer_ mit _Zeile hinzufügen_ alle Teilnehmer hinzu. Zur Auswahl stehen nur Mitglieder des gewählten Vereins.
5. Ändern Sie die _Dauer (Stunden)_ eines Teilnehmers, wenn er kürzer oder länger gearbeitet hat. Beim Auswählen setzt LANDA die geplante Dauer ein.
6. Speichern Sie.
7. Buchen Sie den Arbeitseinsatz nach dem Einsatz, wenn die Stunden stimmen.

Ein Arbeitseinsatz braucht mindestens einen Teilnehmer. Sonst meldet LANDA: "Mindestens ein Mitglied ist erforderlich, um einen Arbeitseinsatz zu buchen."

## Was beim Buchen passiert

LANDA erzeugt für jeden Teilnehmer einen schreibgeschützten Arbeitsbucheintrag mit seinen Stunden und dem Datum des Einsatzes. Um einen gebuchten Arbeitseinsatz zu korrigieren, brechen Sie ihn ab. LANDA löscht dann die zugehörigen Arbeitsbucheinträge. Danach verbessern Sie ihn und buchen die Kopie neu (siehe [Dokumentenstatus](../grundlagen/dokumentenstatus.md)).

## Stundenkonto eines Mitglieds

Das Stundenkonto besteht aus Arbeitsbucheinträgen. Jeder Eintrag hat ein Datum und eine _Stundenänderung_. Plus-Stunden sind geleistete Arbeit. Minus-Stunden sind Soll-Stunden.

| Art des Eintrags | Entsteht durch | Änderbar |
| --- | --- | --- |
| Arbeitseinsatz | Buchen eines Arbeitseinsatzes | nein |
| Systemgeneriert | Soll am 1. Januar oder Anpassung der erwarteten Stunden | nein |
| Manuell | Sie, zum Beispiel für Korrekturen oder Übertrag | ja |

Einen manuellen Eintrag legen Sie in der Liste _Arbeitsbucheintrag_ an. Wählen Sie zuerst den Verein, dann das Mitglied.

## Berichte

Beide Berichte stehen in der Vereinsverwaltung unter _Berichte_.

### Arbeitsstunden

Der Bericht zeigt, wer wann was gearbeitet hat. Filter: _Jahr_ (Standard: laufendes Jahr), _Verein_, _Mitglied_, _Gewässer_ und _Nach Mitglied gruppieren_.

- Ohne Gruppierung zeigt er jeden Eintrag. Bei Einträgen ohne Arbeitseinsatz steht in der Beschreibung "Manuelle Anpassung" oder "Anpassung der erwarteten Arbeitszeit".
- Mit Gruppierung zeigt er je Mitglied den _Stundensaldo_ des Jahres, auch mit dem Soll als Minusstunden.

### Arbeitszeit je Verein und Jahr

Der Bericht zeigt das Stundenkonto jedes Mitglieds am Jahresende. Filter: _Jahr_, _Verein_, _Mitglied_. Mitglieder ohne Eintrag erscheinen nicht.

| Spalte | Bedeutung |
| --- | --- |
| _Saldo am Ende des Vorjahres_ | Summe aller Einträge bis zum 31. Dezember des Vorjahres. LANDA überträgt den Saldo so ins neue Jahr. |
| _Erwartet dieses Jahr_ | Soll des Jahres aus den systemgenerierten Einträgen. |
| _Geleistet dieses Jahr_ | Summe der Arbeitseinsätze und manuellen Einträge des Jahres. |
| _Saldo am Ende des Jahres_ | Saldo Vorjahr minus erwartet plus geleistet. Ein negativer Wert heißt: Das Mitglied schuldet noch Stunden. |

## Typische Probleme

| Problem | Lösung |
| --- | --- |
| Ein Mitglied fehlt in der Teilnehmerauswahl. | Es gehört zu einem anderen Verein als der Arbeitseinsatz. |
| Ein Arbeitsbucheintrag ist gesperrt. | Er stammt aus einem Arbeitseinsatz oder vom System. Brechen Sie den Arbeitseinsatz ab oder gleichen Sie mit einem manuellen Eintrag aus. |
| Der Saldo im Bericht stimmt nicht. | Prüfen Sie, ob der Arbeitseinsatz gebucht ist und ob ein Soll für das Jahr existiert. |
