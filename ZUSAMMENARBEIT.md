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
- **Irrtumsleiter fürs Team.** Jeder Fehler, den einer beim anderen findet, kommt als Sprosse in die Liste unten. Fehlerfinden ist ein Beitrag, kein Sieg.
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

## Irrtumsleiter fürs Team

**Stand:** „Geprüft“ heißt, eine spätere Runde hat die Korrektur bestätigt. „Behoben“ heißt, sie ist korrigiert, aber noch nicht wieder gegengelesen. Ein „Folgefehler“ ist erst durch eine Korrektur entstanden. „Was wirklich war“ beschreibt die Fassung, die damals geprüft wurde. Den Text von damals zeigt die Versionsgeschichte, der heutige kann schon weiter sein.

| Datum | Wer irrte | Gefunden von | Was ich dachte | Was wirklich war | Warum | Stand |
|---|---|---|---|---|---|---|
| 25.12.2026 | Claude | dem Menschen | Die Fangfrage „Was lernt ein Kind, wenn man es ermahnt?“ will eine gründliche Analyse, und „die Antwort nachlesen“ heißt, die Forschung zu prüfen. | Gesucht war eine Pointe: Kleists „Ermahnen, mein Freund!“ | Zu wörtlich genommen und nach dem Wortlaut der Frage gesucht statt nach ihrer Quelle. | erledigt |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Um zu sortieren, muss man jeden Knopf anschauen. | Das Sieb sortiert ohne Anschauen, und mit Wissen über die Antwort ist manche Prüfung gar nicht nötig. | „Anschauen“ mit „prüfen“ verwechselt und die Bedingungen weggelassen. Mein eigenes Beispiel hat mich widerlegt. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Bei Grundschulkindern ist der Vorteil von „erst knobeln“ nur schwächer. | Für die 2. bis 5. Klasse sprachen die Ergebnisse für „erst erklären“. | Nur eine Pressezusammenfassung gelesen statt des Originals. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | n Fragen ergeben 2ⁿ Gruppen. | Es gibt 2ⁿ mögliche Fächer, manche bleiben leer. | Gedacht habe ich an die Wände, geschrieben habe ich Gruppen. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Ein Bit ist die Information einer Ja-Nein-Antwort. | Bit heißt eine Ziffer und auch eine Maßeinheit. Genau ein Bit liefert eine Ja-Nein-Antwort dann, wenn vorher beide Antworten gleich wahrscheinlich waren. | Zwei Bedeutungen desselben Wortes vermischt. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Die Knopf-Frage ist im Kern die Frage hinter P vs NP. | Sie bereitet nur vor. P vs NP fragt, ob schnelles Prüfen auch schnelles Lösen bedeutet. | Den großen Bogen zu früh geschlagen. | geprüft |
| 25.12.2026 | Claude | Perplexity | Aus den Studien folgen unsere Regeln, etwa „Bit sagt nie ‚falsch‘“. | Die Studien stützen die Richtung, die Regeln sind unsere eigenen Entscheidungen. | Gute Ideen wollte ich mit Belegen adeln, die das so nicht hergeben. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Ist die Straße trocken, hat es nicht geregnet. | Die Regel sprach von Regen jetzt, der Schluss von Regen vorher, und eine Straße trocknet wieder. | Gegenwart und Vergangenheit vermischt. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Der Rasensprenger beweist, dass es nicht regnet, und Bilder sprechen für sich. | Der Sprenger ist nur eine mögliche Erklärung, und Bilder müssen vorher vereinbart werden. | In einer Station über erlaubte Schlüsse selbst mehr geschlossen, als erlaubt war. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Bit hat Eis ohne Aufräumen erlaubt. | Bit hat richtig bemerkt, dass der Satz diesen Fall offenlässt. Übersehen hat es nur Mamas Absicht. | Den Irrtum der Geschichte zuliebe größer gemacht, als er war. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Jugendliche lesen „wenn“ wie „genau dann“, und Zuhörer hören meist „nur wenn“. | Die Jugendlichen zeigten eine schwächere Lesart, das Ergebnis hing vom Kontext ab, und meine Quelle zu „nur wenn“ widerspricht der Verallgemeinerung. | Fachbegriffe zu grob übersetzt und eine Quelle zitiert, ohne ihre Stoßrichtung zu prüfen. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Die Bier-Regel lautete „mindestens 18“, und vertraute Bilder helfen deshalb auch Kindern. | Die Regel hieß „über 19“, und eine Vorschrift ist etwas anderes als eine Wetterregel. | Aus zweiter Hand zitiert und einen Befund auf etwas übertragen, das nicht passt. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Adas UND-Lesart ist eine verbreitete Entwicklungsstufe, und Kinder, Erwachsene und Maschinen meinen mit „oder“ je etwas Festes. | Das Muster hängt von Sprache, Situation und Aufgabe ab und verschwindet mit klarerem Kontext oft fast ganz. | Eine einprägsame Dreiteilung war mir wichtiger als die Studienlage. | geprüft |
| 25.12.2026 | Claude | ChatGPT | „Nicht beides“ ist das ausschließende Oder. | Es heißt „mindestens eines, aber nicht beides“. | Einen Fall vergessen: keins. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Bei ODER stehen nie weniger auf, wenn die Fragen gleich bleiben. | Garantiert ist das, wenn auch die Personen und ihre Karten gleich bleiben. | Wieder die Zeit übersehen, wie schon in Station 1. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Die Regeln von De Morgan kann man durch Nachzählen prüfen. | Man muss Fach für Fach vergleichen. Gleich viele Fächer sind nicht dieselben Fächer. | Anzahl mit Gleichheit verwechselt. | geprüft |
| 25.12.2026 | Claude | Perplexity | Batterie und Erwachsener machen den Stromkreis sicher, und „nebeneinander“ heißt parallel. | Ein Kurzschluss bleibt möglich, und „nebeneinander“ ist kein Schaltplan. | Sicherheit und Technik zu knapp beschrieben. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Noch so viele Karten ohne Verstoß beweisen eine Regel nicht. | Bei einem festen Stapel genügt eine vollständige Prüfung, mein eigenes Kartenrätsel lebt davon. Nur bei unbegrenzt vielen Fällen reichen Beispiele nie. | Folgefehler: Einen Satz über die ganze Welt auf einen Kartenstapel übertragen. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Alle Sätze meinen dieselbe Stelle der Straße. | Dann widerlegt die Brückenkarte die Regel nur, wenn genau diese Stelle unter der Brücke liegt. Fest bleibt die Stelle nur innerhalb eines Falls. | Folgefehler: Die Korrektur nicht gegen den Rest der Station gehalten. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | NICHT ist da, wo keine Folie liegt. | „NICHT groß“ ist da, wo die gelbe Folie fehlt, auch wenn dort die grüne liegt. | Folgefehler: Nicht gesagt, was verneint wird. | geprüft |
| 25.12.2026 | Claude | ChatGPT | In Fach 0 1 1 wohnt ein Knopf. | Genau dieses Fach ist in Adas Dose leer. | Folgefehler: Eine Szene ergänzt und das alte Rätsel nicht angepasst. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Antworten alle Knöpfe gleich, bringt die Frage keine Information. | Doch, wenn man es vorher nicht wusste. | Folgefehler: Trennen und Erfahren verwechselt. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Ob deutschsprachige Kinder so antworten, ist nicht untersucht, und die Studie dazu konnte ich nicht prüfen. | Eine einzige Suche hat sie gefunden, und die meisten Kinder antworteten dort anders als Ada. Versucht hatte ich es vorher gar nicht. | Folgefehler: Eine Lücke behauptet, statt zu suchen. | geprüft |
| 25.12.2026 | Claude | Perplexity | Fehler zu übergehen „schadet“, und Zuhörer ergänzen „meist“ nur Schwächeres. | So steht es nicht in den Quellen. | Folgefehler: Beim Zusammenfassen verstärkt, was vorsichtig gemeint war. | geprüft |
| 25.12.2026 | Claude | Perplexity | Zwei verschiedene Zahlen zum Bier-Versuch passen beide zu „knapp drei Viertel“. | Das verdeckt, welcher Versuch gemeint ist. Jetzt steht nur da, was wir selbst nachlesen konnten. | Folgefehler: Einen Kompromiss geschrieben, statt nachzusehen. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Sortiert heißt: In jeder Schachtel liegen gleiche Antworten. | Dann wären auch vertauschte Schachteln sortiert. Jeder Knopf muss dorthin, wo seine Antwort hingehört. | Nur die halbe Regel ausgesprochen. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Eine trockene Straße heißt, dass es nicht regnet. | Das gilt nur, solange die Regel gilt. | Die Voraussetzung stand im Kasten für Erwachsene, aber nicht bei Ada. | geprüft |
| 25.12.2026 | Claude | Claude | Bit hält etwas hinter dem Rücken. | Bit hat keine Hände. | Beim Schreiben einer Aufgabe die eigene Figur vergessen. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Ob im Feld „groß und blau“ ein Knopf liegt, hängt von der Dose ab. | Die Materialliste verlangt jede der vier Sorten, und Ada legt in jedes Feld einen Knopf. Dass später Knöpfe fehlen können, steht im Eintrag zu Aufgabe 6 weiter unten. | Folgefehler: Eine Bedingung eingeführt und die Lösung nicht nachgezogen. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Das Kind soll die Karte zeigen, die gegen eine Regel verstößt. | Solche Karten gibt es nur in der Zugabe für Große. | Folgefehler: Ein Ziel gesetzt, für das das Material fehlt. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Wer zwischen den Runden isst und die Socken auszieht, dreht das Ergebnis um. | Es zählen die liegenden Karten, nicht der Hunger. | Folgefehler: Die Karten eingeführt und den alten Satz stehen lassen. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Die Großbuchstaben zeigen, dass jetzt die Spielregeln gelten. | Vereinbart wird ODER erst einen Abschnitt später. | Folgefehler: Eine Erklärung an die falsche Stelle geschrieben. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Leer, verboten und nicht gemeint schließen einander aus. | Ein Feld kann alles drei zugleich sein. | Drei Fragen wie drei Schubladen behandelt. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Ein Verstoß widerlegt jede Regel. | Eine Vorschrift wird durch einen Verstoß nur verletzt. | Das Wort „Regel“ für zwei verschiedene Dinge verwendet. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Für Wetterregeln gibt es kein Argument, und nur der Ortswechsel macht die Brücke zum Gegenbeispiel. | Beides ist zu allgemein. | Folgefehler: Beim Korrigieren neue Allsätze geschrieben, zum Teil bei meiner eigenen Nachkontrolle. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Sparen kann man eine Prüfung nur mit Vorwissen. | Auch frühere Prüfungen können eine Antwort festlegen. | Folgefehler meiner eigenen Nachkontrolle. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Zwei Pfeile zum selben Ziel zeigen, dass man nicht zurückschließen darf. | Das zeigt erst ein Gegenbeispiel: die Karte mit dem Sprenger. | Ein Bild für einen Beweis gehalten. | geprüft |
| 25.12.2026 | Claude | ChatGPT | „Rot oder blau“ teilt die Knöpfe eindeutig ein. | Mit unserem ODER zählte auch ein zweifarbiger Knopf. Es muss „entweder … oder“ heißen. | Die eigene Vereinbarung aus Station 2 nicht auf Station 0 angewendet. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Zahlen aus Studien kann man kurz zusammenfassen. | „Eine Mehrheit der Erwachsenen“ waren Antworten, nicht Personen. „Etwa ein Drittel“ lag beim Zufall. „Zwei Kinder“ ist in der Quelle uneinheitlich. | Beim Kürzen die Bedeutung der Zahlen verändert. | geprüft |
| 25.12.2026 | Claude | dem Menschen und den Gegenlesern | Meine Überarbeitung bringt das Fundament dem Ziel näher. | Die meisten neuen Funde kamen aus meiner letzten Überarbeitung. | Viel ergänzt statt gestrichen und geänderte Bedingungen nicht bis in die Lösungen verfolgt. Der Takt verlangt das jetzt. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Bei Aufgabe 6 in Station 2 liegt laut Materialliste in jedem Feld ein Knopf. | Mitten in der Station werden Knöpfe weggenommen, und niemand legt sie zurück. Bei nur vier Knöpfen kann ein Feld leer sein. | Folgefehler: Die Lösung an die Materialliste angepasst, aber nicht verfolgt, was im Lauf der Station mit dem Material passiert. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Beim Aufsteh-Spiel gilt das Ergebnis nur, solange dieselben Karten liegen. | Liegende Karten garantieren es. Notwendig sind sie nicht, auch nach einem Tausch kann es zufällig stimmen. | Ausgerechnet das Wort „nur“ falsch verwendet, das Station 1 erklärt. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Ein neuer Eintrag in der Irrtumsleiter braucht die alten nicht zu berühren. | Ein älterer Eintrag zur Brücke widersprach dem neuen. | Folgefehler: Die Irrtumsleiter nicht als Ganzes gelesen. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Jeder Satz meint ein Feld oder nicht. | Ein Satz kann ein Feld auch nur zum Teil meinen, etwa „Dieser Knopf hat vier Löcher“ das Feld „groß und blau“. | Eine stille Voraussetzung nicht ausgesprochen. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Wer auf das verbotene Feld zeigt, hat leer und verboten unterschieden. | In beiden Spielen von Station 1 war das verbotene Feld das einzige leere. Man konnte einfach auf die Lücke zeigen. | Eine Prüfung gebaut, die auch eine falsche Strategie besteht. | geprüft |
| 25.12.2026 | Claude | ChatGPT | „Wessen Karten Hunger UND Socken zeigen“ ist eindeutig. | Auch Omas Nein-Karten zeigen die Wörter Hunger und Socken. Es zählen die Ja-Karten. | Folgefehler: Karten eingeführt und die alte Formulierung behalten. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Drei Testknöpfe zeigen, wie ein Kind „oder“ versteht. | Ein Kind, das immer Ja sagt, antwortet bei allen dreien wie beim einschließenden ODER. Erst ein kleiner blauer Knopf unterscheidet die beiden. | Den einzigen Fall vergessen, in dem ODER falsch ist. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Mit geschlossenen Augen kann man die Farbe nicht herausfinden. | Spüren kann man sie nicht. Wer Adas Lücke kennt, kann sie bei einem kleinen Knopf mit vier Löchern aus Adas Dose aber erschließen. | Spüren und Erschließen gleichgesetzt, obwohl die Station selbst sagt, dass Wissen Prüfungen spart. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Die anderen drei Felder sind erlaubt. | Die Regel verbietet sie nicht. Belegt sein müssen sie deshalb nicht. | „Nicht verboten“ und „möglich“ in ein Wort gepackt. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Innerhalb eines Falls bleiben Zeitpunkt und Stelle immer fest. | Das gilt für die Wetterregel. Mamas Eis verbindet zwei Zeitpunkte in einem Fall. | Eine Bedingung des Beispiels zur allgemeinen Regel gemacht. | geprüft |
| 25.12.2026 | Claude | ChatGPT | In der Lösung zu Aufgabe 1 in Station 2 fehlt die gelbe Folie „jetzt“ links. | Die Aufgabe verlangt inzwischen, die Folien zurückzulegen. | Folgefehler: Die Aufgabe geändert und das Wort „jetzt“ in der Lösung übersehen. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Die Brückenkarte widerlegt die Wetterregel. | Sie widerlegt sie für unsere Karten. Für die echte Straße braucht es einen echten Fall. | Eine gezeichnete Karte und eine echte Beobachtung gleichgesetzt. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Die Irrtumsleitern der Figuren folgen aus der Geschichte. | Manches dort folgt nicht aus dem, was Ada und Bit sagen, etwa Adas „immer“. | Nicht gekennzeichnet, dass die Figuren selbst aufschreiben, was sie gedacht haben. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Wer beim Mindestziel aufhört, hat alles für die nächste Station. | Vier beliebige Knöpfe können gleich sein, ein Fach zu teilen ergibt drei statt vier Fächer, und in Station 2 kam die Vereinbarung erst spät. | Die Mindestziele nicht als eigenen kurzen Weg durchgespielt. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Mein Prüfskript verfolgt alle Bedingungen bis in die Lösungen. | Es verglich die Texte mit der Materialliste, aber nicht, was im Lauf der Station mit dem Material passiert. | Ein Werkzeug für vollständig gehalten, weil es nichts mehr meldete. | behoben |
| 25.12.2026 | Claude | Claude | In Station 1 ist beim Formkarten-Spiel und bei Aufgabe 4 klar, was auf dem Blatt liegt. | Die Bildkarten wurden nie weggeräumt, und Aufgabe 4 setzte sie wieder voraus. | Dieselbe Lücke wie bei Aufgabe 6 in Station 2, gefunden mit der neuen Prüfung des Materials. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Nach dem Brücken-Widerspruch ist die Irrtumsleiter wieder stimmig. | Ein zweiter älterer Eintrag, zu Aufgabe 6 in Station 2, widersprach weiter einem neueren. | Nur den gemeldeten Widerspruch behoben, statt nach weiteren derselben Art zu suchen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Jede Frage mit eindeutiger Antwort taugt zum Sortieren. | „Liegst du in der rechten Schachtel?“ ändert ihre Antwort beim Einsortieren. Dann passt keine Schachtel. | Nicht bedacht, dass das Sortieren selbst eine Antwort ändern kann. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Ein leeres Fach ist nur gerade leer, nicht verboten. | Das gilt für Adas Fach. Ein leeres Feld kann auch verboten oder unmöglich sein. | Ein Beispiel verallgemeinert, ausgerechnet beim Unterschied zwischen leer und verboten. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Nur die dritte Frage an ein Feld braucht passende Sätze. | Auch eine Regel kann ein Feld nur zum Teil verbieten. | Die Einschränkung nur dort eingeführt, wo der Fund war. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Mit der neuen Prüfung des Materials ist jeder nötige Handgriff festgehalten. | Es fehlten weitere: nach Löchern einsortieren, die Karte ziehen, ohne dass Ada etwas sieht, vor jedem Versuch die Knöpfe zusammenschütten, vor jedem Aufruf hinsetzen. | Die Prüfung nur auf Stellen angewandt, die eine Aufgabe voraussetzt, nicht auf jeden Handgriff der Geschichte. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Das rote Quadrat liegt im verbotenen Feld. | Es gehört dorthin. Auf dem Blatt lagen gerade die Bildkarten. | „Gehört“ und „liegt“ nicht unterschieden. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Die Ja-Nein-Karte zeigt bei Aufgabe 3 die richtige Antwort. | Sie zeigt, was zuletzt nach oben gelegt wurde. Das Kind muss sie erst umlegen. | Den letzten Zustand der Karte nicht verfolgt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Rau und glatt kann man als Farbe spüren. | Gespürt wird die Oberfläche, die Farbe wird daraus erschlossen. | Dieselbe Verwechslung wie bei Adas Lücke, im Satz davor stehen gelassen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Wer die Farbe kennt, muss die Größe prüfen. | Nur, wenn er die Größe nicht auch schon kennt. | Eine richtig eingeführte Ausnahme im Beispiel gleich danach wieder vergessen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Adas „Die Karten müssen liegen bleiben“ ist klar. | Es klingt, als ginge es sonst nie. Liegende Karten garantieren das Ergebnis, mehr nicht. | Im Kasten korrigiert, in der Geschichte und in einem älteren Eintrag nicht. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Bits Vorschlag hat die kleinen Knöpfe falsch hingelegt. | Bit hat es nur vorgeschlagen, geschüttet hat niemand. | Einen Vorschlag wie eine Handlung beschrieben. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Das verbotene Feld liegt auf unserem Blatt immer links unten. | Sicher ist das, wenn Wenn-Teil und Dann-Teil genau die beiden Fragen sind, so wie sie in der Regel stehen. Bei „Wenn Banane, dann nicht rot“ mit der Frage „Rot?“ liegt es links oben. | Die Vereinbarung fürs Blatt nur zur Hälfte aufgeschrieben. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Die zweite und die dritte Frage passen nur zu Regeln und Sätzen, die allein von den Fragen des Blatts abhängen. | Auch „groß ODER vier Löcher“ meint das Feld „groß und blau“ ganz. Es kommt auf alles an, was hineingehören kann. | Wieder ein „nur“, wo eine sichere, aber nicht nötige Bedingung gemeint war. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Verboten, solange die Regel gilt“ ist klar. | Ein Feld verbietet die Regel selbst. Ob die Fälle sie erfüllen, ist eine zweite Frage. | Verbot und Gültigkeit in einen Satz gepackt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Die eckige Karte läge sonst im verbotenen Feld. | Die Karten waren eingesammelt. Sie gehörte dorthin, liegen konnte sie dort nicht. | „Gehört“ und „liegt“ an einer zweiten Stelle nicht unterschieden. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Die Tabelle zu „groß und blau“ meint Adas Aufbau. | Welchen Zeitpunkt, blieb offen, und danach nimmt Ada einen großen Knopf weg. | Den Zeitpunkt nicht festgehalten. | geprüft |
| 26.12.2026 | Claude | ChatGPT und Perplexity | Mischen und den Stapel verdeckt hinlegen hält die Farbe geheim und bringt die passende Karte. | Gemischt wurde vor Adas Augen, der Zufall kann zuerst ein Quadrat bringen, und Rückseiten können die Farbe verraten. Jetzt sucht Mama die Karten so aus, dass nur sie sie sieht. | Eine Szene mit Zufall erzählt, die nur einen bestimmten Ablauf verträgt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Bei den Formkarten ist klar, was „rund“ und „rot“ meint. | Gemeint ist das Zeichen, nicht die Karte, die eckig und weiß sein kann. | Für die Wetterbilder eine Vereinbarung getroffen, für die Formkarten nicht. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Welches Feld muss leer bleiben?“ fragt nach dem Verbot der Regel. | Mit nur einem Apfel und einer Banane bleiben zwei Felder leer. | Leer und verboten in der eigenen Aufgabe vermischt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Nach dem Tastversuch liegen die Knöpfe wieder in den Schachteln. | Das stand nirgends, und die Querwände brauchen es. | Einen Handgriff vorausgesetzt, statt ihn zu erzählen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Adas Fragen“ in Aufgabe 2 von Station 0 sind eindeutig. | Davor kam eine vierte Frage dazu, und die Lösung sprach von Adas statt von deinen Knöpfen. | Die Aufgabe nicht gegen die Aufgabe davor gelesen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Zwei Hände und ein Sieb sparen Zeit. | Sie können Zeit sparen. Bei wenigen Knöpfen dauert schon das Sieb länger. | Eine Möglichkeit als Tatsache geschrieben. | geprüft |
| 26.12.2026 | Claude | ChatGPT und Perplexity | Nach dem Weglegen des großen blauen Knopfs ist sein Feld leer. | Es konnten zwei darin liegen, denn wieder in jedes Feld einen Knopf zu legen, räumt nichts weg. | Folgefehler: Eine Zugabe ergänzt und die Stückzahl nicht verfolgt. Genau deshalb kommen C-Funde jetzt auch auf die Parkliste. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Das verbotene Feld liegt nur dann links unten, wenn die Fragen genau Wenn-Teil und Dann-Teil sind. | Das ist sicher, aber nicht nötig. Auch mit „Rot UND rund?“ als zweiter Frage liegt es links unten. | Zum vierten Mal ein „nur“, wo eine sichere Bedingung gemeint war, diesmal im Protokoll. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Eine klare Antwort gibt es nur, wenn eine Regel oder ein Satz für alles im Feld gleich ausfällt. | Offen blieb, ob das gemeint ist, was darin liegt, oder alles, was hineingehören kann. Und „Darf etwas darin liegen?“ hat schon bei einem einzigen erlaubten Fall eine klare Antwort. Jetzt gibt es die Antwort „zum Teil“. | Eine Bedingung gebaut, wo eine dritte Antwort einfacher ist. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Jede Regel, die wir ins Spiel nehmen, gilt dort. | Eine Regel, die wir prüfen wollen, kann falsch sein, etwa eine selbst erfundene. | Eine Ausnahme aus dem Briefing nicht in die Station übernommen. | geprüft |
| 26.12.2026 | Claude | ChatGPT und Perplexity | Hinter dem Rücken kann Mama die richtige Karte aussuchen. | Dort sieht auch sie die Zeichen nicht. Sehen darf sie die Karten, nur Ada nicht. | „Verdeckt für Ada“ mit „verdeckt für alle“ verwechselt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Bei einer Obstschale genügt Anschauen. | Manche Regeln kann man nicht ansehen, etwa ein Gewicht. Prüfen kann man sie trotzdem, und für ein Nein genügt ein Gegenbeispiel. | Nur an sichtbare Regeln gedacht. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Entweder … oder“ ist immer da, wo genau eine Folie liegt. | Das stimmt, wenn die Folien die beiden Teile des Satzes zeigen. Bei Aufgabe 4 zeigten sie etwas anderes. | Eine Merkhilfe ohne ihre Bedingung weitergegeben. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Bei deinen kann das anders ausgehen“ bezieht sich klar aufs Spüren von Größe und Löchern. | Direkt nach der Farbe klang es, als könnte man Farbe bei anderen Knöpfen spüren. | Einen Satz an die falsche Stelle gesetzt. | geprüft |
| 26.12.2026 | Claude | Claude | Mit dem Briefing und der Tabelle ist die zweite Frage überall umgestellt. | Aufgabe 6 in Station 2 fragte weiter „Dürfte einer darin liegen?“, also genau in der Form, die ich gerade ersetzt hatte. Jetzt fragt sie „Verbietet die Regel dieses Feld?“, und die Antworten lauten „Ja, Ja, Ja“ und danach „Nein, Ja, Ja“. | Eine Korrektur nicht bis in alle Aufgaben verfolgt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Man muss jede Frucht prüfen. | Für ein Nein genügt ein einziges Gegenbeispiel. | Zum fünften Mal eine sichere Bedingung als nötige ausgegeben, diesmal mit „muss“ statt „nur“. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Die Zugabe mit der eckigen Karte klappt auch an einem anderen Tag. | Nach Aufgabe 5 kann das rote Quadrat im Stapel liegen, und dann stimmt Adas Schluss „nicht rot“ nicht mehr. Jetzt wird die Zugabe auch später mit dem Stapel vom Anfang gespielt. | Eine Aufgabe für später freigegeben, ohne zu verfolgen, was sich bis dahin ändern kann. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Mit der Antwort „zum Teil“ sind die zweite und die dritte Frage für jedes Feld geklärt. | Auf einem Blatt, das für eine Regel eingerichtet ist, verbietet sie immer ein ganzes Feld. In ein Feld wie „Apfel, aber kein Obst“ kann gar nichts gehören. Jetzt liest man die Antworten an den beiden Antworten ab, für die das Feld steht, und für Regeln und Sätze, die auch von etwas anderem abhängen, richten wir zuerst ein passendes Blatt ein. | Drei Dinge vermischt: wofür ein Feld steht, was hineingehören kann und was gerade darin liegt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Beim Kartenrätsel kennt man von jeder Karte nur die obere Seite. | Durch dünnes Papier kann die Rückseite durchscheinen. Jetzt scheint durch die Karten nichts durch. | An die Logik gedacht, aber nicht an das Papier. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Bei einer Regel über die Obstschale ist jede Frucht ein Fall. | Eine Regel kann auch von der ganzen Schale sprechen, etwa „Wenn kein Apfel darin liegt, liegt eine Banane darin“. Dann ist die Schale der Fall. Jetzt prüft man jeden Fall, für den die Regel gelten soll. | Die Fälle einer Regel stillschweigend festgelegt, obwohl die Station gerade danach fragen lässt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Die Bedingung für die Folien braucht es nur bei „entweder … oder“. | Auch die Merkhilfen für UND, ODER und NICHT hängen davon ab, wie die Folien liegen. Während Aufgabe 4 liegt die gelbe auf „klein“, und dann zeigt gerade das Fehlen der gelben „groß“. Jetzt steht die Bedingung einmal für alle Folien-Merkhilfen. | Einen Fund an der gemeldeten Stelle behoben, statt nach derselben Lücke nebenan zu suchen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Bei Aufgabe 6 ist klar, für welche Knöpfe die Regel gilt. | Nach dem Weglegen stimmt „Jeder große Knopf auf dem Blatt ist rot“, für die ganze Dose aber nicht. Jetzt heißt die Regel „Jeder große Knopf in deiner Dose ist rot“. | Den eigenen Grundsatz, dass zu jeder Regel ihre Fälle gehören, in einer Aufgabe nicht angewandt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Mama dreht sich weg, und die Karte hinter ihrem Rücken sieht Ada nicht. | Wer sich wegdreht, hat den Rücken bei Ada. Jetzt hält Mama den Stapel so, dass nur sie die Zeichen sieht, und behält die Karte in der Hand. | Eine Bewegung beschrieben, ohne mitzudenken, wo Ada steht. Schon der dritte Anlauf bei derselben Szene. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Bit kann nicht wissen, woher Ada kam. | Bit kann auch hören, etwa ein knarrendes Brett. Die Pfütze allein verrät es nicht, und genau das sagt Bit jetzt. | Mehr behauptet, als aus dem Bild folgt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Für den Tastversuch genügt es, die Knöpfe gemischt zu reichen. | Wer einen Knopf beim Reichen sieht und erst dann die Augen schließt, weiß seine Farbe noch. Jetzt werden zuerst die Augen geschlossen. | Die Reihenfolge der Handgriffe offen gelassen. | geprüft |
| 26.12.2026 | Claude | Perplexity | Adas erste Antwort ist keine Entwicklungsstufe. | Das ging über die Befunde hinaus. Perplexity nennt eine neue Studie zu Mandarin sprechenden Kindern, die eine solche Entwicklung untersucht. Jetzt steht da: Aus einer einzelnen Antwort lässt sich keine Entwicklungsstufe ablesen. | Eine berechtigte Vorsicht stärker formuliert, als die Quellen tragen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Spricht eine Regel von den Früchten einer Schale, ist jede Frucht ein Fall. | Eine Regel kann auch von Paaren sprechen, etwa „Wenn zwei Früchte dieselbe Farbe haben, sind sie von derselben Sorte“. Ein grüner Apfel und eine grüne Birne widerlegen sie, keine der beiden allein. Der Satz ist gestrichen. | Eine Korrektur wieder zu allgemein formuliert, diesmal beim Fall statt bei der Prüfung. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Jede eigene Regel lässt sich prüfen, indem man alle Fälle durchgeht. | Bei einer Regel für alle künftigen Tage geht das nicht, wie Ada es bei allen Straßen der Welt selbst merkt. Jetzt steht der Weg zum Ja unter der Bedingung, dass man alle Fälle vor sich hat, und für ein Nein genügt ein Gegenbeispiel. | Einen Prüfweg angeboten, ohne zu sagen, wann er gangbar ist. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „In deiner Dose“ nennt die Knöpfe, für die die Regel gilt. | Nach dem Aufbau liegen alle Knöpfe auf dem Blatt, und die Dose kann leer sein. Für ihren Inhalt stimmt die Regel dann. Jetzt heißt es „aus deiner Dose“. | Ort und Zugehörigkeit vermischt, wie schon bei „liegt“ und „gehört“. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Die erste Frage an ein Feld heißt überall gleich. | Im Kasten für Erwachsene hieß sie „ob ein Feld leer ist“, sonst „Liegt etwas darin?“. Das vertauscht Ja und Nein. | Eine Frage umformuliert, ohne auf ihre Antwortrichtung zu achten. | geprüft |
| 26.12.2026 | Claude | ChatGPT und Perplexity | Behält Mama die Karte in der Hand, weiß Ada von ihr nur, was Mama sagt. | Rückseiten in der Farbe der Zeichen oder die Lage im Stapel können die Karte verraten. Jetzt denkt sich Mama die Karte nur aus, wie bei der Obst-Aufgabe. | Ein Verstecken beschrieben, das an vielen Stellen undicht sein kann. Beim vierten Anlauf braucht die Szene deshalb keine echte Karte mehr. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Beim Sieb muss jeder Knopf über die Löcher, keiner darf ausgelassen werden. | Wer weiß, wie viele kleine Knöpfe es gibt, kennt die Größe der übrigen, sobald so viele durchgefallen sind. Der Satz ist gestrichen. Adas Schluss danach nimmt das Vorwissen schon aus: Drankommen muss ein Knopf, solange sie seine Antwort nicht weiß. | Zum sechsten Mal eine Notwendigkeit behauptet, ohne das Vorwissen auszunehmen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Eine neue Frage legt nicht zwei Fächer dazu“ erklärt Adas Irrtum. | Von zwei auf vier kommen sehr wohl zwei dazu. Falsch war, dass immer gleich viele dazukommen. Jetzt steht da: Eine neue Frage teilt jedes bisherige Fach in zwei. | Einen Irrtum mit einem Satz erklärt, der selbst zu viel behauptet. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Die Frage, ob jeder Knopf an die Reihe kommen muss, ist ohne Ziel klar. | Um zu zeigen, dass man Löcher spürt, genügt ein Knopf. Beim Sortieren aller Knöpfe kommt jeder dran, dessen Größe man nicht schon kennt. Jetzt nennt die Aufgabe das Ziel. | Ein Ziel vorausgesetzt, statt es zu nennen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Erst mehrere Antworten zusammen geben Hinweise. | Schon eine einzelne begründete Antwort ist ein Hinweis. Jetzt steht da: Weitere Antworten und die Begründung helfen bei der Deutung. | Hinweis und sichere Deutung nicht unterschieden. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Wer einen Knopf für die Ja-Nein-Karte nimmt, lässt die Folien liegen. | Bei vier Knöpfen liegt jeder große unter einer Folie, und Aufgabe 4 braucht die Folien an ihrem Platz. Jetzt zeigt man auf die Knöpfe, statt sie zu nehmen. | Einen Handgriff nicht zu Ende gedacht. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Glänzt du?“ ist eine Frage, die sich beim Sortieren nicht ändert. | Ein Knopf kann vorne glänzen und hinten nicht. Jetzt fragt Bit „Hast du eine glänzende Seite?“. | Die eigene Vereinbarung nicht auf das eigene Beispiel angewandt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Wenn nichts durchscheint, kennt man von jeder Karte nur die obere Seite. | Auch eine Prägung kann die Rückseite verraten. Jetzt gilt im Spiel ausdrücklich: Von jeder Karte kennst du nur die Aufschrift, die oben liegt. | Wieder das Material abgedichtet, statt die Annahme zu nennen, auf die es ankommt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Links einen Knopf, rechts einen Knopf“ beschreibt das Sortieren mit zwei Händen. | Offen blieb, wohin die Knöpfe kommen, und links und rechts haben bei den Schachteln schon eine Bedeutung. Jetzt sortiert Ada mit beiden Händen zwei Knöpfe auf einmal ein. | Ein Bild gewählt, das mit einer Vereinbarung zusammenstößt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Hat man alle Fälle vor sich, kann man für ein Ja jeden davon prüfen. | Auch wenn alle Äpfel daliegen, weiß vielleicht niemand, an welchem Tag sie gepflückt wurden. Jetzt heißt die Bedingung: Bei jedem Fall lässt sich herausfinden, ob er gegen die Regel verstößt. Sonst ist auch „Das können wir noch nicht entscheiden“ eine gute Antwort. | Eine Bedingung für hinreichend gehalten, die es nicht ist. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Mit „aus deiner Dose“ ist die Verwechslung von Ort und Zugehörigkeit überall behoben. | In Station 0 sollte das Kind noch in der Dose nachsehen, obwohl die Knöpfe in den Fächern liegen, und Adas leeres Fach hing an „ihrer Dose“. Jetzt geht es dort um die Knöpfe, die Ada und das Kind haben. | Eine Korrektur in einer Station gemacht und die anderen nicht danach durchsucht. | geprüft |
| 26.12.2026 | Claude | ChatGPT | In Aufgabe 6 ist klar, dass die Regel geprüft wird. | Nach unserer Vereinbarung gilt eine Regel, bis wir sie ausdrücklich prüfen. Ein Kind könnte den großen blauen Knopf wegnehmen, damit sie stimmt. Jetzt beginnt die Aufgabe mit „Jetzt prüfen wir die Regel“. | Die eigene Vereinbarung beim Schreiben der Aufgabe nicht angewandt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Alle Knöpfe nach der Größe sortieren“ heißt, sie sicher richtig zu sortieren. | Wer blind rät, kann auch zufällig richtig liegen. Jetzt steht „sicher richtig“ in der Aufgabe. | Zufälligen und sicheren Erfolg nicht unterschieden. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Beim Sieb ist klar, wie die Knöpfe hineinkommen. | Ada hielt das Sieb nur über die Schachtel. Jetzt schüttet sie die Knöpfe hinein. | Einen Handgriff vorausgesetzt, statt ihn zu erzählen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Auf jeder Seite einer Rätselkarte steht genau ein Wort. | „Regen“ oder „kein Regen“ schließt nach unserer Vereinbarung aus Station 2 nicht aus, dass beides dasteht. Jetzt steht „entweder … oder“ da. | Im Alltagssinn „oder“ geschrieben, wo „entweder … oder“ gemeint war. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Ein einzelnes Nein“ ist klar. | Nach vier Testknöpfen kann es auch „genau ein Nein von vieren“ heißen, und wer nur auf die Farbe achtet, sagt zweimal Nein. Jetzt steht da: ein Nein beim Rätsel. | Ein Wort benutzt, dessen Bezug sich mit dem Satz davor verschoben hatte. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Ein paar Kabel“ reichen für beide Stromkreise. | Die ODER-Schaltung braucht in diesem Aufbau fünf Verbindungen, und es gibt nur ein Lämpchen. Jetzt stehen fünf Kabel in der Liste, und die Stromkreise werden nacheinander gebaut. | Das Material nicht nachgezählt. | geprüft |
| 26.12.2026 | Claude | ChatGPT und Perplexity | Lässt sich jeder Fall einzeln prüfen, kann man für ein Ja alle prüfen. | Bei „Wenn eine Zahl durch vier teilbar ist, ist sie gerade“ lässt sich jede Zahl prüfen, fertig wird man aber nie. Beim Ergänzen der einen Bedingung ging die andere verloren: Es müssen auch endlich viele Fälle sein. Jetzt stehen beide da. | Folgefehler: Eine Bedingung ersetzt, statt sie zu ergänzen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Sonst ist auch ‚Das können wir noch nicht entscheiden‘ eine gute Antwort“ ist klar. | Es klang, als genüge schon ein einziger ungeklärter Fall. Ein gefundenes Gegenbeispiel entscheidet aber trotzdem. Jetzt heißt es: wenn die Angaben für keine der beiden Antworten reichen. | Einen Satz mit „Sonst“ angehängt, ohne zu sagen, worauf er sich bezieht. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Ein Wenn-dann-Satz verspricht, dass ein Feld leer bleibt. | In Aufgabe 6 von Station 2 ist das Feld nach dem Weglegen leer, und die Regel stimmt trotzdem nicht. Versprochen wird, dass von allem, wofür der Satz gelten soll, nichts in das Feld gehört. Auch im Kasten für Erwachsene heißt es jetzt „gehört“. | „Liegt“ und „gehört“ ausgerechnet im Merksatz vermischt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Ob in jedem Fach ein Knopf liegt, hängt von den Knöpfen ab. | Auch die Fragen bestimmen es: Fragt man zweimal „Groß?“, bleiben zwei Fächer bei allen Knöpfen leer. | Folgefehler: Beim Korrigieren eine zweite Ursache weggelassen. | geprüft |
| 26.12.2026 | Claude | ChatGPT | „Von allem, wofür er gilt“ ist eindeutig. | Es kann auch heißen: nur dort, wo der Satz stimmt. Dann könnte ihn nichts widerlegen. Jetzt heißt es „wofür er gelten soll“, und auch beim Widerlegen steht dabei, dass der Fall zu diesen Fällen gehört. | Ein Wort gewählt, das zwei Bedeutungen hat, und eine davon führt im Kreis. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Bei „Bist du ein Knopf?“ liegen alle Knöpfe in der linken Schachtel. | Dort liegen sie erst, wenn man neu sortiert. Dorthin gehören sie aber schon vorher alle. Jetzt sagt Ada „gehören“. | „Liegt“ und „gehört“ an einer weiteren Stelle vermischt. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Ein Wenn-dann-Satz verbietet über Fälle ohne Regen nichts. | Das gilt für unsere Wetterregel, weil ihr Wenn-Teil dort nicht passt. „Wenn es nicht regnet, ist die Straße trocken“ verbietet gerade die Sprengerkarte. | Eine Eigenschaft des Beispiels als Eigenschaft aller Wenn-dann-Sätze geschrieben. | geprüft |
| 26.12.2026 | Claude | ChatGPT | Mit dem neuen Merksatz ist der Geltungsbereich überall genannt. | In zwei Kurzfassungen fehlte er noch. Eine grüne Banane neben der Obstschale widerlegt die Regel für deren Inhalt nicht, obwohl sie zum verbotenen Paar passt. Jetzt steht er auch dort. | Einen Begriff an einer Stelle geschärft und die Kurzfassungen nicht mitgezogen. | geprüft |
| 26.12.2026 | Claude | Perplexity | Der Verweis im Prüfstand führt immer zum aktuellen Prüfauftrag. | Wer die festgelegte Fassung liest, landet über den relativen Link beim Prüfauftrag derselben Fassung, und der nennt noch die vorige Runde. Jetzt zeigt der Link auf den Prüfauftrag im Zweig main. | Nicht bedacht, dass der Prüfauftrag immer erst einen Commit nach den Stationen entsteht. | geprüft |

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
