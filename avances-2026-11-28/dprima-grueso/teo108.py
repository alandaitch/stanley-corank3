# Teorema 10.8: hipótesis del 10.7, u0 >= 6, al menos x-1 rectas pares y etiquetas < x distintas en D'(S°).
# Construye con reparto voraz (el de la prueba) y verifica contra h. Mide también la pérdida de D'(S°).
import sys, json, random, pickle
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from dprima import dprime_chains
from g0b import pisos_con_cola, hipotesis
from g0c import hipotesis_c
from collections import Counter
st = Counter()
def uno(G):
    L0 = hipotesis_c(G)
    if L0 is None: return
    U = [p for p in L0 if G.w[p] == 1]; u0 = len(U); t = u0 // 2; eps = u0 - 2*t
    X = [p for p in G.pts if p not in L0]; x = len(X); a0 = len(L0) - u0
    Lp = [L - set(U) for L in G.lines if L != L0 and len(L - set(U)) >= 2]
    E = sum(1 for L in G.lines if L != L0 and G.wl(L) == 5)
    pares = len(Lp) - E
    n1 = x + a0 + t; K1 = a0 + t
    ch, why = dprime_chains(n1, K1, [len(L) for L in Lp if len(L) >= 3])
    fl = pisos_con_cola(n1, K1, ch, orden=True)
    rs = [r for c, r in fl]; Us = [c.count(1) for c, r in fl]
    v = [min(r, rp) for r, rp in zip(rs, [10**9] + rs[:-1])]
    st["hipotesis 10.7"] += 1
    st["perdida <= x-1"] += sum(Uj - vj for Uj, vj in zip(Us, v)) <= x - 1
    lab = [l for c in ch for l in c if l < x]
    if u0 < 6 or pares < x - 1 or len(lab) != len(set(lab)): return
    st["hipotesis 10.8"] += 1
    Z = E + t*x; c = []; resto = Z
    for vj in v: cj = min(vj, resto); c.append(cj); resto -= cj
    assert resto == 0, "colas"
    s = []; rE = E
    for cj in c: sj = min((2*cj + eps)//3, rE); s.append(sj); rE -= sj
    assert rE == 0, "treses"
    pis = []
    for (comp, r), cj, sj in zip(fl, c, s):
        base = [2*y for y in comp]; base = base[:len(base) - cj] if cj else base
        pis.append((2, base + [3]*sj + [1]*(2*cj + eps - 3*sj)))
    ok = check_ideal(stack_ideal(pis), target_h(G))[0]
    st["10.8 ideal ok"] += ok; st["10.8 fuera de 9.1"] += hipotesis(G) is None
rng = random.Random(11)
for it in range(int(sys.argv[1])):
    q = rng.choice([7, 11]); P, lines = pg_lines(q)
    inf = [i for i, p in enumerate(P) if p[0] == 0]; af = [i for i, p in enumerate(P) if p[0] == 1]
    X = rng.sample(af, rng.randint(5, min(len(af), 18)))
    dirs = rng.sample(inf, rng.randint(7, len(inf))); nu = rng.randint(6, len(dirs) - 1)
    pts = X + dirs; w = {p: 2 for p in pts}
    for d in dirs[:nu]: w[d] = 1
    try: uno(Geo(pts, restrict(pts, lines), w))
    except AssertionError: pass
print(json.dumps(st))
