---
title: Organisationsebenen und Nummern
order: 1
roles:
  - LANDA Member
  - LANDA Local Group Management
  - LANDA Local Organization Management
  - LANDA Regional Organization Management
  - LANDA State Organization Employee
  - LANDA Local Water Body Management
  - LANDA Regional Water Body Management
  - LANDA Catch Log User
  - LANDA Magazine Manager
  - System Manager
---

LANDA kennt vier Organisationsebenen. Jede Organisation hat eine Nummer, an der Sie ihre Ebene und ihre übergeordnete Organisation erkennen. LANDA vergibt die Nummern automatisch.

| Ebene | Name | Beispiel für die Nummer | Aufbau |
| --- | --- | --- | --- |
| 0 | Landesverband | "LV" | Es gibt genau einen. |
| 1 | Regionalverband | "AVL" | Kurze Abkürzung, die der Verband bei der Anlage erhält. |
| 2 | Verein | "AVL-001" | Regionalverband, Bindestrich, dreistellige laufende Nummer |
| 3 | Ortsgruppe | "AVL-001-01" | Verein, Bindestrich, zweistellige laufende Nummer |

Ein Verein kann Ortsgruppen haben, muss es aber nicht. Jeder Regionalverband zählt für sich. Deshalb gibt es "AVL-001" und "AVE-001" nebeneinander.

```mermaid
flowchart TD
    LV["Landesverband<br/>LV"] --> RV["Regionalverband<br/>AVL"]
    RV --> V1["Verein<br/>AVL-001"]
    RV --> V2["Verein<br/>AVL-002"]
    V2 --> OG1["Ortsgruppe<br/>AVL-002-01"]
    V2 --> OG2["Ortsgruppe<br/>AVL-002-02"]
    V1 --> M1["Mitglied<br/>AVL-001-0001"]
    OG1 --> M2["Mitglied<br/>AVL-002-01-0001"]
```

## Mitglieder

Ein **Mitglied** gehört zu einem Verein ohne Ortsgruppen oder zu einer Ortsgruppe. Seine Nummer besteht aus der Nummer dieser Organisation und einer vierstelligen laufenden Nummer, zum Beispiel "AVL-001-0001" oder "AVL-002-01-0001".

Landesverband, Regionalverbände und Vereine mit Ortsgruppen haben keine eigenen Mitglieder. Ordnen Sie trotzdem ein Mitglied zu, zeigt LANDA diese Meldung:

> Kann kein Mitglied von Verein/Verband {} sein, da nur Vereine bzw. Ortsgruppen Mitglieder haben dürfen, keine Regional- und Landesverbände.

Mitarbeiter eines Regionalverbands sind Mitglieder eines eigenen Vereins, dessen Nummer üblicherweise auf "000" endet, zum Beispiel "AVL-000".

## Nummern und Struktur

LANDA vergibt eine Nummer nicht wieder. Ausnahme: Löschen Sie die zuletzt angelegte Organisation oder das zuletzt angelegte Mitglied sofort, wird die Nummer wieder frei.

Nach dem Anlegen einer Organisation ändern Sie die übergeordnete Organisation und das Häkchen _Ist Gruppe (kann Unterobjekte haben)_ nicht mehr. Auch das _Verein_ eines Mitglieds bleibt fest. Wie Sie bei einem Wechsel vorgehen, steht unter [Mitglieder](../organisation/mitglieder.md). Organisationen legen Sie unter [Organisationen anlegen und pflegen](../organisation/organisationen.md) an.
