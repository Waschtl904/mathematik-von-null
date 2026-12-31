"""Legt PRUEFAUFTRAG.md fuer eine Runde an.

Aufruf aus dem Ordner des Repos:
    python3 -I werkzeuge/pruefauftrag.py . VOLLER_SHA KURZ_ALT DATUM ["Beschreibung der Runde"]
VOLLER_SHA ist die Fassung, die geprueft wird, KURZ_ALT die zuletzt gepruefte Fassung, DATUM etwa 31.12.2026.
Ohne Beschreibung heisst die Runde "Gesamtpruefung der Stationen 0 bis N". Die Stationen liest das Skript
aus dem Ordner stationen. Die offenen Eintraege der Irrtumsleiter (Stand „behoben“) uebernimmt es aus
IRRTUMSLEITER.md, damit niemand die lange Datei ganz lesen muss. Es schreibt PRUEFAUFTRAG.md neu.
"""
import glob
import os
import sys

if len(sys.argv) not in (5, 6):
    print(__doc__)
    sys.exit(1)
R, SHA, ALT, DATUM = sys.argv[1:5]
KURZ = SHA[:7]
STATIONEN = sorted(os.path.relpath(p, R).replace(os.sep, "/") for p in glob.glob(os.path.join(R, "stationen", "*", "README.md")))
NUMMERN = [int(p.split("/")[1][:2]) for p in STATIONEN]
RUNDE = sys.argv[5] if len(sys.argv) == 6 else f"Gesamtprüfung der Stationen {NUMMERN[0]} bis {NUMMERN[-1]}"
RAW = f"https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/{SHA}"
STATIONSLISTE = "\n".join(f"- {RAW}/{p}" for p in STATIONEN)

il = open(os.path.join(R, "IRRTUMSLEITER.md"), encoding="utf-8").read().split("\n")
kopf = [z for z in il if z.startswith("| Datum | Wer irrte |")]
offen = [z for z in il if z.startswith("| 2") and z.rstrip().endswith("| behoben |")]
if len(kopf) != 1:
    print("NICHTS GESCHRIEBEN: Tabellenkopf der Irrtumsleiter nicht eindeutig")
    sys.exit(1)
if offen:
    offene_tabelle = "\n".join([kopf[0], "|---|---|---|---|---|---|---|"] + offen)
else:
    offene_tabelle = "Zurzeit gibt es keine offenen Einträge."

QUELLEN = ("- Gauffroy & Barrouillet (2014), Station 1: Die Angaben stehen im verlinkten Volltext auf S. 378 "
           "(21 Kinder der 3. Klasse, im Mittel 8,4 Jahre), in Tabelle 2 auf S. 380 (Erwachsene im eingeschränkten Kontext, "
           "Fall „nicht A, aber B“: 0 wahr, 38 unentschieden, 62 falsch, in Prozent der Antworten) und im Absatz auf S. 381–382 "
           "(„no equivalence interpretation was observed“). Claude hat diese Stellen am 26.12.2026 dort gefunden.")
if any(p.startswith("stationen/03-") for p in STATIONEN):
    QUELLEN += ("\n- Station 3, gefunden von Claude am 31.12.2026: Feigenson, Dehaene & Spelke (2004) nennen die Verhältnisse 1:2, 2:3 und 7:8 "
                "auf S. 308, die Obergrenze von drei bei Babys auf S. 310 und das verbale Zählen auf S. 312. Xu & Spelke (2000): je 16 Babys, "
                "8 gegen 16 in Experiment 1, 8 gegen 12 in Experiment 2. Sarnecka & Carey (2008): Alter 2;11 bis 4;3, im Mittel 3;8, auf S. 19 "
                "des verlinkten Manuskripts. Frank, Fedorenko & Gibson (2008): 20 Erwachsene, 94 Prozent beim Eins-zu-eins-Abgleich und "
                "47 Prozent bei der Aufgabe mit dem Becher, im Artikel „nuts-in-a-can“ genannt. Trick & Pylyshyn (1994): Grenzen und Millisekunden "
                "in der Zusammenfassung. Soylu, Lester & Newman (2018): früher Fingergebrauch hilft auf S. 115, funktionelle Verbindung auf S. 120. "
                "McGarrigle & Donaldson (1974): Zahlen aus der Zusammenfassung bei Simply Psychology, das Original lag nicht vor.")

auftrag = f"""# Prüfauftrag

Hier steht der Auftrag für die aktuelle Prüfrunde. Claude erneuert ihn vor jeder Runde und lädt ihn zusammen mit den Stationen hoch. Die Gegenleser bekommen vom Menschen nur einen kurzen Auftrag, der hierher verweist. Er steht in [ZUSAMMENARBEIT.md](ZUSAMMENARBEIT.md#aufträge-zum-kopieren).

**Aktuelle Runde:** {RUNDE} in der Fassung `{KURZ}`, bereitgestellt am {DATUM}.

## Was du liest

Lies genau diese Fassung, auch wenn es auf `main` schon eine neuere gibt.

Briefing und Spielregeln, mit Parkliste und Entscheidungsbuch:
- {RAW}/BRIEFING.md
- {RAW}/ZUSAMMENARBEIT.md

Die Stationen:
{STATIONSLISTE}

Die Irrtumsleiter steht in einer eigenen Datei und ist lang. Für diesen Auftrag brauchst du daraus nur die offenen Einträge, die unten stehen. Die ganze Leiter: {RAW}/IRRTUMSLEITER.md

Was sich seit der letzten Prüfung geändert hat: https://github.com/Waschtl904/mathematik-von-null/compare/{ALT}...{KURZ}

Falls die Raw-Links nicht gehen: Das Repo ist öffentlich, github.com/Waschtl904/mathematik-von-null. Öffne dort die Fassung `{KURZ}`.

## Auftrag für Perplexity

Du bist Faktenprüfer. Prüfe in den Kästen „Für Erwachsene“ jede Behauptung und jede Quelle. Stimmen Zitate, Jahreszahlen, Studiendetails und Zuschreibungen? Belegen die Quellen wirklich, was behauptet wird? Gibt es neuere Forschung, die widerspricht? Forschung, die eine Aussage nur stützt oder ergänzt, nehmen wir laut Entscheidungsbuch nicht auf.

## Auftrag für ChatGPT

Du bist Mathe-Gegenleser. Prüfe alle Stationen dieser Runde auf mathematische und logische Fehler, auch in Geschichten, Rätseln, Schanzentests und Lösungen. Prüfe, ob das Vier-Felder-Blatt und die drei Fragen an ein Feld (leer, verboten, nicht gemeint) überall gleich verwendet werden. Prüfe, ob die Mindestziele („Das reicht für heute“) zu Adas Alter passen.

## Auftrag für Claude

Du bist dritter Gegenleser. Die Stationen hat ein anderer Claude-Chat geschrieben. Lies sie wie fremde Arbeit, streng und ohne Rücksicht. Führ beide Aufträge oben aus, den für Perplexity und den für ChatGPT. Wo du Code ausführen kannst, rechne die Aufgaben und Lösungen nach, statt sie nur zu lesen. Reichen deine Webabrufe nicht für alles, nenne, was offen bleibt.

## Kernauftrag für alle Gegenleser

- Such zu jedem Satz, jeder Aufgabe und jeder Lösung eine erlaubte Lage, in der sie nicht stimmen. Ein Fund braucht keine Quelle, ein Gegenbeispiel genügt.
- Verfolg das Material Schritt für Schritt durch jede Station: Was liegt wo, was wird weggenommen oder verschoben, und welche späteren Aufgaben setzen noch den alten Aufbau voraus?
- Prüf jede geänderte Stelle in allen erlaubten Lagen, nicht nur daraufhin, ob der alte Fehler weg ist. Welche Stellen das sind, zeigen der Vergleichslink und die offenen Einträge der Irrtumsleiter unten.

## Offene Einträge der Irrtumsleiter

Diese Einträge haben den Stand „behoben“: korrigiert, aber noch nicht gegengelesen. Alle übrigen Einträge sind schon geprüft und gehören nicht zum Auftrag. Claudes Prüfskripte liegen im Ordner werkzeuge. Bei einem Eintrag über sie prüfst du vor allem, ob die Stationen selbst stimmen.

{offene_tabelle}

## Hinweise zur Quellenprüfung

{QUELLEN}

## Regeln für alle Gegenleser

- Nenn am Anfang deiner Antwort die Fassung, die du gelesen hast, und ob du in einem neuen Chat prüfst oder in einem, in dem du schon früher geprüft hast.
- Sei streng. Lob hilft uns nicht, gefundene Fehler schon.
- Wenn du einen Link nicht öffnen kannst, sag das ausdrücklich, statt zu raten.
- Schreib die Geschichten nicht um, mach nur Vorschläge.
- Was im Entscheidungsbuch entschieden ist oder auf der Parkliste steht, zählt nicht als Fund, außer es ist sachlich falsch.
- Antworte als Tabelle mit den Spalten Stelle (mit Stationsnummer), Schwere, Problem, Vorschlag, Beleg. Schwere A heißt falsch oder widersprüchlich, B missverständlich, C Verbesserungsvorschlag.
- Nenne alles, was du findest, die schwersten zuerst. Findest du nichts, schreib das ausdrücklich.
- Schließ mit zwei Angaben: Wie viele A, B und C sind es? Und was ist das größte Risiko für das Fundament?
"""

open(os.path.join(R, "PRUEFAUFTRAG.md"), "w", encoding="utf-8").write(auftrag)
print(f"PRUEFAUFTRAG.md für {KURZ} geschrieben, {len(offen)} offene Einträge übernommen.")
