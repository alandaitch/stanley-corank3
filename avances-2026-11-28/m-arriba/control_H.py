# Control del Teorema H y del Corolario H.1.
# Genera geometrías con todas las unidades en una recta L0 con muchos dobles.
# Mide las hipótesis (H1), (H2), (H3). Corre la construcción de haz. Verifica contra h.
# Uso: control_H.py semilla cantidad [modo]. modo "largo": L0 largo, para cumplir las hipótesis.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from math import comb
from nucleo import Geo, pg_lines, restrict
from haz import pila_haz, verificar, etiquetas_haz
from collections import Counter

def datos_H(G, L0):
    """Devuelve a0, u0, x, J_E, Z, delta, |E| y las hipótesis del Teorema H."""
    U = [p for p in L0 if G.w[p] == 1]
    X = [p for p in G.pts if p not in L0]
    a0, u0, x = len(L0) - len(U), len(U), len(X)
    E = [L for L in G.lines if L != L0 and not any(G.w[p] == 1 for p in L)]
    JE = max([len(L) - 2 for L in E] + [0])
    etq = []
    for u in U:
        etq += etiquetas_haz([len(L) - 1 for L in G.lines if u in L and L != L0])
    ZU = len(etq); Z = JE + ZU
    delta = max([0] + [sum(1 for l in etq if l >= r) - (x - r) for r in range(1, x + 1)])
    h1 = a0 >= JE + 1 + delta
    h2 = len(E) >= x // 2 + comb(Z, 2) + Z
    h3 = x >= Z + 1
    cor = a0 >= Z + 1 and x >= Z * (JE + 1)
    return dict(a0=a0, u0=u0, x=x, JE=JE, Z=Z, delta=delta, E=len(E), H1=h1, H2=h2, H3=h3, cor=cor)

if __name__ == "__main__":
    seed, N = int(sys.argv[1]), int(sys.argv[2]); modo = sys.argv[3] if len(sys.argv) > 3 else "largo"
    rng = random.Random(seed); st = Counter(); c0 = 0
    out = open("control_H_%s_%d.log" % (modo, seed), "w")
    while c0 < N:
        q = rng.choice([7, 11, 11, 13] if modo == "largo" else [5, 7, 7, 11]); P, lines = pg_lines(q)
        L0 = lines[rng.randrange(len(lines))]
        resto = [i for i in range(len(P)) if i not in L0]
        if modo == "largo":
            a = rng.sample(L0, rng.randint(max(2, len(L0) - 3), len(L0))); nu = rng.randint(1, 2)
            X = rng.sample(resto, rng.randint(8, 30))
        else:
            a = rng.sample(L0, rng.randint(2, len(L0))); nu = rng.randint(1, len(a))
            X = rng.sample(resto, rng.randint(2, 24))
        pts = a + X; U = a[:nu]
        w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
        try: G = Geo(pts, restrict(pts, lines), w)
        except AssertionError: continue
        L0g = [L for L in G.lines if set(a) <= L][0]
        d = datos_H(G, L0g); c0 += 1
        pisos, why = pila_haz(G, L0g)
        ok = False
        if pisos is not None:
            ok, why = verificar(G, pisos)
        d.update(q=q, n=G.n, K=G.wl(L0g), maxsec=max(G.wl(L) for L in G.lines if L != L0g), ok=ok, motivo=why[:40])
        hyp = d["H1"] and d["H2"] and d["H3"]
        st["instancias"] += 1; st["hipotesis H"] += hyp; st["corolario H.1"] += d["cor"]
        st["ok"] += ok; st["hipotesis H y ok"] += hyp and ok; st["hipotesis H y falla"] += hyp and not ok
        st["corolario y falla"] += d["cor"] and not ok
        st["masa sec >= 7 con hipotesis"] += hyp and d["maxsec"] >= 7
        print(json.dumps(d), file=out, flush=True)
    print(json.dumps(st)); print(json.dumps(st), file=out)
