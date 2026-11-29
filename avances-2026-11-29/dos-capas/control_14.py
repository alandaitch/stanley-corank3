# Control numérico de la sección 14.3 (una unidad en la recta terminal de masa máxima).
# Mide: Lema 14.3 (una parte impar por piso), Proposición 14.4 (b), (c), (d), la cota E_1 >= a_0 (J_O+1) y x >= J_E+J_O+1.
# Uso: python3 control_14.py semilla cantidad. Escribe control_14_<semilla>.log.
import sys, os, json, random
from math import comb
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import prueba_e as E
from nucleo import geo_pg_subset

def medir(q, S0, u, X):
    sub = sorted(set(S0) | set(X)); w = {p: (1 if p == u else 2) for p in sub}
    G = geo_pg_subset(q, sub).reweight(w)
    L0 = next(L for L in G.lines if set(S0) <= set(L)); K = G.wl(L0)
    if any(G.wl(L) > K for L in G.lines): return None
    x = len(X); a0 = len(S0) - 1
    sec = [L for L in G.lines if L != L0]
    d_imp = [len(L) - 1 for L in sec if u in L]
    d_par = [len(L) for L in sec if u not in L]
    E1 = sum(1 for d in d_par if d >= 2)
    JO = max(d_imp) - 1 if d_imp else 0
    JE = max(d_par) - 2 if d_par else 0
    RO = [sum(max(0, d - c) for d in d_imp) for c in range(1, JO + 1)]
    r = {}
    r["b: etiquetas distintas y menores que x"] = all(a > b for a, b in zip(RO, RO[1:])) and all(0 < v < x for v in RO)
    r["c: a0 >= JE+2"] = (a0 >= JE + 2) if E1 else True
    libres = a0 * x + comb(x, 2) - sum(comb(d, 2) for d in d_imp) - sum(comb(d, 2) - 1 for d in d_par if d >= 2)
    r["d: celdas finas libres = E1"] = (libres == E1)
    r["cota E1 >= a0 (JO+1)"] = (E1 >= a0 * (JO + 1)) if d_imp else True
    r["x >= JE+JO+1"] = (x >= JE + JO + 1) if (E1 and d_imp) else True
    pisos, why = E.pista_justa(G, L0)
    if pisos is not None:
        r["14.3: una parte impar por piso"] = all(sum(1 for c in partes if c % 2) == 1 for _, partes in pisos)
    return r

if __name__ == "__main__":
    semilla, cant = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(semilla); C = Counter()
    casos = [E.instancia_red(q) for q in (3, 5, 7)]; hechos = 0
    while hechos < cant:
        r = medir(*(casos.pop() if casos else E.instancia_azar(rng)))
        if r is None: continue
        hechos += 1
        for k, v in r.items(): C[k + (": vale" if v else ": FALLA")] += 1
    print(json.dumps(C, sort_keys=True, ensure_ascii=False))
    print(json.dumps(C, sort_keys=True, ensure_ascii=False), file=open(os.path.join(AQUI, "control_14_%d.log" % semilla), "w"))
