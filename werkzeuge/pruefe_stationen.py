"""Rechnet die logischen Aussagen der Stationen 0 bis 2 nach.

Liest die Texte, wo es geht, direkt aus den Dateien (Baum, Bild, Tabellen),
statt nur eigene Annahmen zu bestaetigen.
"""
import itertools
import os
import re
import sys

REPO = sys.argv[1]
S0, S1, S2 = (
    open(os.path.join(REPO, "stationen", d, "README.md"), encoding="utf-8").read()
    for d in ("00-die-unterscheidung", "01-der-pfeil", "02-und-oder-nicht")
)
ok = True


def check(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("OK   " if cond else "FALSCH ") + name + (f"  [{extra}]" if extra else ""))


B = (True, False)

# ---------- Station 0 ----------
sorten = list(itertools.product(B, repeat=3))  # gross, rot, vier
check("S0: drei Fragen ergeben 8 Faecher", len(sorten) == 8)
check("S0: vier Fragen ergeben 16", 2 ** 4 == 16)
check("S0: 32 Faecher brauchen 5 Fragen", [2 ** k for k in range(1, 6)] == [2, 4, 8, 16, 32])


def adresse(s):
    return " ".join("1" if x else "0" for x in s)


check("S0: gross, blau, vier = 1 0 1", adresse((True, False, True)) == "1 0 1")
check("S0: 0 1 1 = klein, rot, vier", adresse((False, True, True)) == "0 1 1")
check("S0: 0 0 0 = klein, blau, zwei", adresse((False, False, False)) == "0 0 0")
check("S0: leeres Fach in Geschichte und Loesung ist 0 1 1",
      "Ein Fach ist leer: klein, rot, vier Löcher." in S0 and "„Das ist Fach 0 1 1“" in S0
      and "Bei Adas Knöpfen bleibt Fach 0 1 1 leer" in S0)

# Mindestziel: vier Knoepfe, je einer pro Sorte aus Groesse und Farbe
mz_knoepfe = [(True, True), (True, False), (False, True), (False, False)]  # (gross, rot)
check("S0: Mindestziel: vier Knoepfe ergeben nach zwei Fragen vier belegte Faecher",
      len(set(mz_knoepfe)) == 4 and len({k[0] for k in mz_knoepfe}) == 2
      and "ein großer roter, ein großer blauer, ein kleiner roter und ein kleiner blauer" in S0)
# Adas Dose ohne 0 1 1: ein kleiner Knopf mit vier Loechern ist immer blau
ada = [s for s in sorten if s != (False, True, True)]
check("S0: in Adas Dose ist ein kleiner Knopf mit vier Loechern blau",
      {s[1] for s in ada if not s[0] and s[2]} == {False} and "mit geschlossenen Augen, dass er blau ist" in S0)
# vierte Frage: aus 0 1 1 werden 0 1 1 1 und 0 1 1 0, beide leer
belegbar4 = {s + (x,) for s in ada for x in B}
check("S0: vierte Frage teilt Adas leeres Fach in zwei leere",
      not any((False, True, True, x) in belegbar4 for x in B) and len(belegbar4) == 14
      and "Aus Adas leerem Fach 0 1 1 werden die Fächer 0 1 1 1 und 0 1 1 0." in S0)

# Baum aus dem Text lesen
block = re.search(r"```\nAnfang\n(.*?)```", S0, re.S).group(1)
pfad, blaetter = [], []
for z in block.splitlines():
    if not z.strip():
        continue
    tiefe = len(re.match(r"^[│ ]*", z).group(0)) // 4
    name = re.sub(r"^[│ ]*[├└]── ", "", z)
    pfad = pfad[:tiefe] + [name]
    if len(pfad) == 3:
        blaetter.append(tuple(pfad))
soll = {(g, f, l) for g in ("groß", "klein") for f in ("rot", "blau") for l in ("vier Löcher", "zwei Löcher")}
check("S0: Baum im Text hat genau die 8 Sorten", len(blaetter) == 8 and set(blaetter) == soll)

# konstante vierte Frage
check("S0: konstante Frage: 101->1011, 000->0001, nichts faellt zusammen",
      len({s + (True,) for s in sorten}) == 8)
# zweimal dieselbe Frage
check("S0: zweimal dieselbe Frage laesst 01 und 10 leer", {(a, a) for a in B} == {(True, True), (False, False)})

# Sortierdefinition: vertauschte Schachteln erfuellen "gleiche Antworten", nicht aber die neue Definition
knoepfe = [True, True, False]
vertauscht = {"links": [False], "rechts": [True, True]}
gleichartig = all(len(set(v)) == 1 for v in vertauscht.values())
zugeordnet = all(vertauscht["links"]) and not any(vertauscht["rechts"])
check("S0: vertauschte Schachteln: gleichartig ja, sortiert nein", gleichartig and not zugeordnet)
check("S0: alle links ist richtig sortiert fuer 'Bist du ein Knopf?'", all(True for _ in knoepfe))

# ---------- Station 1 ----------
impl = lambda a, b: (not a) or b
verboten = [(a, b) for a in B for b in B if not impl(a, b)]
check("S1: genau ein verbotenes Feld: Ja, dann Nein", verboten == [(True, False)])


def ort(a, b):
    return ("links" if a else "rechts") + " " + ("oben" if b else "unten")


check("S1: verbotenes Feld liegt links unten", ort(True, False) == "links unten")
check("S1: Regen+nass links oben, kein Regen+trocken rechts unten, Sprenger rechts oben",
      (ort(True, True), ort(False, False), ort(False, True)) == ("links oben", "rechts unten", "rechts oben"))
check("S1: Text nennt dieselben Orte",
      "Regen und nasse Straße: links oben." in S1 and "Kein Regen und trockene Straße: rechts unten." in S1
      and "eine nasse Straße: rechts oben." in S1
      and "rote Kreise links oben, blaue Kreise rechts oben." in S1
      and "Rechts unten dürfen blaue Quadrate hin." in S1 and "Links unten bleibt es leer." in S1)
# Formkarten, erste Stufe: nur Kreise (rot, rund). Zwei Felder leer, nur eines verboten.
kreise = {(True, True), (False, True)}
leer_k = set(itertools.product(B, repeat=2)) - kreise
check("S1: nur Kreise: leer sind links unten und rechts unten, verboten nur links unten",
      {ort(*f) for f in leer_k} == {"links unten", "rechts unten"}
      and {ort(*f) for f in leer_k if not impl(*f)} == {"links unten"}
      and "Unten bleiben beide Felder leer." in S1)
check("S1: blaues Quadrat (nicht rot, nicht rund) ist erlaubt und liegt rechts unten",
      impl(False, False) and ort(False, False) == "rechts unten")
modelle = [(a, b) for a in B for b in B if impl(a, b)]
check("S1: Umkehrung unsicher (bei B beides moeglich)", {a for a, b in modelle if b} == {True, False})
check("S1: Rueckschluss sicher (bei nicht B nur nicht A)", {a for a, b in modelle if not b} == {False})

# Kartenraetsel: alle 16 Rueckseiten
sicht = ["Regen", "kein Regen", "nass", "trocken"]


def karte_ok(vorne, hinten):
    wetter, strasse = (vorne, hinten) if vorne in ("Regen", "kein Regen") else (hinten, vorne)
    return not (wetter == "Regen" and strasse == "trocken")


rueck = {"Regen": ("nass", "trocken"), "kein Regen": ("nass", "trocken"),
         "nass": ("Regen", "kein Regen"), "trocken": ("Regen", "kein Regen")}
welten = list(itertools.product(*(rueck[s] for s in sicht)))


def genuegt(auswahl):
    gruppen = {}
    for w in welten:
        gesehen = tuple(w[i] for i, s in enumerate(sicht) if s in auswahl)
        wahr = all(karte_ok(s, w[i]) for i, s in enumerate(sicht))
        gruppen.setdefault(gesehen, set()).add(wahr)
    return all(len(v) == 1 for v in gruppen.values())


gut = [set(a) for r in range(5) for a in itertools.combinations(sicht, r) if genuegt(a)]
kleinste = min(gut, key=len)
check("S1: Kartenraetsel: noetig und genug sind Regen + trocken",
      len(welten) == 16 and kleinste == {"Regen", "trocken"} and all(kleinste <= g for g in gut))

# Bruecke und rotes Quadrat
check("S1: ohne Bruecke gilt die Regel fuer die Karten, mit Bruecke nicht",
      all(impl(*k) for k in [(True, True), (False, False), (False, True)])
      and not all(impl(*k) for k in [(True, True), (False, False), (False, True), (True, False)]))
check("S1: rotes Quadrat (rot, eckig) verletzt 'rot -> rund'", not impl(True, False))

# ---------- Station 2 ----------
felder = {(True, True): "groß und rot", (True, False): "groß und blau",
          (False, True): "klein und rot", (False, False): "klein und blau"}
UND = {f for f in felder if f[0] and f[1]}
ODER = {f for f in felder if f[0] or f[1]}
XOR = {f for f in felder if f[0] != f[1]}
NICHTG = {f for f in felder if not f[0]}

gelb = {f for f in felder if ort(*f).startswith("links")}
gruen = {f for f in felder if ort(*f).endswith("oben")}
check("S2: gelbe Folie = grosse, gruene = rote", gelb == {f for f in felder if f[0]} and gruen == {f for f in felder if f[1]})
check("S2: doppelt=UND, mindestens eine=ODER, genau eine=XOR, ohne gelb=NICHT gross",
      gelb & gruen == UND and gelb | gruen == ODER and gelb ^ gruen == XOR and set(felder) - gelb == NICHTG)
check("S2: unter NICHT gross liegt auf genau einem Feld die gruene Folie", len(NICHTG & gruen) == 1)
check("S2: ganz unbedeckt nur NICHT (gross ODER rot)", set(felder) - (gelb | gruen) == {(False, False)})

# Bild aus dem Text lesen: Zeile 1 = oben, Spalte 1 = links
bild = re.search(r"```\n(groß UND rot.*?)```", S2, re.S).group(1)
zeilen = [z for z in bild.splitlines() if z.strip()]
paare = [re.findall(r"[■□]", z) for z in zeilen]
check("S2: Bild hat 8 Zeilen mit je 2 Kaestchen", len(paare) == 8 and all(len(p) == 2 for p in paare))
lies = []
for i in range(0, 8, 2):
    s = set()
    for zeile, rot in ((paare[i], True), (paare[i + 1], False)):
        for k, gross in ((0, True), (1, False)):
            if zeile[k] == "■":
                s.add((gross, rot))
    lies.append(s)
check("S2: Bild stimmt: UND, ODER, entweder-oder, NICHT gross", lies == [UND, ODER, XOR, NICHTG])

# Kuchen-Tabelle aus dem Text lesen
t = {}
for zeile, eis in (("**Eis**", True), ("**kein Eis**", False)):
    m = re.search(r"\| " + re.escape(zeile) + r" \| ([^|]*) \| ([^|]*) \|", S2)
    for zelle, kuchen in ((m.group(1), True), (m.group(2), False)):
        t[(kuchen, eis)] = zelle
_wort = {"UND": "U", "ODER": "O", "entweder … oder": "E"}
buch = {k: {_wort.get(w.strip(), "?" + w.strip()) for w in v.split("·")[1].split(",")} if "·" in v else set() for k, v in t.items()}
soll_b = {k: {n for n, c in (("U", k[0] and k[1]), ("O", k[0] or k[1]), ("E", k[0] != k[1])) if c} for k in t}
namen = {(True, True): "beides", (False, True): "nur Eis", (True, False): "nur Kuchen", (False, False): "weder Kuchen noch Eis"}
check("S2: Teller-Tabelle stimmt", buch == soll_b and all(t[k].startswith(namen[k]) for k in t))

# Aufsteh-Spiel aus der Tabelle lesen
leute = {n: (h == "ja", s == "ja") for n, h, s in re.findall(r"\| (Mama|Ada|Papa|Oma) \| (ja|nein) \| (ja|nein) \|", S2)}
und1 = {n for n, (h, s) in leute.items() if h and s}
oder1 = {n for n, (h, s) in leute.items() if h or s}
check("S2: Runde 1: UND Mama; ODER Mama, Ada, Papa; Oma sitzt", und1 == {"Mama"} and oder1 == {"Mama", "Ada", "Papa"})
r2 = {"Mama": (True, True), "Ada": (True, True), "Papa": (False, False), "Oma": (False, False)}
check("S2: Runde 2: gleich viele", {n for n, (h, s) in r2.items() if h and s} == {n for n, (h, s) in r2.items() if h or s} == {"Mama", "Ada"})
alle = list(itertools.product(itertools.product(B, repeat=2), repeat=4))
check("S2: ODER nie weniger; gleich viele genau dann, wenn niemand genau eins hat (256 Faelle)",
      all(sum(h or s for h, s in w) >= sum(h and s for h, s in w) for w in alle)
      and all((sum(h or s for h, s in w) == sum(h and s for h, s in w)) == all(h == s for h, s in w) for w in alle))

# Bei liegenden Karten stehen bei ODER genau die mit genau einer Ja-Karte zusaetzlich auf
check("S2: ODER minus UND = Zahl derer mit genau einer Ja-Karte (256 Faelle)",
      all(sum(h or s for h, s in w) - sum(h and s for h, s in w) == sum(h != s for h, s in w) for w in alle))
# Liegende Karten sind hinreichend, aber nicht notwendig
und_n = lambda w: sum(h and s for h, s in w)
oder_n = lambda w: sum(h or s for h, s in w)
weniger = any(oder_n(w2) < und_n(w1) for w1 in alle for w2 in alle)
zufaellig = any(w1 != w2 and oder_n(w2) >= und_n(w1) for w1 in alle for w2 in alle)
check("S2: nach einem Kartentausch kann ODER weniger sein, kann aber auch zufaellig stimmen", weniger and zufaellig)

# Testknoepfe zum Raetsel: welche Lesarten von "oder" trennen sie?
lesarten = {
    "einschliessendes ODER": lambda g, r: g or r,
    "UND": lambda g, r: g and r,
    "entweder oder": lambda g, r: g != r,
    "immer Ja": lambda g, r: True,
    "nur Farbe": lambda g, r: r,
    "nur Groesse": lambda g, r: g,
}
drei = [(True, False), (False, True), (True, True)]  # gross blau (Raetsel), klein rot, gross rot
vier_t = drei + [(False, False)]  # dazu klein blau
muster = lambda tests: {n: tuple(f(*k) for k in tests) for n, f in lesarten.items()}
check("S2: drei Testknoepfe trennen einschliessendes ODER nicht von 'immer Ja'",
      muster(drei)["einschliessendes ODER"] == muster(drei)["immer Ja"])
check("S2: mit dem kleinen blauen trennen die Testknoepfe alle sechs Lesarten",
      len(set(muster(vier_t).values())) == len(lesarten)
      and "einen kleinen roten, einen großen roten und einen kleinen blauen Knopf hoch" in S2)

# Schanzentest
kl_und_bl = {f for f in felder if not f[0] and not f[1]}
kl_oder_bl = {f for f in felder if not f[0] or not f[1]}
check("S2.1: klein UND blau = 1 Feld; klein ODER blau = alle ausser gross und rot",
      kl_und_bl == {(False, False)} and set(felder) - kl_oder_bl == {(True, True)})
check("S2.3: kleiner Knopf: gross Nein, NICHT gross Ja", (False, True) == (False, not False))
x = {f for f in felder if (not f[0]) != f[1]}
check("S2.4: entweder klein oder rot = klein und blau, gross und rot", x == {(False, False), (True, True)})
A5a = {f for f in felder if not (f[0] and f[1])}
A5b = {f for f in felder if (not f[0]) or (not f[1])}
A5c = {f for f in felder if not (f[0] or f[1])}
A5d = {f for f in felder if (not f[0]) and (not f[1])}
check("S2.5: De Morgan, beide Regeln Feld fuer Feld", A5a == A5b == set(felder) - {(True, True)} and A5c == A5d == {(False, False)})
check("S2: gross ODER rot und NICHT(gross UND rot): je 3 Felder, aber verschiedene", len(ODER) == len(A5a) == 3 and ODER != A5a)
gb = (True, False)
check("S2.6: gross und blau: Regel verbietet, ODER meint es, UND nicht", not impl(*gb) and gb in ODER and gb not in UND)
reihe = [(a and b) for a, b in ((0, 0), (0, 1), (1, 0), (1, 1))]
parallel = [(a or b) for a, b in ((0, 0), (0, 1), (1, 0), (1, 1))]
check("S2.7: Reihe 0001, parallel 0111", reihe == [0, 0, 0, 1] and parallel == [0, 1, 1, 1])
check("S2: XOR-Formel (A oder B) und nicht (A und B)",
      all((a != b) == ((a or b) and not (a and b)) for a in B for b in B))
check("S2: doppelte Verneinung", all((not (not a)) == a for a in B))

# Vier-Felder-Blatt: verbotenes Feld links unten nur, wenn der Dann-Teil genau die zweite Frage ist
# Regel "Wenn Banane, dann nicht rot": Fragen (Banane?, Rot?) gegen (Banane?, Nicht rot?)
verboten_mit_rot = {(b, r) for b in B for r in B if b and r}            # Banane und rot verstoesst
verboten_mit_nicht_rot = {(b, nr) for b in B for nr in B if b and not nr}  # Banane und nicht "nicht rot"
check("S1: mit 'Rot?' als zweiter Frage liegt das verbotene Feld links oben, mit 'Nicht rot?' links unten",
      {ort(*f) for f in verboten_mit_rot} == {"links oben"} and {ort(*f) for f in verboten_mit_nicht_rot} == {"links unten"}
      and "beide genau so, wie sie dastehen" in S1)
# Auch ein "nicht" im Wenn-Teil zaehlt: "Wenn es nicht regnet, ist die Straße trocken"
mit_regnet = {(r, t) for r in B for t in B if (not r) and not t}        # Fragen: Regnet es? Trocken?
mit_nicht_regnet = {(nr, t) for nr in B for t in B if nr and not t}     # Fragen: Regnet es nicht? Trocken?
check("S1: 'nicht' im Wenn-Teil: mit 'Regnet es?' rechts unten, mit 'Regnet es nicht?' links unten",
      {ort(*f) for f in mit_regnet} == {"rechts unten"} and {ort(*f) for f in mit_nicht_regnet} == {"links unten"})
# Klare Antwort fuer ein Feld: Satz oder Regel faellt fuer alles im Feld gleich aus, auch wenn sie
# anderswo von einer dritten Eigenschaft abhaengen (Feld gross und blau, dritte Eigenschaft: vier Loecher)
feld = [(True, False, l) for l in B]  # (gross, rot, vier Loecher)
satz = lambda g, r, l: g or l                       # "gross ODER vier Loecher"
regel = lambda g, r, l: (not g) or (r and l)        # "Jeder grosse Knopf ist rot UND hat vier Loecher"
anderswo = [(False, True, l) for l in B]            # Feld klein und rot
check("S2: 'groß ODER vier Löcher' meint ganz 'groß und blau', die Regel verbietet es ganz, anderswo hängt beides an den Löchern",
      all(satz(*k) for k in feld) and not any(regel(*k) for k in feld)
      and len({satz(*k) for k in anderswo}) == 2)
# Aufgabe 6, zweiter Durchgang: grosser blauer neben dem Blatt
liegt_drin = False; verbietet = not impl(True, False); meint = True or False
check("S2: zweiter Durchgang von Aufgabe 6 ergibt Nein, Ja, Ja",
      (liegt_drin, verbietet, meint) == (False, True, True) and "heißt es: Nein, Ja, Ja." in S2)
check("S2: erster Durchgang von Aufgabe 6 ergibt Ja, Ja, Ja, gefragt wird nach dem Verbot",
      (True, verbietet, meint) == (True, True, True)
      and "gelegt. Ja, denn die Regel verbietet genau das Feld „groß, aber nicht rot“. Ja, denn groß genügt." in S2
      and "Jetzt prüfen wir die Regel „Jeder große Knopf aus deiner Dose ist rot“." in S2
      and "Liegt gerade ein Knopf darin? Verbietet die Regel dieses Feld?" in S2 and "Dürfte einer darin liegen" not in S2)

# Aufgabe 6: nur mit genau einem Knopf je Feld ist das Feld nach dem Weglegen leer
for anzahl in (1, 2):
    nachher = anzahl - 1
    if anzahl == 1:
        ok1 = nachher == 0
    else:
        ok2 = nachher > 0
check("S2: mit einem Knopf je Feld ist es danach leer, mit zweien nicht",
      ok1 and ok2 and "genau einen passenden Knopf" in S2)
# Merkhilfe "genau eine Folie" bei Aufgabe 4: mit Folien gross/rot falsch, mit Folien klein/rot richtig
felder4 = list(itertools.product(B, repeat=2))  # (gross, rot)
genau_eine_gr = {f for f in felder4 if f[0] != f[1]}                 # Folien auf gross und rot
genau_eine_kr = {f for f in felder4 if (not f[0]) != f[1]}           # gelbe Folie auf klein, gruene auf rot
gesucht = {f for f in felder4 if (not f[0]) != f[1]}                 # entweder klein oder rot
check("S2: 'entweder klein oder rot' stimmt mit den Folien nur nach dem Verschieben",
      genau_eine_kr == gesucht and genau_eine_gr != gesucht and "Verschieb die gelbe Folie auf „klein“" in S2)
# Regel A -> B, zweite Frage "A UND B": verbotenes Feld trotzdem links unten (also hinreichend, nicht notwendig)
zweite = {(a, a and b) for a in B for b in B if a and not b}
check("S1: auch mit 'Rot UND rund?' als zweiter Frage liegt das verbotene Feld links unten",
      {ort(*f) for f in zweite} == {"links unten"})

# Folien-Merkhilfe: "genau eine Folie" stimmt bei "entweder ... oder" auch mit beiden Folien auf den Gegenteilen.
# Die Bedingung im Text darf also nur hinreichend formuliert sein, nicht als notwendig.
check("S2: Folien-Bedingung ist hinreichend, nicht noetig (XOR auch mit verneinten Folien)",
      all(((not a) != (not b)) == (a != b) for a in B for b in B)
      and "Diese und die folgenden Folien-Merkhilfen gelten, wenn die Folien die Teile des Satzes zeigen" in S2
      and "gelten nur, wenn" not in S2)
# Auf einem Blatt, das fuer eine Regel eingerichtet ist (Wenn-Teil erste, Dann-Teil zweite Frage), verbietet sie genau ein ganzes Feld
for wenn in (lambda g, r, l: g, lambda g, r, l: g and l):
    for dann in (lambda g, r, l: r, lambda g, r, l: l or r):
        felder = {}
        for g in B:
            for r in B:
                for l in B:
                    felder.setdefault((wenn(g, r, l), dann(g, r, l)), set()).add(impl(wenn(g, r, l), dann(g, r, l)))
        assert all(len(v) == 1 for v in felder.values())
        assert {k for k, v in felder.items() if v == {False}} <= {(True, False)}
check("S1/S2: auf dem eigenen Blatt verbietet eine Wenn-dann-Regel genau das Feld 'Ja, Nein' und das ganz", True)

# Eine Regel ueber Paare: Der Fall ist ein Paar, keine einzelne Frucht widerlegt sie allein
fruechte = [("Apfel", "grün"), ("Birne", "grün"), ("Banane", "gelb")]
paare = [(x, y) for i, x in enumerate(fruechte) for y in fruechte[i + 1:]]
verstoss = [pp for pp in paare if pp[0][1] == pp[1][1] and pp[0][0] != pp[1][0]]
check("S1: eine Regel ueber Paare widerlegt ein Paar, nicht eine einzelne Frucht",
      len(verstoss) == 1 and "ist jede Frucht ein Fall" not in S1)
# Leere Dose: "Jeder grosse Knopf in der Dose ist rot" waere leer wahr, fuer die Knoepfe aus der Dose falsch
inhalt_jetzt = []                                   # alles liegt auf dem Blatt
sammlung = [(True, True), (True, False), (False, True), (False, False)]   # (gross, rot)
check("S2: 'in der Dose' waere bei leerer Dose leer wahr, 'aus der Dose' ist falsch",
      all(impl(g, r) for g, r in inhalt_jetzt) and not all(impl(g, r) for g, r in sammlung)
      and "Jeder große Knopf aus deiner Dose ist rot" in S2)

# Kabel: Fuer jeden Knoten mit k Anschluessen braucht man k-1 Kabel (Anschluesse nehmen zwei Klemmen auf)
def kabel(netze):
    return sum(len(n) - 1 for n in netze)
reihe = [{"B+", "S1a"}, {"S1b", "S2a"}, {"S2b", "L1"}, {"L2", "B-"}]
parallel = [{"B+", "S1a", "S2a"}, {"S1b", "S2b", "L1"}, {"L2", "B-"}]
check("S2: Reihe braucht 4, parallel 5 Kabel, die Liste nennt fuenf", kabel(reihe) == 4 and kabel(parallel) == 5 and "fünf Kabel" in S2)

# Urteil ueber eine Regel: ein bekannter Verstoss entscheidet, ungeklaerte Faelle lassen sonst offen
def urteil(faelle):  # True = haelt, False = Verstoss, None = unbekannt
    if any(f is False for f in faelle):
        return "Nein"
    if all(f is True for f in faelle):
        return "Ja"
    return "offen"
check("S1: ein Gegenbeispiel entscheidet auch bei ungeklaerten Faellen, sonst bleibt es offen",
      urteil([False, None]) == "Nein" and urteil([True, None]) == "offen" and urteil([True, True]) == "Ja"
      and "Reichen die Angaben für keine der beiden Antworten" in S1)
# Jede Zahl einzeln pruefbar, aber unendlich viele: Durchgehen endet nie; ein Argument (4k = 2 * 2k) deckt alle ab
check("S1: 'durch vier teilbar -> gerade' gilt fuer jedes k nach dem Argument 4k = 2*(2k)",
      all((4 * k) % 2 == 0 for k in range(1000)) and "Soll die Regel für endlich viele Fälle gelten" in S1)

# Zirkel: "von allem, wofuer die Regel gilt (= wo sie stimmt), gehoert nichts ins verbotene Feld" ist immer wahr
stapel = [(True, True), (True, False), (False, False)]            # (rot, rund): ein rotes Quadrat im Stapel
wo_sie_stimmt = [k for k in stapel if impl(*k)]
check("S1: mit 'wofuer sie gilt' als 'wo sie stimmt' koennte nichts die Regel widerlegen; mit 'gelten soll' widerlegt das rote Quadrat",
      not any(k == (True, False) for k in wo_sie_stimmt) and any(k == (True, False) for k in stapel)
      and "wofür er gelten soll" in S1)

# Negierter Wenn-Teil: "Wenn es nicht regnet, ist die Strasse trocken" verbietet die Sprengerkarte (kein Regen, nass)
sprenger = (False, True)                       # (Regen, nass)
check("S1: 'Wenn nicht Regen, dann trocken' verbietet die Sprengerkarte, die Wetterregel nicht",
      not impl(not sprenger[0], not sprenger[1]) and impl(sprenger[0], sprenger[1])
      and "Dass unsere Wetterregel in Fällen ohne Regen als wahr zählt" in S1)
# Gruene Banane neben der Schale: passt zum verbotenen Paar, gehoert aber nicht zu den Faellen der Regel
schale = [("Banane", "gelb"), ("Apfel", "rot")]
daneben = ("Banane", "grün")
regel = lambda f: f[0] != "Banane" or f[1] == "gelb"
check("S1: die gruene Banane neben der Schale widerlegt die Regel fuer die Schale nicht",
      all(regel(f) for f in schale) and not regel(daneben) and "für den die Regel gelten soll und bei dem der Wenn-Teil passt" in S1)

print("\nALLES OK" if ok else "\nES GIBT FEHLER")
sys.exit(0 if ok else 1)
