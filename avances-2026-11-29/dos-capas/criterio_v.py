# Criterio numérico del D′ a medias: perfil virtual p_L = floor(w_L / 2).
# Cuenta en qué perfiles del catálogo valen (H1) y (H3) del lema 9.2′ para el patrón M↑.
import json, sys, os
from math import comb
from collections import Counter
from base import RAIZ
P = json.load(open(os.path.join(RAIZ, "avances-2026-11-28", "dprima-grueso", "perfiles_9.json")))
tau = lambda w: (w//2)*(w//2 - 1) if w % 2 == 0 else (w//2)**2

def datos_v(n, K, sec, f):
    H = n - K
    g = (H - f)//2
    p = [w//2 for w in sec if w >= 4]
    Kf = K//2
    Jf = max([m - 2 for m in p], default=0)
    bv = Kf*g + comb(g, 2) - sum(comb(m, 2) - 1 for m in p)
    AT = sum(n - f - 2*j for j in range(1, g + 1))
    Bfino = sum(tau(w) for w in sec) - AT
    return dict(g=g, Kf=Kf, Jf=Jf, bv=bv, Bfino=Bfino)

def criterio(n, K, sec, f):
    d = datos_v(n, K, sec, f)
    g, Kf, Jf, bv = d["g"], d["Kf"], d["Jf"], d["bv"]
    if d["Bfino"] < 0:
        return "presupuesto negativo"
    if Jf == 0:
        return "ok (sin ladrillos)" if bv >= 0 else "sin area"
    if not (Jf < g and Kf >= Jf + 2):
        return "H1"
    if bv < g//2 + comb(Jf, 2) + Jf - 1:
        return "H3"
    return "ok"

if __name__ == "__main__":
    C = Counter(); Cneg = Counter()
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]
        H = n - K
        res = None
        for f in range(H % 2, min(H, 6) + 1, 2):
            r = criterio(n, K, sec, f)
            if r.startswith("ok"):
                res = "ok con f=%d" % f; break
            res = res or r
        k = H; J = max([w - 2 for w in sec], default=0)
        fino = (J < k and K >= J + 2 and o["bp"] >= k//2 + comb(J, 2) + J - 1) if J > 0 else (o["bp"] >= 0)
        clave = (("grueso " + res) if res.startswith("ok") else "grueso no", "fino ok" if fino else "fino no")
        C[clave] += 1
        if o["bp"] < 0:
            Cneg[clave] += 1
    print("perfiles:", len(P))
    for k_, v in sorted(C.items()):
        print("  ", k_, v)
    print("con b' < 0:", sum(Cneg.values()))
    for k_, v in sorted(Cneg.items()):
        print("  ", k_, v)
