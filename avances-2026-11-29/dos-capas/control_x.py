# Control del Teorema X: configuración exterior chica y cualquiera; L0 con muchas unidades.
# Geometría en PG(2,q) con q primo grande. Las rectas se calculan sólo entre los puntos elegidos.
# Hipótesis (X) calculada del perfil. Cada pila se verifica contra h.
import sys, random, time, itertools
from collections import Counter
from base import *
from nucleo import target_from_hist
from alg_v import Falla
from teorema_x import construir_x, hipotesis_x, datos_x
semilla, cuantos, q = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(semilla)

def recta(a, b):
    c = (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])
    c = tuple(v % q for v in c)
    k = next(v for v in c if v)
    inv = pow(k, q - 2, q)
    return tuple(v*inv % q for v in c)

def rectas_de(pts):
    grupos = {}
    for a, b in itertools.combinations(pts, 2):
        grupos.setdefault(recta(a, b), set()).update((a, b))
    return [frozenset(s) for s in grupos.values()]

C = Counter(); t0 = time.time(); c = 0; intentos = 0
out = open("control_x_%d.log" % semilla, "w")
while c < cuantos and intentos < 4000:
    intentos += 1
    # exterior: puntos (1, a, b) con b >= 1 en una grilla chica, con pesos al azar
    w_, h_ = rng.choice([(3, 1), (3, 2), (4, 1), (2, 2), (4, 2), (5, 1), (3, 3)])
    cand = [(1, i, j) for i in range(w_) for j in range(1, h_ + 1)]
    ext = rng.sample(cand, rng.randint(max(2, len(cand) - 2), len(cand)))
    wext = {p: rng.choice([1, 2, 2]) for p in ext}
    x = sum(1 for p in ext if wext[p] == 2); fe = len(ext) - x
    if x < 1:
        continue
    a0 = rng.choice([0, 1, 2])
    dob0 = [(1, i, 0) for i in rng.sample(range(w_ + 2), a0)]
    # tanteo: subimos u0 hasta cumplir la hipótesis (X)
    libres = [(1, a, 0) for a in range(q) if (1, a, 0) not in dob0]
    cerca = [p for p in libres if p[1] < w_ + 6]
    lejos = [p for p in libres if p not in cerca]
    rng.shuffle(lejos)
    orden = [(0, 1, 0)] + cerca + lejos
    hecho = False
    for u0 in range(8, min(len(orden), 140) + 1, 4):
        uni = orden[:u0]
        pts = dob0 + ext + uni
        wt = {p: 1 for p in uni}; wt.update({p: 2 for p in dob0}); wt.update(wext)
        lines = rectas_de(pts)
        L0 = [L for L in lines if set(uni) <= L][0]
        n = sum(wt.values()); K = sum(wt[p] for p in L0)
        sec = sorted((sum(wt[p] for p in L) for L in lines if L != L0), reverse=True)
        sec = [v for v in sec if v >= 3]
        if hipotesis_x(n, K, sec, fe, x, u0):
            hecho = True
            break
    if not hecho or n > 150:
        continue
    c += 1
    try:
        fl = construir_x(n, K, sec, fe, x)
        an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
        res = check_ideal(stack_ideal(fl), target_from_hist(n, sec + [K]))[1] if an else "no anidado"
        if res == "ok" and n <= 110:
            idx = {p: i for i, p in enumerate(pts)}
            G = Geo(range(len(pts)), [[idx[p] for p in L] for L in lines], {idx[p]: wt[p] for p in pts})
            res = check_ideal(stack_ideal(fl), target_h(G))[1]
    except Falla as e:
        res = "falla: %s" % e
    d = datos_x(n, K, sec, fe, x)
    C[res] += 1
    print("a0", a0, "x", x, "fe", fe, "u0", u0, "n", n, "| B", d["B"], "rho", d["rho"], "cadenas", d["cadenas"],
          "| masa mayor fuera de L0:", max(sec), "|", res, file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t0), file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t0))
