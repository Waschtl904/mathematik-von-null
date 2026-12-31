# Zusammenarbeit: unser Superhirn

An diesem Projekt arbeiten vier: ein Mensch und drei KIs. Damit wir uns gegenseitig beflügeln, statt uns zu bremsen, gelten diese Rollen und Spielregeln. Der Einstieg für KIs ist das [Briefing](BRIEFING.md).

## Die Rollen

| Wer | Rolle | Aufgaben |
|---|---|---|
| **Der Mensch** | Dirigent und Herz | Vision, Entscheidungen und Praxistest mit echten Knöpfen. Er trägt den Faden zwischen den KIs, denn die können nicht direkt miteinander reden. |
| **Claude** | Architekt und Erzähler | entwirft die Stationen, hält die Stimme von Ada und Bit einheitlich, pflegt Repo und Whiteboard, arbeitet Rückmeldungen ein. Ein neuer Claude-Chat, der den Verlauf nicht kennt, liest jede Runde als dritter Gegenleser. |
| **Perplexity** | Faktenprüfer | prüft Behauptungen und Quellen im Kasten „Für Erwachsene“, sucht nach neuer Forschung |
| **ChatGPT** | Mathe-Gegenleser und Illustrator | rechnet nach, schlägt andere Erklärungswege vor, zeichnet Ada und Bit |

## Der Takt pro Station

1. **Impuls:** Der Mensch gibt eine Idee, einen Wunsch oder eine Fangfrage.
2. **Entwurf:** Claude schreibt die Station ins Repo.
3. **Prüfung:** Claude legt den Auftrag für die Runde in PRUEFAUFTRAG.md ab und lädt ihn mit hoch. Perplexity, ChatGPT und ein neuer Claude-Chat lesen ihn über je einen kurzen Auftrag, unabhängig voneinander.
4. **Rückmeldung:** Der Mensch bringt Claude die Rückmeldungen, jeweils mit Absender.
5. **Einarbeiten:** Claude arbeitet sie ein oder begründet, warum nicht. C-Funde übernimmt Claude nach der Regel im Entscheidungsbuch, die übrigen kommen auf die Parkliste. Wo es geht, korrigiert Claude durch Streichen statt Ergänzen, denn jeder neue Satz kann neue Fehler bringen. Danach verfolgt Claude jede geänderte Bedingung bis in Lösungen und Merksätze, hält bei jeder Veränderung am Material fest, welche späteren Aufgaben den alten Aufbau voraussetzen, rechnet alle Aufgaben nach und liest die ganze Station von vorn. Jeden neuen Satz mit „nur“, „muss“, „immer“ oder „nie“ prüft Claude einzeln: Ist die Bedingung wirklich nötig, oder ist sie bloß hinreichend? Und wo eine Bedingung dazukommt, prüft Claude, ob die alten noch dastehen. Eine Korrektur zieht Claude auf alle gleichartigen Stellen durch: bei „nicht“ auch „kein“, bei einer Vereinbarung alle Aufgaben, bei einem Link alle Links derselben Art, bei einem Mindestziel auch den Rückblick der nächsten Station. Auch die Irrtumsleiter liest Claude dann als Ganzes und passt ältere Einträge an, die ein neuer berichtigt. Bei Streit entscheidet der Mensch.
6. **Praxistest:** Der Mensch probiert die Station mit echten Dingen aus.

Die große Runde lohnt sich für fertige Stationen, nicht für jeden Satz. Sonst wird der Dirigent zum Postboten.

## Spielregeln

- **Ein Gedächtnis.** Was gilt, steht in diesem Repo. Jede KI liest hier nach, statt sich auf Schnipsel zu verlassen.
- **Ein Autor pro Text.** Die anderen machen Vorschläge, schreiben aber nicht um. So bleibt die Stimme von Ada und Bit ganz.
- **Kritik ausdrücklich bestellen.** Jede KI bekommt den Auftrag, streng zu sein. Sonst wird gelobt statt geprüft.
- **Gleicher Kernauftrag.** Alle Gegenleser suchen Gegenbeispiele, verfolgen das Material Schritt für Schritt durch die Station und prüfen geänderte Stellen in allen erlaubten Lagen. Dazu kommt jeweils ihre Spezialität. Ein „nichts gefunden“ zählt nur so viel wie die Suche dahinter.
- **Kleist gilt auch für uns.** Kritik zielt aufs Werk, nie auf die KI. Wer einen Fehler findet, fragt zuerst: Wie bist du darauf gekommen?
- **Irrtumsleiter fürs Team.** Jeder Fehler, den einer beim anderen findet, kommt als Sprosse in die [Irrtumsleiter](IRRTUMSLEITER.md). Fehlerfinden ist ein Beitrag, kein Sieg.
- **Entscheidungsbuch.** Was der Mensch entschieden hat, wird unten mit kurzem Grund notiert. So wird nichts dreimal diskutiert.

## So sieht eine Rückmeldung aus

| Stelle | Schwere | Problem | Vorschlag | Beleg |
|---|---|---|---|---|
| Abschnitt oder Satz | A, B oder C | was falsch, unklar oder zu schwer ist | wie es besser ginge | Quelle oder Rechnung, wo nötig |

**A** heißt falsch oder widersprüchlich, **B** missverständlich, **C** Verbesserungsvorschlag. So sieht man auf einen Blick, wie ernst eine Rückmeldung ist, auch wenn sie viele Zeilen hat.

## Aufträge zum Kopieren

**Am einfachsten:** Den Auftrag jeder Prüfrunde legt Claude in [PRUEFAUFTRAG.md](https://github.com/Waschtl904/mathematik-von-null/blob/main/PRUEFAUFTRAG.md) ab. Die drei kurzen Aufträge dazu bekommst du von Claude jede Runde fertig, je für einen neuen Chat: mit der Fassung und mit Links, die fest auf diese Runde zeigen. Denn auf Links zu main antworten Abrufdienste manchmal mit einer alten gespeicherten Kopie. So sehen die Aufträge aus, [Fassung] und [Commit] setzt Claude ein:

**Für Perplexity, kurz:**

```
Du bist Faktenprüfer im deutschsprachigen Lernprojekt „Mathematik von Null“. Es geht um die Fassung [Fassung]. Dein Auftrag steht in dieser Datei, unter „Auftrag für Perplexity“ und in den Abschnitten für alle Gegenleser:
https://github.com/Waschtl904/mathematik-von-null/blob/[Commit]/PRUEFAUFTRAG.md
(Rohfassung: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/[Commit]/PRUEFAUFTRAG.md)
Lies die Datei ganz und führ den Auftrag vollständig aus. Kannst du sie nicht öffnen, sag das, statt zu raten. Nennt die Datei eine andere Fassung, sag das ebenfalls.
```

**Für ChatGPT, kurz:**

```
Du bist Mathe-Gegenleser im deutschsprachigen Lernprojekt „Mathematik von Null“. Es geht um die Fassung [Fassung]. Dein Auftrag steht in dieser Datei, unter „Auftrag für ChatGPT“ und in den Abschnitten für alle Gegenleser:
https://github.com/Waschtl904/mathematik-von-null/blob/[Commit]/PRUEFAUFTRAG.md
(Rohfassung: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/[Commit]/PRUEFAUFTRAG.md)
Lies die Datei ganz und führ den Auftrag vollständig aus. Kannst du sie nicht öffnen, sag das, statt zu raten. Nennt die Datei eine andere Fassung, sag das ebenfalls.
```

**Für Claude als dritten Gegenleser, kurz:**

```
Du bist dritter Gegenleser im deutschsprachigen Lernprojekt „Mathematik von Null“. Es geht um die Fassung [Fassung]. Dein Auftrag steht in dieser Datei, unter „Auftrag für Claude“ und in den Abschnitten für alle Gegenleser:
https://github.com/Waschtl904/mathematik-von-null/blob/[Commit]/PRUEFAUFTRAG.md
(Rohfassung: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/[Commit]/PRUEFAUFTRAG.md)
Lies die Datei ganz und führ den Auftrag vollständig aus. Kannst du sie nicht öffnen, sag das, statt zu raten. Nennt die Datei eine andere Fassung, sag das ebenfalls.
```

## Parkliste

Hier stehen Verbesserungsvorschläge (C), die wir bewusst nicht übernehmen, weil sie weder verhindern, dass ein Kind etwas Falsches lernt, noch eine Aufgabe erst sicher machen. Bis das Fundament steht, kommt jeder solche Vorschlag hierher, auch wenn er den Text nicht länger machen würde (Endspurt, siehe Entscheidungsbuch). Was hier steht, zählt nicht als offener Fund. Beim Praxistest sehen wir die Liste noch einmal an, und erst recht, wenn einmal ein Kind mitprobiert.

| Datum | Vorschlag von | Vorschlag | Warum geparkt |
|---|---|---|---|
| 26.12.2026 | ChatGPT | Station 2, Mindestziel: Die Wiederholung von „groß ODER rot“ lässt sich auch lösen, indem man sich die Felder merkt. Zusätzlich „klein ODER blau“ mit verschobenen Folien zeigen lassen. | Ob ein Kind die Bedeutung überträgt, fragt schon Aufgabe 1 im Schanzentest. Im Mindestziel würde der Vorschlag den Text länger machen. Beim Praxistest schauen wir, ob sich Kinder die Felder bloß merken. |
| 26.12.2026 | ChatGPT | Station 1, Fensterrätsel: Zwischen Bits Frage und Adas zweitem Blick könnte der Regen gerade aufgehört haben. In der Irrtumsleiter betonen, dass der Schluss auch dann nicht erlaubt war, oder beide Blicke auf denselben Moment legen. | Adas Irrtumsleiter begründet den Fehler schon mit dem Pfeil, nicht mit dem Wetter. Die Änderung würde den Text länger machen. |
| 26.12.2026 | ChatGPT | Station 1, Bits Frage nach dem leeren Fach: Wer in Station 0 beim Mindestziel aufhört, hat selbst noch kein leeres Fach gesehen. Im Gespräch an den gedachten Knopf aus dem Rückblick anknüpfen. | Bit spricht von Adas leerem Fach aus der Geschichte von Station 0, und der Rückblick bereitet die Frage schon vor. Die Änderung würde den Text länger machen. |
| 26.12.2026 | ChatGPT | Station 0, Lösung zu Für Große 3: Statt „Solange Ada dieselben Knöpfe hat“ die Ursache nennen, etwa „solange kein kleiner roter Knopf mit vier Löchern dazukommt“. | Der Satz ist richtig, und die Ursache nennt schon der Satz davor: Beide Fächer entstehen aus dem leeren Fach 0 1 1. Die Änderung würde den Text länger machen. |
| 26.12.2026 | ChatGPT | Station 1, Kasten „Leer ist nicht dasselbe wie verboten“: „eine dritte Frage“ könnte man für eine dritte Sortierfrage halten. „eine dritte Frage an das Feld“ schreiben. | Station 2 nennt die dritte Frage gleich im Rückblick: Welche Felder meint ein Satz? Die Änderung würde den Text länger machen. |
| 26.12.2026 | ChatGPT | Station 0, Kasten „Mögliche und belegte Fächer“: Statt „Aus 1 0 1 und 0 0 0 werden 1 0 1 1 und 0 0 0 1“ schreiben „Die Knöpfe aus 1 0 1 und 0 0 0 gehören dann in 1 0 1 1 und 0 0 0 1“, denn aus jedem Fach werden zwei Fächer. | Die Rechnung stimmt, und der Satz davor spricht von den Fächern, in denen wirklich Knöpfe liegen. Die Änderung würde den Text länger machen. |
| 26.12.2026 | ChatGPT | Station 2, Folien: Gelbe und grüne Folie übereinander können fast so aussehen wie die grüne allein. Dann ist das doppelt bedeckte Feld schwer zu erkennen. Vorher ausprobieren und die Ränder der Folien bei Bedarf verschieden markieren, etwa durchgezogen und gestrichelt. | Ob man den Unterschied sieht, hängt von den Folien ab und zeigt sich beim Praxistest. Wo beide Folien liegen, lässt sich auch an ihrer Lage und ihren Rändern verfolgen. Die Änderung würde den Text länger machen. |
| 26.12.2026 | ChatGPT | Station 0, Kasten „Für Erwachsene“: Der Satz, in dem alle Knöpfe auf „Bist du rot?“ mit Ja antworten, wechselt still zu einer anderen Dose, denn in Adas Dose gibt es auch blaue Knöpfe. „In einer anderen Dose“ ergänzen. | Der Satz ist als Bedingung gebaut und steht im Kasten für Erwachsene. Er behauptet nicht, dass Adas Dose nur rote Knöpfe enthält. Die Ergänzung würde den Text länger machen. |
| 26.12.2026 | ChatGPT | Station 1, Lösung 4 für Große: Für die eingeschränkte Regel reichen die bisherigen Ergebnisse schon, denn die einzige Karte gegen die alte Regel ist die Brückenkarte. Statt „müsste die neue Regel aber wieder prüfen“ diese Abkürzung nennen. | Das Ablesen aus den bisherigen Ergebnissen ist schon eine Prüfung der neuen Regel, „wieder prüfen“ stimmt also. Weil die neue Regel um das bekannte Gegenbeispiel herum gebaut ist, passt sie auf diese Karten von selbst. Etwas Neues über sie erfährt man erst an neuen Fällen. Die Ergänzung würde den Text länger machen. |
| 27.12.2026 | Perplexity | Station 2, Kasten „Für Erwachsene“: Zhu und Chen (2026, *Lingua* 333) ergänzen. Laut ihrer Zusammenfassung lieferte eine bisher verwendete Versuchsanordnung einschließende Antworten sogar bei „und“, und mit einer anderen Anordnung fanden sie bei Kindern eine UND-Lesart des chinesischen „huò“ (oder). Knapp ergänzen, dass auch solche Anordnungen methodisch umstritten sind. | Die Studie widerspricht der Station nicht, sie stützt eher deren vorsichtige Aussage, dass die Ergebnisse von Sprache, Situation und Aufgabe abhängen. Perplexity kannte nur die Zusammenfassung, und wir haben die Studie selbst nicht gefunden. Die Ergänzung würde den Text länger machen. |
| 27.12.2026 | einem neuen Claude-Chat | Station 2, Folien: Farbige Folien verfärben die Knöpfe darunter, ein roter Knopf sieht unter Grün dunkelbraun aus, ein blauer unter Gelb dunkelgrün. Farblose Folien mit gelbem und grünem Rand verwenden. Das löst auch den geparkten Punkt zum doppelt bedeckten Feld. | Welche Felder ein Satz meint, zeigen die Folien, nicht die Farbe der Knöpfe darunter, und welche Farbe ein Knopf hat, weiß das Kind vom Einsortieren. Der Vorschlag beruht auf einer Modellrechnung. Beim Praxistest probieren wir beide Folienpunkte zusammen aus. Die Änderung würde viele Stellen in Station 2 betreffen. |
| 27.12.2026 | einem neuen Claude-Chat | Station 1, Material: Das Vier-Felder-Blatt trägt keine Zeichen für die zwei Fragen. Oben und links je ein Zeichen anlegen, etwa einen roten Fleck und einen Kreis. | Hilfreich, aber zusätzliches Material. Ob Kinder es brauchen, zeigt der Praxistest. Die Ergänzung würde den Text länger machen. |
| 28.12.2026 | einem neuen Claude-Chat | Station 1, Merksatz: Ein Versprechen wird gebrochen, nicht widerlegt, und der Kasten trennt Behauptungen von Vorschriften. „Ein Wenn-dann-Satz behauptet etwas“ schreiben. | „Versprechen“ ist ein Bild für Kinder: Der Satz sagt etwas zu, und ein Gegenbeispiel zeigt, dass er es nicht hält. Die genaue Unterscheidung steht im Kasten für Erwachsene. |
| 28.12.2026 | einem neuen Claude-Chat | Station 0, Forschungsgrund: Die drei Studien ohne Namen im Text wie in Station 1 und 2 benennen. | Die Quellenliste darunter nennt sie, und die Ergänzung würde den Text länger machen. |
| 28.12.2026 | ChatGPT | Station 2, Kasten zu De Morgan: UND, ODER und NICHT auch in den allgemeinen Regeln großschreiben. | Im Kasten stehen die allgemeinen Regeln klein, so wie die Definitionen davor, die „oder“ ausdrücklich einschließend festlegen. Groß schreiben wir die Wörter des Spiels. |
| 28.12.2026 | einem neuen Claude-Chat | Station 2, Vereinbarung am Ende von Abschnitt 4: „Im Spiel heißt ODER eins oder auch beides“ statt „mindestens eins, also auch beides“. | „Also auch beides“ erklärt „mindestens“ gleich mit, und die Vereinbarung liest ein Erwachsener vor. Im Endspurt ändern wir nur, was in die Irre führt. |
| 28.12.2026 | einem neuen Claude-Chat | Station 2, Kasten: den Hinweis, gleich nach dem Rätsel drei weitere Knöpfe hochzuhalten, direkt unter das Rätsel verschieben. Das ist der Rest des offenen Eintrags „Die übrigen Formulierungen sind fertig“ vom 28.12.2026. | Der Hinweis nennt den Zeitpunkt ausdrücklich, und die Beobachtung ist eine Zugabe, die das Mindestziel nicht braucht. Verschieben würde den Aufbau der Station ändern. |
| 28.12.2026 | einem neuen Claude-Chat | Briefing, Gemeinsame Vereinbarungen: die Regel für Sortierfragen aus Station 0 aufnehmen. | Die Regel steht in Station 0, wo sie gebraucht wird, und das Briefing widerspricht ihr nicht. |
| 28.12.2026 | einem neuen Claude-Chat | Station 2, Was du brauchst: beim leer geräumten Blatt „links für die großen Knöpfe“ statt „links die großen Knöpfe“. | Gemeint ist erkennbar die Einteilung des Blatts, die Knöpfe kommen erst in Abschnitt 3 dazu. |
| 28.12.2026 | ChatGPT | Station 2, Aufgabe 7: „Geschlossen (1) heißt, hier kann Strom fließen. Offen (0) heißt, hier ist der Weg unterbrochen.“ | „Lässt Strom durch“ beschreibt den Schalter, nicht den ganzen Stromkreis, und die Aufgabe zeigt gerade, dass es auf beide Schalter ankommt. |
| 28.12.2026 | dem Menschen im Praxistest | Station 0, Rückblick: ein Plan B, wenn das Kind heute noch nichts sortiert hat. | Erwachsene können leicht auf gestern oder aufs Aufräumen ausweichen, und der Rückblick gehört nicht zum Mindestziel. |
| 28.12.2026 | dem Menschen im Praxistest | Station 0, Greifen: Hilfsfragen zum Fühlen, etwa schwer oder leicht, glatt oder rau. | Bits Frage klappt auch mit einer knappen Antwort wie „größer als ein kleiner“. Hilfsfragen wären eine Zugabe. |
| 28.12.2026 | dem Menschen im Praxistest | Station 0: Antwortet das Kind mit einer Zahl, etwa „zwei und zwei“, nachfragen, welche Knöpfe es meint. | Das ergibt sich im Gespräch, und ein eigener Hinweis würde den Text länger machen. |
| 28.12.2026 | dem Menschen im Praxistest | Station 0, Geschichte: der Irrtum „zwei Hände und zwei Augen, also vier Knöpfe auf einmal“ und die Einsicht „Augen können sehen, aber nicht sortieren“. | Ein schöner Irrtum für die Geschichte oder den Comic. Im Endspurt bauen wir die Geschichte nicht um. |
| 28.12.2026 | einem neuen Claude-Chat | Station 0, Vereinbarung: nur nach etwas fragen, „das man sehen oder fühlen kann“, weil bei „Bist du schön?“ niemand prüfen kann, ob richtig sortiert ist. | Die eigene Frage probiert das Kind nur an ein paar Knöpfen aus, und die Antwort gibt es selbst. Danach geht es mit Adas Fragen weiter, die man sehen oder fühlen kann. |
| 28.12.2026 | einem neuen Claude-Chat | Station 0, Vereinbarung: statt „Bist du ein Knopf?“ das Beispiel „Kann man dich essen?“ aus dem Praxistest nehmen, damit Bits Pointe nicht vorweggenommen wird. | Die Vereinbarung lesen Erwachsene, das Kind hört Bits Pointe trotzdem zum ersten Mal. Und „Kann man dich essen?“ passt schlecht neben die Warnung, dass Knöpfe nie in den Mund kommen. |
| 28.12.2026 | einem neuen Claude-Chat | Station 0, Kleist: den Zeilenumbruch im Zweizeiler sichtbar machen, denn ohne Umbruchzeichen laufen beide Verse in einer Zeile. | Der Wortlaut stimmt, es geht nur um die Darstellung. |
| 28.12.2026 | ChatGPT | Irrtumsleiter: in überholten Einträgen „Jetzt gilt“ durch „Zunächst galt“ ersetzen oder auf die spätere Korrektur verweisen. | Die Einleitung der Irrtumsleiter sagt schon, dass „Was wirklich war“ den Stand von damals beschreibt und der heutige Text weiter sein kann. |
| 28.12.2026 | einem neuen Claude-Chat | Station 0, Vereinbarung: „außer es war schon Adas Frage“, damit ein Kind, das selbst „Bist du groß?“ fragt, nicht noch einmal dasselbe sortiert. | Dann sortiert das Kind eben ein zweites Mal nach derselben Frage. Das schadet nicht und braucht keinen eigenen Satz. |
| 28.12.2026 | einem neuen Claude-Chat | Station 2, Kasten zu Singh und Kollegen: die Altersspanne 3;9 bis 6;4 zum Satz über die 31 Kinder der Hauptanalyse verschieben. | Laut Manuskript gilt die Spanne schon für die Stichprobe von 56 Kindern, im Mittel 4;11, und ebenso für die 31. |
| 28.12.2026 | einem neuen Claude-Chat | Station 1, Kartenrätsel: die Metaanalyse von Ragni, Kola und Johnson-Laird (2018) einbeziehen, die eher auf ein Fünftel kommen könnte. | Geprüft: Im Text heißt es, bei abstrakten Regeln wähle kaum jemand das Gegenbeispiel. Die 19 Prozent in Tabelle 4 beziehen sich offenbar nur auf die vier typischen Kartenwahlen. Die Angabe nach Sperber und Kollegen bleibt, laut Entscheidungsbuch nehmen wir keine bloß ergänzende Studie auf. |
| 28.12.2026 | einem neuen Claude-Chat | Station 0, Geschichte: „legt in jedem Fach die Knöpfe mit vier Löchern auf dieselbe Seite“, damit auch die dritte Frage eine feste Seite hat. | Die Aufgaben fragen nach Adressen, nicht nach der Lage im Fach, und klappen auch so. Ada trennt in jedem Fach vier und zwei Löcher. |
| 28.12.2026 | einem neuen Claude-Chat | Station 1, Mindestziel: nachfragen „Was für eine Karte wäre das?“, damit niemand das verbotene Feld nur an der Ecke links unten erkennt. | Ob ein Kind die Ecke versteht oder sich nur merkt, prüfen die Aufgaben mit neuen Regeln und Gegenbeispielen. Das Mindestziel verlangt das Zeigen mit Hilfe. |
| 28.12.2026 | einem neuen Claude-Chat | Station 1, Kasten zu Chao und Cheng: „laut Chao und Cheng nicht mehr als beim Raten“, weil zweimaliges Raten seltener trifft als ein Drittel. | Der Vergleich mit einem Drittel stammt aus der Studie, und der ganze Satz steht unter ihrem Namen. Am Schluss der Station ändert sich nichts. |
| 28.12.2026 | einem neuen Claude-Chat | Station 2, Kasten: Sagt das Kind beim Rätsel „Groß!“, noch einmal fragen: „Stimmt, was Bit sagt?“ | Der Kasten erklärt Auswahlfragen schon, und die Aufgabe klappt auch so. |
| 28.12.2026 | einem neuen Claude-Chat | Station 1, Abschnitt 4: „Und wenn ich nur weiß, wohin der Pfeil zeigt?“ statt „Und wenn ich nur das Ende kenne?“ | Adas Antwort zeigt gleich, was gemeint ist: Bei nass ist beides möglich. |
| 28.12.2026 | einem neuen Claude-Chat | Station 2, Folien: „Auf zwei Feldern liegt nur eine Folie“ statt „Zwei Felder sind einfach bedeckt“. | Auch wer „einfach“ als „leicht“ hört, erfährt, dass die Felder bedeckt sind. Wie viele Folien dort liegen, sieht man auf dem Blatt. |
| 28.12.2026 | einem neuen Claude-Chat | Station 2, Kasten zu Singh: „zwischen knapp vier und gut sechs Jahren“ statt „zwischen 3;9 und 6;4 Jahren“. | Die Schreibweise mit Strichpunkt ist in der Entwicklungsforschung üblich, und auch wer sie als Kommazahl liest, liegt kaum daneben. |
| 29.12.2026 | einem neuen Claude-Chat | Station 1, Lösung 3: „Manchmal steckt das Ja schon in den Wörtern, wie bei ‚Jeder Apfel ist Obst‘.“ ergänzen. | Die Aufgabe lenkt mit der Obstschale auf endlich viele Fälle, und der Kasten erklärt, dass manchmal ein Argument statt Durchprüfen reicht. |
| 29.12.2026 | einem neuen Claude-Chat | Station 1, Material: auf die Sprengerkarte ausdrücklich eine Pfütze malen. | Die Karte zeigt einen Sprenger, der die Straße nass macht, und nass heißt im Spiel Pfütze. |
| 29.12.2026 | einem neuen Claude-Chat | Station 0 und 2: Ada und Mama lachen über Bits Irrtümer, besser „Halt“ statt Lachen. | Gelacht wird über einen Witz oder ein Missverständnis, nicht über Bit, und danach wird erklärt statt geschimpft. |
| 29.12.2026 | einem neuen Claude-Chat | Station 2, Aufsteh-Spiel: das Blatt mit den Knöpfen vorher außer Reichweite stellen. | Das Blatt wird erst danach wieder gebraucht, und Knöpfe, die dabei verrutschen, legt man zurück. |
| 29.12.2026 | einem neuen Claude-Chat | Station 0, Sieb: ein Schachteldeckel mit Löchern statt eines flachen Stücks Pappe. | Noch nicht ausprobiert, das klärt erst ein Praxistest. |
| 29.12.2026 | ChatGPT | Station 1: beim Malen des Pfeilplans die drei Bildkarten wieder danebenlegen. | Die Karten liegen griffbereit, und das Mindestziel nennt die Sprengerkarte ausdrücklich. |
| 29.12.2026 | einem neuen Claude-Chat | Station 0, Kasten „Jeder Knopf kommt an die Reihe“: „Solange man die Antwort eines Knopfs weder kennt noch erschließen kann, muss man ihn berücksichtigen.“ | Derselbe Absatz nennt die Ausnahme mit erschließbaren Antworten gleich danach. |
| 29.12.2026 | einem neuen Claude-Chat | Station 1, Kasten „Was zu einem Fall gehört“: „sonst können die Schlüsse schiefgehen“ statt „sonst gehen die Schlüsse schief“. | Gemeint ist erkennbar, dass man sich auf solche Schlüsse dann nicht verlassen kann. |
| 29.12.2026 | einem neuen Claude-Chat | Station 2, Aufsteh-Spiel: „Die übrigen zwei Karten legt jeder umgedreht zur Seite“ statt „Die anderen zwei kommen umgedreht zur Seite“. | Dass Karten gemeint sind, zeigen der Satz davor und das Wort „umgedreht“. Die Materialliste nennt vier Karten für jede Person, und die Vereinbarung sagt jetzt, welche zwei zählen. |
| 31.12.2026 | einem neuen Claude-Chat | Station 2, Kasten zu Sauerland und Yatsushiro: „Von den 21 Erwachsenen beurteilte ein Teil solche einfachen ‚oder‘-Sätze, der andere Sätze mit ‚entweder … oder‘.“ | Dass es zwei Gruppen waren, zeigt schon „ihren Satz“ im nächsten Satz. |
| 31.12.2026 | einem neuen Claude-Chat | Station 2, „Vorher vereinbaren“: „Beim Aufsteh-Spiel spielen bei UND und bei ODER dieselben Leute mit“ statt „in beiden Runden“. | Derselbe Satz nennt die beiden Runden, eine mit UND und eine mit ODER. Nach dem Kartenwechsel gilt das für das neue Paar. |
| 31.12.2026 | einem neuen Claude-Chat | Station 2, Lösung zu Schanzentest 2 und Kasten „ODER umfasst UND“: „Haken“ statt „Ja-Karten“, wie in der Vereinbarung. | Gemeint sind erkennbar die Hunger- und Sockenkarten mit „ja“, und die Ja-Nein-Karte liegt dann nicht mehr auf dem Tisch. |
| 31.12.2026 | einem neuen Claude-Chat | Station 2, „Vorher vereinbaren“ als Liste setzen, mit eigenem Punkt für das Aufsteh-Spiel, ohne neuen Text. | Reine Gestaltung, an der nichts falsch wird. |
| 31.12.2026 | einem neuen Claude-Chat | Station 0, Kasten zu Kamins und Dweck: Ein noch nicht begutachteter Preprint vom November 2026 nennt eine Wiederholungsstudie ohne Effekt beim Lob. Ist er begutachtet, prüfen, ob der Kasten sie erwähnen soll. | Noch nicht begutachtet und nicht ganz gelesen. Station 0 gibt das Ergebnis von 1999 richtig wieder. |

## Irrtumsleiter fürs Team

Die Irrtumsleiter steht in einer eigenen Datei: [IRRTUMSLEITER.md](IRRTUMSLEITER.md). Dort steht auch, was die Angaben unter „Stand“ bedeuten.

## Entscheidungsbuch

| Datum | Entscheidung | Grund |
|---|---|---|
| 24.12.2026 | Das Ziel der Reise ist P vs NP statt der Riemannschen Vermutung. | Die RH gilt seit November 2026 als bewiesen, formal geprüft in Lean ([The Decoder](https://the-decoder.com/lean-and-mathlib-community-officially-confirms-levent-alpoges-proof-of-the-riemann-hypothesis-is-correct/?cmpscreencustom=1)). |
| 24.12.2026 | Die Lernende ist eine erdachte Tochter, die mit dem Stoff wächst und schnell älter werden darf. Arbeitsname: Ada. | Sie steht für einen Menschen, dem man liebevoll und mit Leidenschaft etwas für die Zukunft beibringen will. |
| 25.12.2026 | Station 0 „Die Unterscheidung“ ist das Muster für alle Stationen. | An ihr wird der Rhythmus jeder Station erprobt. |
| 25.12.2026 | Wir arbeiten zu viert mit festen Rollen nach diesen Spielregeln. | Damit sich alle gegenseitig beflügeln, statt sich zu bremsen. |
| 25.12.2026 | Die Stationen 0 bis 2 werden gemeinsam noch einmal streng gegengeprüft. | Das Fundament muss stimmen, auf dem wir aufbauen. |
| 25.12.2026 | Das Fundament steht erst, wenn kein A, kein B und kein C mehr zu finden ist, egal, wie lange wir dafür brauchen. Daran messen wir es: Beide Gegenleser finden zweimal hintereinander, jeweils in einem neuen Chat und an derselben unveränderten Fassung, nichts mehr, was nicht schon entschieden ist. | Auf den ersten drei Stationen baut alles Weitere auf. |
| 25.12.2026 | Alle Gegenleser bekommen denselben Kernauftrag: Gegenbeispiele suchen, das Material Schritt für Schritt durch die Station verfolgen und geänderte Stellen in allen erlaubten Lagen prüfen. Dazu kommt jeweils ihre Spezialität. | Bei der Prüfung von `4ea59b0` fand ChatGPT 18 Funde und Perplexity keinen, weil beide verschieden gesucht hatten. Ein „nichts gefunden“ zählt nur so viel wie die Suche dahinter. |
| 26.12.2026 | Den Auftrag jeder Prüfrunde legt Claude in PRUEFAUFTRAG.md ab und lädt ihn mit den Stationen hoch. Der Mensch gibt den Gegenlesern nur noch zwei kurze Aufträge, die immer gleich bleiben. | Weniger Kopierarbeit für den Menschen, und alle Gegenleser lesen denselben Auftrag. |
| 26.12.2026 | A- und B-Funde werden immer sofort behoben. Einen C-Fund übernimmt Claude nur, wenn er verhindert, dass ein Kind etwas Falsches lernt, wenn eine Aufgabe ohne ihn nicht sicher klappt oder wenn er den Text nicht länger macht. Die übrigen kommen mit Grund auf die Parkliste und zählen nicht als offene Funde. Der Mensch hat diese Entscheidung Claude überlassen. | Jeder neue Satz kann neue Fehler bringen. Erst wenn die Texte aufhören zu wachsen, kann eine Prüfrunde ohne Fund ausgehen. |
| 26.12.2026 | Die zweite und die dritte Frage an ein Feld stellen wir für Regeln und Sätze, die allein von den beiden Fragen des Blatts abhängen, und lesen die Antwort an den beiden Antworten ab, für die das Feld steht. Für andere Regeln und Sätze richten wir zuerst ein Blatt mit passenden Fragen ein. Vorläufig von Claude entschieden, der Mensch kann es kippen. | Mit einer dritten Antwort „zum Teil“ hätten wir unterscheiden müssen, wofür ein Feld steht, was hineingehören kann und was gerade darin liegt. So bleibt die erste Frage beim Material und die beiden anderen bei den Antworten. |
| 26.12.2026 | Der Prüfstand am Ende jeder Station nennt keine Fassung mehr. Er verweist auf den Prüfauftrag, die Irrtumsleiter und die Parkliste. Vorläufig von Claude entschieden, der Mensch kann es kippen. | Sonst müsste man nach jeder Runde die Stationen ändern, nur um den Prüfstand nachzutragen, und keine Fassung bliebe für die zweite Abschlussrunde unverändert. |
| 26.12.2026 | Die Irrtumsleiter steht in einer eigenen Datei, IRRTUMSLEITER.md. Der Prüfauftrag führt ihre offenen Einträge selbst auf. Vorläufig von Claude entschieden, der Mensch kann es kippen. | Perplexity bekam ZUSAMMENARBEIT.md nur gekürzt und konnte das Entscheidungsbuch nicht lesen. |
| 27.12.2026 | Neue Studien kommen nur in die Stationen, wenn sie einer Aussage widersprechen oder sie missverständlich machen. Studien, die eine Aussage nur stützen oder ergänzen, nehmen wir nicht auf. Vorläufig von Claude entschieden, der Mensch kann es kippen. | Sonst wachsen die Kästen für Erwachsene mit jeder Runde, und jeder neue Satz kann neue Fehler bringen. Der Prüfauftrag fragt ohnehin nach Forschung, die widerspricht. |
| 27.12.2026 | Zur Abschlussprüfung gehört ein dritter Gegenleser: ein neuer Claude-Chat, der diesen Verlauf nicht kennt. Das Fundament steht erst, wenn auch er an derselben unveränderten Fassung nichts mehr findet. Entscheidung des Menschen. | Der Mensch wollte wissen, ob auch Claude als dritter Prüfer nichts mehr findet. Der erste neue Claude-Chat fand Fehler, die beide anderen Gegenleser übersehen hatten. |
| 27.12.2026 | Das Fundament steht, wenn eine Runde mit allen drei Gegenlesern, je in einem neuen Chat und an derselben Fassung, kein A und kein B mehr findet. C-Funde behandelt Claude weiter nach der Regel für C-Funde, sie halten das Fundament aber nicht mehr auf. Das ersetzt die Regel vom 25.12.2026 und den Maßstab „nichts mehr“ beim dritten Gegenleser. Entscheidung des Menschen. | Mit drei verschiedenen Gegenlesern bringt jede Runde neue Verbesserungsvorschläge, weil jeder anders liest. Fehler und Missverständliches sollen trotzdem weg sein, bevor wir weiterbauen. |
| 28.12.2026 | Endspurt: Bis das Fundament steht, behebt Claude nur A- und B-Funde, jeden mit möglichst kleiner Änderung und an allen gleichartigen Stellen. Jeder C-Fund kommt auf die Parkliste. Beschreibt ein C-Fund etwas, das ein Kind in die Irre führt oder eine Aufgabe unzuverlässig macht, behandelt Claude ihn wie einen B-Fund. Steht das Fundament, gehen Mensch und Claude die Parkliste gemeinsam durch. Von Claude entschieden, wie es der Mensch bei den C-Funden überlassen hat. | Jede Änderung ist eine neue Naht. In der Runde an 2cfcb66 kamen 3 der 5 B-Funde aus Korrekturen der Runde davor, und danach waren 8 der 17 Änderungen in den Stationen bloß Verbesserungen. |
| 28.12.2026 | Die kurzen Aufträge nennen jede Runde die Fassung und verlinken den Prüfauftrag fest auf diese Runde. Claude gibt sie dem Menschen jede Runde fertig. Das ersetzt die immer gleichen Aufträge vom 26.12.2026. Von Claude entschieden. | Ein Abrufdienst lieferte über den Link auf main eine gespeicherte Kopie vom Vortag mit einer alten Fassung. |
| 31.12.2026 | Das Fundament steht: die Stationen 0 bis 2 in der Fassung 9cca755. An dieser Fassung fanden Perplexity, ChatGPT und ein neuer Claude-Chat, jeder in einem neuen Chat, kein A und kein B. Die vier C-Funde des Claude-Chats und sein Hinweis auf einen Preprint stehen auf der Parkliste, alle Einträge der Irrtumsleiter sind geprüft. Als Nächstes gehen Mensch und Claude die Parkliste gemeinsam durch, danach folgt Station 3. | So verlangt es die Regel vom 27.12.2026. Als größte verbleibende Grenze nannten alle drei den fehlenden Praxistest, vor allem für Station 1 und 2. Die Regel verlangt ihn nicht. |
