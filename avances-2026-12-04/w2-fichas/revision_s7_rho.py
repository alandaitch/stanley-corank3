# HX': la definicion de rho de la nota ignora puntos de R cuyas rectas son todas fantasmas.
# Busca instancias donde rho_nota < rho real y ningun certificado con la forma de la prueba de HX' cumple C1-C3.
from revision_s7_lib import *
from revision_s6_lib import etapas, cls_de
def rho_nota(lines, R, a, pos):
    ps = [sum(a[('r', i)] for i in p) for p, u in pos.items() if u is not None]
    return max(ps) if ps else max(a[x] for x in R)
def existe_cert(k, pos, Lpts, lines, a, rho):
    R = R_(k); V = [u for u in Lpts if a[u] >= max(2, rho - 1)]; P = [u for u in Lpts if a[u] != 1 and u not in V]
    if len(P) > 2 or len(V) + len(P) <= 2: return 'H2'
    cands = []
    for h1, h2 in itertools.permutations(V, 2):
        if len(V) == 1: continue
        restoV = [u for u in V if u not in (h1, h2)]
        for pz in ([[p] for p in P] if P else [[]]):
            px = [p for p in P if p not in pz]
            for perm in itertools.permutations(restoV):
                cands.append((h1, h2, pz + list(perm), px))
    if len(V) == 1:
        for p in itertools.permutations(P): cands.append((V[0], p[0], [], [p[1]]))
    for h1, h2, Z, X in cands:
        for r1 in R:
            resto = sorted([x for x in R if x != r1], key=lambda x: -a[x]); sig = [r1] + resto
            opciones = [list(itertools.permutations(rayos(lines, R, u))) for u in Z + X]
            for combo in itertools.product(*opciones):
                rord = dict(zip(Z + X, combo))
                (c1, c2, c3), res = armar(k, pos, Lpts, lines, a, h1, h2, Z, X, sig, rord, random.Random(0))
                if c1 and c2 and c3: return True
    return False
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2])
vistos = sinc = 0
while vistos < n:
    k = rng.randint(3, 4)
    pares, pos, grupos, Lpts = config(k, rng, pfus=0.3, pfant=0.6, nfree=rng.randint(1, 2))
    R = R_(k)
    if len(Lpts) < 3: continue
    lines = rectas(k, pos, Lpts)
    a = {x: rng.randint(1, 3) for x in R}; a[rng.choice(R)] = rng.randint(5, 9)
    rn = rho_nota(lines, R, a, pos); rr = max(max(sum(a[x] for x in r) for r in rayos(lines, R, u)) for u in Lpts)
    if rn >= rr: continue
    for u in Lpts: a[u] = max(2, rn - 1)
    if sum(a.values()) > 60: continue
    vistos += 1
    r = existe_cert(k, pos, Lpts, lines, a, rn)
    if r is False:
        sinc += 1
        if sinc <= 2: print("sin certificado de la forma HX':", "k =", k, "pos =", {tuple(sorted(p)): u for p, u in pos.items()}, "L =", Lpts, "a =", a, "rho_nota =", rn, "rho real =", rr)
print("instancias con rho_nota < rho real:", vistos, " sin ningun certificado de la forma de la prueba:", sinc)
