# Contraejemplos con pesos, rehechos con código propio: masa 243 (criterio 9.1 con u0=1),
# masa 100 (Teorema 10.8 sin etiquetas, órdenes de DG) y masa 216 (criterio 10.7 con todo orden).
import itertools, random, sys
from math import comb
from rv_core import dprima, pisos, medidas, A, Lam
from rv_geo import completar, es_lineal, ag2_red, h_vector, ideal_de_pila, verificar_ideal
from rv_pesos import es_lineal_pesos, teorema_C


def ordenes(ch):
    return {"rondas": list(range(len(ch))),
            "103": sorted(range(len(ch)), key=lambda i: -ch[i][0]),
            "inverso": sorted(range(len(ch)), key=lambda i: (-ch[i][0], -i))}


print("==== masa 243: red de 11 clases de AG(2,11), u0 = 1")
for q in (11, 13):
    m, largas, por = ag2_red(q, q)  # q clases: pendientes 0..q-1; falta la vertical
    LS = completar(m, [tuple(sorted(y)) for y in largas])
    L0p = por[0][0]
    X = [p for p in range(m) if p not in L0p]
    # secantes de una unidad: emparejamiento perfecto en los puntos de cada vertical fuera de L0'
    sec = []
    for vl in por["v"]:
        pts = sorted(p for p in vl if p not in L0p)
        for i in range(0, len(pts), 2):
            sec.append(frozenset(pts[i:i + 2]))
    assert all(y in set(LS) for y in sec)
    u = m
    peso = {p: 2 for p in range(m)}
    peso[u] = 1
    rect = [frozenset(set(L0p) | {u})] + [y for y in LS if y != L0p and y not in set(sec)]
    rect += [frozenset(set(y) | {u}) for y in sec]
    cub = set().union(*sec)
    rect += [frozenset({u, y}) for y in X if y not in cub]
    D = dict(peso=peso, rectas=rect)
    assert es_lineal_pesos(D)
    n = sum(peso.values())
    K = len(L0p)
    x = m - K
    ms = [len(y) - 1 for y in LS if y != L0p]
    J = max(ms) - 1
    E = len(sec)
    print("  q=%d masa %d, K'=%d, x=%d, J=%d, E=%d, Teorema 9.1: a0>=J+2: %s" % (q, n, K, x, J, E, K >= J + 2))
    for var in ("literal", "recorte"):
        run = dprima(K, x, ms, var)
        vals = set()
        for nombre, o in ordenes(run["cadenas"]).items():
            for o2 in ("ultima_medio", "primera_medio"):
                med = medidas(K, x, run, pisos(K, x, run["cadenas"], o, o2))
                vals.add((nombre, o2, A(med, 1), Lam(med, 1)))
        U = med["U"]
        cota = sum(1 for j in range(1, x + 1) if U[j] >= 1 and (j == 1 or U[j - 1] >= 1))
        print("   ", var, "A(1), Λ(1) por orden:", sorted(vals), " cota indep. del orden:", cota, " E =", E)

print("\n==== masa 100: Teorema 10.8 sin etiquetas")


def construir_100(semilla):
    rng = random.Random(semilla)
    M = list(range(19))
    Z = list(range(19, 31))
    while True:
        usados = set()
        bl = []
        tern = list(itertools.combinations(Z, 3))
        rng.shuffle(tern)
        for T in tern:
            ps = {frozenset(c) for c in itertools.combinations(T, 2)}
            if not ps & usados:
                bl.append(list(T))
                usados |= ps
                if len(bl) == 17:
                    break
        if len(bl) < 17:
            continue
        pares = [list(c) for c in itertools.combinations(Z, 2) if frozenset(c) not in usados]
        rng.shuffle(pares)
        bl += pares[:12]
        col = {}
        ok = True
        for i, B in enumerate(bl):
            proh = {col[j] for j in range(i) if set(bl[j]) & set(B)}
            lib = [p for p in M if p not in proh]
            if not lib:
                ok = False
                break
            col[i] = rng.choice(lib)
        if ok:
            return [M] + [B + [col[i]] for i, B in enumerate(bl)]


largas = construir_100(7)
mS = 31
LS = completar(mS, [tuple(sorted(y)) for y in largas])
assert es_lineal(mS, LS)
u0 = 38
dos = [y for y in LS if len(y) == 2]
# reparto de las rectas de dos puntos en emparejamientos, uno por unidad (coloreo voraz de aristas)
rng = random.Random(1)
for intento in range(200):
    rng.shuffle(dos)
    color = [set() for _ in range(u0)]
    asign = []
    ok = True
    for y in dos:
        c = next((c for c in range(u0) if not (color[c] & y)), None)
        if c is None:
            ok = False
            break
        color[c] |= y
        asign.append((mS + c, y))
    if ok:
        break
assert ok
peso = {p: 2 for p in range(mS)}
U = list(range(mS, mS + u0))
for uu in U:
    peso[uu] = 1
rect = [frozenset(U)] + [y for y in LS if len(y) >= 3] + [frozenset(set(y) | {uu}) for (uu, y) in asign]
for uu in U:
    cub = set().union(*[y for (v, y) in asign if v == uu]) if any(v == uu for (v, y) in asign) else set()
    rect += [frozenset({uu, p}) for p in range(mS) if p not in cub]
D = dict(peso=peso, rectas=rect, a0=0, x=31, u0=u0, E=len(asign), Npar=sum(1 for y in LS if len(y) >= 3),
         J=max(len(y) for y in LS) - 2, pares=[y for y in LS if len(y) >= 3], mS=mS)
assert es_lineal_pesos(D)
print("  masa", sum(peso.values()), "E", D["E"], "N_par", D["Npar"], "J", D["J"], "x", D["x"])
for var in ("literal", "recorte"):
    for orden in ("rondas", "103", "inverso"):
        for o2 in ("ultima_medio", "primera_medio"):
            res = teorema_C(D, var, orden, o2, reparto="voraz", construir=(orden == "inverso" and var == "literal" and o2 == "ultima_medio"))
            print("   %s %s %s: H3=%s H4=%s suma v=%d Z=%d pérdida=%d W=%d F=%d criterio10.7=%s ideal=%s" % (
                var, orden, o2, res["H3"], res["H4"], res["sumv"], res["Z"], res["perdida"], res["W"], res["F"],
                res.get("criterio"), res.get("ideal")))

print("\n==== masa 216: criterio 10.7 con todo orden (perfil; espacio armado)")
# AG(2,4) sobre GF(4) = {0,1,w,w^2} codificado 0..3 con suma xor y producto por tabla
mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
afin = [(a, b) for a in range(4) for b in range(4)]
ia = {p: 46 + i for i, p in enumerate(afin)}
rectas_af = set()
for (a, b) in afin:
    for (c, d) in afin:
        if (c, d) != (a, b):
            dx, dy = a ^ c, b ^ d
            y = frozenset(ia[((a ^ mul[t][dx]), (b ^ mul[t][dy]))] for t in range(4))
            rectas_af.add(y)
rectas_af = sorted(rectas_af, key=sorted)
assert len(rectas_af) == 20 and all(len(y) == 4 for y in rectas_af)
largas = [list(range(46))] + [sorted(y) + [i] for i, y in enumerate(rectas_af)]
mS = 62
LS = completar(mS, largas)
assert es_lineal(mS, LS)
E = sum(1 for y in LS if len(y) == 2)
t = 46
x = 62
Kc = t
ms = [len(y) - 1 for y in LS if len(y) >= 3] + [1] * E + [1] * (t * x)
Z = E + t * x
print("  E=%d N_par=%d J=%d Z=%d" % (E, sum(1 for y in LS if len(y) >= 3), max(len(y) for y in LS) - 2, Z))
for var in ("literal", "recorte"):
    run = dprima(Kc, x, ms, var)
    for o in itertools.permutations(range(len(run["cadenas"]))):
        for o2 in ("ultima_medio", "primera_medio"):
            med = medidas(Kc, x, run, pisos(Kc, x, run["cadenas"], list(o), o2))
            print("   %s cadenas %s orden %s %s: suma v=%d pérdida=%d Z=%d falta=%d" % (
                var, [c[:4] + ["..."] for c in run["cadenas"]], o, o2, sum(med["v"][1:]), med["perdida"], Z,
                Z - sum(med["v"][1:])))
