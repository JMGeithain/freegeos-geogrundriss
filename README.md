# GeoGrundriss für FreeGEOS

Grundrisse von Wohnungen und Häusern zeichnen, vermaßen und möblieren – unter
FreeGEOS (PC/GEOS 2.x und neuer). GeoGrundriss enthält die Werkzeuge, Menüs
und Leisten von GeoDraw und dazu das Menü und die Leiste **Grundriss**.

![Beispielwohnung](bilder/wohnung.png)

[Möbel wählen](bilder/moebel.png) · [Raum- und Möbelliste](bilder/liste.png) ·
[Schwebender Werkzeugkasten](bilder/werkzeugkasten.png) ·
[Symbole](icon/vorschau.png)

## Installation

`GRUNDR.GEO` (oder die Fehlerprüf-Version `GRUNDREC.GEO`) aus dem Ordner
`fertig` in den Ordner `WORLD` der FreeGEOS-Installation kopieren,
`BEISPIEL.000` (die *Beispielwohnung*) in den Ordner `DOCUMENT`.

## In fünf Schritten zum Grundriss

1. **Raum** wählen (zweites Symbol der Leiste) und die Außenwände aufziehen.
   Die Statuszeile zeigt dabei Innenmaß und Fläche.
2. Dünnere Wanddicke wählen, mit **Wand** die Innenwände ziehen. Enden
   rasten an vorhandenen Wänden ein.
3. **Tür** und **Fenster**: auf die Wand klicken.
4. **m²**: in jeden Raum klicken, Namen vorher unter *Raum* wählen.
5. **Möbel …**: Stück wählen, ins Blatt klicken. In Wandnähe stellt es sich
   an die Wand.

## Menü und Leiste Grundriss

| Befehl | Wirkung |
|---|---|
| Wand | Wand ziehen, 5 bis 49 cm dick |
| Raum | vier Wände auf einmal, mit Raumname und Fläche |
| Tür | Drehtür, Doppeltür, Schiebetür oder Durchgang, Breite wählbar |
| Fenster | Breite wählbar |
| Möbel | gewähltes Stück setzen |
| Maß | Maßkette zwischen zwei Punkten |
| Raumfläche | Fläche eines geschlossenen Raums (auch L-förmig) |
| Raum / Wand nach Maß | Maße in cm eintippen; Wände auch mit Winkel |
| Möbel und Bauteile | 62 Stücke in 6 Gruppen; Breite, Tiefe, Drehung wählbar |
| Raum- und Möbelliste | Flächen mit Summe und Stückzahlen; auf Wunsch ins Blatt |
| Maßstab | 1:20 bis 1:250, je Dokument gespeichert; rechnet auf Wunsch um |
| Gitter, Einrasten auf | Gitterweite und Fangraster |

Ein zweiter Klick auf das Werkzeug oder Esc führt zum Zeiger zurück.

**Leiste umbauen:** Wand, Raum, Raumfläche, Tür, Fenster, Möbel und Maß sind
sieben eigene Werkzeuggruppen. Unter *Optionen → Werkzeugleisten einrichten*
lässt sich jede einzeln in eine andere Leiste oder in den schwebenden
Werkzeugkasten setzen; auch einzelne Teile (z. B. die Wanddicke) lassen sich
ausblenden. Zieht man den Kasten schmaler, brechen die Gruppen um.
*Optionen → Einstellungen sichern* merkt sich die Anordnung.

**Gut zu wissen**

- Das Lineal zeigt Papiermaß. Nur bei 1:100 ist 1 cm am Lineal gerade 1 m.
- Rückgängig (Strg+Z) nimmt wie in GeoDraw den letzten Schritt zurück, noch
  einmal gedrückt stellt es ihn wieder her. Ein Maßstabwechsel lässt sich nur
  durch Zurückstellen des Maßstabs umkehren.
- Mit schrägen Wänden ist die Raumfläche eine Näherung.
- Fläche, Maße und Liste ändern sich nicht von selbst mit, wenn Wände
  verschoben werden: noch einmal klicken bzw. einsetzen.
- Verschieben: Stück anklicken und am mittleren Griff ziehen.

## Was aus GeoDraw dabei ist

Zeiger, Drehen, Zoom, Text, Linie, Rechteck, abgerundetes Rechteck, Ellipse,
Bogen, Linienzug, Kurve, Bitmap-Werkzeuge; Farben, Raster, Verläufe,
Linienstärke und Pfeile; Spiegeln, Drehen, Neigen, Größe; Gruppieren,
Ausrichten, Reihenfolge; Duplizieren, Einfügen in Formen, Form erzeugen;
Schriften und Absätze; Lineale, Gitter, Hilfslinien; Grafik importieren und
exportieren; Blattgröße, Drucken. Möbel, Türen und Maße sind gewöhnliche
Gruppen – alle diese Befehle wirken auch auf sie.

**Anders als in GeoDraw:** keine Benutzerebenen (alles ist immer da), kein
Vorlagen-Assistent; Bilddateien kommen über *Datei → Grafik importieren*
herein statt über *Öffnen*. Neue Formen sind weiß statt schwarz gefüllt.

## Technik

- `grundr.goc` Klassen und Oberfläche, `gdraw.goh` GeoDraw-Teil, `gplan.goh`
  Menü/Leiste/Dialoge Grundriss, `gdoc.goh` Dokument und Druck, `gtool.goh`
  Mauswerkzeuge, `gobj.goh` Zeichenobjekte und Rückgängig, `garea.goh`
  Flächen, Liste, Maßstab, `gsym.goh` Möbel, `gcmd.goh` Befehle, `gctrl.goh`
  Werkzeuggruppen, `gmath.goh`
  Umrechnung.
- Einstieg in den Quelltext: Der Kopf von `grundr.goc` erklärt Aufbau und
  Ablauf am Beispiel „Wand ziehen“ und die wichtigsten GOC-Begriffe.
- Alle Teile sind Objekte der GrObj-Bibliothek. Woran das Programm Wände,
  Möbel und Beschriftungen wiedererkennt, steht in `grundr.goc` (Marke).
- `tools/make_icon.py` erzeugt die Symbole, `tools/pruefe_tasten.py` prüft
  die unterstrichenen Buchstaben der Menüs.
- Kennung GGRU, Dokumente GGRD, Hersteller-ID 16506.

## Bauen

Mit dem FreeGEOS-SDK (bluewaysw/pcgeos, CI-latest) und Open Watcom 2:

```
cp -r GeoGrundriss $LOCAL_ROOT/Appl/GeoGrundriss
cd $LOCAL_ROOT/Appl/GeoGrundriss
mkmf && pmake depend
pmake grundr.geo grundrec.geo
```

## Änderungen

- **1.2** – löscht den Abschnitt `[GeoGrundriss Leisten]` von 1.0 aus der
  `GEOS.INI`, den niemand mehr braucht.
- **1.1** – sieben eigene Werkzeuggruppen statt einer festen Leiste,
  schwebender Werkzeugkasten bricht um, ausführlichere Kommentare. Eine in
  1.0 gesicherte Leisten-Anordnung wird nicht übernommen.
- **1.0** – erste Fassung.

---

2026 © Johannes Möller, Syhra · Apache-2.0
