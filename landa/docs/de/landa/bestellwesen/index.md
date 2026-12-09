---
title: Bestellwesen
order: 4
roles:
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - Sales User
  - Accounts User
  - System Manager
---

Im Bestellwesen bestellen Vereine bei ihrem Regionalverband Erlaubnisscheine, Beitragsmarken und weitere Artikel. Der Regionalverband liefert, stellt die Rechnung und bucht den Zahlungseingang. So bleibt nachvollziehbar, was ein Verein erhalten und bezahlt hat. Wie Listen, Formulare und Buchen funktionieren, steht in den [Grundlagen](../grundlagen/index.md).

```mermaid
flowchart LR
    B["Bestellung<br/>(Verein)"] --> L["Lieferschein<br/>(Regionalverband)"]
    L --> R["Rechnung<br/>(Regionalverband)"]
    R --> Z["Zahlung<br/>(Regionalverband)"]
    L -.-> RE["Retoure"]
    R -.-> G["Gutschrift"]
```

Der Verein bucht die **Bestellung**. Alle weiteren Belege legt der Regionalverband an. LANDA erstellt die **Rechnung** nicht automatisch aus dem **Lieferschein**. Vereine sehen und drucken Lieferscheine, Rechnungen und Zahlungen nur.

Die Rollen heißen "LANDA Mitgliederverwaltung Verein" und "LANDA Mitgliederverwaltung Regionalverband" (siehe [Zugriff](../zugriff/index.md)). Jeder Verein hat ein _Bestellwesenkonto Verein_, jeder Regionalverband ein _Bestellwesenkonto Regionalverband_. LANDA legt sie mit der Organisation an (siehe [Organisationen](../organisation/organisationen.md)).

## Die Seiten dieses Bereichs

- [Artikel und Preise](artikel-und-preise.md): Was Vereine bestellen können und was es kostet.
- [Bestellungen](auftraege.md): So bestellt ein Verein.
- [Lieferscheine und Rechnungen](lieferscheine-und-rechnungen.md): So liefert und berechnet der Regionalverband.
- [Retouren](retouren.md): Rückgaben und Gutschriften.
- [Abrechnungsjahr](abrechnungsjahr.md): Das Jahr, dem jeder Beleg zugeordnet ist.
- [Zahlungen](zahlungen.md): Zahlungseingänge buchen.
- [Mahnungen](mahnungen.md): Überfällige Rechnungen anmahnen.
- [Erlaubnisscheine](erlaubnisscheine.md): Ausgegebene Erlaubnisscheine der Mitglieder.
- [Berichte](berichte.md): Kostenübersicht, Ausgabestatistik und Beitragsabrechnung.
