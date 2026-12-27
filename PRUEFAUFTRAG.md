# Prüfauftrag

Hier steht der Auftrag für die aktuelle Prüfrunde. Claude erneuert ihn vor jeder Runde und lädt ihn zusammen mit den Stationen hoch. Die Gegenleser bekommen vom Menschen nur einen kurzen Auftrag, der immer gleich bleibt und hierher verweist. Er steht in [ZUSAMMENARBEIT.md](ZUSAMMENARBEIT.md#aufträge-zum-kopieren).

**Aktuelle Runde:** Gesamtprüfung der Stationen 0 bis 2 in der Fassung `2cfcb66`, bereitgestellt am 27.12.2026.

## Was du liest

Lies genau diese Fassung, auch wenn es auf `main` schon eine neuere gibt.

Briefing und Spielregeln, mit Parkliste und Entscheidungsbuch:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/2cfcb66136c7873cca92a5f133c284fb439ff0aa/BRIEFING.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/2cfcb66136c7873cca92a5f133c284fb439ff0aa/ZUSAMMENARBEIT.md

Die drei Stationen:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/2cfcb66136c7873cca92a5f133c284fb439ff0aa/stationen/00-die-unterscheidung/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/2cfcb66136c7873cca92a5f133c284fb439ff0aa/stationen/01-der-pfeil/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/2cfcb66136c7873cca92a5f133c284fb439ff0aa/stationen/02-und-oder-nicht/README.md

Die Irrtumsleiter steht in einer eigenen Datei und ist lang. Für diesen Auftrag brauchst du daraus nur die offenen Einträge, die unten stehen. Die ganze Leiter: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/2cfcb66136c7873cca92a5f133c284fb439ff0aa/IRRTUMSLEITER.md

Was sich seit der letzten Prüfung geändert hat: https://github.com/Waschtl904/mathematik-von-null/compare/48e0d0f...2cfcb66

Falls die Raw-Links nicht gehen: Das Repo ist öffentlich, github.com/Waschtl904/mathematik-von-null. Öffne dort die Fassung `2cfcb66`.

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
| 27.12.2026 | Claude | einem neuen Claude-Chat | Eine Frage mit „nicht“ lässt sich auf dem Blatt wie jede andere mit Ja oder Nein beantworten. | Auf „Regnet es nicht?“ antwortet man bei Sonne meist mit Nein, und damit landet etwa die Sprengerkarte bei der Regel „Wenn es nicht regnet, ist die Straße trocken“ im falschen Feld. Jetzt fragen wir in Station 1 und im Briefing wie in Station 2 mit „Stimmt das?“. | Die Logik der Frage geprüft, aber nicht, wie man im Deutschen auf sie antwortet. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Mit fünf bis sechs kann ein Kind sagen oder zeigen, warum das blaue Quadrat in seinem Feld liegen darf. | Das blaue Quadrat ist der Fall „weder A noch B“, den in unserer Quelle selbst Drittklässler meist für falsch hielten, und der Kasten nennt das Verständnis dafür einen Keim, kein Lernziel. Jetzt ist die Begründung Zugabe. | Ein Mindestziel verschärft, ohne es mit dem eigenen Kasten abzugleichen. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Merksatz, Aufgaben und Wege durchs Repo sind fertig. | Der Merksatz in Station 1 war für Fünf- bis Sechsjährige zu verschachtelt, „zeig es Bit“ in Aufgabe 5 geht zu Hause nicht, der Prüfstand führte auf einen Platzhalter, die Übersicht hatte keine Links, und die langen Aufträge in ZUSAMMENARBEIT.md waren veraltet. Alles ist geändert, ohne die Stationen länger zu machen. | Auf den Inhalt geachtet, weniger auf Lesbarkeit und auf die Wege dazwischen. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat und ChatGPT | Mit „Stimmt das?“ bei „nicht“ sind Fragen mit Verneinung eindeutig. | Dasselbe passiert bei „kein“: Auf „Ist es kein Apfel?“ antwortet man bei einer Birne meist mit Nein, und die Birne landet im falschen Feld. Jetzt gilt die Regel in Station 1 und im Briefing für jede Verneinung, etwa „nicht“ oder „kein“, und Bit rät in Station 0 zu einer Frage ohne Verneinung. | Eine Korrektur an das gefundene Wort gebunden statt an die Sache. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Mit der Begründung als Zugabe passt das Mindestziel von Station 1 zum Kasten. | Auch das verbotene Feld neben einem erlaubten leeren Feld zu zeigen, verlangt die Unterscheidung beim Fall „weder A noch B“. Jetzt zeigt das Kind es mit Hilfe eines Erwachsenen, wie es der Kasten mit dem angeleiteten Sortieren meint. | Beim Abgleich mit dem Kasten nur den beanstandeten Satz geprüft, nicht das ganze Mindestziel. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Aufgabe 5 in Station 1 passt zur Vereinbarung über Regeln. | Eine Regel gilt im Spiel, bis wir sie ausdrücklich prüfen. Aufgabe 5 sagte das nicht, und wer der Vereinbarung folgte, durfte das rote Quadrat gar nicht in den Stapel legen. Jetzt beginnt sie mit „Jetzt prüfen wir die Regel“, wie Aufgabe 6 in Station 2. | Eine Korrektur in Station 2 nicht auf die gleiche Aufgabe in Station 1 übertragen. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Von den 2ⁿ Fächern bleiben immer manche leer. | Mit den vier Startknöpfen und zwei Fragen ist kein Fach leer. Jetzt heißt es „können leer bleiben“ und „können gar nicht belegt sein, wenn …“. | Ein Beispiel als allgemeine Aussage formuliert. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | „Genau eine Ja-Karte haben“ ist beim Aufsteh-Spiel eindeutig. | Laut Materialliste hat jede Person zwei Ja-Karten. Gemeint sind die Karten, die vor ihr liegen. Jetzt steht „vor sich haben“, auch in der Lösung. | Die Materialliste beim Formulieren nicht mitgelesen. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat und ChatGPT | „In beiden Fällen“ ist im Satz über die Erwachsenen bei Singh und Kollegen klar. | Vorher war nur ein Fall genannt. Jetzt heißt es „ob nur eines oder beides zutraf“. | Beim Kürzen den Bezug eines Wortes verloren. | behoben |
| 27.12.2026 | Claude | Perplexity | Laut Singh und Kollegen zeigt sich die UND-Lesart bei Handlungsaufträgen weniger deutlich. | Das ist eine Vermutung aus einer Fußnote, die sich auf eine persönliche Mitteilung stützt, kein untersuchter Vergleich. Jetzt ist die Begründung gestrichen, und die Station nennt nur noch ihre eigene Wahl. | Eine Fußnote wie ein Ergebnis gelesen. | behoben |
| 27.12.2026 | Claude | ChatGPT | „Ohne zweiten Weg“ beschreibt den ersten Versuch von Evcen und Barner genau. | Es kann so klingen, als sei ein zweiter Weg ausgeschlossen gewesen. Unterschieden wurde, ob er sichtbar war. Jetzt steht „ohne sichtbaren zweiten Weg“. | Beim Korrigieren die Bedingung „sichtbar“ nicht mitgenommen. | behoben |
| 27.12.2026 | Claude | ChatGPT | Die neuen Links auf den Prüfauftrag führen zur aktuellen Runde. | In der Übersicht und in ZUSAMMENARBEIT.md waren sie relativ und führten in der festgelegten Fassung zum vorigen Auftrag. Jetzt zeigen sie wie der Prüfstand der Stationen auf main. | Denselben Fehler wie beim Prüfstand noch einmal gemacht. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat und ChatGPT | Wortwahl und Aufgaben in den Stationen sind fertig. | Kleinere Stellen: „kein Regen“ auf den Rätselkarten enthält das Wort „Regen“, jetzt steht „Sonne“; „Jede rote Karte ist rund“ wurde nie als Wenn-dann-Satz ausgesprochen, jetzt sagt Bit es; der Merksatz ist kürzer; „Warum nicht?“ verriet die Antwort; bei Chao und Cheng fehlte „auch auf Nachfrage“; im Kasten zu De Morgan stand „oder“ klein; „Die stellen wir erst am Ende“ stimmte nicht; „beschreibt“ heißt jetzt „beschriftet“; das Mindestziel von Station 0 sagt „Schachtel“ statt „Fach“; und es heißt „Als es Ada fad wurde“. | Beim Korrigieren nicht jede Stelle so wörtlich gelesen wie ein Kind oder wie Bit. | behoben |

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
