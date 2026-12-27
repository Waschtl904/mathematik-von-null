# Zusammenarbeit: unser Superhirn

An diesem Projekt arbeiten vier: ein Mensch und drei KIs. Damit wir uns gegenseitig beflügeln, statt uns zu bremsen, gelten diese Rollen und Spielregeln. Der Einstieg für KIs ist das [Briefing](BRIEFING.md).

## Die Rollen

| Wer | Rolle | Aufgaben |
|---|---|---|
| **Der Mensch** | Dirigent und Herz | Vision, Entscheidungen und Praxistest mit echten Knöpfen. Er trägt den Faden zwischen den KIs, denn die können nicht direkt miteinander reden. |
| **Claude** | Architekt und Erzähler | entwirft die Stationen, hält die Stimme von Ada und Bit einheitlich, pflegt Repo und Whiteboard, arbeitet Rückmeldungen ein |
| **Perplexity** | Faktenprüfer | prüft Behauptungen und Quellen im Kasten „Für Erwachsene“, sucht nach neuer Forschung |
| **ChatGPT** | Mathe-Gegenleser und Illustrator | rechnet nach, schlägt andere Erklärungswege vor, zeichnet Ada und Bit |

## Der Takt pro Station

1. **Impuls:** Der Mensch gibt eine Idee, einen Wunsch oder eine Fangfrage.
2. **Entwurf:** Claude schreibt die Station ins Repo.
3. **Prüfung:** Claude legt den Auftrag für die Runde in PRUEFAUFTRAG.md ab und lädt ihn mit hoch. Perplexity und ChatGPT lesen ihn über einen kurzen, gleichbleibenden Auftrag, unabhängig voneinander.
4. **Rückmeldung:** Der Mensch bringt Claude die Rückmeldungen, jeweils mit Absender.
5. **Einarbeiten:** Claude arbeitet sie ein oder begründet, warum nicht. C-Funde übernimmt Claude nach der Regel im Entscheidungsbuch, die übrigen kommen auf die Parkliste. Wo es geht, korrigiert Claude durch Streichen statt Ergänzen, denn jeder neue Satz kann neue Fehler bringen. Danach verfolgt Claude jede geänderte Bedingung bis in Lösungen und Merksätze, hält bei jeder Veränderung am Material fest, welche späteren Aufgaben den alten Aufbau voraussetzen, rechnet alle Aufgaben nach und liest die ganze Station von vorn. Jeden neuen Satz mit „nur“, „muss“, „immer“ oder „nie“ prüft Claude einzeln: Ist die Bedingung wirklich nötig, oder ist sie bloß hinreichend? Und wo eine Bedingung dazukommt, prüft Claude, ob die alten noch dastehen. Auch die Irrtumsleiter liest Claude dann als Ganzes und passt ältere Einträge an, die ein neuer berichtigt. Bei Streit entscheidet der Mensch.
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

**Am einfachsten:** Den Auftrag jeder Prüfrunde legt Claude in [PRUEFAUFTRAG.md](PRUEFAUFTRAG.md) ab. Dann genügen diese zwei kurzen Aufträge, die immer gleich bleiben, je in einem neuen Chat.

**Für Perplexity, kurz:**

```
Du bist Faktenprüfer im deutschsprachigen Lernprojekt „Mathematik von Null“. Dein Auftrag steht in dieser Datei, unter „Auftrag für Perplexity“ und in den Abschnitten für alle Gegenleser:
https://github.com/Waschtl904/mathematik-von-null/blob/main/PRUEFAUFTRAG.md
(Rohfassung: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/PRUEFAUFTRAG.md)
Lies die Datei ganz und führ den Auftrag vollständig aus. Kannst du sie nicht öffnen, sag das, statt zu raten.
```

**Für ChatGPT, kurz:**

```
Du bist Mathe-Gegenleser im deutschsprachigen Lernprojekt „Mathematik von Null“. Dein Auftrag steht in dieser Datei, unter „Auftrag für ChatGPT“ und in den Abschnitten für alle Gegenleser:
https://github.com/Waschtl904/mathematik-von-null/blob/main/PRUEFAUFTRAG.md
(Rohfassung: https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/PRUEFAUFTRAG.md)
Lies die Datei ganz und führ den Auftrag vollständig aus. Kannst du sie nicht öffnen, sag das, statt zu raten.
```

Die langen Aufträge darunter sind die Vorlage dafür und gehen auch direkt. Für eine andere Station den Link zur Station austauschen. Nicht jede KI kann die Raw-Links öffnen, deshalb steht die normale GitHub-Seite jeweils dabei. Bei einer Gesamtprüfung bekommen alle Gegenleser Links auf dieselbe feste Fassung.

**Für Perplexity:**

```
Du bist Faktenprüfer in einem deutschsprachigen Lernprojekt namens „Mathematik von Null“.

Lies zuerst das Briefing und die Spielregeln:
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/BRIEFING.md
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/ZUSAMMENARBEIT.md
(falls das nicht geht: https://github.com/Waschtl904/mathematik-von-null)

Lies dann die Station:
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/stationen/00-die-unterscheidung/README.md
(falls das nicht geht: https://github.com/Waschtl904/mathematik-von-null/blob/main/stationen/00-die-unterscheidung/README.md)

Deine Aufgabe: Prüfe im Abschnitt „Für Erwachsene“ jede Behauptung und jede Quelle. Stimmen Zitate, Jahreszahlen, Studiendetails und Zuschreibungen? Belegen die Quellen wirklich, was behauptet wird? Fehlt etwas Wichtiges, oder gibt es neuere Forschung, die widerspricht?

Dazu kommt der Kernauftrag, den alle Gegenleser haben:
- Such zu jedem Satz, jeder Aufgabe und jeder Lösung eine erlaubte Lage, in der sie nicht stimmen. Ein Fund braucht keine Quelle, ein Gegenbeispiel genügt.
- Verfolg das Material Schritt für Schritt durch die Station: Was liegt wo, was wird weggenommen oder verschoben, und welche späteren Aufgaben setzen noch den alten Aufbau voraus?
- Prüf jede Stelle, die seit der letzten Prüfung geändert wurde, in allen erlaubten Lagen, nicht nur daraufhin, ob der alte Fehler weg ist. Welche Stellen das sind, zeigen die Einträge mit dem Stand „behoben“ in der Irrtumsleiter.

Regeln:
- Sei streng. Lob hilft uns nicht, gefundene Fehler schon.
- Wenn du einen Link nicht öffnen kannst, sag das ausdrücklich, statt zu raten.
- Schreib die Geschichte nicht um, mach nur Vorschläge.
- Was im Entscheidungsbuch entschieden ist oder auf der Parkliste steht, zählt nicht als Fund, außer es ist sachlich falsch.
- Antworte als Tabelle mit den Spalten Stelle, Schwere, Problem, Vorschlag, Beleg. Schwere A heißt falsch oder widersprüchlich, B missverständlich, C Verbesserungsvorschlag.
- Nenne alles, was du findest, die schwersten zuerst. Findest du nichts, schreib das ausdrücklich.
- Schließ mit einem Satz: Was ist das größte Risiko dieser Station?
```

**Für ChatGPT:**

```
Du bist Mathe-Gegenleser in einem deutschsprachigen Lernprojekt namens „Mathematik von Null“.

Lies zuerst das Briefing und die Spielregeln:
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/BRIEFING.md
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/ZUSAMMENARBEIT.md
(falls das nicht geht: https://github.com/Waschtl904/mathematik-von-null)

Lies dann die Station:
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/stationen/00-die-unterscheidung/README.md
(falls das nicht geht: https://github.com/Waschtl904/mathematik-von-null/blob/main/stationen/00-die-unterscheidung/README.md)

Deine Aufgabe: Prüfe die ganze Station auf mathematische Fehler, auch die Rätsel, den Schanzentest und die Lösungen. Prüfe außerdem, ob die Mathematik für Adas Alter machbar ist und ob die Erklärungen tragen. Schlag, wo es hilft, einen anderen Erklärungsweg vor.

Dazu kommt der Kernauftrag, den alle Gegenleser haben:
- Such zu jedem Satz, jeder Aufgabe und jeder Lösung eine erlaubte Lage, in der sie nicht stimmen. Ein Fund braucht keine Quelle, ein Gegenbeispiel genügt.
- Verfolg das Material Schritt für Schritt durch die Station: Was liegt wo, was wird weggenommen oder verschoben, und welche späteren Aufgaben setzen noch den alten Aufbau voraus?
- Prüf jede Stelle, die seit der letzten Prüfung geändert wurde, in allen erlaubten Lagen, nicht nur daraufhin, ob der alte Fehler weg ist. Welche Stellen das sind, zeigen die Einträge mit dem Stand „behoben“ in der Irrtumsleiter.

Regeln:
- Sei streng. Lob hilft uns nicht, gefundene Fehler schon.
- Wenn du einen Link nicht öffnen kannst, sag das ausdrücklich, statt zu raten.
- Schreib die Geschichte nicht um, mach nur Vorschläge.
- Was im Entscheidungsbuch entschieden ist oder auf der Parkliste steht, zählt nicht als Fund, außer es ist sachlich falsch.
- Antworte als Tabelle mit den Spalten Stelle, Schwere, Problem, Vorschlag, Beleg. Schwere A heißt falsch oder widersprüchlich, B missverständlich, C Verbesserungsvorschlag.
- Nenne alles, was du findest, die schwersten zuerst. Findest du nichts, schreib das ausdrücklich.
- Schließ mit einem Satz: Was ist das größte Risiko dieser Station?
```

## Parkliste

Hier stehen Verbesserungsvorschläge (C), die wir bewusst nicht übernehmen. Ein Vorschlag kommt hierher, wenn er weder verhindert, dass ein Kind etwas Falsches lernt, noch eine Aufgabe erst sicher macht, und wenn er den Text länger machen würde. Was hier steht, zählt nicht als offener Fund. Beim Praxistest sehen wir die Liste noch einmal an, und erst recht, wenn einmal ein Kind mitprobiert.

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

## Irrtumsleiter fürs Team

Die Irrtumsleiter steht in einer eigenen Datei: [IRRTUMSLEITER.md](IRRTUMSLEITER.md). Dort steht auch, was die Angaben unter „Stand“ bedeuten.

## Entscheidungsbuch

| Datum | Entscheidung | Grund |
|---|---|---|
| 24.12.2026 | Das Ziel der Reise ist P vs NP statt der Riemannschen Vermutung. | Die RH gilt seit November 2026 als bewiesen, formal geprüft in Lean. |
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
