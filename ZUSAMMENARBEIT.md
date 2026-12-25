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
5. **Einarbeiten:** Claude arbeitet sie ein oder begründet, warum nicht. Bei Streit entscheidet der Mensch.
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

| Stelle | Problem | Vorschlag | Beleg |
|---|---|---|---|
| Abschnitt oder Satz | was falsch, unklar oder zu schwer ist | wie es besser ginge | Quelle oder Rechnung, wo nötig |

## Aufträge zum Kopieren

Erprobt am 25.12.2026 mit Station 0. Für eine andere Station den Link zur Station austauschen. Nicht jede KI kann die Raw-Links öffnen, deshalb steht die normale GitHub-Seite jeweils dabei.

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
- Antworte als Tabelle mit den Spalten Stelle, Problem, Vorschlag, Beleg. Höchstens zehn Zeilen, die wichtigsten zuerst.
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
- Antworte als Tabelle mit den Spalten Stelle, Problem, Vorschlag, Beleg. Höchstens zehn Zeilen, die wichtigsten zuerst.
- Schließ mit einem Satz: Was ist das größte Risiko dieser Station?
```

## Irrtumsleiter fürs Team

| Datum | Wer irrte | Gefunden von | Was ich dachte | Was wirklich war | Warum |
|---|---|---|---|---|---|
| 25.12.2026 | Claude | dem Menschen | Die Fangfrage „Was lernt ein Kind, wenn man es ermahnt?“ will eine gründliche Analyse, und „die Antwort nachlesen“ heißt, die Forschung zu prüfen. | Gesucht war eine Pointe: Kleists „Ermahnen, mein Freund!“ | Zu wörtlich genommen und nach dem Wortlaut der Frage gesucht statt nach ihrer Quelle. |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Um zu sortieren, muss man jeden Knopf anschauen. | Das Sieb sortiert ohne Anschauen, und mit Vorwissen ist manche Prüfung gar nicht nötig. | „Anschauen“ mit „prüfen“ verwechselt und die Bedingungen weggelassen. Mein eigenes Beispiel hat mich widerlegt. |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Bei Grundschulkindern ist der Vorteil von „erst knobeln“ nur schwächer. | Für die 2. bis 5. Klasse sprachen die Ergebnisse für „erst erklären“. | Nur eine Pressezusammenfassung gelesen statt des Originals. |
| 25.12.2026 | Claude | ChatGPT und Perplexity | n Fragen ergeben 2ⁿ Gruppen. | Es gibt 2ⁿ mögliche Fächer, manche bleiben leer. | Gedacht habe ich an die Wände, geschrieben habe ich Gruppen. |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Ein Bit ist die Information einer Ja-Nein-Antwort. | Ein Bit ist zuerst eine Ziffer. Als Informationsmaß gilt „ein Bit“ nur bei zwei gleich wahrscheinlichen Antworten. | Zwei Bedeutungen desselben Wortes vermischt. |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Die Knopf-Frage ist im Kern die Frage hinter P vs NP. | Sie bereitet nur vor. P vs NP fragt, ob schnelles Prüfen auch schnelles Lösen bedeutet. | Den großen Bogen zu früh geschlagen. |
| 25.12.2026 | Claude | Perplexity | Aus den Studien folgen unsere Regeln, etwa „Bit sagt nie ‚falsch‘“. | Die Studien stützen die Richtung, die Regeln sind unsere eigenen Entscheidungen. | Gute Ideen wollte ich mit Belegen adeln, die das so nicht hergeben. |
| 25.12.2026 | Claude | ChatGPT | Ist die Straße trocken, hat es nicht geregnet. | Die Regel sprach von Regen jetzt, der Schluss von Regen vorher, und eine Straße trocknet wieder. | Gegenwart und Vergangenheit vermischt. |
| 25.12.2026 | Claude | ChatGPT | Der Rasensprenger beweist, dass es nicht regnet, und Bilder sprechen für sich. | Der Sprenger ist nur eine mögliche Erklärung, und Bilder müssen vorher vereinbart werden. | In einer Station über erlaubte Schlüsse selbst mehr geschlossen, als erlaubt war. |
| 25.12.2026 | Claude | ChatGPT | Bit hat Eis ohne Aufräumen erlaubt. | Bit hat richtig bemerkt, dass der Satz diesen Fall offenlässt. Übersehen hat es nur Mamas Absicht. | Den Irrtum der Geschichte zuliebe größer gemacht, als er war. |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Jugendliche lesen „wenn“ wie „genau dann“, und Zuhörer hören meist „nur wenn“. | Die Jugendlichen zeigten eine schwächere Lesart, das Ergebnis hing vom Kontext ab, und meine Quelle zu „nur wenn“ widerspricht der Verallgemeinerung. | Fachbegriffe zu grob übersetzt und eine Quelle zitiert, ohne ihre Stoßrichtung zu prüfen. |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Die Bier-Regel lautete „mindestens 18“, und vertraute Bilder helfen deshalb auch Kindern. | Im Versuch hieß es „über 19“, und eine Vorschrift ist etwas anderes als eine Wetterregel. | Aus zweiter Hand zitiert und einen Befund auf etwas übertragen, das nicht passt. |
| 25.12.2026 | Claude | ChatGPT und Perplexity | Adas UND-Lesart ist eine verbreitete Entwicklungsstufe, und Kinder, Erwachsene und Maschinen meinen mit „oder“ je etwas Festes. | Das Muster hängt von Sprache, Situation und Aufgabe ab und verschwindet mit klarerem Kontext oft fast ganz. | Eine einprägsame Dreiteilung war mir wichtiger als die Studienlage. |
| 25.12.2026 | Claude | ChatGPT | „Nicht beides“ ist das ausschließende Oder. | Es heißt „mindestens eines, aber nicht beides“. | Einen Fall vergessen: keins. |
| 25.12.2026 | Claude | ChatGPT | Bei ODER stehen nie weniger auf, wenn die Fragen gleich bleiben. | Auch die Personen und ihre Antworten müssen gleich bleiben. | Wieder die Zeit übersehen, wie schon in Station 1. |
| 25.12.2026 | Claude | ChatGPT | Die Regeln von De Morgan kann man durch Nachzählen prüfen. | Man muss Fach für Fach vergleichen. Gleich viele Fächer sind nicht dieselben Fächer. | Anzahl mit Gleichheit verwechselt. |
| 25.12.2026 | Claude | Perplexity | Batterie und Erwachsener machen den Stromkreis sicher, und „nebeneinander“ heißt parallel. | Ein Kurzschluss bleibt möglich, und „nebeneinander“ ist kein Schaltplan. | Sicherheit und Technik zu knapp beschrieben. |

## Entscheidungsbuch

| Datum | Entscheidung | Grund |
|---|---|---|
| 24.12.2026 | Das Ziel der Reise ist P vs NP statt der Riemannschen Vermutung. | Die RH gilt seit November 2026 als bewiesen, formal geprüft in Lean. |
| 24.12.2026 | Die Lernende ist eine erdachte Tochter, die mit dem Stoff wächst und schnell älter werden darf. Arbeitsname: Ada. | Sie steht für einen Menschen, dem man liebevoll und mit Leidenschaft etwas für die Zukunft beibringen will. |
| 25.12.2026 | Station 0 „Die Unterscheidung“ ist das Muster für alle Stationen. | An ihr wird der Rhythmus jeder Station erprobt. |
| 25.12.2026 | Wir arbeiten zu viert mit festen Rollen nach diesen Spielregeln. | Damit sich alle gegenseitig beflügeln, statt sich zu bremsen. |
