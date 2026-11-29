# Control 3 (coordinador): bosques de ternas. Construccion dirigida con parametros al azar.
# Verifica: PG, N_A tiene exactamente las ternas pedidas, y el teorema (Hilbert, pureza) con pesos al azar.
import random, itertools, sys
exec(open('control_coordinador.py').read().split("random.seed")[0])
random.seed(int(sys.argv[1]))
tot = exact = bad = 0
for trial in range(300):
    k = random.randint(1, 3)            # cantidad de ternas
    extra = random.randint(0, 1)        # puntos sueltos
    apex = []; triples = []
    for i in range(k):
        if apex and random.random() < 0.85:
            a = random.randrange(len(apex)); c = apex[a]
            role = random.randrange(3)  # rol del apice existente: 0 = E, 1 = N, 2 = SO
            t = [random.randint(1, 60) for _ in range(3)]
            if role == 0: v = (c[0]-t[0], c[1])
            elif role == 1: v = (c[0], c[1]-t[1])
            else: v = (c[0]+t[2], c[1]+t[2])
            new = []
            if role != 0: new.append((v[0]+t[0], v[1], 0))
            if role != 1: new.append((v[0], v[1]+t[1], 0))
            if role != 2: new.append((v[0]-t[2], v[1]-t[2], 0))
            ids = [a] + list(range(len(apex), len(apex)+2)); apex += new
        else:
            v = (random.randint(-60, 60), random.randint(-60, 60)); t = [random.randint(1, 60) for _ in range(3)]
            new = [(v[0]+t[0], v[1], 0), (v[0], v[1]+t[1], 0), (v[0]-t[2], v[1]-t[2], 0)]
            ids = list(range(len(apex), len(apex)+3)); apex += new
        triples.append(frozenset(ids))
    for _ in range(extra): apex.append((random.randint(-90, 90), random.randint(-90, 90), 0))
    m = len(apex)
    if m > 7 or m < 4: continue
    if not all(gp(a, b) for a, b in itertools.combinations(apex, 2)): continue   # parametros no genericos: descartar
    vert = {}
    for i, j in itertools.combinations(range(m), 2):
        vert.setdefault(inter(apex[i], apex[j]), set()).update([i, j])
    got = set(frozenset(B) for B in vert.values() if len(B) >= 3)
    tot += 1
    if got == set(triples): exact += 1
    w = [random.randint(1, 2) for _ in range(m)]
    if sum(w) <= 11:
        r = check(apex, w)
        if r is not None and not (r[0] and r[1] and r[2]): bad += 1; print("FALLA", apex, w)
print("bosques construidos:", tot, "| N_A igual al bosque pedido:", exact, "| fallas del teorema:", bad)
