# Unidades colineales en una recta L0 que no tiene masa máxima. Variantes A, B y C de pistas.py.
# Cada pila se verifica contra h. Uso: control_no_maxima.py semilla cantidad.
import sys, random, json
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict
from pistas import pila_mejor
from collections import Counter
seed, N = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); st = Counter(); c0 = 0
while c0 < N:
    q = rng.choice([5, 7, 7, 11]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, 4)); X = rng.sample(resto, rng.randint(4, 22))
    pts = a + X; nu = rng.randint(2, len(a)); U = a[:nu]
    w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    L0g = [L for L in G.lines if set(a) <= L][0]
    if G.wl(L0g) == max(G.wl(L) for L in G.lines): continue
    c0 += 1
    pisos, v = pila_mejor(G, L0g)
    st["instancias"] += 1; st["ok " + v if pisos is not None else "falla"] += 1
print(json.dumps(st)); open("control_no_maxima_%d.log" % seed, "w").write(json.dumps(st) + "\n")
