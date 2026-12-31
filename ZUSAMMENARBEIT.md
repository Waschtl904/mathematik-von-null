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

Hier stehen Verbesserungsvorschläge (C), die wir bewusst nicht übernehmen, weil sie weder verhindern, dass ein Kind etwas Falsches lernt, noch eine Aufgabe erst sicher machen. Bis das Fundament stand, kam jeder solche Vorschlag hierher, auch wenn er den Text nicht länger gemacht hätte (Endspurt, siehe Entscheidungsbuch). Am 31.12.2026 sind wir die Liste gemeinsam durchgegangen. Was wir übernommen oder gestrichen haben, ist hier entfernt, die Versionsgeschichte bewahrt es auf. Was hier steht, zählt nicht als offener Fund. Beim Praxistest sehen wir die Liste noch einmal an, und erst recht, wenn einmal ein Kind mitprobiert.

| Datum | Vorschlag von | Vorschlag | Warum geparkt |
|---|---|---|---|
| 26.12.2026 | ChatGPT | Station 2, Mindestziel: Die Wiederholung von „groß ODER rot“ lässt sich auch lösen, indem man sich die Felder merkt. Zusätzlich „klein ODER blau“ mit verschobenen Folien zeigen lassen. | Ob ein Kind die Bedeutung überträgt, fragt schon Aufgabe 1 im Schanzentest. Im Mindestziel würde der Vorschlag den Text länger machen. Beim Praxistest schauen wir, ob sich Kinder die Felder bloß merken. |
| 26.12.2026 | ChatGPT | Station 1, Bits Frage nach dem leeren Fach: Wer in Station 0 beim Mindestziel aufhört, hat selbst noch kein leeres Fach gesehen. Im Gespräch an den gedachten Knopf aus dem Rückblick anknüpfen. | Ob Kinder, die in Station 0 beim Mindestziel aufgehört haben, hier stocken, zeigt erst der Praxistest. Der Rückblick bereitet die Frage schon vor. |
| 26.12.2026 | ChatGPT | Station 2, Folien: Gelbe und grüne Folie übereinander können fast so aussehen wie die grüne allein. Dann ist das doppelt bedeckte Feld schwer zu erkennen. Vorher ausprobieren und die Ränder der Folien bei Bedarf verschieden markieren, etwa durchgezogen und gestrichelt. | Ob man den Unterschied sieht, hängt von den Folien ab und zeigt sich beim Praxistest. Wo beide Folien liegen, lässt sich auch an ihrer Lage und ihren Rändern verfolgen. Die Änderung würde den Text länger machen. |
| 27.12.2026 | einem neuen Claude-Chat | Station 2, Folien: Farbige Folien verfärben die Knöpfe darunter, ein roter Knopf sieht unter Grün dunkelbraun aus, ein blauer unter Gelb dunkelgrün. Farblose Folien mit gelbem und grünem Rand verwenden. Das löst auch den geparkten Punkt zum doppelt bedeckten Feld. | Ob die verfärbten Knöpfe stören, zeigt erst der Praxistest. Dort probieren wir beide Folienpunkte zusammen aus. Die Änderung würde viele Stellen in Station 2 betreffen. |
| 27.12.2026 | einem neuen Claude-Chat | Station 1, Material: Das Vier-Felder-Blatt trägt keine Zeichen für die zwei Fragen. Oben und links je ein Zeichen anlegen, etwa einen roten Fleck und einen Kreis. | Hilfreich, aber zusätzliches Material. Ob Kinder es brauchen, zeigt der Praxistest. Die Ergänzung würde den Text länger machen. |
| 28.12.2026 | einem neuen Claude-Chat | Station 2, Vereinbarung am Ende von Abschnitt 4: „Im Spiel heißt ODER eins oder auch beides“ statt „mindestens eins, also auch beides“. | Ob Kinder „mindestens“ verstehen, zeigt erst der Praxistest. „Also auch beides“ erklärt das Wort gleich mit. |
| 28.12.2026 | dem Menschen im Praxistest | Station 0, Geschichte: der Irrtum „zwei Hände und zwei Augen, also vier Knöpfe auf einmal“ und die Einsicht „Augen können sehen, aber nicht sortieren“. | Für den Comic gedacht, nicht für die Station. |
| 28.12.2026 | einem neuen Claude-Chat | Station 1, Mindestziel: nachfragen „Was für eine Karte wäre das?“, damit niemand das verbotene Feld nur an der Ecke links unten erkennt. | Ob ein Kind die Ecke versteht oder sich nur merkt, prüfen die Aufgaben mit neuen Regeln und Gegenbeispielen. Das Mindestziel verlangt das Zeigen mit Hilfe. |
| 29.12.2026 | einem neuen Claude-Chat | Station 0, Sieb: ein Schachteldeckel mit Löchern statt eines flachen Stücks Pappe. | Noch nicht ausprobiert, das klärt erst ein Praxistest. |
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
| 31.12.2026 | Parkliste gemeinsam durchgegangen: 14 kleine Klarstellungen sind in den Stationen übernommen, 28 Vorschläge gestrichen, 9 bleiben bis zum Praxistest auf der Parkliste, und der Irrtum mit zwei Händen und zwei Augen ist für den Comic gedacht. Die übernommenen Stellen lesen die Gegenleser in der Runde für Station 3 mit. Entscheidung des Menschen. | So sah es das Entscheidungsbuch vom 28.12.2026 vor. Gestrichen ist, was an seiner Stelle nichts Falsches oder Missverständliches beseitigt hätte. |
| 31.12.2026 | Der Comic heißt vorläufig „Ada und das kleine Bit“. Bit bleibt ein „es“, wie in den Stationen. „Bitman“ und „Chatman“ sind verworfen. Vor Cover, Website oder einer Serie wird der Titel noch geprüft, etwa in see.ip oder mit der Ähnlichkeitsrecherche des Patentamts. Entscheidung des Menschen. | A und B passen zu „Wenn Ada, dann Bit“. „Bitman“ spielt auf eine bekannte Marke an, und unter „Chatman“ gibt es schon einen sprechenden Computerbegleiter für Kinder. |
