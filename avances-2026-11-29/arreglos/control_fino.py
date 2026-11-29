"""Control directo de los Lemas 2 y 3 (graduacion fina), sin posicion general.

Lema 2: la etiqueta de cada celda acotada es el mcm de las etiquetas de sus vertices.
        Los vertices de sigma son las 0-celdas w con T_p(w) que contiene a T_p(sigma) para todo p.
Lema 3 (consecuencia): para todo b, la caracteristica de Euler de X_{<=b} es 1 si X_{<=b} no es vacio.
        Ademas se controla que X_{<=b} es conexo (grafo de vertices y aristas).
Uso: python3 control_fino.py semilla repeticiones modo
"""
import itertools
import random
import sys
from arreglo import celdas, estricto
from verificar import azar


def contiene(tw, ts):
    return all((a & b) == b for a, b in zip(tw, ts))


def conexo(verts, aristas):
    if not verts:
        return True
    padre = {v: v for v in verts}

    def raiz(v):
        while padre[v] != v:
            padre[v] = padre[padre[v]]
            v = padre[v]
        return v
    for u, v in aristas:
        padre[raiz(u)] = raiz(v)
    return len(set(raiz(v) for v in verts)) == 1


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]))
    reps = int(sys.argv[2])
    modo = sys.argv[3]
    cuenta = {"arreglos": 0, "celdas": 0, "mcm_mal": 0, "b_probados": 0, "euler_mal": 0, "inconexo": 0}
    for _ in range(reps):
        m = rng.randint(3, 6)
        ap = azar(m, rng.randint(m, m + 3), rng, modo)
        a = [rng.randint(1, 2) for _ in range(m)]
        n = sum(a)
        cel = celdas(ap)
        cuenta["arreglos"] += 1
        vs = [t for d, t in cel if d == 0]
        lab = {t: estricto(t, a) for d, t in cel}
        ext = {}
        for d, t in cel:
            cuenta["celdas"] += 1
            ws = [w for w in vs if contiene(w, t)]
            ext[t] = ws
            mcm = tuple(max(lab[w][i] for w in ws) for i in range(3)) if ws else None
            if mcm != lab[t]:
                cuenta["mcm_mal"] += 1
                print("MCM MAL", ap, a, t, lab[t], mcm, flush=True)
        for b in itertools.product(range(n + 1), repeat=3):
            sub = [(d, t) for d, t in cel if all(lab[t][i] <= b[i] for i in range(3))]
            if not sub:
                continue
            cuenta["b_probados"] += 1
            chi = sum((-1) ** d for d, t in sub)
            if chi != 1:
                cuenta["euler_mal"] += 1
                print("EULER MAL", ap, a, b, chi, flush=True)
            verts = [t for d, t in sub if d == 0]
            ar = [tuple(ext[t]) for d, t in sub if d == 1]
            if any(len(e) != 2 for e in ar) or not conexo(verts, ar):
                cuenta["inconexo"] += 1
                print("INCONEXO", ap, a, b, flush=True)
    print(modo, cuenta, flush=True)
