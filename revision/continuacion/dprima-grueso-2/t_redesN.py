# N reales sobre redes de AG(2,q), q impar: S' = red de r clases; cada unidad usa un factor perfecto
# de K_{q-1} sobre los puntos exteriores de cada recta de una clase faltante (secantes de masa 5).
# Mide el criterio del Teorema 9.1, el de 10.7 y, si n es chico, verifica el ideal de 10.7 contra h.
import sys, json
from collections import Counter
from geo import pg2, Esp, h_dual
from pve import ideal, verificar
from dp2 import dprima, pisos_finos, chequeo_fino
from t_teo import datos, reparto_dp, pila_107, colas

def factorizacion(P):
    """1-factorización de K_{2s} sobre la lista P (|P| par)."""
    s2 = len(P); inf = P[-1]; Q = P[:-1]; M = len(Q)
    return [[(inf, Q[i])] + [(Q[(i + d) % M], Q[(i - d) % M]) for d in range(1, M // 2 + 1)] for i in range(M)]

def construir(q, r, u0):
    F, pts, idx, lines = pg2(q)
    inf = [i for i, p in enumerate(pts) if p[0] == 0]
    af = [i for i, p in enumerate(pts) if p[0] != 0]
    pos = {g: i for i, g in enumerate(af)}
    dirs = inf[:r]; faltan = inf[r:]
    clase = lambda d: [sorted(pos[g] for g in L if g in pos) for L in lines if d in L and len(L & set(af)) == q]
    red = [b for d in dirs for b in clase(d)]
    L0p = red[0]
    U = list(range(q * q, q * q + u0)); m = q * q + u0
    bl = [b for b in red if b != L0p] + [L0p + U]
    k = 0
    for d in faltan:
        facs = [factorizacion([y for y in O if y not in L0p]) for O in clase(d)]
        for f in range(len(facs[0])):
            if k == u0: break
            for fac in facs:
                for a, b in fac[f]: bl.append([U[k], a, b])
            k += 1
    if k < u0: return None
    E = Esp(m, bl, [2] * (q * q) + [1] * u0)
    L0 = next(y for y in E.lines if y == frozenset(L0p + U))
    return E, L0

for arg in sys.argv[1:]:
    q, r, u0, verif = map(int, arg.split(","))
    res = construir(q, r, u0)
    if res is None: print(arg, "u0 no realizable"); continue
    E, L0 = res; d = datos(E, L0)
    x, a0, Ec = d["x"], d["a0"], d["E"]; t = u0 // 2; eps = u0 % 2
    tam1 = [len(T) for T in d["traz"]]
    ch1 = dprima(x + a0, a0, tam1); fl1 = pisos_finos(x + a0, a0, ch1, True)
    A91 = sum(min(a, u0) for a in colas(fl1))
    tam2 = tam1 + [2] * (t * x)
    ch2 = dprima(x + a0 + t, a0 + t, tam2); fl2 = pisos_finos(x + a0 + t, a0 + t, ch2, True)
    assert chequeo_fino(x + a0 + t, a0 + t, tam2, fl2)
    v = colas(fl2); Z = Ec + t * x
    c = reparto_dp(v, Z, Ec, eps) if sum(v) >= Z else None
    out = dict(q=q, r=r, u0=u0, n=E.n, x=x, E=Ec, crit91=A91, ok91=A91 >= Ec, suma_v=sum(v), Z=Z, ok107=c is not None)
    lab = [l for cc in ch2 for l in cc if l < x]; out["etiquetas_distintas"] = len(lab) == len(set(lab))
    if c is not None and verif:
        pis = pila_107(fl2, c, Ec, eps)
        out["ideal107"] = verificar(ideal(E.n, pis), h_dual(E))[1]
    print(json.dumps(out), flush=True)
