# Werkzeuge

Mit diesen Skripten rechnet Claude die Stationen nach und prüft sie, bevor eine Fassung zu den Gegenlesern geht. Sie ersetzen die Gegenleser nicht: „ALLES OK“ heißt nur, dass alle eingebauten Prüfungen bestanden sind.

| Datei | Was sie prüft oder tut |
|---|---|
| `pruefe_stationen.py` | Rechnungen und Logik der Stationen 0 bis 2, etwa alle Belegungen, Wahrheitstafeln, das Kartenrätsel und das Aufsteh-Spiel |
| `pruefe_bedingungen.py` | Bedingungen, Material und Formulierungen in den Stationen 0 bis 2 und in den Begleitdateien, Satz für Satz |
| `pruefe_station3.py` | Rechnungen, Material, Aufbau und Verweise in Station 3 |
| `pruefauftrag.py` | schreibt PRUEFAUFTRAG.md für eine neue Prüfrunde |

Aufruf aus dem Ordner des Repos, mit Python 3 ohne weitere Pakete:

```
python3 -I werkzeuge/pruefe_stationen.py .
python3 -I werkzeuge/pruefe_bedingungen.py .
python3 -I werkzeuge/pruefe_station3.py .
python3 -I werkzeuge/pruefauftrag.py . VOLLER_SHA KURZ_ALT DATUM "Beschreibung der Runde"
```

Die Prüfskripte vergleichen oft den genauen Wortlaut. Ändert sich ein Satz in einer Station, der Irrtumsleiter oder der Parkliste, schlägt deshalb mit Absicht eine Prüfung fehl. Dann klärt man, ob die Änderung gewollt ist, und passt die Prüfung an. So bleibt jede Änderung sichtbar.

Bewährt hat sich dabei:

- Vor dem Hochladen meldet jedes Skript „ALLES OK“.
- Wer eine Prüfung anpasst oder neu schreibt, legt den alten Fehler probeweise in eine Kopie des Repos und sieht nach, ob die Prüfung ihn findet.
- Für jede neue Station kommt ein eigenes Prüfskript dazu, so wie `pruefe_station3.py`.
