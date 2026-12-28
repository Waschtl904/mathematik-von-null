# Prüfauftrag

Hier steht der Auftrag für die aktuelle Prüfrunde. Claude erneuert ihn vor jeder Runde und lädt ihn zusammen mit den Stationen hoch. Die Gegenleser bekommen vom Menschen nur einen kurzen Auftrag, der immer gleich bleibt und hierher verweist. Er steht in [ZUSAMMENARBEIT.md](ZUSAMMENARBEIT.md#aufträge-zum-kopieren).

**Aktuelle Runde:** Gesamtprüfung der Stationen 0 bis 2 in der Fassung `7fdb007`, bereitgestellt am 28.12.2026.

## Was du liest

Lies genau diese Fassung, auch wenn es auf `main` schon eine neuere gibt.

Briefing und Spielregeln, mit Parkliste und Entscheidungsbuch:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7fdb0070801e1c57485e4a0d8d7d8c76495ce380/BRIEFING.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7fdb0070801e1c57485e4a0d8d7d8c76495ce380/ZUSAMMENARBEIT.md

Die drei Stationen:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7fdb0070801e1c57485e4a0d8d7d8c76495ce380/stationen/00-die-unterscheidung/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7fdb0070801e1c57485e4a0d8d7d8c76495ce380/stationen/01-der-pfeil/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7fdb0070801e1c57485e4a0d8d7d8c76495ce380/stationen/02-und-oder-nicht/README.md

Die Irrtumsleiter steht in einer eigenen Datei und ist lang. Für diesen Auftrag brauchst du daraus nur die offenen Einträge, die unten stehen. Die ganze Leiter: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/7fdb0070801e1c57485e4a0d8d7d8c76495ce380/IRRTUMSLEITER.md

Was sich seit der letzten Prüfung geändert hat: https://github.com/Waschtl904/mathematik-von-null/compare/7b8d45f...7fdb007

Falls die Raw-Links nicht gehen: Das Repo ist öffentlich, github.com/Waschtl904/mathematik-von-null. Öffne dort die Fassung `7fdb007`.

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
| 28.12.2026 | Claude | dem Menschen im Praxistest | „Linke“ und „rechte Schachtel“ reichen einer Fünfjährigen. | Im Praxistest fragte das Kind, auf welcher Schachtel Nein steht. Jetzt bekommen die Schachteln gleich zu Beginn einen Haken ✓ für Ja und ein Kreuz ✗ für Nein, auch in Adas Geschichte. | Eine Aufgabe nur mit den Augen eines Erwachsenen gelesen. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | Die Frage, die sich ein Kind ausdenkt, trennt die Knöpfe. | Das Kind fragte: „Kann man dich essen?“ Dann bekommen alle Knöpfe Nein, und alle auf einmal in die rechte Schachtel zu schütten wäre richtig sortiert, anders, als Adas Antwort auf Bits Witz nahelegt. Jetzt steht unter „Vorher vereinbaren“, dass ihr dann eine Frage sucht, die trennt. | Nur an die Frage aus der Geschichte gedacht, nicht an die Fragen echter Kinder. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | Wie Ada erkennt jedes Kind Bits Schütt-Idee als Fehler. | Das müde Kind nahm sie einfach an und wollte fernsehen. Jetzt steht im Kasten für Erwachsene, was dann hilft. | Vom Kind in der Geschichte auf jedes Kind geschlossen. | behoben |
| 28.12.2026 | Claude | dem Menschen im Praxistest | Das Mindestziel darf die Sortierfragen vorgeben, und die ganze Dose passt in eine Sitzung. | Das Kind wählte seine Frage selbst, „Bist du blau?“, und die ganze Dose verbrauchte die Geduld, bevor die Fächer drankamen. Jetzt nennt das Mindestziel die Fragen nur als Beispiel und sagt, wann man gleich zu den Fächern springt. | Das Mindestziel nicht gegen die eigene Regel „Das darfst du bestimmen“ geprüft. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat, Perplexity und ChatGPT | Mit frei gewählter erster Frage passt der weitere Aufbau von Station 0. | Fragt das Kind wie im Praxistest „Bist du blau?“, teilt Adas „Bist du rot?“ keine Schachtel, zwei Fächer bleiben leer, und das Verdoppeln ist nicht zu sehen. Auch Sieb, Baum und Adressen setzen Adas Größenfrage voraus. Jetzt probiert das Kind seine eigene Frage an ein paar Knöpfen aus, danach geht es ausdrücklich mit Adas Fragen weiter. | Eine Freiheit eingeführt, ohne zu prüfen, was danach auf der alten Festlegung aufbaut. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Haken und Kreuz auf den Schachteln sind eindeutig. | Sie gelten nur für die erste Frage. Bei „Bist du rot?“ bekommt der kleine rote Knopf Ja und liegt doch in der Schachtel mit dem Kreuz, und welches Fach bei der zweiten Frage Ja ist, stand nirgends. Jetzt entscheidet die erste Frage über die Schachteln und die zweite über die Fächer, Ja hinten, und die Fächer bekommen eigene Zeichen. | Ein Zeichen eingeführt, ohne festzulegen, wofür es gilt. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | „Wo liegen beide Folien?“ fragt eindeutig nach dem doppelt bedeckten Feld. | Man kann auch verstehen: Wo liegt die eine, wo die andere? Dann zeigt das Kind auf drei Felder, also auf ODER. Jetzt heißt es „übereinander“, auch in Adas zwei Sätzen dazu. | Eine Frage nur in der Lesart gelesen, die ich gemeint hatte. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Aufgabe 3 in Station 2 kommt ohne „Stimmt das?“ aus. | Bei „Dieser Knopf ist NICHT groß“ kann ein Kind „Nein“ legen und meinen: Nein, groß ist er nicht. Die Geschichte fragt mit „Stimmt das?“, die Aufgabe tat es nicht. Jetzt steht es in Aufgabe und Lösung. | Eine Vereinbarung in der Geschichte eingehalten, in der Aufgabe dazu nicht. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | „Dieses Feld verbietet die Regel“ ist klar. | „Das Feld“ und „die Regel“ sehen im Wer- und im Wen-Fall gleich aus, also kann man auch verstehen, das Feld verbiete die Regel. Jetzt steht die Regel vorne, an allen vier Stellen in Station 1 und 2. | Einen Satz nach dem Sinn gelesen, den ich kannte, nicht nach der Form, die ein Kind hört. | behoben |
| 28.12.2026 | Claude | ChatGPT und einem neuen Claude-Chat | Bei „Kann man dich essen?“ wäre Bits Witz mit dem Schütten richtig. | Bit will alles in die linke Schachtel schütten, bei lauter Nein gehört aber alles nach rechts. Richtig wäre nur, alles in die rechte zu schütten. Jetzt steht es im Eintrag zum Praxistest so da. | Einen Eintrag über einen Fehler selbst zu ungenau geschrieben. | behoben |
| 28.12.2026 | Claude | einem neuen Claude-Chat | Der Hinweis zu Bits Schütt-Idee hilft dort, wo er im Kasten steht. | Er stand über 140 Zeilen hinter der Szene, im Moment selbst findet ihn kaum jemand. Jetzt steht er unter „Vorher vereinbaren“. | Einen Hinweis dort abgelegt, wo er thematisch passt, nicht dort, wo man ihn braucht. | behoben |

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
