# Control numérico de los pasos de la prueba del Teorema H.
# Lema H1: la fase 1 usa a lo sumo delta filas completas.
# Lema H2: quedan J_E + 1 filas completas, si vale (H1).
# Identidad (I) al final: |E| = área libre + W, con demanda nula.
# Cota de reservas: a lo sumo Z reservas, sin contar la salida doble final.
import sys, json, random
from bisect import bisect_left
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict
from haz import dprima_filas, etiquetas_haz
from control_H import datos_H
from collections import Counter
seed, N = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); st = Counter(); c0 = 0
while c0 < N:
    q = rng.choice([5, 7, 11, 11, 13]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); nu = rng.randint(1, min(3, len(a)))
    X = rng.sample(resto, rng.randint(4, min(30, len(resto)))); pts = a + X; U = a[:nu]
    w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    L0g = [L for L in G.lines if set(a) <= L][0]
    d = datos_H(G, L0g); c0 += 1
    if not (d["H1"] and d["H2"] and d["H3"]): continue
    st["con hipotesis"] += 1
    k = d["x"]; free = list(range(1, k)) + [k] * d["a0"]
    etq = []
    for u in U: etq += etiquetas_haz([len(L) - 1 for L in G.lines if u in L and L != L0g])
    W = 0; completas = 0
    for l in sorted(etq, reverse=True):
        pos = bisect_left(free, l); W += free[pos] - l; completas += free[pos] == k; del free[pos]
    assert completas <= d["delta"], "Lema H1"
    assert sum(1 for r in free if r == k) >= d["JE"] + 1, "Lema H2"
    area0 = sum(free)
    ms = [len(L) - 1 for L in G.lines if L != L0g and not any(G.w[p] == 1 for p in L)]
    demanda = 2 * sum(max(0, m - 1) for m in ms) + sum(max(0, m - c) for m in ms for c in range(2, d["JE"] + 1))
    assert demanda + d["E"] == area0 + W, "identidad (I) tras la fase 1"
    ch, why = dprima_filas(k, ms, free)
    assert ch is not None, "fase 2: " + why
    pagado = sum(2 * c[0] + sum(c[1:]) for c in ch)
    assert pagado == demanda, "pago"
    W2 = (area0 - sum(free)) - pagado
    assert d["E"] == sum(free) + W + W2, "identidad (I) final"
    st["W maximo"] = max(st["W maximo"], W + W2)
    st["holgura minima |E| - W"] = min(st.get("holgura minima |E| - W", 10**9), d["E"] - W - W2)
    st["pasan"] += 1
print(json.dumps(st)); open("control_lemas_%d.log" % seed, "w").write(json.dumps(st) + "\n")
