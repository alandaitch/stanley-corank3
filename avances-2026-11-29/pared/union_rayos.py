"""Union de criterios: los de esta carpeta y los de la carpeta `rayos`.

Uso: python3 union_rayos.py familia G S C1 C2 [SEGUNDOS]
     python3 union_rayos.py abierto
Modo familia: arma el espacio TD(S, G) con dos exteriores aisladas de `rayos` y evalua los criterios de las dos carpetas.
Modo abierto: evalua los criterios de `rayos` en el perfil de 41 puntos sin cubrir de esta carpeta.
Los criterios de `rayos` corren en un proceso aparte. Hay modulos con el mismo nombre.
"""
import json
import os
import subprocess
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog

import base as B
import colgantes as H
import exp_mixto_general as MG
import mixto as M
import triangulo as T
sys.path.insert(0, B.UPP2)
import cobertura as COB  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
RAYOS = os.path.normpath(os.path.join(AQUI, "..", "rayos"))


def construir(g, s, c1, c2):
    """Copia de `construir` de rayos/hueco_td.py. El punto p es 0."""
    assert s <= g - 1 and c1 + c2 <= g - s
    lams = [x for x in range(g) if all((x + j) % g != 0 for j in range(s))]
    L1, L2 = lams[:c1], lams[c1:c1 + c2]

    def pt(j, x):
        return 1 + j * g + (x % g)
    xs = [s * g + 1 + i for i in range(c1)]
    ys = [s * g + 1 + c1 + i for i in range(c2)]
    m = s * g + c1 + c2 + 1
    a0, b0 = 1, 0
    rectas = [tuple([0] + [pt(j, x) for x in range(g)]) for j in range(s)]
    rectas += [(0, x) for x in xs + ys]
    for a in range(g):
        for b in range(g):
            Bq = [pt(j, a * j + b) for j in range(s)]
            for i, lam in enumerate(L1):
                if b == (lam * a) % g:
                    Bq.append(xs[i])
            for i, lam in enumerate(L2):
                if b == (lam * (a - a0) + b0) % g:
                    Bq.append(ys[i])
            rectas.append(tuple(sorted(Bq)))
    return m, rectas


def criterios_rayos(rayos, exts, limite=300):
    """Criterios probados de `rayos` que valen para el perfil. Devuelve (lista, termina T) o None."""
    guion = (
        "import json, sys\n"
        "import hueco_td as HT\n"
        "import rayos as R\n"
        "d = json.loads(sys.argv[1])\n"
        "r, e = tuple(d['r']), tuple(d['e'])\n"
        "print('RESULTADO ' + json.dumps([HT.criterios(r, e), R.tablero_rayos(r[0], r[1:], e) is not None]))\n"
    )
    dato = json.dumps({"r": sorted(rayos, reverse=True), "e": sorted(exts, reverse=True)})
    try:
        res = subprocess.run([sys.executable, "-c", guion, dato], cwd=RAYOS, capture_output=True, text=True, timeout=limite)
    except subprocess.TimeoutExpired:
        return None
    for linea in res.stdout.splitlines():
        if linea.startswith("RESULTADO "):
            return json.loads(linea[len("RESULTADO "):])
    return None


def ht_relajado(orden, S):
    """Relajacion lineal del criterio HT. Devuelve True si es factible."""
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    m = max(S)
    var = {}
    for j in range(1, t):
        for w in range(2, min(m, orden[j]) + 1):
            var[(w, j)] = len(var)
    if any(S[w] > 0 for w in range(2, m + 1) if not any(ww >= w for (ww, j) in var)):
        return False
    N = len(var)
    A, bb = [], []
    for j in range(1, t):
        r = np.zeros(N)
        for (w, jj), i in var.items():
            if jj == j:
                r[i] = w
        A.append(r)
        bb.append(orden[j])
    for w in range(2, m + 1):
        r = np.zeros(N)
        for (ww, j), i in var.items():
            if ww >= w:
                r[i] = -h[j]
        A.append(r)
        bb.append(-S[w])
    res = linprog(np.zeros(N), A_ub=np.array(A), b_ub=np.array(bb), bounds=(0, None), method="highs")
    return res.status == 0


def criterios_pared(m, R, p, segundos=60):
    """Criterios de esta carpeta, uno por uno. Devuelve dict nombre -> texto."""
    rayos, ext = B.perfil_completo(m, R, p)
    orden = tuple(sorted(rayos))
    ext3 = tuple(l for l in ext if l >= 3)
    out = {}
    out["T3"] = ext[0] <= 3
    cota, bajo = H.cota_rayos_largos(rayos, ext)
    out["L"] = "%s (cota %.1f, rayos por debajo %d)" % (bajo <= 1, cota, bajo)
    for var in (1, 2):
        d = T.datos(orden, list(ext), var)
        out["D%d" % var] = bool(d is not None and T.hipotesis(d[0], d[1], d[2]))
    out["10.1'"] = bool(COB.cond_101p_general(tuple(sorted(rayos, reverse=True)), ext3))
    # teorema M: cortes en los cambios de tamano de rayo, y el corte vacio
    rr = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    t = len(rr)
    cortes = [0] + [s for s in range(1, t) if len(rr[s]) != len(rr[s - 1])]
    notas = []
    for s in cortes:
        A, Bs = rr[:s], rr[s:]
        ptsA = set(x for L in A for x in L if x != p)
        lam = [len(ptsA.intersection(L)) for L in exts]
        ca = "vacio" if s == 0 else MG.condicion_a([len(L) - 1 for L in A], [la for la in lam if la >= 2])
        if ca is None:
            notas.append("s=%d: A sin teorema" % s)
            continue
        b2 = {}
        for L, la in zip(exts, lam):
            for w in range(max(la, 1), len(L)):
                b2[w] = b2.get(w, 0) + 1
        ordenB = tuple(([len(ptsA)] if s else []) + [len(L) - 1 for L in Bs])
        S = M.S_de_b(b2)
        t0 = time.time()
        lp = ht_relajado(ordenB, S)
        if not lp:
            notas.append("s=%d (A %s): HT infactible aun relajado" % (s, ca))
            continue
        bases = M.ht_bases(ordenB, S, tiempo=segundos)
        seg = time.time() - t0
        if bases is None:
            notas.append("s=%d (A %s): HT relajado factible, entero sin solucion en %.0f s" % (s, ca, seg))
            continue
        torres = M.ht_etiquetas(ordenB, bases, S)
        if torres is None:
            notas.append("s=%d (A %s): bases halladas pero el reparto falla" % (s, ca))
            continue
        filas = H.construir(ordenB, torres)
        ok = B.filas_ok(ordenB, filas, b2) if hasattr(B, "filas_ok") else None
        notas.append("s=%d (A %s): HT entero con solucion en %.0f s, filas correctas: %s" % (s, ca, seg, ok))
        out["M"] = True
        break
    out.setdefault("M", False)
    out["M notas"] = notas
    return rayos, ext, out


def resumen(c):
    from collections import Counter
    return dict(sorted(Counter(c).items(), reverse=True))


def main():
    modo = sys.argv[1]
    if modo == "abierto":
        rayos = (7, 7, 7, 5, 3, 3, 2, 2, 2, 2)
        exts = tuple([9] + [8] + [7] * 2 + [6] * 9 + [5] * 30 + [4] * 19 + [3] * 12 + [2] * 6)
        print("perfil abierto de pared: rayos", resumen(rayos), "exteriores", resumen(exts))
        print("  criterios de rayos (lista, termina T):", criterios_rayos(rayos, exts))
        return
    g, s, c1, c2 = (int(x) for x in sys.argv[2:6])
    segundos = int(sys.argv[6]) if len(sys.argv) > 6 else 60
    m, R = construir(g, s, c1, c2)
    t0 = time.time()
    rayos, ext, out = criterios_pared(m, R, 0, segundos)
    print("familia g=%d s=%d c1=%d c2=%d | %d puntos | rayos %s | exteriores %s" % (g, s, c1, c2, m, resumen(rayos), resumen(ext)))
    for k, v in out.items():
        if k != "M notas":
            print("  pared %-6s %s" % (k, v))
    for n in out["M notas"]:
        print("     M:", n)
    print("  criterios de rayos (lista, termina T):", criterios_rayos(rayos, ext), "| seg", round(time.time() - t0, 1), flush=True)


if __name__ == "__main__":
    main()
