# Control del Corolario H.1 en la familia del ejemplo.
# X: puntos de AG(2,q) con a lo sumo mu colineales. L0: las q+1 direcciones. u0 direcciones son unidades.
import sys, json, random, itertools
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict
from haz import pila_haz, verificar
from control_H import datos_H
from collections import Counter
seed, N = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); st = Counter(); c0 = 0
out = open("control_cor_%d.log" % seed, "w")
while c0 < N:
    q = rng.choice([7, 11, 13]); mu = rng.choice([3, 3, 4]); P, lines = pg_lines(q)
    inf = [i for i, p in enumerate(P) if p[0] == 0]; af = [i for i, p in enumerate(P) if p[0] == 1]
    rng.shuffle(af); X = []; cnt = Counter(); meta = rng.randint(12, 26)
    lin_de = {i: [j for j, L in enumerate(lines) if i in L] for i in af}
    for p in af:
        if len(X) >= meta: break
        if all(cnt[j] < mu for j in lin_de[p]):
            X.append(p)
            for j in lin_de[p]: cnt[j] += 1
    u0 = rng.randint(1, 2); U = inf[:u0]; pts = inf + X
    w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
    G = Geo(pts, restrict(pts, lines), w)
    L0 = [L for L in G.lines if set(inf) <= L][0]
    d = datos_H(G, L0); c0 += 1
    pisos, why = pila_haz(G, L0); ok = False
    if pisos is not None: ok, why = verificar(G, pisos)
    d.update(q=q, mu=mu, n=G.n, K=G.wl(L0), maxsec=max(G.wl(L) for L in G.lines if L != L0), ok=ok)
    hyp = d["H1"] and d["H2"] and d["H3"]
    st["instancias"] += 1; st["hipotesis H"] += hyp; st["corolario H.1"] += d["cor"]; st["ok"] += ok
    st["hipotesis H y falla"] += hyp and not ok; st["corolario con masa >= 7"] += d["cor"] and d["maxsec"] >= 7
    st["L0 no maxima con hipotesis"] += hyp and d["maxsec"] > d["K"]
    print(json.dumps(d), file=out, flush=True)
print(json.dumps(st)); print(json.dumps(st), file=out)
