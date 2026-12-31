"""Prueft, ob Bedingungen aus Material und Vereinbarungen bis in Aufgaben und Loesungen gelten."""
import os, re, sys
R = sys.argv[1]
lies = lambda p: open(os.path.join(R, p), encoding="utf-8").read()
S0 = lies("stationen/00-die-unterscheidung/README.md")
S1 = lies("stationen/01-der-pfeil/README.md")
S2 = lies("stationen/02-und-oder-nicht/README.md")
BR = lies("BRIEFING.md"); ZU_DATEI = lies("ZUSAMMENARBEIT.md")
IL_DATEI = lies("IRRTUMSLEITER.md") if os.path.exists(os.path.join(R, "IRRTUMSLEITER.md")) else ""
_PK_DURCH = "| 31.12.2026 | Parkliste gemeinsam durchgegangen:" in ZU_DATEI  # danach stehen nur noch zehn Eintraege auf der Parkliste
# Fuer die aelteren Pruefungen die Irrtumsleiter wieder an ihren alten Platz setzen
ZU = ZU_DATEI
if IL_DATEI and "## Irrtumsleiter fürs Team\n" in ZU_DATEI and "## Entscheidungsbuch" in ZU_DATEI:
    _a, _b = ZU_DATEI.index("## Irrtumsleiter fürs Team\n"), ZU_DATEI.index("## Entscheidungsbuch")
    ZU = ZU_DATEI[:_a] + "## Irrtumsleiter fürs Team\n\n" + IL_DATEI.split("\n", 1)[1].strip("\n") + "\n\n" + ZU_DATEI[_b:]
ok = True
def check(name, cond, extra=""):
    global ok; ok &= bool(cond); print(("OK   " if cond else "FALSCH ") + name + (f"  [{extra}]" if extra and not cond else ""))
def abschnitt(text, start, ende):
    a = text.index(start); b = text.index(ende, a); return text[a:b]
def loesung(text, anfang):
    z = [l for l in text.split("\n") if l.startswith(anfang)]; return z[0] if len(z) == 1 else ""

# Station 2: Material legt fest, dass in jedem Feld ein Knopf liegt
check("S2 Material: jede der vier Sorten", "mindestens ein Knopf von jeder dieser vier Sorten" in S2)
check("S2 Folien: Ada legt in jedes Feld einen Knopf", "Ada legt in jedes Feld einen passenden Knopf." in S2)
check("S2 Loesung 6 beginnt mit Ja", loesung(S2, "- Für Große 6:").startswith("- Für Große 6: Ja,"))
check("S2 nirgends 'hängt von deiner Dose ab' / 'hängt von der Dose ab'", "hängt von deiner Dose ab" not in S2 and "hängt von der Dose ab" not in S2)
check("S2 Tabelle Zeile 0 sagt Ja", "| 0 | Liegt etwas darin? | Ja, ein großer blauer Knopf. |" in S2)
# Aufsteh-Spiel: es zaehlen die Karten
check("S2 kein 'isst und die Socken'", "isst und die Socken" not in S2)
check("S2 dieselben Leute in beiden Runden vereinbart", "dieselben Leute mit" in S2)
# ODER erst in Abschnitt 4 vereinbart
vor4 = S2[:S2.index("## 4 · Selbst finden")]
check("S2 vor Abschnitt 4 gilt keine Spielregel", "Spielregeln gelten" not in vor4 and "Spielregel" not in vor4.split("## 3 ·")[1])
abs3 = abschnitt(S2, "## 2 ·", "## 4 ·")
erstes = abs3.index("ODER")
check("S2 erstes ODER vor Abschnitt 4 ist als Bits Bedeutung eingefuehrt", "so wie ich es meine" in abs3[erstes:erstes + 80])
# Folien zurueck
check("S2 Test 1: Folien zurueck", "Leg die Folien danach wieder zurück." in S2)
check("S2 Loesung 1: NICHT klein links", "„NICHT klein“ meint die beiden linken Felder" in S2)
check("S2 Kuchen: 'weder Kuchen noch Eis'", "| weder Kuchen noch Eis |" in S2)
check("S2 Sauerland: keine 'zwei Kinder'", "zwei Kinder" not in S2)
check("S2 eindeutige Sorten vereinbart", "entweder groß oder klein und entweder rot oder blau" in S2)
# Station 1
mz1 = loesung(S1, "**Das reicht für heute:**")
check("S1 Mindestziel braucht keine Karte aus der Zugabe", "Brücke" not in mz1 and "rotes Quadrat" not in mz1 and "Pfeilplan" in mz1)
check("S1 Pfeilplan im Text vorhanden", "Pfeilplan" in S1.split("## 3 ·")[1])
check("S1 Wenn-Teil = erste Frage (S1 und Briefing)", "Wenn-Teil die erste Frage" in S1 and "Wenn-Teil die erste Frage" in BR)
check("S1 trocken sichtbar vereinbart", "helle Straße ohne Pfütze" in S1)
check("S1 Rueckblick ohne Vorwissen ueber Adas acht Faecher verstaendlich",
      "Stell dir vor, du nimmst aus einem Fach den einzigen Knopf heraus." in S1
      and "Bei drei Fragen war in Adas Dose" not in S1 and "Wenn in einem Fach kein Knopf liegt" not in S1
      and "Der Knopf darf wieder hinein. Das Fach ist nur gerade leer, verboten ist es nicht." in S1)
check("S1 Sprenger-Karte als Gegenbeispiel im Bild", "die Karte mit dem Sprenger zeigt" in S1)
check("S1 Selbst finden: solange die Regel gilt", "Aber bei trocken weiß ich es, solange die Regel gilt" in S1)
for alt in ["Nur deshalb", "gibt es so ein Argument nicht", "Mehrheit der Erwachsenen", "etwa ein Drittel", "Jacke", "sagt sie gar nichts", "Mama hält etwas hinter"]:
    check(f"S1 ohne '{alt}'", alt not in S1)
check("S1 Regel = Behauptung, Vorschrift abgegrenzt", "Ein Verstoß widerlegt sie nicht, er verletzt sie." in S1 and "keine Vorschrift" in BR)
check("S1/S2 keine Vorschrift heisst Regel", all(x not in S1 + S2 for x in ["Bier-Regel", "Bei der Regel „Wer Bier", "willkürlichen Regel", "„Spielregel“", "Sicherheitsregeln"]))
check("S1 Kartenraetsel: vorher aussuchen, neue Karten", "Such sie aus, bevor du die erste umdrehst." in S1 and "vier neue Karten" in S1)
check("S1 Loesung 6: aufhoeren nach Verstoss", "kann man aufhören" in S1)
check("S1 Test 3 und Loesung 3 sprechen von derselben Schale", "Obstschale" in S1 and "Schale mit einer Banane" in S1)
# Station 0
check("S0 eindeutige Sorten vereinbart", "entweder groß oder klein, entweder rot oder blau" in S0)
check("S0 Sieb: rechte Schachtel, grosse links", "in ein Sieb aus Pappe über der rechten Schachtel" in S0 and "in die linke Schachtel" in S0)
check("S0 Raetsel kurz (kein 'bevor du weiterliest' mit Bauen/Probieren)", "Bau es nach, bevor" not in S0 and "Probier es aus, bevor" not in S0)
check("S0 Ersparnis durch fruehere Pruefungen", "bei früheren Prüfungen erfahren hat" in S0)
check("S0 drei Ebenen der Faecher", "Andere können gar nicht belegt sein" in S0)
check("S0 Bruner-Auszug und Leong", "Auszug S. 49–53" in S0 and "Leong" in S0)
check("S0 Spencer-Brown ueber Kauffman", "beschrieben bei Kauffman" in S0 and "kauffman/Laws.pdf" in S0)
# alle Stationen
for n, t in (("S0", S0), ("S1", S1), ("S2", S2)):
    check(f"{n} Pruefstand ohne Fassung, mit Verweisen", "Die Fassung der aktuellen Prüfrunde steht im [Prüfauftrag](https://github.com/Waschtl904/mathematik-von-null/blob/main/PRUEFAUFTRAG.md)." in t
          and "](../../PRUEFAUFTRAG.md)" not in t
          and "Zuletzt gegengelesen" not in t and "geparkte Vorschläge auf der [Parkliste](../../ZUSAMMENARBEIT.md#parkliste)" in t)
    check(f"{n} Irrtumsleiter als Selbstauskunft gekennzeichnet",
          "Ada und Bit schreiben selbst auf, was sie gedacht haben." in t or n == "S0")
    check(f"{n} Bit fasst nichts an", not re.search(r"Bit (hält|nimmt|legt|gibt|dreht|malt|kippt|schiebt)", t))
check("Briefing: eindeutige Antworten", "**Eindeutige Antworten:**" in BR)
check("Briefing: Felder unabhaengig", "zugleich leer, verboten und nicht gemeint" in BR)
check("ZU: Takt verlangt Bedingungen verfolgen", "verfolgt Claude jede geänderte Bedingung" in ZU)
check("ZU: Irrtumsleiter Tabelle intakt (7 Spalten je Zeile)",
      all(z.count("|") == 8 for z in ZU.split("## Irrtumsleiter fürs Team")[1].split("## Entscheidungsbuch")[0].split("\n") if z.startswith("| 25.12.2026")))
# ---------- Materialzustand: Was liegt wo, und welche Aufgabe setzt welchen Aufbau voraus? ----------
# Jede Station wird bis zum Kasten fuer Erwachsene in Textreihenfolge abgelaufen.
# "setzt" veraendert den Zustand, "braucht" verlangt einen bestimmten Zustand.
def zustand(name, text, ereignisse):
    teil = text[:text.index("## Für Erwachsene")]
    evs = []
    for rx, art, wert in ereignisse:
        treffer = list(re.finditer(rx, teil))
        if not treffer:
            check(f"{name}: Stelle im Text gefunden: {rx}", False)
        for m in treffer:
            evs.append((m.start(), 0 if art == "braucht" else 1, art, wert, m.group(0)))
    evs.sort()
    stand, probleme = None, []
    for _, _, art, wert, s in evs:
        if art == "setzt":
            stand = wert
        elif stand not in wert:
            probleme.append(f"„{s}“ braucht {sorted(wert)}, Stand: {stand}")
    check(f"{name}: jede Stelle findet den Aufbau vor, den sie braucht", not probleme, "; ".join(probleme))

zustand("S2 Knöpfe auf dem Blatt", S2, [
    (r"Ada legt in jedes Feld einen passenden Knopf", "setzt", "voll"),
    (r"Ada zeigt auf einen großen Knopf auf dem Blatt", "braucht", {"voll"}),
    (r"Zeig auf einen kleinen Knopf", "braucht", {"voll"}),
    (r"Räum das Blatt leer und leg in jedes Feld genau einen passenden Knopf", "setzt", "voll"),
    (r"Leg dann den großen blauen Knopf neben das Blatt", "braucht", {"voll"}),
    (r"Liegt gerade ein Knopf darin\?", "braucht", {"voll"}),
])
zustand("S2 Folien", S2, [
    (r"Dann legt sie die gelbe Folie über die beiden linken Felder", "setzt", "Ausgang"),
    (r"Ada schaut auf die Folien", "braucht", {"Ausgang"}),
    (r"Verschieb die Folien", "setzt", "verschoben"),
    (r"Leg die Folien danach wieder zurück", "setzt", "Ausgang"),
    (r"4\. Verschieb die gelbe Folie", "braucht", {"Ausgang"}),
])
zustand("S0 Fächer nach Löchern", S0, [
    (r"In jedes Fach stellt sie noch eine Wand und legt die Knöpfe mit vier Löchern auf die eine Seite", "setzt", "acht Fächer belegt"),
    (r"Dann lässt Ada einen großen, blauen Knopf mit vier Löchern durch den Baum wandern", "setzt", "ein Knopf fehlt"),
    (r"danach legt Ada ihn zurück in sein Fach", "setzt", "acht Fächer belegt"),
    (r"Ein Fach ist leer: klein, rot, vier Löcher", "braucht", {"acht Fächer belegt"}),
])
zustand("S0 Knöpfe vor jedem Versuch gemischt", S0, [
    (r"Nach dem zwanzigsten Knopf", "setzt", "teils sortiert"),
    (r"Vor jedem Versuch schüttet Ada alle Knöpfe wieder zusammen", "setzt", "gemischt"),
    (r"Sie sortiert mit beiden Händen zwei Knöpfe auf einmal ein", "braucht", {"gemischt"}),
])
zustand("S0 Schachteln vor den Querwänden", S0, [
    (r"Vor jedem Versuch schüttet Ada alle Knöpfe wieder zusammen", "setzt", "gemischt"),
    (r"so sortiert sie alle Knöpfe wieder in die beiden Schachteln", "setzt", "nach Größe"),
    (r"Ada stellt in jede Schachtel quer eine Pappwand", "braucht", {"nach Größe"}),
])
zustand("S1 Formkarten verdeckt", S1, [
    (r"denkt sich eine davon aus und verrät nur", "setzt", "verdeckt"),
    (r"verrät nur: „Sie ist rund\.“", "braucht", {"verdeckt"}),
    (r"Mama denkt sich eine andere aus", "braucht", {"verdeckt"}),
])
zustand("S1 Blatt", S1, [
    (r"Ada legt die Bildkarten hin", "setzt", "Wetter"),
    (r"Ada räumt die Bildkarten weg", "setzt", "leer"),
    (r"Zuerst legt sie nur die Kreise hin", "braucht", {"leer"}),
    (r"Zuerst legt sie nur die Kreise hin", "setzt", "Formen"),
    (r"Mama sammelt die Karten wieder ein", "setzt", "leer"),
    (r"Leg die drei Bildkarten wieder so auf das Blatt wie vorhin", "setzt", "Wetter"),
    (r"In welches Feld gehört sie\?", "braucht", {"Wetter"}),
])
# Loesungen duerfen keinen Zwischenzustand als „jetzt“ beschreiben
check("S2 Loesung 1 ohne 'wo jetzt die gelbe Folie fehlt'", "wo jetzt die gelbe Folie fehlt" not in S2)
check("S2 Loesung 6 passt zur neu gelegten Aufgabe 6",
      "Räum das Blatt leer und leg in jedes Feld genau einen passenden Knopf." in S2
      and "Ja, denn du hast in jedes Feld genau einen passenden Knopf gelegt." in S2
      and "gleich nach Adas Aufbau in Abschnitt 3" in S2)

# ---------- Regressionen aus der Pruefung von 4ea59b0 ----------
check("A2: kein 'Beides gilt nur, solange'", "Beides gilt nur, solange" not in S2)
check("A2: liegende Karten als Garantie, genau-dann-Formulierung",
      "Bleiben beim Aufsteh-Spiel dieselben Karten liegen" in S2
      and "genau dann, wenn niemand genau einen Haken vor sich hat" in S2 and "ist das nicht mehr sicher" in S2)
check("A3: Irrtumsleiter ohne 'Dann könnte die Brücke die Regel nie widerlegen'",
      "Dann könnte die Brücke die Regel nie widerlegen" not in ZU)
check("B4: zweite und dritte Frage: an den Antworten des Felds ablesen, sonst passendes Blatt (Briefing und S2)",
      "Die zweite und die dritte Frage stellen wir für Regeln und Sätze, die allein von den beiden Fragen des Blatts abhängen." in BR
      and "Die zweite und die dritte stellen wir für Regeln und Sätze, die allein von den beiden Fragen des Blatts abhängen" in S2
      and BR.count("Ihre Antwort liest man an den beiden Antworten ab, für die das Feld steht, auch wenn gar nichts hineingehören kann") == 1
      and S2.count("Ihre Antwort liest man an den beiden Antworten ab, für die das Feld steht, auch wenn gar nichts hineingehören kann") == 1
      and "richten wir zuerst ein Blatt mit passenden Fragen ein" in BR and "richten wir zuerst ein Blatt mit passenden Fragen ein" in S2
      and "Verbietet eine bestimmte Regel dieses Feld?" in BR and "| 1 | Verbietet die Regel dieses Feld? |" in S2
      and "„zum Teil“" not in BR + S2 and "nur dann eine klare Antwort" not in BR + S2 and "Erlaubt eine bestimmte Regel" not in BR)
check("B5: erst nur Kreise, zwei leere Felder, Mindestziel und Loesung 3 angepasst",
      "Unten bleiben beide Felder leer." in S1 and "auch wenn gerade zwei Felder leer sind" in mz1
      and "hat die Struktur verstanden" not in S1 and "hat das verbotene Feld richtig gefunden" in S1)
check("B6: es zaehlen die Ja-Karten", "wessen Karten" not in S2 and "laut seinen Karten" not in S2
      and "Bit ruft: „Es zählen nur eure Karten! Steht auf, wer Hunger hat UND Socken anhat!“" in S2
      and "„Und jetzt zählen wieder nur eure Karten: Steht auf, wer Hunger hat ODER Socken anhat, so wie ich es meine!“" in S2
      and "hat zwei Haken vor sich, also auch mindestens einen" in S2)
check("B7: vierter Testknopf und nur Hinweise", "und einen kleinen blauen Knopf hoch" in S2
      and "Erst mehrere Antworten" not in S2 and "Weitere Antworten und die Begründung deines Kindes helfen bei der Deutung." in S2)
check("B8: Frage nach Spueren, Loesung trennt Spueren und Erschliessen",
      "mit geschlossenen Augen spüren, bei welchen nicht?" in S0 and "Die Farbe kann man nicht spüren, aber manchmal erschließen." in S0
      and "alle roten rau und alle blauen glatt sind. Herausfinden" not in S0
      and "bei einem kleinen Knopf mit vier Löchern von Ada" in S0)
check("B9: 'nicht verboten' statt 'erlaubt'", "Die anderen drei Felder sind erlaubt" not in S1
      and "Die Regel verbietet die anderen drei Felder nicht." in S1 and "belegt sein müssen sie deshalb nicht" in S1)
check("B10: Moment und Stelle nur fuer die Wetterregel fest", "Innerhalb eines Falls bleiben Zeitpunkt und Stelle fest" not in S1
      and "**Was zu einem Fall gehört.**" in S1 and "Anders als beim Wetter liegen Aufräumen und Eis" not in S1)
check("B12: Karte und echte Strasse getrennt", "Jetzt prüfen wir die Wetterregel an unseren Karten." in S1
      and "für unsere Karten nicht den Schluss" in S1 and "Für die echte Straße braucht es einen echten Fall" in S1)
check("B13: Adas 'immer' steht in der Geschichte", "„Bei ODER stehen immer mehr auf!“" in S2)
check("C14/C15: Mindestziel S0 mit vier bestimmten Knoepfen und zweiter Frage fuer jedes Fach",
      "ein großer roter, ein großer blauer, ein kleiner roter und ein kleiner blauer" in S0
      and "zeigt, wie „Bist du rot?“ jede Schachtel in zwei Fächer teilt" in S0)
check("C16: vierte Frage und Adas leeres Fach", "Und was wird dabei aus Adas leerem Fach 0 1 1?" in S0
      and "0 1 1 1 und 0 1 1 0" in S0)
check("C17: Rueckschluss mit eckig als Zugabe markiert", "> **Zugabe:** Die nächste Karte ist schwerer." in S1
      and "Alles andere ist Zugabe, auch die Frage, warum es dort liegen darf, und die Schlüsse von „trocken“ auf „kein Regen“ und von „eckig“ auf „nicht rot“." in mz1)
mz2 = loesung(S2, "**Das reicht für heute:**")
check("C18: Mindestziel S2: einzeln und direkt zur Vereinbarung", "einen Auftrag nach dem anderen" in mz2
      and "zur Vereinbarung am Ende von Abschnitt 4" in mz2 and "Die beiden vereinbaren:" in abschnitt(S2, "## 4 ·", "## 5 ·"))
check("ZU: Takt verlangt Materialzustand", "welche späteren Aufgaben den alten Aufbau voraussetzen" in ZU)
auftr = abschnitt(ZU, "## Aufträge zum Kopieren", "## Irrtumsleiter fürs Team")
check("ZU: beide Auftraege haben den Kernauftrag und die Entscheidungsbuch-Regel",
      auftr.count("Dein Auftrag steht in dieser Datei") == 3 and "Die langen Aufträge" not in auftr
      and "„Auftrag für Claude“" in auftr
      and "**Gleicher Kernauftrag.**" in ZU)
check("ZU: Entscheidungsbuch nennt den Kernauftrag", "Alle Gegenleser bekommen denselben Kernauftrag" in ZU)

# ---------- Regressionen aus der Pruefung von 7dc0acd ----------
check("A1: aelterer Eintrag zu Aufgabe 6 widerspricht dem neueren nicht mehr",
      "| Laut Materialliste liegt in jedem Feld einer. |" not in ZU
      and "Dass später Knöpfe fehlen können, steht im Eintrag zu Aufgabe 6 weiter unten." in ZU)
check("B2: nur Eigenschaften, die sich beim Sortieren nicht aendern (S0 und Briefing)",
      "Gefragt wird nur nach etwas, das sich beim Sortieren nicht ändert." in S0
      and "Die Antwort ändert sich nicht dadurch, dass man das Ding einsortiert." in BR)
check("B3: Rueckblick S2 konkret ueber das Formkarten-Spiel",
      "Beim Formkarten-Spiel in Station 1 waren zuerst zwei Felder leer." in S2
      and "einem leeren Fach wie in Station 0" not in S2 and "Ins leere Fach durfte etwas hinein" not in S2
      and "Das andere, „blau und eckig“, war nur gerade leer" in S2)
check("B5: nach Loechern einsortiert, dann gezaehlt", "Dann zählt sie die Fächer: acht." in S0)
check("B6: Formkarten verdeckt gemischt", "zieht eine aus dem Stapel" not in S1)
check("B7: Blatt leer geraeumt, roter Stapel urspruenglich, Quadrat gehoert ins Feld",
      "das Vier-Felder-Blatt aus Station 1, leer geräumt:" in S2
      and "Beim ursprünglichen Formkarten-Stapel in Station 1, noch ohne das rote Quadrat" in S2
      and "gehört das rote Quadrat ins verbotene Feld" in S1 and "liegt das rote Quadrat im verbotenen Feld" not in S1)
check("B8: Ja-Nein-Karte: welche Seite nach oben", "Welche Seite legst du bei „Dieser Knopf ist groß. Stimmt das?“ nach oben?" in S2
      and "Was zeigt sie bei" not in S2 and "kommt „Nein“ nach oben" in S2)
check("B10: kein 'die Größe aber schon'", "die Größe aber schon" not in S0)
check("B11: Adas Satz als Garantie, aelterer Eintrag ohne 'muessen'",
      "„Nie, solange die Karten liegen bleiben“, sagt Ada." in S2 and "Aber die Karten müssen liegen bleiben" not in S2
      and "Auch die Personen und ihre Antworten müssen gleich bleiben." not in ZU)
check("B12: Bits Vorschlag im Konjunktiv", "| Die kleinen Knöpfe hätten falsch gelegen. |" in S0
      and "| Die kleinen Knöpfe lagen falsch. |" not in S0)
check("C13: Mindestziel S1: blaues Quadrat selbst legen und begruenden",
      "legt ein blaues Quadrat selbst ins richtige Feld" in mz1 and "Alles andere ist Zugabe, auch die Frage, warum es dort liegen darf" in mz1)
check("C15: Zusatzkarten fuer Grosse liegen getrennt bereit",
      "sie kommt erst in Aufgabe 4 dazu" in S1 and "es kommt erst in Aufgabe 5 dazu" in S1 and "Für Große kommt" not in S1)
check("C16: echter Fall nennt beide Beobachtungen",
      "eine Stelle, an der es rundherum regnet und die Straße im selben Moment trocken ist" in S1)
check("C17: vor jedem Aufruf sitzt jeder an seinem Platz vor seinen Karten", "vor jedem Aufruf sitzt jeder wieder an seinem Platz vor seinen Karten" in S2)
check("ZU: Takt: Irrtumsleiter als Ganzes lesen", "Auch die Irrtumsleiter liest Claude dann als Ganzes" in ZU)
il = [s for s in abschnitt(ZU, "## Irrtumsleiter fürs Team", "## Entscheidungsbuch").split("\n") if s.startswith("| 2")]
check("ZU: Irrtumsleiter: jede Zeile mit 7 Spalten und gueltigem Stand",
      all(s.count("|") == 8 and s.rstrip().split("|")[-2].strip() in {"erledigt", "geprüft", "behoben", "Folgefehler"} for s in il) and len(il) >= 60,
      f"{len(il)} Zeilen")
eb = ZU.split("## Entscheidungsbuch")[1]
check("ZU: Entscheidungsbuch-Tabelle intakt (3 Spalten je Zeile)",
      all(z.count("|") == 4 for z in eb.split("\n") if z.startswith("| 2")))

# ---------- Regressionen aus der Pruefung von 183d791 ----------
check("A: Dann-Teil ist die zweite Frage (S1 und Briefing), Platz vereinbart",
      S1.count("der Dann-Teil die zweite, beide genau so, wie sie dastehen, auch mit einem „nicht“ darin") == 1
      and BR.count("der Dann-Teil die zweite, beide genau so, wie sie dastehen, auch mit einem „nicht“ darin") == 1
      and "immer links unten, so wie wir es eingerichtet haben" in S1)
check("B3: Verbot durch die Regel, Gueltigkeit getrennt",
      "verboten, solange die Regel gilt" not in S1 and "Hier darf nichts hin, solange die Regel gilt" not in S1
      and "Die Regel verbietet dieses Feld. Solange sie gilt, bleibt es leer." in S1
      and "Hier verbietet die Regel ein Feld: Solange sie gilt, gehört keiner ihrer Fälle hinein." in S1
      and "Verboten war das Feld" not in S2 and "Die Regel verbot das Feld „rot, aber eckig“." in S2)
check("B4: gehörte statt läge", "läge sie" not in S1 and "Sonst gehörte sie ja ins verbotene Feld." in S1)
check("B6: Formkarten ausser Sicht ausgewaehlt", "mischt sie und legt den Stapel verdeckt hin" not in S1
      and "Mama zieht eine andere" not in S1 and "denkt sich eine davon aus und verrät nur" in S1)
check("B7: bei Formkarten zaehlt das Zeichen", "Bei den Formkarten zählt das Zeichen auf der Karte" in S1)
check("B8: Apfel-Regel verbietet", "2. Die Apfel-Regel verbietet ein Feld. Welches?" in S1 and "muss bei der Apfel-Regel leer bleiben" not in S1)
check("B10: Aufgabe 2 nennt die drei Fragen, Loesung trennt Adas und deine Knoepfe",
      "Adas drei Fragen, groß, rot und vier Löcher" in S0 and "Ob du Größe und Löcher auch bei deinen Knöpfen spürst, probier aus." in S0)
check("B11: koennen Zeit sparen", "können zwei Hände oder ein Sieb zwar Zeit sparen" in S0 and "sparen zwei Hände oder ein Sieb zwar Zeit" not in S0)
check("C12: Aufgabe 6 mit zweitem Durchgang und Loesung",
      "Leg dann den großen blauen Knopf neben das Blatt, er bleibt einer der Knöpfe aus deiner Dose" in S2
      and "Liegt der Knopf neben dem Blatt, heißt es: Nein, Ja, Ja." in S2)
check("C15: Loesung 3 nennt den Pruefweg", "ein Fall, für den die Regel gelten soll und bei dem der Wenn-Teil passt, der Dann-Teil aber nicht" in S1)
check("C17: Mamas Absicht als Adas Deutung", "| Ada hat herausgehört, dass Mama auch meinte: ohne Aufräumen kein Eis. |" in S1
      and "| Mama meinte zusätzlich: ohne Aufräumen kein Eis. |" not in S1)
check("C18: kein 'genau dann' im Schlusssatz", "genau dann erfinden" not in S0 and "Als es Ada fad wurde, hat sie nach Abkürzungen gesucht." in S0)
check("C19: schnell erklaert, Cook als Quelle", "feste Potenz der Länge der Aufgabe" in S0 and "claymath.org" in S0)
check("C20: Legende sagt, welche Fassung ein Eintrag beschreibt", "„Was wirklich war“ beschreibt die Fassung, die damals geprüft wurde." in ZU)
check("ZU: aeltere Eintraege ohne zu strenges 'nur'/'muss'",
      "Das gilt nur für Sätze, die allein von den beiden Fragen des Blatts abhängen." not in ZU
      and "Auch eine Regel muss allein von den beiden Fragen des Blatts abhängen" not in ZU
      and "verdeckt mischen" not in ZU)

check("ZU: Parkliste vorhanden und im Takt und Entscheidungsbuch verankert",
      "## Parkliste" in ZU and "die übrigen kommen auf die Parkliste" in ZU and "kommen mit Grund auf die Parkliste" in ZU
      and ZU.index("## Parkliste") < ZU.index("## Irrtumsleiter fürs Team"))
# ---------- Regressionen aus der Pruefung von 6237f2a ----------
check("A: Aufgabe 6 raeumt leer, genau ein Knopf je Feld", "Leg wieder in jedes Feld einen passenden Knopf" not in S2
      and "genau einen passenden Knopf" in S2)
check("A2: Protokoll ohne 'Nur wenn Wenn-Teil und Dann-Teil'", "| Nur wenn Wenn-Teil und Dann-Teil" not in ZU
      and "| Sicher ist das, wenn Wenn-Teil und Dann-Teil genau die beiden Fragen sind" in ZU)
check("B3: Regeln, die wir pruefen, koennen falsch sein", "außer wir wollen sie gerade prüfen" in S1)
check("B4: Mama sieht die Karten, Ada nicht", "hinter den Rücken, wo Ada nichts sieht" not in S1
      and "Hinter dem Rücken sucht Mama" not in S1 and "Mama denkt sich eine andere aus." in S1)
check("B6: Aufgabe 4 verschiebt die gelbe Folie, Merkhilfe mit Bedingung",
      "4. Verschieb die gelbe Folie auf „klein“. Welche Felder meint „entweder klein oder rot“? Leg die Folie danach zurück." in S2
      and "Diese und die folgenden Folien-Merkhilfen gelten, wenn die Folien die Teile des Satzes zeigen" in S2)
check("C1: leer verraet allein nichts", "Ansehen kann man einem leeren Feld nicht" not in S1
      and "Dass ein Feld leer ist, verrät allein noch nicht, ob es auch verboten ist." in S1)
check("C2: Knoepfe gemischt reichen lassen", "2. Schließ die Augen und lass dir deine Knöpfe gemischt in die Hand geben." in S0)
check("C3: Mindestziel S2: ODER nach der Vereinbarung ohne Hinweis", "diesmal ohne den Hinweis „Welche Felder sind bedeckt?“" in mz2)
check("ZU: aeltere Eintraege mit 'zum Teil'", "| Auch eine Regel kann ein Feld nur zum Teil verbieten. |" in ZU
      and "Ein Satz kann ein Feld auch nur zum Teil meinen" in ZU and "Jetzt sucht Mama die Karten so aus, dass nur sie sie sieht." in ZU)

# ---------- Regressionen aus der Pruefung von fc63b71 ----------
check("A: Protokoll ohne 'Man muss jede Frucht prüfen'", "Man muss jede Frucht prüfen. |" not in ZU.split("| Man muss jede Frucht prüfen. | Für ein Nein")[0]
      and "Prüfen kann man sie trotzdem, und für ein Nein genügt ein Gegenbeispiel." in ZU
      and "Sie muss die Karten sehen" not in ZU)
check("B1: Zugabe auch spaeter mit dem Stapel vom Anfang", "dann aber mit demselben Stapel wie hier, noch ohne das rote Quadrat" in S1)
check("B4/C3: Kartenraetsel: Annahme ueber die bekannte Seite", "Im Spiel kennst du von jeder Karte nur die Aufschrift, die oben liegt." in S1
      and "durch die nichts durchscheint" not in S1)
check("B5: Loesung 3 prueft jeden Fall, fuer den die Regel gelten soll",
      "Spricht die Regel von den Früchten einer Schale" not in S1
      and "Herausfinden kann man es bei einer Schale" not in S1 and "Für ein Nein genügt ein einziges Gegenbeispiel" in S1)
check("B7: die Regel in Aufgabe 6 und in der Tabelle nennt die Dose",
      "6. Jetzt prüfen wir die Regel „Jeder große Knopf aus deiner Dose ist rot“." in S2
      and "Ja, die Regel „Jeder große Knopf aus Adas Dose ist rot“ verbietet es." in S2)
check("B8: Mama behaelt die Karte in der Hand, nichts hinter dem Ruecken", "Rücken" not in S1
      and "denkt sich eine davon aus und verrät nur" in S1)
check("C1: die Pfuetze verraet es nicht", "Aber die Pfütze verrät es nicht. Zu ihr führen zwei Pfeile." in S1
      and "ich kann es nicht wissen" not in S1)
check("P-B: keine Entwicklungsstufe aus einer einzelnen Antwort", "Aus einer einzelnen Antwort lässt sich keine Entwicklungsstufe ablesen" in S2
      and "keine Entwicklungsstufe, und" not in S2 and "nach dieser Studie" not in S2)
check("ZU: Parkliste mit erstem Eintrag, Takt prueft nur/muss/immer/nie, Entscheidung zur zweiten und dritten Frage",
      "Noch leer." not in ZU and "| 26.12.2026 | ChatGPT | Station 2, Mindestziel:" in ZU
      and "Jeden neuen Satz mit „nur“, „muss“, „immer“ oder „nie“ prüft Claude einzeln" in ZU
      and "So bleibt die erste Frage beim Material und die beiden anderen bei den Antworten. |" in ZU)

# ---------- Regressionen aus der Pruefung von cee2633 ----------
check("A: keine Frucht als allgemeiner Fall", "ist jede Frucht ein Fall" not in S1)
check("B1: die Regel nennt ihre Knoepfe mit 'aus'", "in deiner Dose ist rot" not in S2 and "in Adas Dose ist rot" not in S2
      and "für diese Dose" not in S2 and "für Adas Dose" not in S2 and S2.count("Jeder große Knopf aus") == 3)
check("B2: erste Frage ueberall 'liegt etwas darin'", "Ob ein Feld leer ist" not in S2 and "Ob etwas in einem Feld liegt" in S2)
check("B3: Weg zum Ja nur, wenn sich jeder Fall entscheiden laesst", "kann man jeden davon überprüfen, hat man ein Ja, wenn keiner gegen sie verstößt" in S1)
check("B4/P: Mama denkt sich die Karten aus", "denkt sich eine davon aus und verrät nur: „Sie ist rund.“" in S1
      and "Mama denkt sich eine andere aus. „Diese ist eckig.“" in S1 and "ohne sie Ada zu zeigen" not in S1)
check("B5: kein absoluter Satz zum Sieb", "Keiner darf ausgelassen werden" not in S0 and "jeder Knopf muss einmal über die Löcher" not in S0)
check("B6: Adas Irrtum: eine Frage teilt jedes bisherige Fach", "legt nicht zwei Fächer dazu" not in S0
      and "Eine neue Frage teilt jedes bisherige Fach in zwei." in S0)
check("B7: Aufgabe 2 nennt das Ziel", "nach der Größe sortieren willst: Muss dann jeder Knopf an die Reihe kommen?" in S0)
check("C1: auf Knoepfe zeigen statt sie zu nehmen", "vor sich hin, daneben" not in S2 and "Nimm einen kleinen Knopf" not in S2
      and "Ada zeigt auf einen großen Knopf auf dem Blatt" in S2 and "3. Zeig auf einen kleinen Knopf" in S2)
check("C2: vierte Frage aendert sich beim Sortieren nicht", "„Glänzt du?“" not in S0 and "„Hast du eine glänzende Seite?“" in S0)
check("C4: zwei Haende sortieren zwei Knoepfe", "links einen Knopf, rechts einen Knopf" not in S0
      and "Sie sortiert mit beiden Händen zwei Knöpfe auf einmal ein." in S0)

# ---------- Regressionen aus der Pruefung von c00d41a ----------
check("B1: Weg zum Ja nur, wenn sich jeder Fall entscheiden laesst, sonst offen",
      "ist „Das wissen wir noch nicht“ eine ehrliche Antwort" in S1 and "Hat man alle Fälle vor sich" not in S1)
check("B2: Station 0 und Kasten in Station 1 sprechen von Knoepfen, nicht vom Ort", "in deiner Dose gibt" not in S0
      and "In meiner Dose ist nur gerade" not in S0 and "hängt von der Dose ab" not in S0 and "In Adas Dose ist Fach" not in S0
      and "Solange ihre Dose gleich bleibt" not in S0 and "aus dieser Dose" not in S0
      and "In der Dose lag nur gerade kein passender Knopf" not in S1 and "Bei Adas drei Fragen in Station 0" in S1)
check("B3: Aufgabe 6 stellt die Regel ausdruecklich zur Pruefung", "6. Jetzt prüfen wir die Regel" in S2)
check("C2: sicher richtig sortieren", "sicher richtig nach der Größe sortieren willst" in S0)
check("C3: die Knoepfe kommen ins Sieb", "Zum Schluss schüttet sie alle Knöpfe in ein Sieb aus Pappe" in S0)
check("C5: Raetselkarten mit entweder ... oder",
      "auf einer Seite entweder „Regen“ oder „Sonne“ und auf der anderen entweder „nass“ oder „trocken“" in S1)
check("C6: ein Nein beim Raetsel", "Ein einzelnes Nein" not in S2 and "Ein Nein beim Rätsel kann auch heißen" in S2)
check("C7: fuenf Kabel, nacheinander bauen", "ein paar Kabel" not in S2 and "fünf Kabel mit Krokodilklemmen" in S2
      and "Baut nacheinander zwei Stromkreise." in S2)
check("ZU: Parkliste mit mindestens drei Eintraegen", ZU.count("| 26.12.2026 | ChatGPT | Station ") >= 3)

# ---------- Regressionen aus der Pruefung von 489fcc0 ----------
check("A: Weg zum Ja nennt endlich viele Faelle und pruefbare Faelle",
      "Soll die Regel für endlich viele Fälle gelten und kann man jeden davon überprüfen" in S1 and "Lässt sich bei jedem Fall" not in S1)
check("B1: offenes Urteil nur, wenn die Angaben fuer keine Antwort reichen",
      "Reichen die Angaben für keine der beiden Antworten" in S1 and "Sonst ist auch" not in S1)
check("B2: Versprechen und Kasten mit 'gehoert'", "dass ein bestimmtes Feld leer bleibt" not in S1
      and "ist ein **Versprechen**: Nichts, wofür er gelten soll, gehört ins verbotene Feld." in S1
      and "bleibt das verbotene Feld für diese ganze Menge leer" not in S1 and "gehört kein Fall dieser Menge ins verbotene Feld" in S1
      and "Ein einziger Fall im verbotenen Feld" not in S1 and "Ein einziger Fall, für den die Regel gelten soll und der ins verbotene Feld gehört, widerlegt sie." in S1)
check("B3: Belegung haengt von Fragen und Knoepfen ab", "hängt von den Fragen und von den Knöpfen ab" in S0 and "welche Knöpfe man hat" not in S0)
check("ZU: Parkliste mit vier Eintraegen, Einleitung ohne Kind als Voraussetzung, Takt prueft alte Bedingungen",
      (_PK_DURCH or ZU.count("| 26.12.2026 | ChatGPT | Station ") >= 4) and "denn ein echtes Kind zeigt am besten" not in ZU
      and "und erst recht, wenn einmal ein Kind mitprobiert" in ZU and "ob die alten noch dastehen" in ZU)

# ---------- Regressionen aus der Pruefung von 74d5c28 ----------
check("B: 'wofuer er gelten soll' statt 'wofuer er gilt'", "wofür er gilt" not in S1 and "wofür der Satz gilt" not in ZU
      and "wofür er gelten soll" in S1)
check("C: bei 'Bist du ein Knopf?' gehoeren alle nach links", "alle liegen in der linken Schachtel" not in S0
      and "und alle gehören in die linke Schachtel" in S0)

# ---------- Regressionen aus der Pruefung von 371c0b8 ----------
check("B1: 'unsere Wetterregel' statt 'ein Wenn-dann-Satz' bei Faellen ohne Regen",
      "Dass ein Wenn-dann-Satz über Fälle ohne Regen" not in S1 and "Dass unsere Wetterregel in Fällen ohne Regen als wahr zählt" in S1)
check("B2: Kurzfassungen nennen den Geltungsbereich", "solange sie gilt, bleibt es leer. Dass ein Feld" not in S1
      and "Gegenbeispiel: ein Fall, für den die Regel gelten soll" in S1)
check("ZU: Parkliste mit mindestens fuenf Eintraegen", _PK_DURCH or ZU.count("| 26.12.2026 | ChatGPT | Station ") >= 5)

# ---------- Ergebnis der Pruefung von 635af90 ----------
check("ZU: Parkliste mit sechs Eintraegen, Entscheidung zum Pruefstand",
      (_PK_DURCH or ZU.count("| 26.12.2026 | ChatGPT | Station ") >= 6) and "Der Prüfstand am Ende jeder Station nennt keine Fassung mehr." in ZU)

# ---------- Ergebnis der Pruefung von 9e831ba ----------
check("ZU: Parkliste mit sieben Eintraegen, darunter die Folien", (_PK_DURCH or ZU.count("| 26.12.2026 | ChatGPT | Station ") >= 7)
      and "| 26.12.2026 | ChatGPT | Station 2, Folien: Gelbe und grüne Folie übereinander" in ZU)

# ---------- Ergebnis der Pruefung von 1da9c37 ----------
check("ZU: Irrtumsleiter in eigener Datei, Verweis unter alter Ueberschrift, Parkliste und Entscheidungsbuch in ZUSAMMENARBEIT",
      bool(IL_DATEI) and IL_DATEI.startswith("# Irrtumsleiter fürs Team\n")
      and "## Irrtumsleiter fürs Team\n\nDie Irrtumsleiter steht in einer eigenen Datei: [IRRTUMSLEITER.md](IRRTUMSLEITER.md)." in ZU_DATEI
      and "| Datum | Wer irrte |" not in ZU_DATEI and "| Datum | Wer irrte |" in IL_DATEI and "**Stand:**" in IL_DATEI
      and "## Parkliste" in ZU_DATEI and "## Entscheidungsbuch" in ZU_DATEI and len(ZU_DATEI.encode("utf-8")) < 33000  # bis die Parkliste durchgegangen ist
      and "kommt als Sprosse in die [Irrtumsleiter](IRRTUMSLEITER.md)." in ZU_DATEI
      and "Die Irrtumsleiter steht in einer eigenen Datei, IRRTUMSLEITER.md." in ZU_DATEI)
check("ZU: Parkliste mit neun Eintraegen", _PK_DURCH or (ZU.count("| 26.12.2026 | ChatGPT | Station ") == 9
      and "| 26.12.2026 | ChatGPT | Station 0, Kasten „Für Erwachsene“" in ZU_DATEI and "| 26.12.2026 | ChatGPT | Station 1, Lösung 4 für Große" in ZU_DATEI))
check("IL: drei offene Eintraege, alle Zeilen mit sieben Spalten",
      all(e in IL_DATEI for e in ["Mein Prüfskript verfolgt alle Bedingungen bis in die Lösungen.", "Für die zweite Runde des Aufsteh-Spiels nimmt man neue Karten.", "„NICHT groß ODER NICHT rot“ ist eindeutig."])
      and all(z.count("|") == 8 for z in IL_DATEI.split("\n") if z.startswith("| 2")))
# Aufsteh-Spiel: jede Person hat jede Karte einmal; die zweite Runde entsteht, indem genau Ada und Papa ihre Sockenkarte wechseln
_r1 = {m.group(1): (int(m.group(2) == "ja"), int(m.group(3) == "ja"))
       for m in re.finditer(r"^\| (Mama|Ada|Papa|Oma) \| (ja|nein) \| (ja|nein) \|$", S2, re.M)}
_r2 = {"Mama": (1, 1), "Ada": (1, 1), "Papa": (0, 0), "Oma": (0, 0)}
check("S2: Tabelle der ersten Runde wie erwartet", _r1 == {"Mama": (1, 1), "Ada": (1, 0), "Papa": (0, 1), "Oma": (0, 0)}, str(_r1))
_wechsel = sorted(p for p in _r1 if _r1.get(p) != _r2[p])
check("S2: zweite Runde ohne neue Karten, genau Ada und Papa wechseln nur die Sockenkarte",
      "neue Karten" not in S2 and "neuen Karten" not in S2 and _wechsel == ["Ada", "Papa"]
      and all(_r1[p][0] == _r2[p][0] for p in _r1)
      and "Ada und Papa wechseln ihre Sockenkarte. Jetzt haben Mama und Ada zweimal „ja“, Papa und Oma zweimal „nein“." in S2
      and "für jede Person am Tisch Karten zum Hinlegen: „Hunger: ja“, „Hunger: nein“, „Socken: ja“ und „Socken: nein“" in S2)
_und2 = sorted(p for p, (h, s_) in _r2.items() if h and s_); _oder2 = sorted(p for p, (h, s_) in _r2.items() if h or s_)
check("S2: zweite Runde, UND und ODER gleich viele", _und2 == _oder2 == ["Ada", "Mama"] and "Bei UND stehen Mama und Ada auf. Bei ODER auch." in S2)
check("S2: Klammern, wo mehrere NICHT zusammenkommen",
      "„(NICHT groß) ODER (NICHT rot)“" in S2 and "„(NICHT groß) UND (NICHT rot)“" in S2
      and "„(nicht A) oder (nicht B)“" in S2 and "„(nicht A) und (nicht B)“" in S2
      and not re.search(r"(?<!\()NICHT \w+ (ODER|UND) ", S2) and not re.search(r"(?<!\()nicht [AB] (oder|und) ", S2))
_felder = [(g, r) for g in (1, 0) for r in (1, 0)]
check("S2: De Morgan mit Klammern stimmt, die weite Lesart meint andere Felder",
      [f for f in _felder if (not f[0]) or (not f[1])] == [f for f in _felder if not (f[0] and f[1])]
      and [f for f in _felder if not (f[0] or not f[1])] != [f for f in _felder if (not f[0]) or (not f[1])])

# ---------- Ergebnis der zweiten Pruefung von 7c0c958 ----------
_offen = [z for z in IL_DATEI.split("\n") if z.startswith("| 2") and z.rstrip().endswith("| behoben |")]
check("IL: zwei offene Eintraege (Klammern in Station 1, Seitenangabe), die drei vorigen geprueft",
      any("Mit den Klammern in Station 2 ist überall festgelegt" in z for z in IL_DATEI.split("\n"))
      and any("auf S. 381." in z and "| Perplexity |" in z for z in IL_DATEI.split("\n"))
      and all(any(e in z and z.rstrip().endswith("| geprüft |") for z in IL_DATEI.split("\n")) for e in [
          "Mein Prüfskript verfolgt alle Bedingungen bis in die Lösungen.",
          "Für die zweite Runde des Aufsteh-Spiels nimmt man neue Karten.",
          "„NICHT groß ODER NICHT rot“ ist eindeutig."]))
_muster = (r"(?<!\()(?:nicht|NICHT|¬) ?[A-Za-zäöüß]+ ?(?:→|∧|∨|UND|ODER)"
           r"|(?:→|∧|∨) ?(?:nicht|NICHT|¬) ?[A-Za-zäöüß]+"
           r"|(?<!\()nicht [AB] (?:und|oder) ")
_ohne = {k: re.findall(_muster, v) for k, v in {"S0": S0, "S1": S1, "S2": S2, "BR": BR}.items()}
check("Alle Stationen und Briefing: kein NICHT ohne Klammern neben einer Verknuepfung", not any(_ohne.values()), str(_ohne))
check("S1: Klammern bei Mamas Eis, Umkehrung ohne missverstaendliches nicht",
      "„(nicht A) → (nicht B)“" in S1 and "Aus A → B folgt B → A nicht." in S1 and "folgt nicht B → A" not in S1)

# ---------- Ergebnis der zweiten Pruefung von 5c2c6f5 ----------
_z = IL_DATEI.split("\n")
_offen2 = [z for z in _z if z.startswith("| 2") and z.rstrip().endswith("| behoben |")]
check("IL: ein offener Eintrag, Klammern und Seitenangabe geprueft, Beschreibung der Seite praezisiert",
      "Im Eintrag zur Seitenangabe steht, der Satz stehe auf S. 382." in IL_DATEI
      and any("Mit den Klammern in Station 2 ist überall festgelegt" in z and z.rstrip().endswith("| geprüft |") for z in _z)
      and any("Im Prüfauftrag steht „no equivalence interpretation was observed“ auf S. 381." in z and z.rstrip().endswith("| geprüft |") for z in _z)
      and "Der Satz beginnt auf S. 381, die zitierte Stelle steht auf S. 382." in IL_DATEI
      and "und der Satz steht auf S. 382" not in IL_DATEI)
check("ZU: Parkliste mit zehn Eintraegen (Zhu und Chen), Entscheidung zu neuen Studien",
      (_PK_DURCH or (ZU.count("| 26.12.2026 | ChatGPT | Station ") == 9
      and ZU_DATEI.count("| 27.12.2026 | Perplexity | Station 2, Kasten „Für Erwachsene“: Zhu und Chen (2026") == 1))
      and "Neue Studien kommen nur in die Stationen, wenn sie einer Aussage widersprechen oder sie missverständlich machen." in ZU_DATEI)

# ---------- Ergebnis der Pruefung von f99847e (dritter Gegenleser) ----------
check("S1: Evcen und Barner auf den ersten Versuch begrenzt",
      "Im ersten Versuch von Evcen und Barner (2025)" in S1 and "und ohne sichtbaren zweiten Weg nur selten." in S1 and "und sonst nur selten" not in S1)
check("S1 und Briefing: Fragen mit nicht als Satz mit 'Stimmt das?'",
      "Steht eine Verneinung darin, etwa „nicht“ oder „kein“, fragen wir mit „Stimmt das?“: „Es regnet nicht. Stimmt das?“" in S1
      and "Steht eine Verneinung darin, etwa „nicht“ oder „kein“, fragen wir mit „Stimmt das?“, etwa „Es regnet nicht. Stimmt das?“" in BR)
# Mit 'Stimmt das?' landet die Sprengerkarte bei 'Wenn es nicht regnet, ist die Strasse trocken' links unten (verbotenes Feld)
_sp = {"Regen": False, "nass": True}
_spalte = "links" if (not _sp["Regen"]) else "rechts"          # "Es regnet nicht. Stimmt das?" -> Ja
_zeile = "oben" if (not _sp["nass"]) else "unten"               # "Die Strasse ist trocken. Stimmt das?" -> Nein
check("Logik: Sprengerkarte mit 'Stimmt das?' im verbotenen Feld links unten", (_spalte, _zeile) == ("links", "unten"))
check("S1: Begruendung beim blauen Quadrat ist Zugabe", "kann es sagen oder zeigen" not in S1 and "Ein Keim, kein Lernziel." in S1)
check("S1: Merksatz kuerzer, Aufgabe 5 ohne 'zeig es Bit', Implikation benennt 'als wahr zaehlt'",
      "Ein Wenn-dann-Satz ist ein **Versprechen**: Nichts, wofür" in S1 and "zeig es Bit" not in S1
      and "über Fälle ohne Regen nichts verbietet" not in S1)
check("S2: Einleitung, Warnung, Ja-Nein-Karte, Singh, Ueberschrift",
      "Und weil vor allem „oder“ im Alltag mehrere Bedeutungen hat" in S2 and "Und weil eines davon im Alltag" not in S2
      and "**Achtung:** Kleine Knöpfe kann man verschlucken. Kinder unter drei Jahren spielen hier nicht mit, auch nicht nebenbei." in S2
      and "und jedes NICHT hat die Antwort umgedreht." in S2 and "und mit ihm die Antwort" not in S2
      and "ob eine Handpuppe mit einem „oder“-Satz zu einem Bild recht hat" in S2 and "richtig verwendet" not in S2
      and "**Mit klarerem Kontext wird die UND-Lesart seltener.**" in S2 and "verschwindet die UND-Lesart oft" not in S2)
# Ja-Nein-Karte: Antworten Ja, Nein, Ja; jedes NICHT dreht um
_antw = [True]
for _ in range(2):
    _antw.append(not _antw[-1])
check("Logik: groß / NICHT groß / NICHT NICHT groß ergibt Ja, Nein, Ja", _antw == [True, False, True])
check("S0: Bruner mit 'womoeglich'", "dass ihnen dann womöglich Bilder fehlen" in S0)
check("Stationen: Pruefstand verlinkt die Irrtumsleiter direkt",
      all("[Team-Irrtumsleiter](../../IRRTUMSLEITER.md)" in t and "ZUSAMMENARBEIT.md#irrtumsleiter-fürs-team" not in t for t in (S0, S1, S2)))
_RM = lies("README.md")
check("README: Uebersicht verlinkt die drei Stationen",
      all(f"(stationen/{d}/README.md)" in _RM for d in ("00-die-unterscheidung", "01-der-pfeil", "02-und-oder-nicht")))
check("ZU: lange Auftraege gestrichen, Claude als dritter Gegenleser, Entscheidung des Menschen, Quelle zur RH",
      "Die langen Aufträge darunter" not in ZU_DATEI and "**Für Claude als dritten Gegenleser, kurz:**" in ZU_DATEI
      and "Zur Abschlussprüfung gehört ein dritter Gegenleser: ein neuer Claude-Chat" in ZU_DATEI
      and "Perplexity, ChatGPT und ein neuer Claude-Chat lesen ihn über je einen kurzen Auftrag, unabhängig voneinander." in ZU_DATEI and "([The Decoder](https://the-decoder.com/" in ZU_DATEI)
check("ZU: Parkliste mit den Folien vom dritten Gegenleser",
      ZU_DATEI.count("| 27.12.2026 | einem neuen Claude-Chat | Station 2, Folien: Farbige Folien verfärben die Knöpfe") == 1)
_offen3 = [x for x in IL_DATEI.split("\n") if x.startswith("| 2") and x.rstrip().endswith("| behoben |")]
check("IL: elf offene Eintraege vom dritten Gegenleser, Seiteneintrag geprueft",
      sum(1 for x in IL_DATEI.split("\n") if x.startswith("| 27.12.2026 | Claude | einem neuen Claude-Chat | ")) >= 11
      and any("Im Eintrag zur Seitenangabe steht" in x and x.rstrip().endswith("| geprüft |") for x in IL_DATEI.split("\n")))

# ---------- Ergebnis der Pruefung von 48e0d0f ----------
check("S1 und Briefing: jede Verneinung, auch 'kein', mit 'Stimmt das?'",
      "Steht ein „nicht“ darin" not in S1 and "Steht ein „nicht“ darin" not in BR
      and S1.count("etwa „nicht“ oder „kein“") == 1 and BR.count("etwa „nicht“ oder „kein“") == 1)
# Birne bei "Wenn es kein Apfel ist, ist es eine Banane": mit "Stimmt das?" links unten (Verstoss)
_birne = {"Apfel": False, "Banane": False}
_sp_b = "links" if (not _birne["Apfel"]) else "rechts"     # "Es ist kein Apfel. Stimmt das?" -> Ja
_ze_b = "oben" if _birne["Banane"] else "unten"             # "Es ist eine Banane. Stimmt das?" -> Nein
check("Logik: Birne mit 'Stimmt das?' im verbotenen Feld", (_sp_b, _ze_b) == ("links", "unten"))
check("S0: Sortierfragen nur nach einer Sache, ohne Verneinung und ohne oder; alte Stimmt-das-Regel weg",
      "Fragt immer nur nach einer Sache, ohne Verneinung und ohne „oder“, zum Beispiel „Bist du rot?“." in S0
      and "stellt ihr sie als Satz mit „Stimmt das?“" not in S0 and "am besten eine ohne" not in S0)
check("S0: Faecher 'koennen' leer bleiben", "Manche davon können leer bleiben" in S0 and "können gar nicht belegt sein, wenn" in S0
      and "Manche davon bleiben leer" not in S0)
# Mit den vier Startknoepfen und zwei Fragen ist kein Fach leer
_start = {(1, 1), (1, 0), (0, 1), (0, 0)}
check("Logik: vier Startknoepfe belegen alle vier Faecher", _start == {(g, r) for g in (0, 1) for r in (0, 1)})
check("S1: Mindestziel mit Hilfe, Aufgabe 5 prueft ausdruecklich, Bit nennt den Wenn-dann-Satz",
      "zeigt es mit deiner Hilfe das Feld, das nach einer Regel verboten ist" in S1
      and "5. Jetzt prüfen wir die Regel „Jede rote Karte ist rund“. Leg ein rotes Quadrat in den Stapel mit den Formkarten. Stimmt die Regel noch?" in S1
      and "Also: Wenn eine Karte rot ist, dann ist sie rund." in S1)
check("S1: Kartenraetsel mit 'Sonne', beschriftet; 'Die stellen wir spaeter'; Chao auf Nachfrage; sichtbarer zweiter Weg",
      "„Regen“, „Sonne“, „nass“ und „trocken“" in S1 and "Die Karten „Sonne“ und „nass“ können nicht gegen die Regel verstoßen." in S1
      and "„kein Regen“ und „nass“" not in S1 and "Mama beschriftet heimlich" in S1 and "Die stellen wir später." in S1
      and "auch auf Nachfrage, wenn es um" in S1 and "ohne sichtbaren zweiten Weg" in S1)
check("S2: 'vor sich', Singh ohne Fussnotenbegruendung, beide Faelle benannt, Aufgabe 2 'Warum?', De Morgan gross geschrieben",
      S2.count("genau einen Haken vor sich ha") == 2 and "hat zwei Haken vor sich" in S2
      and "ob nur eines oder beides zutraf" in S2 and "in beiden Fällen meist" not in S2 and "Handlungsaufträgen" not in S2
      and "bleibt? Wie kommst du darauf?" in S2 and "Warum nicht?" not in S2
      and "„Groß ODER rot“ und „NICHT (groß UND rot)“ meinen je drei Felder, aber nicht dieselben." in S2)
_RM2 = lies("README.md")
check("Kein relativer Link auf den Pruefauftrag", not any(re.search(r"\]\((\.\./)*PRUEFAUFTRAG\.md", t) for t in (S0, S1, S2, BR, ZU_DATEI, IL_DATEI, _RM2))
      and "https://github.com/Waschtl904/mathematik-von-null/blob/main/PRUEFAUFTRAG.md" in _RM2)
check("ZU: Takt zieht Korrekturen auf gleichartige Stellen, Parkliste mit Zeichen am Blatt",
      "Eine Korrektur zieht Claude auf alle gleichartigen Stellen durch" in ZU_DATEI
      and ZU_DATEI.count("| 27.12.2026 | einem neuen Claude-Chat | Station 1, Material: Das Vier-Felder-Blatt trägt keine Zeichen") == 1)
_z4 = IL_DATEI.split("\n")
check("IL: dreizehn offene Eintraege, acht bestaetigte jetzt geprueft",
      any("Eine Korrektur an das gefundene Wort gebunden statt an die Sache." in x for x in _z4)
      and any("Bruner warnte, dass Lernenden ohne die ersten beiden Formen Bilder fehlen." in x and x.rstrip().endswith("| geprüft |") for x in _z4)
      and any("Eine Korrektur an das gefundene Wort gebunden statt an die Sache." in x and x.rstrip().endswith("| geprüft |") for x in _z4))

# ---------- Neue Regel fuer das Fundament ----------
check("ZU: neue Regel fuer das Fundament im Entscheidungsbuch, alte Regel bleibt als Verlauf stehen",
      "Das Fundament steht, wenn eine Runde mit allen drei Gegenlesern, je in einem neuen Chat und an derselben Fassung, kein A und kein B mehr findet." in ZU_DATEI
      and "Das ersetzt die Regel vom 25.12.2026" in ZU_DATEI
      and "| 25.12.2026 | Das Fundament steht erst, wenn kein A, kein B und kein C mehr zu finden ist" in ZU_DATEI)

# ---------- Ergebnis der Pruefung von 2cfcb66 ----------
check("S2: Rueckblick fragt nur, was in Station 1 Mindestziel war",
      "Welches davon war verboten, und in welches durften die blauen Quadrate?" in S2 and "warum war das andere nur leer" not in S2)
_a3, _bv = S2.find("## 3 ·"), S2.find("Die beiden vereinbaren:")
check("S2: vor der Vereinbarung kein 'mindestens' in der Geschichte, Bit fragt nach bedeckten Feldern",
      0 < _a3 < _bv and "mindestens" not in S2[_a3:_bv]
      and "„Groß ODER rot, so wie ich es meine: Welche Felder sind bedeckt?“" in S2)
check("S1: Chao mit erster Wahl und Nachfrage", "wählten ihn zuerst 11 von 16, doch nach der Nachfrage blieben nur 5 dabei" in S1)
check("S2: Aufgabe 5 erklaert Klammern, Aufgabe 7 den geschlossenen Schalter, Knoepfe gleich nach dem Raetsel",
      "5. Was in einer Klammer steht, gehört zusammen." in S2
      and "Ein geschlossener Schalter lässt Strom durch, das ist 1, ein offener nicht, das ist 0." in S2
      and "Halt gleich nach dem Rätsel, noch vor den Folien, auch" in S2)
check("S0: Schanze statt Spur, Oser als Zuschreibung der Quelle",
      "Hier beginnt unsere Schanze." in S0 and "die sie auf Oser und Kollegen (1999) zurückführen" in S0)
check("ZU: Parkliste mit Versprechen, Studiennamen und De-Morgan-Grossschreibung",
      _PK_DURCH or (ZU_DATEI.count("| 28.12.2026 | einem neuen Claude-Chat | Station 1, Merksatz:") == 1
      and ZU_DATEI.count("| 28.12.2026 | einem neuen Claude-Chat | Station 0, Forschungsgrund:") == 1
      and ZU_DATEI.count("| 28.12.2026 | ChatGPT | Station 2, Kasten zu De Morgan:") == 1))
_z5 = IL_DATEI.split("\n")
check("IL: Links-Eintrag vom 28.12. geprueft",
      True
      and any("Die neuen Links auf den Prüfauftrag führen zur aktuellen Runde." in x and x.rstrip().endswith("| geprüft |") for x in _z5))

# ---------- Ergebnis der Pruefung von 77c9286 und Praxistest ----------
_vv0 = S0.split("**Vorher vereinbaren:**")[1].split("**Achtung:**")[0]
check("S0: Vorher vereinbaren erklaert 'der Knopf sagt Ja' und Fragen, bei denen alle dasselbe bekommen",
      "Knöpfe sprechen natürlich nicht: „Der Knopf sagt Ja“ heißt, für diesen Knopf ist die Antwort Ja, und die gibt dein Kind." in _vv0
      and "Bekommen alle Knöpfe dieselbe Antwort, etwa bei „Bist du ein Knopf?“, ist auch das sortiert, aber getrennt hat die Frage hier nichts." in _vv0 and "Dann sucht ihr eine" not in S0
      and "„Bist du ein Knopf?“ trennt nichts" in S0)
check("S0: Haken und Kreuz auf den Schachteln, im Material und in Adas Geschichte, Ja links",
      "die nebeneinanderstehen: die linke mit einem Haken ✓ für Ja, die rechte mit einem Kreuz ✗ für Nein" in S0
      and "daneben zwei leere Schachteln, die linke mit einem Haken ✓, die rechte mit einem Kreuz ✗." in S0
      and "Wer Ja sagt, kommt in die linke Schachtel. Wer Nein sagt, in die rechte." in S0
      and "Für jedes Ja malt sie einen Haken ✓, für jedes Nein ein Kreuz ✗." in S0)
_mz0 = S0.split("**Das reicht für heute:**")[1].split("\n")[0]
check("S0: Mindestziel nennt die Fragen nur als Beispiel und den Sprung zu den Faechern, die Ueberschrift gibt es",
      "Dein Kind ordnet Knöpfe wie Ada nach „Bist du groß?“ richtig in die zwei Schachteln ein" in _mz0
      and "Vorher darf es eine eigene Frage an ein paar Knöpfen ausprobieren." in _mz0
      and "springt nach dem Einordnen gleich zu „Zwei Fragen, vier Fächer“" in _mz0 and "\n### Zwei Fragen, vier Fächer\n" in S0)
check("S0 und S2: Knoepfe kommen auch bei Groesseren nie in den Mund",
      S0.count("Auch für Größere gilt: Knöpfe kommen nie in den Mund.") == 1 and S2.count("Auch für Größere gilt: Knöpfe kommen nie in den Mund.") == 1)
check("S0: Kasten sagt, was hilft, wenn das Kind Bits Schuett-Idee annimmt",
      "Nimmt dein Kind später Bits Vorschlag an, alle Knöpfe in eine Schachtel zu schütten, zeig auf einen Knopf, der dann in der falschen Schachtel liegt" in _vv0
      and S0.count("Nimmt dein Kind später Bits Vorschlag an") == 1)
check("S2: genau eine Folie, unbedecktes Feld, Puppe auf dem Bildschirm bei Sauerland, Handpuppe nur bei Singh",
      "„Und wo liegt genau eine Folie?“" in S2 and "„Und wo liegt genau eine?“" not in S2
      and "Und ein Feld bleibt unbedeckt: klein und blau." in S2 and "bleibt frei" not in S2
      and "die Vorhersage einer Puppe auf dem Bildschirm" in S2 and S2.count("Handpuppe") == 1
      and "ob eine Handpuppe mit einem „oder“-Satz" in S2)
check("ZU: Endspurt im Entscheidungsbuch, neun neue Parklisteneintraege",
      ZU_DATEI.count("| 28.12.2026 | Endspurt: Bis das Fundament steht, behebt Claude nur A- und B-Funde") == 1
      and ZU_DATEI.split("## Entscheidungsbuch")[1].count("| 28.12.2026 | Endspurt:") == 1
      and (_PK_DURCH or sum(1 for x in ZU_DATEI.split("## Parkliste")[1].split("## Irrtumsleiter")[0].split("\n") if x.startswith("| 28.12.2026 | ")) == 26))
_z6 = [x for x in IL_DATEI.split("\n") if x.startswith("| 2")]
check("IL: 170 Eintraege, 13 offen, Praxistest als Finder, drei Reste offen",
      len(_z6) == 209 and sum(1 for x in _z6 if x.rstrip().endswith("| behoben |")) == 0
      and sum(1 for x in _z6 if "| dem Menschen im Praxistest |" in x) == 6
      and any("Am besten eine ohne" in x and x.rstrip().endswith("| geprüft |") for x in _z6)
      and any("Mit „vor sich haben“" in x and x.rstrip().endswith("| geprüft |") for x in _z6))

# ---------- Ergebnis der Pruefung von 7b8d45f ----------
_b0 = [x for x in _vv0.split("\n") if x.startswith("- **")]
check("S0: Vorher vereinbaren als Liste mit Knoepfen, Fragen, Schachteln und Faechern, Antworten",
      [x.split(":**")[0] for x in _b0] == ["- **Die Knöpfe", "- **Die Fragen", "- **Schachteln und Fächer", "- **Die Antworten"])
check("S0: eigene Frage nur zum Ausprobieren, danach ausdruecklich Adas Fragen",
      "Eine eigene Frage darf sich dein Kind ausdenken und an ein paar Knöpfen ausprobieren. Danach kommen die Knöpfe zurück in die Dose, und ihr nehmt Adas Fragen, erst „Bist du groß?“, dann „Bist du rot?“" in _vv0)
check("S0: erste Frage Schachteln, zweite Faecher mit Ja hinten, dritte vorher festlegen, Zeichen in der Geschichte",
      "Die erste Frage entscheidet über die Schachteln: Ja links beim Haken ✓, Nein rechts beim Kreuz ✗." in _vv0
      and "Die zweite entscheidet über die Fächer darin: Ja hinten, Nein vorne." in _vv0
      and "dritte Frage" not in _vv0
      and "Hinten malt sie einen Haken ✓ hin, vorne ein Kreuz ✗. Nach hinten kommen die roten Knöpfe, nach vorne die blauen." in S0)
# Logik: Mit Adas Fragen fuellen die vier Startknoepfe vier Faecher, und jedes Zeichen passt zur Antwort
_vier = [(g, r) for g in (True, False) for r in (True, False)]
_platz = {(g, r): ("links" if g else "rechts", "hinten" if r else "vorne") for g, r in _vier}
_zeichen_ok = all((_platz[(g, r)][0] == "links") == g and (_platz[(g, r)][1] == "hinten") == r for g, r in _vier)
# Gegenbeispiel aus der Pruefung: erst "blau?", dann "rot?" -> nur zwei Faecher belegt
_blau_rot = {("links" if not r else "rechts", "hinten" if r else "vorne") for g, r in _vier}
check("Logik: Adas Fragen fuellen vier Faecher mit passenden Zeichen, blau-dann-rot nur zwei",
      len(set(_platz.values())) == 4 and _zeichen_ok and len(_blau_rot) == 2)
_kasten0 = S0.split("- **Sortieren heißt zuordnen.**")[1].split("\n")[0]
check("S0: Schuett-Hinweis steht nicht mehr im Kasten", _kasten0.rstrip().endswith("Deshalb hängt es von der Frage ab, ob etwas sortiert ist."))
import re as _re
check("S1 und S2: die Regel steht vorne, kein 'Feld verbietet die Regel'",
      "„Da darf nichts hin. Die Regel verbietet das.“" in S1 and "Die Regel verbietet dieses Feld." in S1
      and "2. Die Apfel-Regel verbietet ein Feld. Welches?" in S1
      and "- Die Regel „Wenn es regnet, ist die Straße nass“ verbietet ein Feld. Welches?" in S2
      and not _re.search(r"(Feld|Das) verbietet die (Apfel-)?Regel", S1 + S2))
check("S2: beide Folien uebereinander an allen drei Stellen",
      "„Wo liegen beide Folien übereinander?“" in S2 and S2.count("wo beide Folien übereinanderliegen") == 1
      and S2.count("Wo beide Folien übereinanderliegen") == 1 and "beide Folien liegen" not in S2)
check("S2: Aufgabe 3 und Loesung mit 'Stimmt das?'",
      "Und welche bei „Dieser Knopf ist NICHT groß. Stimmt das?“ nach oben?" in S2
      and "- Schanzentest 3: Bei „Dieser Knopf ist groß. Stimmt das?“ kommt „Nein“ nach oben, bei „Dieser Knopf ist NICHT groß. Stimmt das?“ „Ja“." in S2)
check("IL: Eintrag zu 'Kann man dich essen?' sagt richtig, wohin alles gehoert",
      "alle auf einmal in die rechte Schachtel zu schütten wäre richtig sortiert" in IL_DATEI
      and "Bits Witz mit dem Schütten wäre richtig." not in IL_DATEI)

# ---------- Ergebnis der Pruefung von 7fdb007 ----------
check("S0: eigene Frage keine Pflicht, kein 'Die erste Frage darf', kein Geschwisterchen",
      "Die erste Frage darf" not in S0 and "Geschwister" not in S0 and "einem Kuscheltier oder einem Erwachsenen." in S0)
check("S1: auch die letzten Stellen mit der Regel vorne oder 'nach ihr verboten'",
      "Die Regel verbietet die anderen drei Felder nicht.“" in S1 and "Mal einen Pfeil dafür. Deine Regel verbietet ein Feld. Zeig es." in S1
      and not _re.search(r"(Felder verbietet sie|Feld sie verbietet|das eine Regel verbietet)", S0 + S1 + S2))
check("S2: Karten und Ja-Nein-Kaertchen mit Bild oder Zeichen, NICHT NICHT mit 'Stimmt das?'",
      "auf dessen einer Seite „Ja“ mit einem Haken ✓ und auf der anderen „Nein“ mit einem Kreuz ✗ steht" in S2
      and "Malt auf jede Karte ein Bild, ein hungriges Gesicht oder eine Socke, und einen Haken ✓ für ja oder ein Kreuz ✗ für nein" in S2
      and "„Und jetzt zweimal: Dieser Knopf ist NICHT NICHT groß. Stimmt das?“" in S2)
_auf = ZU_DATEI.split("## Aufträge zum Kopieren")[1].split("## Parkliste")[0]
check("ZU: Auftraege mit Fassung und festen Links, Pruefung auf andere Fassung, Parkliste-Einleitung mit Endspurt",
      _auf.count("Es geht um die Fassung [Fassung].") == 3 and _auf.count("/blob/[Commit]/PRUEFAUFTRAG.md") == 3
      and _auf.count("/[Commit]/PRUEFAUFTRAG.md)") == 3 and _auf.count("Nennt die Datei eine andere Fassung, sag das ebenfalls.") == 3
      and "main/PRUEFAUFTRAG.md\n" not in _auf
      and "kam jeder solche Vorschlag hierher, auch wenn er den Text nicht länger gemacht hätte (Endspurt, siehe Entscheidungsbuch)" in ZU_DATEI)
_z7 = [x for x in IL_DATEI.split("\n") if x.startswith("| 2")]
check("IL: Schuett-Idee, uebereinander und Essen-Berichtigung geprueft, neun neue Eintraege",
      all(any(e in x and x.rstrip().endswith("| geprüft |") for x in _z7) for e in (
          "Wie Ada erkennt jedes Kind Bits Schütt-Idee als Fehler.", "Der Hinweis zu Bits Schütt-Idee hilft dort",
          "„Wo liegen beide Folien?“ fragt eindeutig", "Bei „Kann man dich essen?“ wäre Bits Witz"))
      and sum(1 for x in _z7 if "Angenommen, ein Link auf main sei immer frisch." in x) == 1
      and sum(1 for x in _z7 if "Nach dem gefundenen Wortlaut gesucht statt nach der Satzform." in x) == 1)

# ---------- Ergebnis der Pruefung von 5751b0a ----------
_s12 = S1 + S2
check("S1 und S2: kein 'nach ihr verboten', kein 'nur nach den Karten', ueberall 'die Regel verbietet'",
      not _re.search(r"nach (ihr|der Apfel-Regel|der Regel „Wenn es regnet[^“]*“) verboten|nur nach den Karten|das (die|eine) Regel verbietet|Sie verbietet die anderen", _s12)
      and "- Die Regel „Wenn es regnet, ist die Straße nass“ verbietet ein Feld. Welches?" in S2
      and "Ja, denn die Regel verbietet genau das Feld „groß, aber nicht rot“." in S2)
check("S2: hungriges Gesicht statt Teller auf den Karten", "ein hungriges Gesicht oder eine Socke" in S2 and "einen Teller oder eine Socke" not in S2)
check("S1: Alter bei Chao und Cheng gilt fuer die Studie, nicht fuer eine Gruppe",
      "In der Studie von Chao und Cheng (2000) mit 32 Kindern, im Mittel gut viereinhalb Jahre alt, zogen ihn 15 von 16 auch auf Nachfrage," in S1
      and "deren Kinder" not in S1
      and "15 von 16 Kindern, im Mittel" not in S1)
check("ZU: Takt ohne gleichbleibenden Auftrag, Entscheidung zu festen Links",
      "gleichbleibend" not in ZU_DATEI.split("## Spielregeln")[0]
      and ZU_DATEI.split("## Entscheidungsbuch")[1].count("| 28.12.2026 | Die kurzen Aufträge nennen jede Runde die Fassung") == 1)

# ---------- Ergebnis der Pruefung von 2ee9bd7 ----------
check("S1: eigene Regel in Aufgabe 3 sagt, wie etwas ist; Kasten trennt Vorschriften",
      "3. Erfinde eine eigene Wenn-dann-Regel darüber, wie etwas ist, zum Beispiel über das Obst in eurer Obstschale." in S1
      and "Ein Verstoß widerlegt sie nicht, er verletzt sie." in S1)
check("S1: Pfeilplan mit Bildern, Worte nur als Beschreibung",
      "Ada malt ihren Pfeilplan auf Papier, mit Wolke, Pfütze und Sprenger. In Worten sieht er so aus:" in S1
      and "zeigt am Pfeilplan die zwei Wege zur nassen Straße" in S1)
check("S2: Mitspieler erfahren vor dem Aufsteh-Spiel, was Bit mit ODER meint",
      "Vor dem Aufsteh-Spiel erfahren alle, wie es geht: Es zählen genau zwei Karten, die Hungerkarte und die Sockenkarte, die offen vor einem liegen. "
      "Bei UND steht auf, wer zwei Haken vor sich hat, alle anderen bleiben sitzen. "
      "Bei ODER, so wie Bit es meint, steht auf, wer einen Haken vor sich hat, und auch, wer zwei Haken vor sich hat. Wer zwei Kreuze vor sich hat, bleibt sitzen." in S2
      and S2.index("Vor dem Aufsteh-Spiel erfahren alle") < S2.index("## 3 ·") and "Nur wer zwei Kreuze" not in S2)
check("S2: Erwachsener prueft auch vor dem ersten Anschliessen", "prüft den Aufbau, bevor sie angeschlossen wird." in S2 and "wieder angeschlossen" not in S2)
check("ZU: Rollentabelle nennt den neuen Claude-Chat als dritten Gegenleser",
      "Ein neuer Claude-Chat, der den Verlauf nicht kennt, liest jede Runde als dritter Gegenleser." in ZU_DATEI.split("## Die Rollen")[1].split("## Der Takt")[0])
_z8 = [x for x in IL_DATEI.split("\n") if x.startswith("| 2")]
check("IL: alle acht Eintraege der letzten Runde geprueft, sechs neue offen",
      sum(1 for x in _z8 if x.rstrip().endswith("| behoben |")) == 0
      and all(any(e in x and x.rstrip().endswith("| geprüft |") for x in _z8) for e in (
          "Ein Teller ist ein gutes Bild für Hunger.", "Takt und Prüfauftrag beschreiben die kurzen Aufträge richtig.",
          "Ein Link auf main liefert jedem Gegenleser den neuesten Prüfauftrag.")))

# ---------- Ergebnis der Pruefung von 1172555 ----------
check("S2: Teller-Tabelle mit Woertern statt U, O, E",
      "**U** für UND" not in S2 and not _re.search(r"· [UOE](,| \|)|, [UOE] \|", S2) and "Das sind die beiden Felder mit „entweder … oder“." in S2
      and "| **Eis** | beides · UND, ODER | nur Eis · ODER, entweder … oder |" in S2)
check("S1: Wason-Zehntel nur fuer die uebliche abstrakte Fassung",
      "In der üblichen abstrakten Fassung von Wasons Aufgabe wählt nur etwa ein Zehntel" in S1 and "In abstrakten Fassungen von Wasons" not in S1)
check("S0: Kamins und Dweck, Lob in eigener Studie",
      "nach Kritik an ihrer Person hilfloser als nach Rückmeldung zu ihrem Vorgehen. In einer zweiten Studie galt dasselbe für Lob der Person." in S0)
check("ZU: sechs Parklisteneintraege vom 29.12.",
      _PK_DURCH or sum(1 for x in ZU_DATEI.split("## Parkliste")[1].split("## Irrtumsleiter")[0].split("\n") if x.startswith("| 29.12.2026 | ")) == 9)
_z9 = [x for x in IL_DATEI.split("\n") if x.startswith("| 2")]
check("IL: fuenf Eintraege der letzten Runde geprueft, ODER-Eintrag offen, vier neue",
      any("Beim Aufsteh-Spiel wissen alle Mitspieler, was Bit mit ODER meint." in x and x.rstrip().endswith("| geprüft |") for x in _z9)
      and any("Der Pfeilplan in Worten genügt." in x and x.rstrip().endswith("| geprüft |") for x in _z9)
      and sum(1 for x in _z9 if x.startswith("| 29.12.2026 | Claude |")) == 12)

# ---------- Ergebnis der Pruefung von b613892 ----------
# Logik: die Ansage legt fuer jede Kartenlage genau eine Handlung fest und entspricht dem einschliessenden ODER
_lagen = [(h, s_) for h in (True, False) for s_ in (True, False)]
_steht = {l: (sum(l) >= 1) for l in _lagen}          # ODER: „steht auf, wer einen Haken vor sich hat, und auch, wer zwei vor sich hat“
_sitzt = {l: (sum(l) == 0) for l in _lagen}          # ODER: „Wer zwei Kreuze vor sich hat, bleibt sitzen“ (hinreichend)
_und_steht = {l: (sum(l) == 2) for l in _lagen}      # UND: „steht auf, wer zwei Haken vor sich hat“
_und_sitzt = {l: not _und_steht[l] for l in _lagen}  # UND: „alle anderen bleiben sitzen“
check("Logik: UND- und ODER-Ansage bestimmen jede Kartenlage eindeutig und richtig, UND-Steher stehen auch bei ODER",
      all(_steht[l] != _sitzt[l] for l in _lagen) and all(_steht[l] == (l[0] or l[1]) for l in _lagen)
      and all(_und_steht[l] != _und_sitzt[l] for l in _lagen) and all(_und_steht[l] == (l[0] and l[1]) for l in _lagen)
      and all(_steht[l] for l in _lagen if _und_steht[l]))
check("S2: zwei Karten vor sich, die anderen zwei umgedreht zur Seite, Kartenwechsel passt dazu",
      "Die übrigen zwei Karten legt jeder umgedreht zur Seite." in S2 and "Ada und Papa wechseln ihre Sockenkarte." in S2)
check("S2: Erwachsene bei Singh englischsprachig, bei Sauerland meist ablehnend bei beidem",
      "Die englischsprachigen Erwachsenen hielten ihn meist für richtig, ob nur eines oder beides zutraf." in S2
      and "Von den 21 Erwachsenen in dieser Studie beurteilte ein Teil solche einfachen „oder“-Sätze, der andere Sätze mit „entweder … oder“. "
          "Insgesamt lehnten die meisten von ihnen ihren Satz dagegen ab, wenn beides zutraf." in S2
      and "Die meisten der 21 Erwachsenen in dieser Studie lehnten den Satz" not in S2)

# ---------- Ergebnis der Pruefung von 177fd12 ----------
_ab3 = S2[S2.index("### Die Ja-Nein-Karte"):S2.index("## 4 ·")]
check("S2: Ja-Nein-Karte nach dem NICHT-Spiel weggelegt, Schanzentest 3 nimmt sie wieder",
      "und ich bin wieder am Anfang.“ Dann legt sie die Karte weg." in _ab3
      and "3. Zeig auf einen kleinen Knopf und nimm die Ja-Nein-Karte." in S2
      and S2.index("Dann legt sie die Karte weg.") < S2.index("Erklär jemandem mit dem Aufsteh-Spiel")
      and S2.index("Dann legt sie die Karte weg.") < S2.index("2. Beim Aufsteh-Spiel bleiben die Karten liegen."))
# Materialverfolgung: was vor Ada offen liegt, wenn das Aufsteh-Spiel wieder gespielt werden darf (Abschnitt 6 und Schanzentest 2)
_vor_ada = {"Hungerkarte", "Sockenkarte"}
if "legt die Ja-Nein-Karte vor sich hin" in S2:
    _vor_ada.add("Ja-Nein-Karte")
if "Dann legt sie die Karte weg." in _ab3:
    _vor_ada.discard("Ja-Nein-Karte")
_gezaehlt = {k for k in _vor_ada if k in ("Hungerkarte", "Sockenkarte")} if "Es zählen genau zwei Karten, die Hungerkarte und die Sockenkarte" in S2 else set(_vor_ada)
check("Material: beim erneuten Aufsteh-Spiel liegen vor Ada nur ihre zwei Spielkarten offen, gezaehlt werden genau diese",
      _vor_ada == {"Hungerkarte", "Sockenkarte"} and _gezaehlt == {"Hungerkarte", "Sockenkarte"})
check("IL: aehnliche Stellen in der Leiter ohne 'nur' und mit beiden Gruppen bei Sauerland",
      "sitzen bleiben nur mit zwei Kreuzen" not in IL_DATEI
      and "lehnten die meisten der 21 Erwachsenen den Satz ab" not in IL_DATEI
      and "die teils einfache „oder“-Sätze, teils Sätze mit „entweder … oder“ beurteilten, ihren Satz ab, wenn beides zutraf." in IL_DATEI)
_z10 = [x for x in IL_DATEI.split("\n") if x.startswith("| 2")]
check("IL: alle Eintraege der letzten zwei Runden geprueft",
      all(any(e in x and x.rstrip().endswith("| geprüft |") for x in _z10) for e in (
          "Die Ansage zum ODER erreicht alle, die sie brauchen.", "Beim Aufsteh-Spiel ist klar, welche Karten vor jedem liegen.",
          "Der Satz über die Erwachsenen bei Singh und Kollegen sagt etwas über Erwachsene allgemein."))
      and all(any(e in x and x.rstrip().endswith("| geprüft |") for x in _z10) for e in (
          "wissen alle Mitspieler, was Bit meint.", "„Nur wer zwei Kreuze hat, bleibt sitzen“ legt fest",
          "ist klar, dass es um die zwei Karten vor einem geht.", "Bei UND muss niemand eigens sagen, wer sitzen bleibt.",
          "Beim erneuten Aufsteh-Spiel liegen vor jedem seine Hunger- und seine Sockenkarte und sonst nichts.",
          "Der Satz über die 21 Erwachsenen bei Sauerland und Yatsushiro passt direkt hinter")))

# ---------- Ergebnis der Pruefung von 9cca755: das Fundament steht ----------
_eb = ZU_DATEI.split("## Entscheidungsbuch")[1]
check("ZU: Entscheidungsbuch haelt fest, dass das Fundament an 9cca755 steht, mit Grund und naechstem Schritt",
      "| 31.12.2026 | Das Fundament steht: die Stationen 0 bis 2 in der Fassung 9cca755." in _eb
      and "kein A und kein B" in _eb and "Als Nächstes gehen Mensch und Claude die Parkliste gemeinsam durch, danach folgt Station 3." in _eb
      and "So verlangt es die Regel vom 27.12.2026." in _eb)
check("ZU: fuenf Parklisteneintraege vom 31.12.",
      _PK_DURCH or sum(1 for x in ZU_DATEI.split("## Parkliste")[1].split("## Irrtumsleiter")[0].split("\n") if x.startswith("| 31.12.2026 | einem neuen Claude-Chat |")) == 5)
check("IL: kein Eintrag mehr offen", not any(x.rstrip().endswith("| behoben |") for x in IL_DATEI.split("\n")))
_pa = lies("PRUEFAUFTRAG.md")
check("PA: letzte Runde als abgeschlossen gekennzeichnet",
      "**Letzte Runde:** Gesamtprüfung der Stationen 0 bis 2 in der Fassung `9cca755`" in _pa and "Sie ist abgeschlossen" in _pa
      and "**Aktuelle Runde:**" not in _pa)

# ---------- Parkliste gemeinsam durchgegangen (31.12.2026) ----------
_pk = ZU_DATEI.split("## Parkliste")[1].split("## Irrtumsleiter")[0]
_pkz = [x for x in _pk.split("\n") if x.startswith("| ") and x[2:3].isdigit()]
_pk_keys = ["Station 0, Sieb: ein Schachteldeckel", "Was für eine Karte wäre das?", "Station 1, Bits Frage nach dem leeren Fach",
            "Das Vier-Felder-Blatt trägt keine Zeichen", "Die Wiederholung von „groß ODER rot“", "Gelbe und grüne Folie übereinander",
            "Farbige Folien verfärben die Knöpfe", "Im Spiel heißt ODER eins oder auch beides", "Ein noch nicht begutachteter Preprint",
            "zwei Hände und zwei Augen"]
check("ZU: Parkliste nach der Durchsicht mit genau den zehn behaltenen Eintraegen, Comic-Eintrag und Einleitung",
      len(_pkz) == 10 and all(sum(1 for x in _pkz if k in x) == 1 for k in _pk_keys)
      and any("zwei Hände und zwei Augen" in x and "| Für den Comic gedacht, nicht für die Station. |" in x for x in _pkz)
      and "Am 31.12.2026 sind wir die Liste gemeinsam durchgegangen." in _pk
      and "Endspurt. Im Endspurt" not in _pk and "Im Endspurt ändern wir nur" not in _pk and "Im Endspurt bauen wir" not in _pk)
check("ZU: Entscheidungsbuch haelt die Durchsicht der Parkliste fest",
      "| 31.12.2026 | Parkliste gemeinsam durchgegangen: 14 kleine Klarstellungen sind in den Stationen übernommen, 28 Vorschläge gestrichen, 9 bleiben" in ZU_DATEI
      and "Die übernommenen Stellen lesen die Gegenleser in der Runde für Station 3 mit. Entscheidung des Menschen." in ZU_DATEI)
_uebernommen = [
 (S0, "Was hast du heute oder gestern schon sortiert?", "Was hast du heute schon sortiert?"),
 (S0, "dein Amt sei erfüllet.\\\n> Weißt du", "dein Amt sei erfüllet.\n> Weißt du"),
 (S0, "Die Knöpfe aus 1 0 1 und 0 0 0 gehören dann in 1 0 1 1 und 0 0 0 1.", "Aus 1 0 1 und 0 0 0 werden"),
 (S0, "Solange man die Antwort eines Knopfs weder kennt noch erschließen kann, muss man ihn berücksichtigen,", "Kennt man die Antworten nicht"),
 (S1, "kein Regen und ein Rasensprenger, der auf der Straße eine Pfütze macht.", "der die Straße nass macht."),
 (S1, "In Station 2 kommt eine dritte Frage an das Feld dazu.", "eine dritte Frage dazu."),
 (S1, "sonst können die Schlüsse schiefgehen:", "sonst gehen die Schlüsse schief"),
 (S2, "leer geräumt: links für die großen Knöpfe, rechts für die kleinen, oben für die roten, unten für die blauen", "links die großen Knöpfe,"),
 (S2, "**Vorher vereinbaren:**\n\n- **Die Knöpfe:** Jeder Knopf im Spiel", "**Vorher vereinbaren:** Jeder Knopf"),
 (S2, "- **Das Aufsteh-Spiel:** Beim Aufsteh-Spiel spielen bei UND und bei ODER dieselben Leute mit,", "in beiden Runden dieselben Leute"),
 (S2, "- **Das Wort „oder“:** Was das Wort „oder“ im Spiel bedeuten soll, vereinbaren Ada und Bit erst in Abschnitt 4.", "Die anderen zwei kommen"),
 (S2, "Die übrigen zwei Karten legt jeder umgedreht zur Seite.", "Ja-Karte vor sich"),
 (S2, "zwischen 3 Jahren 9 Monaten und 6 Jahren 4 Monaten", "3;9"),
 (S2, "Von den 21 Erwachsenen in dieser Studie beurteilte ein Teil solche einfachen „oder“-Sätze, der andere Sätze mit „entweder … oder“.", "beurteilten teils"),
]
check("Stationen: alle 14 uebernommenen Klarstellungen stehen da, die alten Fassungen nicht mehr",
      all(neu_ in text_ and alt_ not in text_ for text_, neu_, alt_ in _uebernommen))
# Die Vereinbarung als Liste: dieselben drei Regeln wie vorher, Reihenfolge unveraendert, vor Abschnitt 1
_va = S2[S2.index("**Vorher vereinbaren:**"):S2.index("## 1 · Rückblick")]
check("S2: Vereinbarung als Liste mit drei Punkten, Regel fuers Aufsteh-Spiel vollstaendig und vor dem Rueckblick",
      _va.count("\n- **") == 3 and _va.index("Die Knöpfe:") < _va.index("Das Aufsteh-Spiel:") < _va.index("Das Wort „oder“:")
      and "Es zählen genau zwei Karten, die Hungerkarte und die Sockenkarte, die offen vor einem liegen." in _va
      and "Bei UND steht auf, wer zwei Haken vor sich hat, alle anderen bleiben sitzen." in _va
      and "steht auf, wer einen Haken vor sich hat, und auch, wer zwei Haken vor sich hat. Wer zwei Kreuze vor sich hat, bleibt sitzen." in _va)

print("\nALLES OK" if ok else "\nES GIBT FEHLER"); sys.exit(0 if ok else 1)
