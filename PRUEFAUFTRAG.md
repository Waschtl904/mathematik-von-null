# Prüfauftrag

Hier steht der Auftrag für die aktuelle Prüfrunde. Claude erneuert ihn vor jeder Runde und lädt ihn zusammen mit den Stationen hoch. Die Gegenleser bekommen vom Menschen nur einen kurzen Auftrag, der hierher verweist. Er steht in [ZUSAMMENARBEIT.md](ZUSAMMENARBEIT.md#aufträge-zum-kopieren).

**Aktuelle Runde:** Gesamtprüfung der Stationen 0 bis 2 in der Fassung `b613892`, bereitgestellt am 29.12.2026.

## Was du liest

Lies genau diese Fassung, auch wenn es auf `main` schon eine neuere gibt.

Briefing und Spielregeln, mit Parkliste und Entscheidungsbuch:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/b6138921077e64bef101dedeb41d1dc239389dcb/BRIEFING.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/b6138921077e64bef101dedeb41d1dc239389dcb/ZUSAMMENARBEIT.md

Die drei Stationen:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/b6138921077e64bef101dedeb41d1dc239389dcb/stationen/00-die-unterscheidung/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/b6138921077e64bef101dedeb41d1dc239389dcb/stationen/01-der-pfeil/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/b6138921077e64bef101dedeb41d1dc239389dcb/stationen/02-und-oder-nicht/README.md

Die Irrtumsleiter steht in einer eigenen Datei und ist lang. Für diesen Auftrag brauchst du daraus nur die offenen Einträge, die unten stehen. Die ganze Leiter: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/b6138921077e64bef101dedeb41d1dc239389dcb/IRRTUMSLEITER.md

Was sich seit der letzten Prüfung geändert hat: https://github.com/Waschtl904/mathematik-von-null/compare/1172555...b613892

Falls die Raw-Links nicht gehen: Das Repo ist öffentlich, github.com/Waschtl904/mathematik-von-null. Öffne dort die Fassung `b613892`.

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

Diese Einträge haben den Stand „behoben“: korrigiert, aber noch nicht gegengelesen. Alle übrigen Einträge sind schon geprüft und gehören nicht zum Auftrag. Claudes Prüfskripte liegen nicht im Repo. Bei einem Eintrag über sie prüfst du, ob die Stationen selbst stimmen.

| Datum | Wer irrte | Gefunden von | Was ich dachte | Was wirklich war | Warum | Stand |
|---|---|---|---|---|---|---|
| 28.12.2026 | Claude | einem neuen Claude-Chat | Beim Aufsteh-Spiel wissen alle Mitspieler, was Bit mit ODER meint. | Das wusste nur, wer bei den Folien dabei war, vereinbart wird es erst später. Versteht Papa „entweder … oder“ und bleibt mit zwei Haken sitzen, kann bei UND einer aufstehen und bei ODER keiner. Jetzt erfahren die anderen Mitspieler es vorher. | Eine Szene nur aus der Sicht des Kindes gelesen, nicht aus der Sicht der anderen Mitspieler. | behoben |
| 29.12.2026 | Claude | einem neuen Claude-Chat und ChatGPT | Mit „Bei ODER steht auch auf, wer zwei Haken vor sich hat“ wissen alle Mitspieler, was Bit meint. | Der Satz schloss nur „entweder … oder“ aus. Wer „oder“ wie „und“ versteht, blieb mit einem Haken sitzen. Jetzt steht der ganze Fall da: aufstehen mit einem oder zwei Haken, sitzen bleiben nur mit zwei Kreuzen. | Wieder nur die zuletzt gefundene Lesart ausgeschlossen, statt alle Fälle festzulegen. | behoben |
| 29.12.2026 | Claude | einem neuen Claude-Chat | „In abstrakten Fassungen wählt nur etwa ein Zehntel richtig“ gibt Sperber und Kollegen richtig wieder. | Das Zehntel gilt für die übliche abstrakte Fassung. Bei Regeln der Form „Wenn P, dann nicht Q“ wählen laut derselben Quelle etwa 60 Prozent richtig. Jetzt heißt es „in der üblichen abstrakten Fassung“. | Eine Zahl aus der Quelle weiter gefasst, als die Quelle sie meint. | behoben |
| 29.12.2026 | Claude | einem neuen Claude-Chat | Die Buchstaben U, O und E in der Teller-Tabelle sind für Kinder klar. | Neben „Eis“ liest ein Kind E leicht als „Eis“, und O sieht aus wie die 0, die seit Station 0 Nein heißt. Jetzt stehen dort die Wörter. | Abkürzungen benutzt, die neben den Wörtern der Geschichte etwas anderes heißen. | behoben |
| 29.12.2026 | Claude | einem neuen Claude-Chat | Bei Kamins und Dweck gilt die Angabe „Fünf- bis Sechsjährige“ auch für die Studie zum Lob. | Die Zusammenfassung nennt das Alter nur bei der Studie zur Kritik. Jetzt steht das Lob in einem eigenen Satz über eine zweite Studie. | Zwei Studien in einem Satz zusammengezogen. | behoben |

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
