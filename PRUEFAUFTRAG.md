# Prüfauftrag

Hier steht der Auftrag für die aktuelle Prüfrunde. Claude erneuert ihn vor jeder Runde und lädt ihn zusammen mit den Stationen hoch. Die Gegenleser bekommen vom Menschen nur einen kurzen Auftrag, der immer gleich bleibt und hierher verweist. Er steht in [ZUSAMMENARBEIT.md](ZUSAMMENARBEIT.md#aufträge-zum-kopieren).

**Aktuelle Runde:** Gesamtprüfung der Stationen 0 bis 2 in der Fassung `7b8d45f`, bereitgestellt am 28.12.2026.

## Was du liest

Lies genau diese Fassung, auch wenn es auf `main` schon eine neuere gibt.

Briefing und Spielregeln, mit Parkliste und Entscheidungsbuch:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7b8d45f590fa1cc66063babab8cd5d7394ab2421/BRIEFING.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7b8d45f590fa1cc66063babab8cd5d7394ab2421/ZUSAMMENARBEIT.md

Die drei Stationen:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7b8d45f590fa1cc66063babab8cd5d7394ab2421/stationen/00-die-unterscheidung/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7b8d45f590fa1cc66063babab8cd5d7394ab2421/stationen/01-der-pfeil/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7b8d45f590fa1cc66063babab8cd5d7394ab2421/stationen/02-und-oder-nicht/README.md

Die Irrtumsleiter steht in einer eigenen Datei und ist lang. Für diesen Auftrag brauchst du daraus nur die offenen Einträge, die unten stehen. Die ganze Leiter: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7b8d45f590fa1cc66063babab8cd5d7394ab2421/IRRTUMSLEITER.md

Was sich seit der letzten Prüfung geändert hat: https://github.com/Waschtl904/mathematik-von-null/compare/77c9286...7b8d45f

Falls die Raw-Links nicht gehen: Das Repo ist öffentlich, github.com/Waschtl904/mathematik-von-null. Öffne dort die Fassung `7b8d45f`.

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
| 28.12.2026 | Claude | einem neuen Claude-Chat | Der Hinweis „mindestens eine Folie“ ist für Sechsjährige klar. | „Mindestens“ verstehen viele Kinder in diesem Alter noch nicht sicher, und wer nur „eine“ hört, zeigt zwei statt drei Felder. Jetzt fragt Bit: „Welche Felder sind bedeckt?“, und auch Ada sagt es vor der Vereinbarung ohne „mindestens“. | Ein Wort aus der Logik in einen Hinweis für Kinder übernommen. | behoben |
| 28.12.2026 | Claude | ChatGPT | „Am besten eine ohne ‚nicht‘ oder ‚kein‘“ verhindert Fragen mit Verneinung in Station 0. | Der Satz lässt sie weiter zu, und es gibt Verneinungen ohne diese Wörter, etwa „weder … noch“. Jetzt gilt in Station 0 dieselbe Vereinbarung wie in Station 1: Eine Frage mit Verneinung stellen wir als Satz mit „Stimmt das?“. | Eine weiche Empfehlung gegeben statt derselben Vereinbarung wie in den anderen Stationen. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Die übrigen Formulierungen sind fertig. | Kleinere Stellen: „Warum?“ in Aufgabe 2 klang, als ginge es, jetzt heißt es „Wie kommst du darauf?“; die drei weiteren Knöpfe hält man jetzt gleich nach dem Rätsel hoch, noch vor den Folien; Aufgabe 7 sagt, dass ein geschlossener Schalter Strom durchlässt; Aufgabe 5 erklärt die Klammer; im Mindestziel von Station 1 ist alles andere Zugabe; bei De Morgan heißt es „aber nicht dieselben“; Station 0 beginnt mit „unsere Schanze“; und Oser und Kollegen sind als Zuschreibung von Hascher und Hagenauer gekennzeichnet. | Neue Wörter und Hinweise nicht aus der Sicht eines Kindes gelesen, das sie zum ersten Mal hört. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Mit „Stimmt das?“ wird in Station 0 jede Sortierfrage mit Verneinung eindeutig. | „Bist du rot oder nicht?“ wird damit zu einem Satz, der immer stimmt, und „Bist du groß oder rot?“ bleibt mehrdeutig. Jetzt gilt in Station 0 eine einfachere Regel: nur nach einer Sache fragen, ohne Verneinung und ohne „oder“. | Eine Regel dreimal nachgebessert, statt sie zu vereinfachen. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Nach der neuen Frage „Welche Felder sind bedeckt?“ bleibt Bits nächste Frage verständlich. | „Und wo liegt genau eine?“ bezog sich auf „Folie“ in der alten Frage, und dieses Wort fehlte jetzt. Jetzt heißt es „genau eine Folie“. | Einen Satz geändert, ohne den nächsten mitzulesen. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Bei Sauerland und Yatsushiro gab eine Handpuppe die Vorhersage ab. | Die Puppe erschien auf einem Bildschirm. Jetzt steht „eine Puppe auf dem Bildschirm“. Bei Singh und Kollegen war es tatsächlich eine Handpuppe. | Vermutlich das Detail aus der Studie von Singh und Kollegen übertragen. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | „Ein Feld bleibt frei“ ist eindeutig. | In dem Feld liegt ein Knopf, nur keine Folie, und „frei“ klingt nach „leer“, also nach dem Wort, das die Stationen sorgfältig von anderen trennen. Jetzt heißt es „unbedeckt“. | Ein Alltagswort nicht gegen die Begriffe der Station geprüft. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | „Linke“ und „rechte Schachtel“ reichen einer Fünfjährigen. | Im Praxistest fragte das Kind, auf welcher Schachtel Nein steht. Jetzt bekommen die Schachteln gleich zu Beginn einen Haken ✓ für Ja und ein Kreuz ✗ für Nein, auch in Adas Geschichte. | Eine Aufgabe nur mit den Augen eines Erwachsenen gelesen. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | Dass „jeder Knopf antwortet“, versteht ein Kind als Spiel. | Das Kind sagte: „Knöpfe können nicht sprechen“, und wusste dann nicht mehr, was es fragen sollte. Jetzt steht unter „Vorher vereinbaren“, dass das Kind für den Knopf antwortet. | Ein Bild benutzt, ohne zu sagen, dass es ein Bild ist. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | Die Frage, die sich ein Kind ausdenkt, trennt die Knöpfe. | Das Kind fragte: „Kann man dich essen?“ Dann bekommen alle Knöpfe Nein, alles liegt sortiert in einer Schachtel, und Bits Witz mit dem Schütten wäre richtig. Jetzt steht unter „Vorher vereinbaren“, dass ihr dann eine Frage sucht, die trennt. | Nur an die Frage aus der Geschichte gedacht, nicht an die Fragen echter Kinder. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | Wie Ada erkennt jedes Kind Bits Schütt-Idee als Fehler. | Das müde Kind nahm sie einfach an und wollte fernsehen. Jetzt steht im Kasten für Erwachsene, was dann hilft. | Vom Kind in der Geschichte auf jedes Kind geschlossen. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | Das Mindestziel darf die Sortierfragen vorgeben, und die ganze Dose passt in eine Sitzung. | Das Kind wählte seine Frage selbst, „Bist du blau?“, und die ganze Dose verbrauchte die Geduld, bevor die Fächer drankamen. Jetzt nennt das Mindestziel die Fragen nur als Beispiel und sagt, wann man gleich zu den Fächern springt. | Das Mindestziel nicht gegen die eigene Regel „Das darfst du bestimmen“ geprüft. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | Die Warnung für Kinder unter drei Jahren genügt. | Das Kind fragte, ob man Knöpfe essen kann. Jetzt steht in Station 0 und 2: Auch für Größere gilt, Knöpfe kommen nie in den Mund. | Sicherheit nur nach dem Alter beurteilt, nicht danach, was Kinder ausprobieren. | behoben |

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
