# Intento de construir el perfil de masa 262 (abierto en la sección 8.3 del autor):
# X = M (55 puntos) + Z (21); 26 rectas = cuaterna de Z + punto de M; 48 rectas = par de Z + punto de M;
# L0 con 110 unidades, a0 = 0; las 961 rectas de dos puntos de X son trazas de secantes.
# Si se arma, se verifica como espacio lineal con pesos y se corre el criterio 10.7 con todo orden.
import itertools, random, sys
from math import comb
from rv_core import dprima, pisos, medidas
from rv_geo import completar, es_lineal
from rv_pesos import es_lineal_pesos

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
M = list(range(55))
Z = list(range(55, 76))
mejor = 0
for intento in range(20000):
    usados = set()
    cuat = []
    cands = list(itertools.combinations(Z, 4))
    rng.shuffle(cands)
    for B in cands:
        ps = {frozenset(c) for c in itertools.combinations(B, 2)}
        if not ps & usados:
            cuat.append(list(B))
            usados |= ps
            if len(cuat) == 26:
                break
    mejor = max(mejor, len(cuat))
    if len(cuat) == 26:
        break
print("cuaternas disjuntas en aristas:", mejor, "intento", intento)
if mejor < 26:
    sys.exit(0)
pares = [list(c) for c in itertools.combinations(Z, 2) if frozenset(c) not in usados]
rng.shuffle(pares)
bloques = cuat + pares[:48]
# un punto de M por bloque; bloques con un punto común de Z reciben puntos distintos
orden = sorted(range(len(bloques)), key=lambda i: -len(bloques[i]))
col = {}
for i in orden:
    proh = {col[j] for j in col if set(bloques[j]) & set(bloques[i])}
    lib = [p for p in M if p not in proh]
    assert lib
    col[i] = rng.choice(lib)
largas = [M] + [bloques[i] + [col[i]] for i in range(len(bloques))]
mS = 76
LS = completar(mS, [tuple(sorted(y)) for y in largas])
assert es_lineal(mS, LS)
dos = [y for y in LS if len(y) == 2]
u0 = 110
ok = False
for intento in range(300):
    rng.shuffle(dos)
    color = [set() for _ in range(u0)]
    asign = []
    ok = True
    for y in dos:
        c = next((c for c in rng.sample(range(u0), u0) if not (color[c] & y)), None)
        if c is None:
            ok = False
            break
        color[c] |= y
        asign.append((mS + c, y))
    if ok:
        break
print("secantes repartidas en", u0, "emparejamientos:", ok)
peso = {p: 2 for p in range(mS)}
U = list(range(mS, mS + u0))
for uu in U:
    peso[uu] = 1
rect = [frozenset(U)] + [y for y in LS if len(y) >= 3] + [frozenset(set(y) | {uu}) for (uu, y) in asign]
cubre = {uu: set() for uu in U}
for (uu, y) in asign:
    cubre[uu] |= y
for uu in U:
    rect += [frozenset({uu, p}) for p in range(mS) if p not in cubre[uu]]
D = dict(peso=peso, rectas=rect)
assert es_lineal_pesos(D)
x = 76; t = 55; E = len(asign); Npar = sum(1 for y in LS if len(y) >= 3)
J = max(len(y) for y in LS) - 2
print("masa", sum(peso.values()), "x", x, "E", E, "N_par", Npar, "J", J, "(H3) a0+t >= J+2:", t >= J + 2,
      "rectas por unidad de masa <= 5:", all(sum(peso[p] for p in y) <= 5 for y in rect if (y & set(U)) and len(y & set(U)) == 1))
ms = [len(y) - 1 for y in LS if len(y) >= 3] + [1] * E + [1] * (t * x)
Zc = E + t * x
for var in ("literal", "recorte"):
    run = dprima(t, x, ms, var)
    ch = run["cadenas"]
    res = []
    for o in itertools.permutations(range(len(ch))):
        for o2 in ("ultima_medio", "primera_medio"):
            med = medidas(t, x, run, pisos(t, x, ch, list(o), o2))
            res.append(sum(med["v"][1:]))
    print(var, "cadenas", [c[:4] for c in ch], "máx suma v sobre", len(res), "órdenes:", max(res), "Z =", Zc,
          "->", "criterio 10.7 FALLA con todo orden" if max(res) < Zc else "algún orden alcanza")
with open("rv_262_espacio.txt", "w") as f:
    f.write("# N de masa 262: dobles 0..75 (M = 0..54, Z = 55..75), unidades 76..185 sobre L0 (a0 = 0)\n")
    f.write("# rectas de S' con 3 o más puntos:\n")
    for y in sorted((sorted(y) for y in LS if len(y) >= 3), key=lambda y: (-len(y), y)):
        f.write(" ".join(map(str, y)) + "\n")
    f.write("# secantes {u, y, y'}:\n")
    for (uu, y) in sorted(asign, key=lambda t: (t[0], sorted(t[1]))):
        f.write("%d %s\n" % (uu, " ".join(map(str, sorted(y)))))
print("espacio guardado en rv_262_espacio.txt")
