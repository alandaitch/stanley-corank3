"""Busca contraejemplos chicos en las paredes genericas registradas (archivos .jsonl).

Para cada pared generica (una sola relacion c0.A = 0 con c0 en {-1,0,1}^m) de cierto tipo:
  ninguno : ningun giro simple sirve.
  callejon: la componente del tipo (giros gruesos, tipos validos en A) no toca V+.
  cola    : falla el lema de cola (no hay tipo en V+ que conserve las etapas previas al par roto).
achica A sin cambiar el signo de ninguna forma c.A con c en {-1,0,1}^m.
Con el mismo patron de signos, cada tipo vale en A, A+ y A- igual que antes.
Uso: python3 busca_contraejemplos.py giros_fano_salidas_103.jsonl.gz giros_fano_lejos_101.jsonl.gz giros_fano_azar_102.jsonl.gz > busca_contraejemplos_fano.log
"""
import itertools
import gzip
import json
import math
import sys

import numpy as np

from pilas import relaciones


def formas(m):
    C = [c for c in itertools.product((-1, 0, 1), repeat=m) if any(c)]
    C = [c for c in C if next(x for x in c if x) == 1]
    return np.array(C, dtype=np.int64)


def patron(C, A):
    return tuple(np.sign(C @ np.array(A, dtype=np.int64)).tolist())


def relacion_unica(C, A):
    s = C @ np.array(A, dtype=np.int64)
    idx = np.nonzero(s == 0)[0]
    assert len(idx) == 1
    return C[idx[0]].tolist()


def achicar(A, C):
    """Vector entero mas chico con el mismo patron de signos (busqueda voraz)."""
    g = math.gcd(*A)
    A = [x // g for x in A]
    P = patron(C, A)
    c0 = relacion_unica(C, A)
    m = len(A)

    def arreglar(B):
        # fuerza c0.B = 0 moviendo una coordenada del soporte
        d = sum(x * y for x, y in zip(c0, B))
        out = []
        for p in range(m):
            if c0[p] == 0:
                continue
            B2 = list(B)
            B2[p] -= c0[p] * d
            if B2[p] >= 1:
                out.append(B2)
        return out

    mejor = A
    for den in range(2, 41):
        for num in range(1, den):
            B = [max(1, round(x * num / den)) for x in A]
            for B2 in arreglar(B):
                if sum(B2) < sum(mejor) and patron(C, B2) == P:
                    mejor = B2
    cambio = True
    while cambio:
        cambio = False
        for paso in [8 ** i for i in range(15, -1, -1)]:
            for p in range(m):
                for q in range(m):
                    B = list(mejor)
                    B[p] -= paso
                    if c0[p] != 0:
                        # bajar p cambia c0.B en -paso*c0[p]; se compensa con q de signo opuesto
                        if c0[q] != -c0[p]:
                            continue
                        B[q] -= paso
                    elif q != p:
                        continue
                    if min(B) < 1:
                        continue
                    if patron(C, B) == P:
                        mejor = B
                        cambio = True
    assert patron(C, mejor) == P and relaciones(mejor) == 1
    return mejor


def main():
    porclase = {}
    for f in sys.argv[1:]:
        for l in gzip.open(f, "rt"):
            e = json.loads(l)
            if e["relaciones"] != 1 or max(e["A"]) > 2 ** 55:
                continue
            tipos = []
            if not any(e["sirven"].values()):
                tipos.append("ninguno")
            if e["dist"] == "callejon":
                tipos.append("callejon")
            if e["ventana"] == e["k"]:
                tipos.append("total")
            if not e["cola_en_falla"] and min(e["fallas"]) >= 1:
                tipos.append("cola")
            g = math.gcd(*e["A"])
            for t in tipos:
                porclase.setdefault(t, []).append((sum(x // g for x in e["A"]), f, e))
    m = None
    for t in sorted(porclase):
        L = sorted(porclase[t], key=lambda x: x[0])[:25]
        if m is None:
            m = len(L[0][2]["A"])
            C = formas(m)
        mejor = None
        for _, f, e in L:
            B = achicar(e["A"], C)
            c0 = relacion_unica(C, B)
            s0 = int(np.sign(np.array(c0, dtype=np.int64) @ np.array(e["v"], dtype=np.int64)))
            v = [s0 * x for x in c0]
            clave = (sum(B), max(B))
            if mejor is None or clave < mejor[0]:
                mejor = (clave, B, v, e, f)
        clave, B, v, e, f = mejor
        print(t, "candidatos", len(porclase[t]), "| A =", B, "v =", v, "T =", e["T"], "fallas", e["fallas"],
              "dist", e["dist"], "componente", e.get("componente"), "ventana", e["ventana"], "origen", f, flush=True)


if __name__ == "__main__":
    main()
