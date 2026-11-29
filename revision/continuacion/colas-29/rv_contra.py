# Contraejemplos del autor, rehechos con código propio (rv_core, rv_geo, rv_pesos).
import itertools, random, sys, os
from math import comb
from rv_core import dprima, pisos, medidas, A, Lam
from rv_geo import completar, es_lineal, perfil, pg2, ag2_red, h_vector
from rv_pesos import armar_N, es_lineal_pesos, teorema_C

AQUI = os.path.dirname(os.path.abspath(__file__))


def ordenes(ch):
    return {"rondas": list(range(len(ch))),
            "103": sorted(range(len(ch)), key=lambda i: -ch[i][0]),
            "inverso": sorted(range(len(ch)), key=lambda i: (-ch[i][0], -i))}


def colas(m, L, L0, var="literal", orden="rondas", o2="ultima_medio"):
    K, x, ms = perfil(m, L, L0)
    run = dprima(K, x, ms, var)
    o = ordenes(run["cadenas"])[orden] if isinstance(orden, str) else list(orden)
    fl = pisos(K, x, run["cadenas"], o, o2)
    return K, x, ms, run, medidas(K, x, run, fl)


def bext(L, L0):
    return sum(1 for y in L if y != L0 and not (y & L0)), sum(1 for y in L if y != L0 and not (y & L0) and len(y) == 2)


def conj102(m, L, L0, u0s):
    out = []
    for var in ("literal", "recorte"):
        for orden in ("rondas", "103", "inverso"):
            K, x, ms, run, med = colas(m, L, L0, var, orden)
            be, be2 = bext(L, L0)
            for u0 in u0s:
                B = sum(min(u0, i) for i in range(x))
                C = u0 * (x // 2)
                out.append((var, orden, u0, A(med, u0), B, C, be, be2))
    return out


def seccion(t):
    print("\n==== " + t)


# 1. Conjetura 10.2: plano de orden 5 más un punto (32 puntos)
seccion("10.2: PG(2,5) más un punto")
pts, lines = pg2(5)
m = 32
L = completar(m, [tuple(sorted(y)) for y in lines])
assert es_lineal(m, L)
for L0 in [y for y in L if len(y) == 6][:3]:
    for row in conj102(m, L, L0, [2]):
        print(" ", row, "falla" if row[3] < min(row[4], row[5], row[6]) else "vale")
for q in (7,):
    pts, lines = pg2(q)
    mm = len(pts) + 1
    LL = completar(mm, [tuple(sorted(y)) for y in lines])
    L0 = [y for y in LL if len(y) == q + 1][0]
    K, x, ms, run, med = colas(mm, LL, L0)
    be, be2 = bext(LL, L0)
    print("  q=%d: déficit con u0=2..6:" % q,
          [min(sum(min(u, i) for i in range(x)), u * (x // 2), be) - A(med, u) for u in range(1, 7)])

# 2. PG(2,11) menos cinco rectas en posición general (83 puntos)
seccion("10.2: PG(2,11) menos cinco rectas")
pts, lines = pg2(11)
# cinco rectas en posición general: sin tres concurrentes
rng = random.Random(3)
while True:
    cinco = rng.sample(range(len(lines)), 5)
    ok = all(len(lines[a] & lines[b] & lines[c]) == 0 for a, b, c in itertools.combinations(cinco, 3))
    if ok:
        break
quit_ = set().union(*[lines[i] for i in cinco])
resto = sorted(set(range(len(pts))) - quit_)
idx = {p: i for i, p in enumerate(resto)}
m = len(resto)
LS = []
for y in lines:
    z = frozenset(idx[p] for p in y if p in idx)
    if len(z) >= 2:
        LS.append(z)
assert es_lineal(m, LS)
big = max(len(y) for y in LS)
print("  puntos", m, "recta máxima", big, "rectas máximas", sum(1 for y in LS if len(y) == big))
peores = []
for L0 in [y for y in LS if len(y) == big]:
    K, x, ms, run, med = colas(m, LS, L0)
    be, be2 = bext(LS, L0)
    a1 = A(med, 1)
    peores.append((a1 - min(x - 1, x // 2, be), a1, be, be2, x, len(ms)))
peores.sort()
print("  (A(1)-objetivo, A(1), b_ext, b2_ext, x, b) por recta máxima, las 3 peores:", peores[:3])
print("  fallas:", sum(1 for p in peores if p[0] < 0), "de", len(peores))

# 3. Conjetura 10.9: 24 puntos
seccion("10.9: 24 puntos")
largas = [list(range(10)), [0] + list(range(10, 19)),
          [3, 15, 20, 21], [4, 18, 22, 23], [6, 11, 21, 23], [6, 13, 19, 22], [7, 17, 21, 22], [8, 18, 19, 20],
          [9, 12, 19, 21], [9, 14, 20, 23],
          [1, 11, 20], [1, 15, 23], [1, 17, 19], [1, 18, 21], [2, 12, 20], [2, 15, 22], [2, 16, 23], [3, 10, 19],
          [3, 12, 22], [3, 17, 23], [4, 10, 20], [4, 13, 21], [5, 14, 22], [5, 15, 19], [6, 17, 20], [7, 10, 23],
          [7, 16, 20], [8, 16, 22], [9, 10, 22]]
m = 24
L = completar(m, largas)
assert es_lineal(m, L)
for L0 in [frozenset(largas[0]), frozenset(largas[1])]:
    for var in ("literal", "recorte"):
        K, x, ms, run, med = colas(m, L, L0, var, "rondas")
        res = {}
        for o in itertools.permutations(range(len(run["cadenas"]))):
            fl = pisos(K, x, run["cadenas"], list(o))
            res[o] = medidas(K, x, run, fl)["perdida"]
        o103 = tuple(ordenes(run["cadenas"])["103"])
        print("  L0=%s.. %s b=%d cadenas %s U %s r %s" % (sorted(L0)[:3], var, len(ms), run["cadenas"], med["U"][1:], med["r"][1:]))
        print("     pérdida rondas %d, 10.3 %d, inverso %d, mín todo orden %d, x-1=%d, W=%d" % (
            res[tuple(range(len(run["cadenas"])))], res[o103], res[tuple(ordenes(run["cadenas"])["inverso"])],
            min(res.values()), x - 1, med["W"]))

# 4. 76 puntos, todo orden (rectas leídas del registro del autor como datos)
seccion("10.9: 76 puntos con todo orden")
reg = os.path.join(AQUI, "..", "..", "..", "avances-2026-11-29", "colas", "contra_109_orden.log")
largas = []
for ln in open(reg):
    s = ln.strip()
    if s.startswith("[") and "]" in s and "cadenas" not in s:
        largas.append([int(v) for v in s.strip("[]").split(",")])
m = 76
L = completar(m, largas)
assert es_lineal(m, L)
big = max(len(y) for y in L)
for L0 in [y for y in L if len(y) == big]:
    for var in ("literal", "recorte"):
        K, x, ms, run, med = colas(m, L, L0, var)
        vals = []
        for o in itertools.permutations(range(len(run["cadenas"]))):
            for o2 in ("ultima_medio", "primera_medio"):
                vals.append(medidas(K, x, run, pisos(K, x, run["cadenas"], list(o), o2))["perdida"])
        print("  %s cadenas %s: pérdida mín %d máx %d sobre %d órdenes, x-1=%d, W=%d" % (
            var, [c[:4] for c in run["cadenas"]], min(vals), max(vals), len(vals), x - 1, med["W"]))
