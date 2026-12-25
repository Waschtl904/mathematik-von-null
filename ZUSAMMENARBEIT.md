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
3. **Prüfung:** Perplexity und ChatGPT lesen die Station über ihren Link, unabhängig voneinander.
4. **Rückmeldung:** Der Mensch bringt Claude die Rückmeldungen, jeweils mit Absender.
5. **Einarbeiten:** Claude arbeitet sie ein oder begründet, warum nicht. Wo es geht, korrigiert Claude durch Streichen statt Ergänzen, denn jeder neue Satz kann neue Fehler bringen. Danach verfolgt Claude jede geänderte Bedingung bis in Lösungen und Merksätze, rechnet alle Aufgaben nach und liest die ganze Station von vorn. Bei Streit entscheidet der Mensch.
6. **Praxistest:** Der Mensch probiert die Station mit echten Dingen aus.

Die große Runde lohnt sich für fertige Stationen, nicht für jeden Satz. Sonst wird der Dirigent zum Postboten.

## Spielregeln

- **Ein Gedächtnis.** Was gilt, steht in diesem Repo. Jede KI liest hier nach, statt sich auf Schnipsel zu verlassen.
- **Ein Autor pro Text.** Die anderen machen Vorschläge, schreiben aber nicht um. So bleibt die Stimme von Ada und Bit ganz.
- **Kritik ausdrücklich bestellen.** Jede KI bekommt den Auftrag, streng zu sein. Sonst wird gelobt statt geprüft.
- **Kleist gilt auch für uns.** Kritik zielt aufs Werk, nie auf die KI. Wer einen Fehler findet, fragt zuerst: Wie bist du darauf gekommen?
- **Irrtumsleiter fürs Team.** Jeder Fehler, den einer beim anderen findet, kommt als Sprosse in die Liste unten. Fehlerfinden ist ein Beitrag, kein Sieg.
- **Entscheidungsbuch.** Was der Mensch entschieden hat, wird unten mit kurzem Grund notiert. So wird nichts dreimal diskutiert.

## So sieht eine Rückmeldung aus

| Stelle | Schwere | Problem | Vorschlag | Beleg |
|---|---|---|---|---|
| Abschnitt oder Satz | A, B oder C | was falsch, unklar oder zu schwer ist | wie es besser ginge | Quelle oder Rechnung, wo nötig |

**A** heißt falsch oder widersprüchlich, **B** missverständlich, **C** Verbesserungsvorschlag. So sieht man auf einen Blick, wie ernst eine Rückmeldung ist, auch wenn sie viele Zeilen hat.

## Aufträge zum Kopieren

Für eine andere Station den Link zur Station austauschen. Nicht jede KI kann die Raw-Links öffnen, deshalb steht die normale GitHub-Seite jeweils dabei.

**Für Perplexity:**

```
Du bist Faktenprüfer in einem deutschsprachigen Lernprojekt namens „Mathematik von Null“.

Lies zuerst das Briefing:
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/BRIEFING.md
(falls das nicht geht: https://github.com/Waschtl904/mathematik-von-null/blob/main/BRIEFING.md)

Lies dann die Station:
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/stationen/00-die-unterscheidung/README.md
(falls das nicht geht: https://github.com/Waschtl904/mathematik-von-null/blob/main/stationen/00-die-unterscheidung/README.md)

Deine Aufgabe: Prüfe im Abschnitt „Für Erwachsene“ jede Behauptung und jede Quelle. Stimmen Zitate, Jahreszahlen, Studiendetails und Zuschreibungen? Belegen die Quellen wirklich, was behauptet wird? Fehlt etwas Wichtiges, oder gibt es neuere Forschung, die widerspricht?

Regeln:
- Sei streng. Lob hilft uns nicht, gefundene Fehler schon.
- Wenn du einen Link nicht öffnen kannst, sag das ausdrücklich, statt zu raten.
- Schreib die Geschichte nicht um, mach nur Vorschläge.
- Antworte als Tabelle mit den Spalten Stelle, Schwere, Problem, Vorschlag, Beleg. Schwere A heißt falsch oder widersprüchlich, B missverständlich, C Verbesserungsvorschlag.
- Nenne alles, was du findest, die schwersten zuerst. Findest du nichts, schreib das ausdrücklich.
- Schließ mit einem Satz: Was ist das größte Risiko dieser Station?
```

**Für ChatGPT:**

```
Du bist Mathe-Gegenleser in einem deutschsprachigen Lernprojekt namens „Mathematik von Null“.

Lies zuerst das Briefing:
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/BRIEFING.md
(falls das nicht geht: https://github.com/Waschtl904/mathematik-von-null/blob/main/BRIEFING.md)

Lies dann die Station:
https://raw.githubusercontent.com/Waschtl904/mathematik-von-null/main/stationen/00-die-unterscheidung/README.md
(falls das nicht geht: https://github.com/Waschtl904/mathematik-von-null/blob/main/stationen/00-die-unterscheidung/README.md)

Deine Aufgabe: Prüfe die ganze Station auf mathematische Fehler, auch die Rätsel, den Schanzentest und die Lösungen. Prüfe außerdem, ob die Mathematik für Adas Alter machbar ist und ob die Erklärungen tragen. Schlag, wo es hilft, einen anderen Erklärungsweg vor.

Regeln:
- Sei streng. Lob hilft uns nicht, gefundene Fehler schon.
- Wenn du einen Link nicht öffnen kannst, sag das ausdrücklich, statt zu raten.
- Schreib die Geschichte nicht um, mach nur Vorschläge.
- Antworte als Tabelle mit den Spalten Stelle, Schwere, Problem, Vorschlag, Beleg. Schwere A heißt falsch oder widersprüchlich, B missverständlich, C Verbesserungsvorschlag.
- Nenne alles, was du findest, die schwersten zuerst. Findest du nichts, schreib das ausdrücklich.
- Schließ mit einem Satz: Was ist das größte Risiko dieser Station?
```

## Irrtumsleiter fürs Team

**Stand:** „Geprüft“ heißt, eine spätere Runde hat die Korrektur bestätigt. „Behoben“ heißt, sie ist korrigiert, aber noch nicht wieder gegengelesen. Ein „Folgefehler“ ist erst durch eine Korrektur entstanden.

| Datum | Wer irrte | Gefunden von | Was ich dachte | Was wirklich war | Warum | Stand |
|---|---|---|---|---|---|---|
| 25.12.2026 | Claude | dem Menschen | Die Fangfrage „Was lernt ein Kind, wenn man es ermahnt?“ will eine gründliche Analyse, und „die Antwort nachlesen“ heißt, die Forschung zu prüfen. | Gesucht war eine Pointe: Kleists „Ermahnen, mein Freund!“ | Zu wörtlich genommen und nach dem Wortlaut der Frage gesucht statt nach ihrer Quelle. | erledigt |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Um zu sortieren, muss man jeden Knopf anschauen. | Das Sieb sortiert ohne Anschauen, und mit Wissen über die Antwort ist manche Prüfung gar nicht nötig. | „Anschauen“ mit „prüfen“ verwechselt und die Bedingungen weggelassen. Mein eigenes Beispiel hat mich widerlegt. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Bei Grundschulkindern ist der Vorteil von „erst knobeln“ nur schwächer. | Für die 2. bis 5. Klasse sprachen die Ergebnisse für „erst erklären“. | Nur eine Pressezusammenfassung gelesen statt des Originals. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | n Fragen ergeben 2ⁿ Gruppen. | Es gibt 2ⁿ mögliche Fächer, manche bleiben leer. | Gedacht habe ich an die Wände, geschrieben habe ich Gruppen. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Ein Bit ist die Information einer Ja-Nein-Antwort. | Bit heißt eine Ziffer und auch eine Maßeinheit. Genau ein Bit liefert eine Ja-Nein-Antwort dann, wenn vorher beide Antworten gleich wahrscheinlich waren. | Zwei Bedeutungen desselben Wortes vermischt. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Die Knopf-Frage ist im Kern die Frage hinter P vs NP. | Sie bereitet nur vor. P vs NP fragt, ob schnelles Prüfen auch schnelles Lösen bedeutet. | Den großen Bogen zu früh geschlagen. | geprüft |
| 25.12.2026 | Claude | Perplexity | Aus den Studien folgen unsere Regeln, etwa „Bit sagt nie ‚falsch‘“. | Die Studien stützen die Richtung, die Regeln sind unsere eigenen Entscheidungen. | Gute Ideen wollte ich mit Belegen adeln, die das so nicht hergeben. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Ist die Straße trocken, hat es nicht geregnet. | Die Regel sprach von Regen jetzt, der Schluss von Regen vorher, und eine Straße trocknet wieder. | Gegenwart und Vergangenheit vermischt. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Der Rasensprenger beweist, dass es nicht regnet, und Bilder sprechen für sich. | Der Sprenger ist nur eine mögliche Erklärung, und Bilder müssen vorher vereinbart werden. | In einer Station über erlaubte Schlüsse selbst mehr geschlossen, als erlaubt war. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Bit hat Eis ohne Aufräumen erlaubt. | Bit hat richtig bemerkt, dass der Satz diesen Fall offenlässt. Übersehen hat es nur Mamas Absicht. | Den Irrtum der Geschichte zuliebe größer gemacht, als er war. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Jugendliche lesen „wenn“ wie „genau dann“, und Zuhörer hören meist „nur wenn“. | Die Jugendlichen zeigten eine schwächere Lesart, das Ergebnis hing vom Kontext ab, und meine Quelle zu „nur wenn“ widerspricht der Verallgemeinerung. | Fachbegriffe zu grob übersetzt und eine Quelle zitiert, ohne ihre Stoßrichtung zu prüfen. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Die Bier-Regel lautete „mindestens 18“, und vertraute Bilder helfen deshalb auch Kindern. | Die Regel hieß „über 19“, und eine Vorschrift ist etwas anderes als eine Wetterregel. | Aus zweiter Hand zitiert und einen Befund auf etwas übertragen, das nicht passt. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Adas UND-Lesart ist eine verbreitete Entwicklungsstufe, und Kinder, Erwachsene und Maschinen meinen mit „oder“ je etwas Festes. | Das Muster hängt von Sprache, Situation und Aufgabe ab und verschwindet mit klarerem Kontext oft fast ganz. | Eine einprägsame Dreiteilung war mir wichtiger als die Studienlage. | geprüft |
| 25.12.2026 | Claude | ChatGPT | „Nicht beides“ ist das ausschließende Oder. | Es heißt „mindestens eines, aber nicht beides“. | Einen Fall vergessen: keins. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Bei ODER stehen nie weniger auf, wenn die Fragen gleich bleiben. | Auch die Personen und ihre Antworten müssen gleich bleiben. | Wieder die Zeit übersehen, wie schon in Station 1. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Die Regeln von De Morgan kann man durch Nachzählen prüfen. | Man muss Fach für Fach vergleichen. Gleich viele Fächer sind nicht dieselben Fächer. | Anzahl mit Gleichheit verwechselt. | geprüft |
| 25.12.2026 | Claude | Perplexity | Batterie und Erwachsener machen den Stromkreis sicher, und „nebeneinander“ heißt parallel. | Ein Kurzschluss bleibt möglich, und „nebeneinander“ ist kein Schaltplan. | Sicherheit und Technik zu knapp beschrieben. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Noch so viele Karten ohne Verstoß beweisen eine Regel nicht. | Bei einem festen Stapel genügt eine vollständige Prüfung, mein eigenes Kartenrätsel lebt davon. Nur bei unbegrenzt vielen Fällen reichen Beispiele nie. | Folgefehler: Einen Satz über die ganze Welt auf einen Kartenstapel übertragen. | behoben |
| 25.12.2026 | Claude | ChatGPT | Alle Sätze meinen dieselbe Stelle der Straße. | Dann könnte die Brücke die Regel nie widerlegen. Fest bleibt die Stelle nur innerhalb eines Falls. | Folgefehler: Die Korrektur nicht gegen den Rest der Station gehalten. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | NICHT ist da, wo keine Folie liegt. | „NICHT groß“ ist da, wo die gelbe Folie fehlt, auch wenn dort die grüne liegt. | Folgefehler: Nicht gesagt, was verneint wird. | behoben |
| 25.12.2026 | Claude | ChatGPT | In Fach 0 1 1 wohnt ein Knopf. | Genau dieses Fach ist in Adas Dose leer. | Folgefehler: Eine Szene ergänzt und das alte Rätsel nicht angepasst. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Antworten alle Knöpfe gleich, bringt die Frage keine Information. | Doch, wenn man es vorher nicht wusste. | Folgefehler: Trennen und Erfahren verwechselt. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Ob deutschsprachige Kinder so antworten, ist nicht untersucht, und die Studie dazu konnte ich nicht prüfen. | Eine einzige Suche hat sie gefunden, und die meisten Kinder antworteten dort anders als Ada. Versucht hatte ich es vorher gar nicht. | Folgefehler: Eine Lücke behauptet, statt zu suchen. | behoben |
| 25.12.2026 | Claude | Perplexity | Fehler zu übergehen „schadet“, und Zuhörer ergänzen „meist“ nur Schwächeres. | So steht es nicht in den Quellen. | Folgefehler: Beim Zusammenfassen verstärkt, was vorsichtig gemeint war. | geprüft |
| 25.12.2026 | Claude | Perplexity | Zwei verschiedene Zahlen zum Bier-Versuch passen beide zu „knapp drei Viertel“. | Das verdeckt, welcher Versuch gemeint ist. Jetzt steht nur da, was wir selbst nachlesen konnten. | Folgefehler: Einen Kompromiss geschrieben, statt nachzusehen. | geprüft |
| 25.12.2026 | Claude | ChatGPT | Sortiert heißt: In jeder Schachtel liegen gleiche Antworten. | Dann wären auch vertauschte Schachteln sortiert. Jeder Knopf muss dorthin, wo seine Antwort hingehört. | Nur die halbe Regel ausgesprochen. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Eine trockene Straße heißt, dass es nicht regnet. | Das gilt nur, solange die Regel gilt. | Die Voraussetzung stand im Kasten für Erwachsene, aber nicht bei Ada. | behoben |
| 25.12.2026 | Claude | Claude | Bit hält etwas hinter dem Rücken. | Bit hat keine Hände. | Beim Schreiben einer Aufgabe die eigene Figur vergessen. | geprüft |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Ob im Feld „groß und blau“ ein Knopf liegt, hängt von der Dose ab. | Laut Materialliste liegt in jedem Feld einer. | Folgefehler: Eine Bedingung eingeführt und die Lösung nicht nachgezogen. | behoben |
| 25.12.2026 | Claude | ChatGPT | Das Kind soll die Karte zeigen, die gegen eine Regel verstößt. | Solche Karten gibt es nur in der Zugabe für Große. | Folgefehler: Ein Ziel gesetzt, für das das Material fehlt. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Wer zwischen den Runden isst und die Socken auszieht, dreht das Ergebnis um. | Es zählen die liegenden Karten, nicht der Hunger. | Folgefehler: Die Karten eingeführt und den alten Satz stehen lassen. | behoben |
| 25.12.2026 | Claude | ChatGPT | Die Großbuchstaben zeigen, dass jetzt die Spielregeln gelten. | Vereinbart wird ODER erst einen Abschnitt später. | Folgefehler: Eine Erklärung an die falsche Stelle geschrieben. | behoben |
| 25.12.2026 | Claude | ChatGPT | Leer, verboten und nicht gemeint schließen einander aus. | Ein Feld kann alles drei zugleich sein. | Drei Fragen wie drei Schubladen behandelt. | behoben |
| 25.12.2026 | Claude | ChatGPT | Ein Verstoß widerlegt jede Regel. | Eine Vorschrift wird durch einen Verstoß nur verletzt. | Das Wort „Regel“ für zwei verschiedene Dinge verwendet. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Für Wetterregeln gibt es kein Argument, und nur der Ortswechsel macht die Brücke zum Gegenbeispiel. | Beides ist zu allgemein. | Folgefehler: Beim Korrigieren neue Allsätze geschrieben, zum Teil bei meiner eigenen Nachkontrolle. | behoben |
| 25.12.2026 | Claude | ChatGPT | Sparen kann man eine Prüfung nur mit Vorwissen. | Auch frühere Prüfungen können eine Antwort festlegen. | Folgefehler meiner eigenen Nachkontrolle. | behoben |
| 25.12.2026 | Claude | ChatGPT | Zwei Pfeile zum selben Ziel zeigen, dass man nicht zurückschließen darf. | Das zeigt erst ein Gegenbeispiel: die Karte mit dem Sprenger. | Ein Bild für einen Beweis gehalten. | behoben |
| 25.12.2026 | Claude | ChatGPT | „Rot oder blau“ teilt die Knöpfe eindeutig ein. | Mit unserem ODER zählte auch ein zweifarbiger Knopf. Es muss „entweder … oder“ heißen. | Die eigene Vereinbarung aus Station 2 nicht auf Station 0 angewendet. | behoben |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Zahlen aus Studien kann man kurz zusammenfassen. | „Eine Mehrheit der Erwachsenen“ waren Antworten, nicht Personen. „Etwa ein Drittel“ lag beim Zufall. „Zwei Kinder“ ist in der Quelle uneinheitlich. | Beim Kürzen die Bedeutung der Zahlen verändert. | behoben |
| 25.12.2026 | Claude | dem Menschen und den Gegenlesern | Meine Überarbeitung bringt das Fundament dem Ziel näher. | Die meisten neuen Funde kamen aus meiner letzten Überarbeitung. | Viel ergänzt statt gestrichen und geänderte Bedingungen nicht bis in die Lösungen verfolgt. Der Takt verlangt das jetzt. | behoben |

## Entscheidungsbuch

| Datum | Entscheidung | Grund |
|---|---|---|
| 24.12.2026 | Das Ziel der Reise ist P vs NP statt der Riemannschen Vermutung. | Die RH gilt seit November 2026 als bewiesen, formal geprüft in Lean. |
| 24.12.2026 | Die Lernende ist eine erdachte Tochter, die mit dem Stoff wächst und schnell älter werden darf. Arbeitsname: Ada. | Sie steht für einen Menschen, dem man liebevoll und mit Leidenschaft etwas für die Zukunft beibringen will. |
| 25.12.2026 | Station 0 „Die Unterscheidung“ ist das Muster für alle Stationen. | An ihr wird der Rhythmus jeder Station erprobt. |
| 25.12.2026 | Wir arbeiten zu viert mit festen Rollen nach diesen Spielregeln. | Damit sich alle gegenseitig beflügeln, statt sich zu bremsen. |
| 25.12.2026 | Die Stationen 0 bis 2 werden gemeinsam noch einmal streng gegengeprüft. | Das Fundament muss stimmen, auf dem wir aufbauen. |
| 25.12.2026 | Das Fundament steht erst, wenn kein A, kein B und kein C mehr zu finden ist, egal, wie lange wir dafür brauchen. Daran messen wir es: Beide Gegenleser finden zweimal hintereinander, jeweils in einem neuen Chat und an derselben unveränderten Fassung, nichts mehr, was nicht schon entschieden ist. | Auf den ersten drei Stationen baut alles Weitere auf. |
