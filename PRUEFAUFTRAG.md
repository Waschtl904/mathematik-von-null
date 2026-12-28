# Prüfauftrag

Hier steht der Auftrag für die aktuelle Prüfrunde. Claude erneuert ihn vor jeder Runde und lädt ihn zusammen mit den Stationen hoch. Die Gegenleser bekommen vom Menschen nur einen kurzen Auftrag, der immer gleich bleibt und hierher verweist. Er steht in [ZUSAMMENARBEIT.md](ZUSAMMENARBEIT.md#aufträge-zum-kopieren).

**Aktuelle Runde:** Gesamtprüfung der Stationen 0 bis 2 in der Fassung `77c9286`, bereitgestellt am 28.12.2026.

## Was du liest

Lies genau diese Fassung, auch wenn es auf `main` schon eine neuere gibt.

Briefing und Spielregeln, mit Parkliste und Entscheidungsbuch:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/77c92867026ff51653049a4e2873079da176172c/BRIEFING.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/77c92867026ff51653049a4e2873079da176172c/ZUSAMMENARBEIT.md

Die drei Stationen:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/77c92867026ff51653049a4e2873079da176172c/stationen/00-die-unterscheidung/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/77c92867026ff51653049a4e2873079da176172c/stationen/01-der-pfeil/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/77c92867026ff51653049a4e2873079da176172c/stationen/02-und-oder-nicht/README.md

Die Irrtumsleiter steht in einer eigenen Datei und ist lang. Für diesen Auftrag brauchst du daraus nur die offenen Einträge, die unten stehen. Die ganze Leiter: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/77c92867026ff51653049a4e2873079da176172c/IRRTUMSLEITER.md

Was sich seit der letzten Prüfung geändert hat: https://github.com/Waschtl904/mathematik-von-null/compare/2cfcb66...77c9286

Falls die Raw-Links nicht gehen: Das Repo ist öffentlich, github.com/Waschtl904/mathematik-von-null. Öffne dort die Fassung `77c9286`.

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
| 27.12.2026 | Claude | einem neuen Claude-Chat | Mit fünf bis sechs kann ein Kind sagen oder zeigen, warum das blaue Quadrat in seinem Feld liegen darf. | Das blaue Quadrat ist der Fall „weder A noch B“, den in unserer Quelle selbst Drittklässler meist für falsch hielten, und der Kasten nennt das Verständnis dafür einen Keim, kein Lernziel. Jetzt ist die Begründung Zugabe. | Ein Mindestziel verschärft, ohne es mit dem eigenen Kasten abzugleichen. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat und ChatGPT | Mit „Stimmt das?“ bei „nicht“ sind Fragen mit Verneinung eindeutig. | Dasselbe passiert bei „kein“: Auf „Ist es kein Apfel?“ antwortet man bei einer Birne meist mit Nein, und die Birne landet im falschen Feld. Jetzt gilt die Regel in Station 1 und im Briefing für jede Verneinung, etwa „nicht“ oder „kein“, und Bit rät in Station 0 zu einer Frage ohne Verneinung. | Eine Korrektur an das gefundene Wort gebunden statt an die Sache. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Mit der Begründung als Zugabe passt das Mindestziel von Station 1 zum Kasten. | Auch das verbotene Feld neben einem erlaubten leeren Feld zu zeigen, verlangt die Unterscheidung beim Fall „weder A noch B“. Jetzt zeigt das Kind es mit Hilfe eines Erwachsenen, wie es der Kasten mit dem angeleiteten Sortieren meint. | Beim Abgleich mit dem Kasten nur den beanstandeten Satz geprüft, nicht das ganze Mindestziel. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | „Genau eine Ja-Karte haben“ ist beim Aufsteh-Spiel eindeutig. | Laut Materialliste hat jede Person zwei Ja-Karten. Gemeint sind die Karten, die vor ihr liegen. Jetzt steht „vor sich haben“, auch in der Lösung. | Die Materialliste beim Formulieren nicht mitgelesen. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat und ChatGPT | Wortwahl und Aufgaben in den Stationen sind fertig. | Kleinere Stellen: „kein Regen“ auf den Rätselkarten enthält das Wort „Regen“, jetzt steht „Sonne“; „Jede rote Karte ist rund“ wurde nie als Wenn-dann-Satz ausgesprochen, jetzt sagt Bit es; der Merksatz ist kürzer; „Warum nicht?“ verriet die Antwort; bei Chao und Cheng fehlte „auch auf Nachfrage“; im Kasten zu De Morgan stand „oder“ klein; „Die stellen wir erst am Ende“ stimmte nicht; „beschreibt“ heißt jetzt „beschriftet“; das Mindestziel von Station 0 sagt „Schachtel“ statt „Fach“; und es heißt „Als es Ada fad wurde“. | Beim Korrigieren nicht jede Stelle so wörtlich gelesen wie ein Kind oder wie Bit. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Wird das Mindestziel von Station 1 leichter, bleibt der Rückblick von Station 2 passend. | Der Rückblick fragte weiter nach der Begründung, die in Station 1 jetzt Zugabe ist. Jetzt fragt er, welches Feld verboten war und wohin die blauen Quadrate durften. | Eine Änderung am Mindestziel nicht bis in den Rückblick der nächsten Station verfolgt. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Der Hinweis „mindestens eine Folie“ ist für Sechsjährige klar. | „Mindestens“ verstehen viele Kinder in diesem Alter noch nicht sicher, und wer nur „eine“ hört, zeigt zwei statt drei Felder. Jetzt fragt Bit: „Welche Felder sind bedeckt?“, und auch Ada sagt es vor der Vereinbarung ohne „mindestens“. | Ein Wort aus der Logik in einen Hinweis für Kinder übernommen. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Mit „auch auf Nachfrage“ beim ersten Wert ist klar, was die Zahlen bei Chao und Cheng zählen. | Auch die 5 von 16 gelten erst nach der Nachfrage, zuerst wählten bei der willkürlichen Festlegung 11 von 16 den richtigen Schluss. Jetzt steht beides da. | Eine Korrektur nur an den ersten von zwei gleichartigen Werten gesetzt. | behoben |
| 28.12.2026 | Claude | ChatGPT | „Am besten eine ohne ‚nicht‘ oder ‚kein‘“ verhindert Fragen mit Verneinung in Station 0. | Der Satz lässt sie weiter zu, und es gibt Verneinungen ohne diese Wörter, etwa „weder … noch“. Jetzt gilt in Station 0 dieselbe Vereinbarung wie in Station 1: Eine Frage mit Verneinung stellen wir als Satz mit „Stimmt das?“. | Eine weiche Empfehlung gegeben statt derselben Vereinbarung wie in den anderen Stationen. | behoben |
| 28.12.2026 | Claude | ChatGPT | Mit „vor sich haben“ ist beim Aufsteh-Spiel klar, welche Karten zu wem gehören. | Tauschen zwei die Plätze, liegen andere Karten vor ihnen, und die Aussage über einzelne Personen stimmt nicht mehr. Jetzt sitzt vor jedem Aufruf jeder wieder an seinem Platz vor seinen Karten. | Eine neue Formulierung nicht gegen alle erlaubten Handgriffe geprüft. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Die übrigen Formulierungen sind fertig. | Kleinere Stellen: „Warum?“ in Aufgabe 2 klang, als ginge es, jetzt heißt es „Wie kommst du darauf?“; die drei weiteren Knöpfe hält man jetzt gleich nach dem Rätsel hoch, noch vor den Folien; Aufgabe 7 sagt, dass ein geschlossener Schalter Strom durchlässt; Aufgabe 5 erklärt die Klammer; im Mindestziel von Station 1 ist alles andere Zugabe; bei De Morgan heißt es „aber nicht dieselben“; Station 0 beginnt mit „unsere Schanze“; und Oser und Kollegen sind als Zuschreibung von Hascher und Hagenauer gekennzeichnet. | Neue Wörter und Hinweise nicht aus der Sicht eines Kindes gelesen, das sie zum ersten Mal hört. | behoben |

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
