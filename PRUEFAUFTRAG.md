# Prüfauftrag

Hier steht der Auftrag für die aktuelle Prüfrunde. Claude erneuert ihn vor jeder Runde und lädt ihn zusammen mit den Stationen hoch. Die Gegenleser bekommen vom Menschen nur einen kurzen Auftrag, der hierher verweist. Er steht in [ZUSAMMENARBEIT.md](ZUSAMMENARBEIT.md#aufträge-zum-kopieren).

**Letzte Runde:** Gesamtprüfung der Stationen 0 bis 2 in der Fassung `9cca755`, bereitgestellt am 29.12.2026. Sie ist abgeschlossen: Keiner der drei Gegenleser fand ein A oder ein B, das Fundament steht (siehe Entscheidungsbuch vom 31.12.2026). Die offenen Einträge unten sind inzwischen geprüft. Eine neue Runde gibt es erst mit Station 3.

## Was du liest

Lies genau diese Fassung, auch wenn es auf `main` schon eine neuere gibt.

Briefing und Spielregeln, mit Parkliste und Entscheidungsbuch:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/9cca7557826850e2ab267e25723694497c0a5a5a/BRIEFING.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/9cca7557826850e2ab267e25723694497c0a5a5a/ZUSAMMENARBEIT.md

Die drei Stationen:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/9cca7557826850e2ab267e25723694497c0a5a5a/stationen/00-die-unterscheidung/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/9cca7557826850e2ab267e25723694497c0a5a5a/stationen/01-der-pfeil/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/9cca7557826850e2ab267e25723694497c0a5a5a/stationen/02-und-oder-nicht/README.md

Die Irrtumsleiter steht in einer eigenen Datei und ist lang. Für diesen Auftrag brauchst du daraus nur die offenen Einträge, die unten stehen. Die ganze Leiter: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/9cca7557826850e2ab267e25723694497c0a5a5a/IRRTUMSLEITER.md

Was sich seit der letzten Prüfung geändert hat: https://github.com/Waschtl904/mathematik-von-null/compare/177fd12...9cca755

Falls die Raw-Links nicht gehen: Das Repo ist öffentlich, github.com/Waschtl904/mathematik-von-null. Öffne dort die Fassung `9cca755`.

## Auftrag für Perplexity

Du bist Faktenprüfer. Prüfe in den Kästen „Für Erwachsene“ jede Behauptung und jede Quelle. Stimmen Zitate, Jahreszahlen, Studiendetails und Zuschreibungen? Belegen die Quellen wirklich, was behauptet wird? Gibt es neuere Forschung, die widerspricht? Forschung, die eine Aussage nur stützt oder ergänzt, nehmen wir laut Entscheidungsbuch nicht auf.

## Auftrag für ChatGPT

Du bist Mathe-Gegenleser. Prüfe alle drei Stationen auf mathematische und logische Fehler, auch in Geschichten, Rätseln, Schanzentests und Lösungen. Prüfe, ob das Vier-Felder-Blatt und die drei Fragen an ein Feld (leer, verboten, nicht gemeint) überall gleich verwendet werden. Prüfe, ob die Mindestziele („Das reicht für heute“) zu Adas Alter passen.

## Auftrag für Claude

Du bist dritter Gegenleser. Die Stationen hat ein anderer Claude-Chat geschrieben. Lies sie wie fremde Arbeit, streng und ohne Rücksicht. Führ beide Aufträge oben aus, den für Perplexity und den für ChatGPT. Wo du Code ausführen kannst, rechne die Aufgaben und Lösungen nach, statt sie nur zu lesen. Reichen deine Webabrufe nicht für alles, nenne, was offen bleibt.

## Kernauftrag für alle Gegenleser

- Such zu jedem Satz, jeder Aufgabe und jeder Lösung eine erlaubte Lage, in der sie nicht stimmen. Ein Fund braucht keine Quelle, ein Gegenbeispiel genügt.
- Verfolg das Material Schritt für Schritt durch jede Station: Was liegt wo, was wird weggenommen oder verschoben, und welche späteren Aufgaben setzen noch den alten Aufbau voraus?
- Prüf jede geänderte Stelle in allen erlaubten Lagen, nicht nur daraufhin, ob der alte Fehler weg ist. Welche Stellen das sind, zeigen der Vergleichslink und die offenen Einträge der Irrtumsleiter unten.

## Offene Einträge der Irrtumsleiter

Diese Einträge haben den Stand „behoben“: korrigiert, aber noch nicht gegengelesen. Alle übrigen Einträge sind schon geprüft und gehören nicht zum Auftrag. Claudes Prüfskripte lagen in dieser Runde noch nicht im Repo. Bei einem Eintrag über sie prüfst du, ob die Stationen selbst stimmen.

| Datum | Wer irrte | Gefunden von | Was ich dachte | Was wirklich war | Warum | Stand |
|---|---|---|---|---|---|---|
| 29.12.2026 | Claude | einem neuen Claude-Chat und ChatGPT | Mit „Bei ODER steht auch auf, wer zwei Haken vor sich hat“ wissen alle Mitspieler, was Bit meint. | Der Satz schloss nur „entweder … oder“ aus. Wer „oder“ wie „und“ versteht, blieb mit einem Haken sitzen. Jetzt steht der ganze Fall da: aufstehen mit einem oder zwei Haken, sitzen bleiben mit zwei Kreuzen. | Wieder nur die zuletzt gefundene Lesart ausgeschlossen, statt alle Fälle festzulegen. | behoben |
| 29.12.2026 | Claude | ChatGPT | „Nur wer zwei Kreuze hat, bleibt sitzen“ legt fest, was mit zwei Kreuzen geschieht. | Der Satz sagt nur: Wer sitzen bleibt, hat zwei Kreuze. Dass man mit zwei Kreuzen sitzen bleibt, sagt er nicht, also hätte Papa mit zwei Kreuzen aufstehen dürfen. Jetzt heißt es „Wer zwei Kreuze hat, bleibt sitzen“. | Ausgerechnet „nur“ falsch gesetzt, also genau den Unterschied zwischen „wenn“ und „nur wenn“ übersehen, um den es in Station 1 geht. | behoben |
| 29.12.2026 | Claude | einem neuen Claude-Chat | In „und auch, wer zwei hat“ und „Wer zwei Kreuze hat, bleibt sitzen“ ist klar, dass es um die zwei Karten vor einem geht. | Jeder hat vier Karten, also immer zwei Haken und zwei Kreuze. Wörtlich hätte jeder zugleich aufstehen und sitzen bleiben sollen. Jetzt legt die Vereinbarung fest, welche zwei Karten zählen, und jede Regel sagt „vor sich“. | Die übrigen Karten zur Seite gelegt, aber nicht jeden Satz der Ansage daraufhin gelesen, ob er sie noch mitzählt. | behoben |
| 29.12.2026 | Claude | ChatGPT | Bei UND muss niemand eigens sagen, wer sitzen bleibt. | „Steht auf, wer … UND …“ sagt bloß, wer aufsteht. Dass alle anderen sitzen bleiben, braucht aber die Lösung zum Schanzentest 2. Jetzt steht in der Vereinbarung: Bei UND steht auf, wer zwei Haken vor sich hat, alle anderen bleiben sitzen. | Bei ODER beide Richtungen ausgeschrieben, bei UND nicht, weil es selbstverständlich schien. | behoben |
| 29.12.2026 | Claude | ChatGPT und einem neuen Claude-Chat | Beim erneuten Aufsteh-Spiel liegen vor jedem seine Hunger- und seine Sockenkarte und sonst nichts. | Die Ja-Nein-Karte aus Abschnitt 3 blieb mit dem Haken nach oben vor Ada liegen und hätte mitgezählt werden können. Jetzt legt Ada sie danach weg, und die Vereinbarung sagt, welche zwei Karten zählen. | Das Material nur innerhalb des Aufsteh-Spiels verfolgt, nicht über die späteren Abschnitte hinweg. | behoben |
| 29.12.2026 | Claude | ChatGPT | Der Satz über die 21 Erwachsenen bei Sauerland und Yatsushiro passt direkt hinter die Zahlen zu einfachen „oder“-Sätzen. | Die Erwachsenen beurteilten teils einfache „oder“-Sätze, teils Sätze mit „entweder … oder“. Die Quelle sagt, dass insgesamt die meisten ablehnten, wenn beides zutraf, aber nicht, wie viele in jeder Gruppe waren. Jetzt steht das so da. | Einen Befund über zwei Gruppen direkt hinter Zahlen zu einer Gruppe gestellt. | behoben |

## Hinweise zur Quellenprüfung

- Gauffroy & Barrouillet (2014), Station 1: Die Angaben stehen im verlinkten Volltext auf S. 378 (21 Kinder der 3. Klasse, im Mittel 8,4 Jahre), in Tabelle 2 auf S. 380 (Erwachsene im eingeschränkten Kontext, Fall „nicht A, aber B“: 0 wahr, 38 unentschieden, 62 falsch, in Prozent der Antworten) und im Absatz auf S. 381–382 („no equivalence interpretation was observed“). Claude hat diese Stellen am 26.12.2026 dort gefunden.

## Regeln für alle Gegenleser

- Nenn am Anfang deiner Antwort die Fassung, die du gelesen hast, und ob du in einem neuen Chat prüfst oder in einem, in dem du schon früher geprüft hast.
- Sei streng. Lob hilft uns nicht, gefundene Fehler schon.
- Wenn du einen Link nicht öffnen kannst, sag das ausdrücklich, statt zu raten.
- Schreib die Geschichten nicht um, mach nur Vorschläge.
- Was im Entscheidungsbuch entschieden ist oder auf der Parkliste steht, zählt nicht als Fund, außer es ist sachlich falsch.
- Antworte als Tabelle mit den Spalten Stelle (mit Stationsnummer), Schwere, Problem, Vorschlag, Beleg. Schwere A heißt falsch oder widersprüchlich, B missverständlich, C Verbesserungsvorschlag.
- Nenne alles, was du findest, die schwersten zuerst. Findest du nichts, schreib das ausdrücklich.
- Schließ mit zwei Angaben: Wie viele A, B und C sind es? Und was ist das größte Risiko für das Fundament?
