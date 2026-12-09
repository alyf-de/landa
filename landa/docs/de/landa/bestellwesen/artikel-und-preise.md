---
title: Artikel und Preise
order: 1
roles:
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - Sales User
  - Accounts User
  - System Manager
---

Artikel sind alles, was ein Verein bei seinem Regionalverband bestellen kann, zum Beispiel ein Erlaubnisschein, eine Beitragsmarke oder ein Flyer. Jeder Regionalverband pflegt eigene Artikel und Preise. Die Preise erscheinen automatisch in Bestellung, Lieferschein und Rechnung.

Nur der Regionalverband legt Artikel, Preise und Preislisten an und ändert sie. Dafür braucht er die Berechtigung zur Artikelpflege. Jeder Nutzer sieht nur die Artikel, Preislisten und Preise seines eigenen Regionalverbands.

## Artikel anlegen

Die Artikel stehen im Arbeitsbereich "Bestellwesen" unter "Artikel".

1. Öffnen Sie die Artikelliste und wählen Sie _Hinzufügen_.
2. Geben Sie den _Artikelnamen_ ein, zum Beispiel "Erlaubnisschein".
3. Prüfen Sie das _Bestellwesenkonto Regionalverband_. Es muss Ihr Regionalverband sein.
4. Wählen Sie die _Artikelsteuervorlage_, zum Beispiel "Umsatzsteuer 19%". Sie erscheint nur beim Neuanlegen. Der Steuersatz in Bestellung, Lieferschein und Rechnung kommt aus dieser Vorlage.
5. Tragen Sie in der Schnelleingabe den Standardpreis ein. LANDA legt daraus den Artikelpreis an.
6. Speichern Sie.

LANDA vergibt die Artikelnummer selbst, zum Beispiel "A-AVL-0001". Die _Artikelgruppe_ ist mit "Alle Artikelarten" vorbelegt. Felder für Lager, Einkauf und Fertigung sind ausgeblendet.

> [!IMPORTANT]
> Arbeiten Sie nicht mit den "Voreinstellungen für diese Sitzung" eines anderen Regionalverbands. Sonst entsteht der Artikel für den falschen Regionalverband.

## Wichtige Felder

| Feld | Bedeutung |
| --- | --- |
| _Gültig ab Jahr_, _Gültig bis Jahr_ | Der Artikel ist nur in Belegen mit einem [Abrechnungsjahr](abrechnungsjahr.md) in diesem Bereich nutzbar. Leer bzw. 2100 heißt: unbegrenzt. |
| _Darf nicht bestellt werden_ | Der Artikel erscheint nicht in der Bestellung des Vereins. Der Regionalverband kann ihn trotzdem liefern, zum Beispiel einen Flyer. |
| _Kann nicht zurückgegeben werden_ | In einer [Retoure](retouren.md) ist der Artikel nicht wählbar. Das Häkchen steht auch in den Zeilen von Bestellung und Lieferschein. |

## Artikel mit Varianten

Für Erlaubnisscheine und Beitragsmarken legen Sie einen Artikel mit Varianten an. Die Varianten unterscheiden sich in Artikelattributen:

- _Gültigkeitsjahr_, zum Beispiel "2026"
- _Erlaubnisscheinart_, zum Beispiel "Allgemein" oder "Salmoniden"
- _Beitragsart_: "Vollzahler", "Fördermitglied", "Jugend" oder "Austauschmarke"
- _Bundesland_, zum Beispiel für Austauschmarken

Jede Variante ist ein eigener Artikel mit eigenem Preis. Hat sie das Attribut _Gültigkeitsjahr_, setzt LANDA _Gültig ab Jahr_ und _Gültig bis Jahr_ auf dieses Jahr. Sie können die Felder dann nicht ändern. Für ein neues Jahr legen Sie die Varianten und Preise neu an.

## Preise und Preislisten

Ein Preis gehört zu einem Artikel und einer Preisliste ("Artikelpreisliste"). Jeder Regionalverband hat mindestens eine Verkaufspreisliste.

1. Prüfen Sie in der _Artikelpreisliste_, dass sie Ihrem Regionalverband gehört und für den Verkauf aktiv ist.
2. Legen Sie einen _Artikelpreis_ an. Wählen Sie Artikel und Preisliste und tragen Sie den _Preis_ ein.
3. Speichern Sie.

Ein Artikelpreis gilt für alle Vereine des Regionalverbands. Felder wie Kunde oder Lieferzeit setzt LANDA beim Speichern zurück. Die Maßeinheit ist immer "Anzahl". Jeder Verein erhält die Verkaufspreisliste seines Regionalverbands als Standard. Er kann den Preis in der Bestellung nicht ändern.

## Typische Probleme

- **Ein Artikel fehlt in der Bestellung.** Prüfen Sie _Gültig ab Jahr_ und _Gültig bis Jahr_ gegen das Abrechnungsjahr, außerdem _Darf nicht bestellt werden_ und das _Bestellwesenkonto Regionalverband_ des Artikels.
- **Der Preis ist 0 €.** Die Preisliste des Regionalverbands hat keinen _Artikelpreis_ für den Artikel.
- **Meldung "Preisliste … ist nicht gültig für das Bestellwesenkonto RV …".** Die Preisliste gehört zu einem anderen Regionalverband.
- **Die Steuer ist 0 %.** Der Artikel hat keine _Artikelsteuervorlage_.
