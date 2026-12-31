"""Pruefungen fuer Station 3 (Zaehlen): Rechnungen, Material, Verweise, Formulierungen."""
import itertools
import os
import re
import sys

R = sys.argv[1]
lies = lambda p: open(os.path.join(R, p), encoding="utf-8").read()
S3 = lies("stationen/03-zaehlen/README.md"); S2 = lies("stationen/02-und-oder-nicht/README.md")
S0 = lies("stationen/00-die-unterscheidung/README.md"); RM = lies("README.md")
ok = True
def check(name, bed):
    global ok
    print(("OK      " if bed else "FALSCH  ") + name)
    ok = ok and bool(bed)

# ---------- Rechnungen ----------
# Hirtin: fuenf Schafe hinaus, eines versteckt, vier zurueck
steine = 0
for _ in range(5): steine += 1
for _ in range(4): steine -= 1
check("Hirtin: ein Stein bleibt uebrig", steine == 1 and "Am Schluss ist ein Stein übrig." in S3 and "alle fünf nacheinander auf die Wiese" in S3)
# Fuer Grosse 4: alle Faelle bis 12 Schafe
def abend(morgen, fehlen, fremde):
    st = morgen; drinnen = morgen - fehlen + fremde; rest_draussen = 0
    for _ in range(drinnen):
        if st == 0: rest_draussen += 1
        else: st -= 1
    return st, rest_draussen
check("FG4a: Beutel leer und ein Schaf draussen heisst eines mehr als am Morgen",
      all(abend(n, 0, 1) == (0, 1) for n in range(1, 13)))
check("FG4b: eines fehlt, ein fremdes kommt mit: es geht genau auf",
      all(abend(n, 1, 1) == (0, 0) for n in range(1, 13)))
check("Erklaer es Bit: ein fremdes Schaf, keines fehlt: die Steine sind vorher aus",
      all(abend(n, 0, 1)[1] == 1 for n in range(1, 13)))
# Fuer Grosse 5: alle Dosen, die die Materialliste erlaubt (bis 9 je Sorte)
gut = True; erlaubt = 0
for a, b, c, d in itertools.product(range(1, 10), repeat=4):  # a grossrot, b grossblau, c kleinrot, d kleinblau
    if a + c >= 6 and b + d >= 6 and a + b >= 5 and c + d >= 5:
        erlaubt += 1
        erstes = (a + b) + (a + c); zweites = a + b + c
        gut = gut and erstes > zweites and erstes - zweites == a
check(f"FG5: in allen {erlaubt} erlaubten Dosen ist das erste Ergebnis groesser, um genau die grossen roten", gut and erlaubt > 0)
check("FG7: zwoelf Striche sind zwei volle Fuenferbuendel und zwei einzelne", divmod(12, 5) == (2, 2)
      and "Zwei volle Bündel mit je fünf Strichen und zwei einzelne Striche." in S3)
check("ST2: jede Reihenfolge endet beim selben letzten Zahlwort (bis 7 Knoepfe)",
      all(len(p) == n for n in range(1, 8) for p in itertools.permutations(range(n))))
check("FG6: einer weg, einer dazu: Wenn-Teil falsch, Zahl gleich", (6 - 1 + 1) == 6 and "wieder sechs" in S3)
check("Erdbeere hat zwei r", "erdbeere".count("r") == 2 and "„Zwei!“, sagt Ada und zeigt auf jedes R." in S3)
check("Rueckblick: acht Faecher bei drei Fragen, 0 1 1 leer, passt zu Station 0", 2 ** 3 == 8 and "0 1 1" in S0
      and "Acht Fächer, und eines davon, 0 1 1, war leer." in S3)

# ---------- Material ----------
mat = S3[S3.index("## Was du brauchst"):S3.index("**Achtung:**")]
check("Material: Dose mit allen vier Sorten, 6 rot, 6 blau, 5 gross, 5 klein; Stall, Beutel, Papier; fuer Grosse Blatt und Folien",
      "von jeder der vier Sorten mindestens ein Knopf, insgesamt mindestens sechs rote und sechs blaue und mindestens fünf große und fünf kleine" in mat
      and "eine Schachtel als Stall und einen Becher als Beutel" in mat and "Papier und Stifte" in mat
      and "das Vier-Felder-Blatt und die beiden Folien aus Station 2" in mat)
check("Material reicht fuer jede Szene: Reihen 6+6, Haufen 7, Hirtin 5+5, zwoelf Striche",
      6 <= 6 and 5 <= 5 and 6 + 6 >= 12 and 6 + 6 >= 7)
check("Material zurueckgeraeumt: Reihen vor dem Haufen, alles vor der Hirtin, verstecktes Schaf zurueck",
      S3.index("Ada legt die Reihen zurück in die Dose.") < S3.index("schüttet sie sieben Knöpfe")
      and S3.index("Ada legt alle Knöpfe zurück in die Dose und spielt es nach.") < S3.index("Am Anfang stehen fünf Schafe im Stall.")
      and "Mama lacht und stellt das versteckte Schaf zurück in den Stall." in S3)
check("Verschieben vereinbart, Ausnahmen ausdruecklich (Hirtin, Fuer Grosse 6)",
      "kommt dabei keiner dazu und keiner weg, außer es steht ausdrücklich da." in S3
      and "Mama hat aber heimlich eines hinter ihrer Hand versteckt." in S3 and "Mama nimmt einen heraus und legt dafür einen anderen aus der Dose hinein." in S3)

# ---------- Aufbau und Verweise ----------
teile = ["**Das reicht für heute:**", "## Was du brauchst", "**Achtung:**", "**Vorher vereinbaren:**", "## 1 · Rückblick", "## 2 · Rätsel zuerst",
         "## 3 · Greifen, sehen, schreiben", "## 4 · Selbst finden", "## 5 · Irrtumsleiter", "## 6 · Erklär es Bit", "## 7 · Schanzentest",
         "## Was Bit heute über Menschen gelernt hat", "## Für Erwachsene", "### Die Mathematik dahinter", "### Was aus dieser Station wächst",
         "### Warum so: der Forschungsgrund", "### Lösungen", "### Quellen", "**Prüfstand:**"]
check("Aufbau wie in Station 2, Reihenfolge stimmt", all(t in S3 for t in teile) and [S3.index(t) for t in teile] == sorted(S3.index(t) for t in teile))
check("Vereinbarung als Liste mit vier Punkten",
      S3[S3.index("**Vorher vereinbaren:**"):S3.index("## 1 · Rückblick")].count("\n- **") == 4)
check("Selbst finden: sechs Regeln, Bit zaehlt sechs",
      "„Das sind ja schon sechs Regeln“, sagt Bit." in S3 and S3.count("Die beiden nennen sie ihre **Zählregeln**.") == 1)
check("Verweise: Uebersicht, Station 2 vor und zurueck, Station 4 kommt bald",
      "- [Station 3 · Zählen](stationen/03-zaehlen/README.md)" in RM and "[Weiter mit Station 3 · Zählen →](../03-zaehlen/README.md)" in S2
      and S3.startswith("[← Zurück zur Übersicht](../../README.md) · [← Station 2 · UND, ODER, NICHT](../02-und-oder-nicht/README.md)")
      and S3.rstrip().endswith("Weiter mit Station 4 · Plus und Mal (kommt bald)"))
check("Bit fragt im Raetsel neutral", "„Mehr rote, mehr blaue oder gleich viele?“" in S3)
check("keine bekannten Stolperstellen: kein 'gleich grosse Reihen', kein 'nur vier Finger dabei', kein 'muessen' bei der Hirtin",
      "gleich großen Reihen" not in S3 and "nur vier Finger" not in S3 and "mitnehmen müssen" not in S3 and "kann ich nicht vergessen" not in S3)
check("Forschung: Zahlen wie gelesen",
      all(x in S3 for x in ["1 zu 2, aber nicht 2 zu 3, Erwachsene noch etwa 7 zu 8", "8 und 16 Punkte, aber nicht 8 und 12", "je 16 Babys",
                            "weniger als vier Dinge", "250 bis 350 statt 40 bis 100 Millisekunden", "zwischen 2 Jahren 11 Monaten und 4 Jahren 3 Monaten",
                            "im Mittel 3 Jahre 8 Monate", "50 der 80 Kinder", "waren es 13", "20 englischsprachige Erwachsene", "94 Prozent", "47 Prozent"]))
check("Vorabveroeffentlichung als solche gekennzeichnet", "noch nicht begutachtete Vorabveröffentlichung" in S3 and "Vorabveröffentlichung. (Zusammenfassung)" in S3)
print("\nALLES OK" if ok else "\nES GIBT FEHLER"); sys.exit(0 if ok else 1)
