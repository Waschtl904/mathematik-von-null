# Prüfauftrag

Hier steht der Auftrag für die aktuelle Prüfrunde. Claude erneuert ihn vor jeder Runde und lädt ihn zusammen mit den Stationen hoch. Die Gegenleser bekommen vom Menschen nur einen kurzen Auftrag, der immer gleich bleibt und hierher verweist. Er steht in [ZUSAMMENARBEIT.md](ZUSAMMENARBEIT.md#aufträge-zum-kopieren).

**Aktuelle Runde:** Gesamtprüfung der Stationen 0 bis 2 in der Fassung `48e0d0f`, bereitgestellt am 27.12.2026.

## Was du liest

Lies genau diese Fassung, auch wenn es auf `main` schon eine neuere gibt.

Briefing und Spielregeln, mit Parkliste und Entscheidungsbuch:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/48e0d0f93777e78e209e61206f9e59a0b36392b4/BRIEFING.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/48e0d0f93777e78e209e61206f9e59a0b36392b4/ZUSAMMENARBEIT.md

Die drei Stationen:
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/48e0d0f93777e78e209e61206f9e59a0b36392b4/stationen/00-die-unterscheidung/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/48e0d0f93777e78e209e61206f9e59a0b36392b4/stationen/01-der-pfeil/README.md
- https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/48e0d0f93777e78e209e61206f9e59a0b36392b4/stationen/02-und-oder-nicht/README.md

Die Irrtumsleiter steht in einer eigenen Datei und ist lang. Für diesen Auftrag brauchst du daraus nur die offenen Einträge, die unten stehen. Die ganze Leiter: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/48e0d0f93777e78e209e61206f9e59a0b36392b4/IRRTUMSLEITER.md

Was sich seit der letzten Prüfung geändert hat: https://github.com/Waschtl904/mathematik-von-null/compare/f99847e...48e0d0f

Falls die Raw-Links nicht gehen: Das Repo ist öffentlich, github.com/Waschtl904/mathematik-von-null. Öffne dort die Fassung `48e0d0f`.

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
| 27.12.2026 | Claude | einem neuen Claude-Chat | Bei Evcen und Barner verstanden Kinder „wenn“ ohne sichtbaren zweiten Weg nur selten wörtlich. | Das galt für den ersten Versuch. Im zweiten verstanden sie Sätze, deren Dann-Teil ohnehin gilt, meist wörtlich, und einen zweiten Weg beschreibt die Studie dort nicht. Jetzt steht „Im ersten Versuch“ und „ohne zweiten Weg nur selten“. | Das Ergebnis eines Versuchs als Ergebnis der ganzen Studie geschrieben. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Eine Frage mit „nicht“ lässt sich auf dem Blatt wie jede andere mit Ja oder Nein beantworten. | Auf „Regnet es nicht?“ antwortet man bei Sonne meist mit Nein, und damit landet etwa die Sprengerkarte bei der Regel „Wenn es nicht regnet, ist die Straße trocken“ im falschen Feld. Jetzt fragen wir in Station 1 und im Briefing wie in Station 2 mit „Stimmt das?“. | Die Logik der Frage geprüft, aber nicht, wie man im Deutschen auf sie antwortet. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Mit fünf bis sechs kann ein Kind sagen oder zeigen, warum das blaue Quadrat in seinem Feld liegen darf. | Das blaue Quadrat ist der Fall „weder A noch B“, den in unserer Quelle selbst Drittklässler meist für falsch hielten, und der Kasten nennt das Verständnis dafür einen Keim, kein Lernziel. Jetzt ist die Begründung Zugabe. | Ein Mindestziel verschärft, ohne es mit dem eigenen Kasten abzugleichen. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Bei der Ja-Nein-Karte ändert sich mit jedem Satz auch die Antwort. | Die Antworten lauten Ja, Nein, Ja. Dass die dritte wieder der ersten gleicht, ist gerade die Entdeckung. Jetzt heißt es „jedes NICHT hat die Antwort umgedreht“. | Einen Satz für die Erzählung geschrieben und nicht gegen den Ablauf geprüft. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | An der Implikation wirkt seltsam, dass die Wetterregel über Fälle ohne Regen nichts verbietet. | Seltsam wirkt, dass sie dort als wahr zählt. Die Erwachsenen in unserer Quelle nannten solche Fälle in der uneingeschränkten Fassung meist unentschieden. Jetzt steht es so im Kasten. | Nicht genau benannt, was an der Festlegung überrascht. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Mit klarerem Kontext verschwindet die UND-Lesart oft. | Fast verschwunden ist sie nur bei Skordos und Kollegen. Bei Bleotu und Kollegen wurde sie seltener, blieb aber. Jetzt heißt die Überschrift „wird seltener“. | Die Überschrift nach der deutlicheren der beiden Studien formuliert. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Bruner warnte, dass Lernenden ohne die ersten beiden Formen Bilder fehlen. | Er schrieb, dass sie ihnen fehlen können („may not possess the imagery“). Jetzt steht „womöglich“. | Beim Wiedergeben einer Quelle aus einem Möglich ein Sicher gemacht. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Von UND, ODER und NICHT hat nur eines im Alltag mehrere Bedeutungen. | Auch „und“ ist mehrdeutig: „die großen und die roten Knöpfe“ meint drei Felder. Jetzt steht „vor allem ‚oder‘“. | Nur an das Wort gedacht, um das es in der Station hauptsächlich geht. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Bei Singh und Kollegen beurteilten die Kinder, ob die Handpuppe einen „oder“-Satz richtig verwendet. | Sie beurteilten, ob die Handpuppe mit ihrem Satz zum Bild recht hat. Jetzt steht es so im Kasten. | Eine Frage nach der Wahrheit als Frage nach dem Sprachgebrauch beschrieben. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Die Warnung vor kleinen Knöpfen in Station 0 genügt. | Station 2 verwendet dieselben Knöpfe und kann auch allein aufgeschlagen werden. Jetzt steht die Warnung auch dort. | Sicherheitshinweise nicht mit dem Material in jede Station mitgenommen. | behoben |
| 27.12.2026 | Claude | einem neuen Claude-Chat | Merksatz, Aufgaben und Wege durchs Repo sind fertig. | Der Merksatz in Station 1 war für Fünf- bis Sechsjährige zu verschachtelt, „zeig es Bit“ in Aufgabe 5 geht zu Hause nicht, der Prüfstand führte auf einen Platzhalter, die Übersicht hatte keine Links, und die langen Aufträge in ZUSAMMENARBEIT.md waren veraltet. Alles ist geändert, ohne die Stationen länger zu machen. | Auf den Inhalt geachtet, weniger auf Lesbarkeit und auf die Wege dazwischen. | behoben |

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
