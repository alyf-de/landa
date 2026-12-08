---
title: Gewässer
order: 2
roles:
  - LANDA Member
  - LANDA Local Water Body Management
  - LANDA Regional Water Body Management
  - LANDA State Organization Employee
  - LANDA Catch Log User
  - System Manager
---

Ein **Gewässer** ist der zentrale Datensatz der Gewässerverwaltung. Fangbucheinträge, Besatz und Pachtverträge verweisen darauf. Ein Teil der Angaben sieht die Öffentlichkeit im Angelatlas.

## Wer darf was?

| Rolle | Gewässer |
|---|---|
| Mitarbeiter Landesverband | alle Gewässer anlegen, ändern, löschen; Karte und Symbole bearbeiten |
| Gewässerverwaltung Regionalverband | Gewässer des eigenen Regionalverbands anlegen und ändern; Karte und Symbole bearbeiten |
| Alle anderen Nutzer, auch Vereine | alle Gewässer ansehen; Karte nur ansehen |

Gehört ein Gewässer zu einem anderen Regionalverband, ist das Formular gesperrt. Beim Speichern meldet LANDA: "Sie können ein Gewässer nur bearbeiten, wenn es zu Ihrem Regionalverband gehört."

## Gewässer anlegen

1. Klicken Sie im Arbeitsbereich _Gewässerverwaltung_ unter _Stammdaten_ auf _Gewässer_ und dann auf _Neu_ (siehe [Grundlagen](../grundlagen/index.md)).
2. Tragen Sie im Kurzformular _Bezeichnung_, _Nummer_ und _Region_ ein. Prüfen Sie den _Status_.
3. Speichern Sie und vervollständigen Sie das Formular.

LANDA setzt die Kennung aus Region und Nummer zusammen, zum Beispiel "L01-0815". Den _Regionalverband_ übernimmt LANDA aus der **Region** (siehe [Regionen](fischereigebiete.md)).

## Stammdaten

| Feld | Bedeutung |
|---|---|
| _Status_ | "Allgemeines Angelgewässer", "Verbandsvertragsgewässer" (Vorgabe), "Salmonidenstrecke gelb", "Salmonidenstrecke grün" oder "Jugendgewässer". |
| _Gewässergröße_ und _Einheit der Gewässergröße_ | Größe in "ha" oder "km". Mit einer Größe ist die Einheit Pflicht. |
| _Ist aktiv_ | Gesetzt für Gewässer in Gebrauch. |
| _In Angelatlas anzeigen_ | Das Gewässer erscheint in der App (siehe [Angelatlas](angel-app.md)). |
| _Ist Eigentumsgewässer_ | Nur zur Information. |
| _Gastkarten verfügbar_ | Vorgabe: gesetzt. |
| _Bemerkungen (öffentlich)_ | Dauerhafter Hinweis für Angler. |
| _Aktuelle Informationen (öffentlich)_ | Kurzfristiger Hinweis, zum Beispiel eine Sperrung. |
| _Aktuelle Informationen zurücksetzen am_ | Der Tag, an dem LANDA die Information nachts löscht. Tragen Sie den ersten Tag ein, an dem sie nicht mehr gelten soll. Das Feld erscheint, sobald Sie eine Information eintragen. |

Löschen Sie ein Gewässer, das Sie nicht mehr brauchen, nicht. Entfernen Sie das Häkchen bei _Ist aktiv_. LANDA löscht ein Gewässer ohnehin nicht, solange zum Beispiel Fangbucheinträge darauf verweisen.

## Fischarten

- _Hauptfischarten_: Arten, die im Gewässer typisch sind.
- _Ausgeschlossene Fischarten_: Arten, die im Gewässer sicher nicht vorkommen. Ein Fangbucheintrag mit einer solchen Art wird abgelehnt (siehe [Fangmeldungen](fangmeldungen.md)).

Eine Art darf nicht in beiden Listen stehen. Sonst meldet LANDA "Ungültige Fischart": "Ausgeschlossene Fischart … kann nicht gleichzeitig eine Hauptfischart sein." Die Fischarten selbst stehen auf der Seite [Fischarten](fischarten.md).

## Sonderbestimmungen

In der Tabelle _Gewässer Sonderbestimmungen_ ordnen Sie dem Gewässer Sonderbestimmungen zu (siehe [Gewässerordnung und Sonderbestimmungen](regeln-und-sonderbestimmungen.md)).

## Betreuende Vereine und Ansprechpartner

Die Tabelle _Betreuende Vereine_ im Gewässer ist nur eine Anzeige mit Vereinsname und _Anmerkung_, zum Beispiel dem betreuten Abschnitt. Alle Nutzer sehen sie. Schreiben Sie deshalb keine vertraulichen Angaben in die Anmerkung.

Die Gewässerverwaltung des Regionalverbands (oder der Landesverband) legt die Zuordnung als eigenen Datensatz an:

1. Klicken Sie unter _Stammdaten_ auf _Gewässerbetreuung Verein_ und dann auf _Neu_.
2. Wählen Sie _Gewässer_ und _Verein_. Die Auswahl zeigt nur Vereine des Regionalverbands des Gewässers.
3. Tragen Sie bei Bedarf eine _Anmerkung_ ein.
4. Fügen Sie unter _Mitglieder_ die Ansprechpartner hinzu. Die Auswahl zeigt nur Mitglieder dieses Vereins.
5. Speichern Sie.

Ein Gewässer kann mehrere betreuende Vereine haben. Setzen Sie das Häkchen _Deaktiviert_, wenn ein Verein das Gewässer nicht mehr betreut. Er verschwindet dann aus der Anzeige am Gewässer und aus dem Angelatlas. Die Gewässerverwaltung eines Vereins sieht nur die Zuordnungen des eigenen Vereins und ändert sie nicht. Die Ansprechpartner wertet der Bericht "Mitglieder in der Gewässerbetreuung" aus (siehe [Berichte](berichte.md)).

## Anhänge

Hängen Sie Dateien über die Seitenleiste an das Gewässer (siehe [Grundlagen](../grundlagen/index.md)). Öffentliche Dateien erscheinen im Angelatlas, zum Beispiel ein Gewässerplan. Auch private Dateien sehen alle Nutzer, die das Gewässer öffnen dürfen. Hängen Sie deshalb keine vertraulichen Dokumente an. Pachtverträge gehören an den **Pachtvertrag** (siehe [Pacht](pacht.md)).

## Karte und Termine

Die Lage zeichnen Sie in der Karte des Gewässers ein (siehe [Karte](karte.md)). Termine tragen Sie in der Tabelle _Ereignisse_ ein (siehe [Termine und Veranstaltungen](veranstaltungen.md)).

## Typische Probleme

- **Das Gewässer ist gesperrt.** Es gehört zu einem anderen Regionalverband.
- **Das Gewässer fehlt im Angelatlas.** Setzen Sie _Ist aktiv_ und _In Angelatlas anzeigen_.
- **Änderungen erscheinen nicht in der App.** Fischarten, Gewässerordnung und Vereinsliste brauchen bis zu eine Stunde.
