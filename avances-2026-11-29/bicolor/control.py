# Control del D' bicolor OE propio sobre el catálogo. Uso: python3 control.py mmax
import sys, pickle, json
from collections import Counter
sys.path.insert(0, "../../avances-2026-11-28/m-arriba"); sys.path.insert(0, "../../avances-2026-11-28/pesos-uno-y-dos")
from dbic import correr, lineas, datos, h_dual, verificar
from arena import pila_arena
cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
st = Counter(); filas = []
mmax = int(sys.argv[1])
for m in range(4, mmax + 1):
    for gi, trip in enumerate(cat[m]):
        Ls = lineas(m, trip)
        if any(len(L) == m for L in Ls): continue
        for bits in range(1 << m):
            w = [1 + ((bits >> p) & 1) for p in range(m)]
            K = max(sum(w[p] for p in L) for L in Ls); U = set(p for p in range(m) if w[p] == 1)
            C = [L for L in Ls if sum(w[p] for p in L) == K and U <= L]
            if not C: continue
            st["instancias"] += 1
            h = None
            for L0 in C:
                d = datos(m, Ls, w, L0)
                st["pares (G,L0)"] += 1
                r = correr(d["x"], d["K"], d["mi"], d["me"], d["bO"] + 2 * d["bE"])
                if r[0] is None:
                    st["falla OE"] += 1; print("FALLA", m, gi, bits, r[1]); continue
                (co, ce), _, reg = r
                st["no(F4) cadenas impares > u0"] += len(co) > d["u0"]
                nE = sum(1 for c in ce if c[0] < d["x"])
                st["no nE<=bE"] += nE > d["bE"]
                cad = co + ce
                marca = [[1] * (d["x"] + 2) for _ in co] + [[0] * (d["x"] + 2) for _ in ce]
                pisos, why = pila_arena(d["n"], d["K"], d["x"], cad, marca, d["bO"], d["bE"])
                if pisos is None:
                    st["pila falla: " + why[:20]] += 1; continue
                if h is None: h = h_dual(m, Ls, w)
                ok, why = verificar(pisos, h)
                st["verificada" if ok else "verificador: " + why] += 1
                filas.append(dict(m=m, gi=gi, bits=bits, x=d["x"], K=d["K"], u0=d["u0"], a0=d["a0"], bO=d["bO"], bE=d["bE"],
                                  mi=d["mi"], me=d["me"], nO=len(co), co=co, ce=ce, reg=reg))
print(json.dumps(st, indent=1))
pickle.dump(filas, open("corridas_cat%d.pkl" % mmax, "wb"))
