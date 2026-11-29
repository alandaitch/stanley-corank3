"""Cubrimiento universal en k pasos.

Para un primer centro p: nivel = menor k tal que existen centros p_2, ..., p_(k+1) con esta propiedad:
todo orden del piso k+1 se extiende hacia abajo a ordenes anidados de los pisos k, ..., 1.
Si el nivel existe, 'p sirve de primer centro' se reduce a 'p_(k+1) sirve de primer centro de lo que queda'.
Tambien termina si el piso k+1 es el ultimo y tiene algun orden cubierto (nivel 'fin').
Uso: python3 exp_uc_k.py familia pruebas semilla [modos] [kmax]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def nivel(P, Q, p, kmax):
    """Menor k con cubrimiento universal en k pasos desde el primer centro p. None si no hay hasta kmax."""
    Qn = Q & ~(1 << p)
    dc0 = frozenset(P.cortes([P.masa(b) for b in o]) for o in P.ordenes_anidados(Q, p, None))
    frontera = [(Qn, dc0)]
    for k in range(1, kmax + 1):
        nueva = {}
        for Qc, dc in frontera:
            for q in P.puntos(Qc):
                Q2 = Qc & ~(1 << q)
                fin = P.g.collinear(Q2)
                tau = P.a[q]
                todos = set()
                cubiertos = set()
                for o2 in P.ordenes_anidados(Qc, q, None):
                    c2 = P.cortes([P.masa(b) for b in o2])
                    if c2 in todos:
                        continue
                    todos.add(c2)
                    if any(all(P.cabe(lp, ci, tau) for lp in c2) for ci in dc):
                        cubiertos.add(c2)
                if not cubiertos:
                    continue
                if fin or cubiertos == todos:
                    return k
                key = (Q2, frozenset(cubiertos))
                nueva[key] = True
        frontera = list(nueva)
        if not frontera:
            return None
    return None


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    kmax = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    hist = {}
    ejemplos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        Q = (1 << m) - 1
        for p in range(m):
            if P.g.collinear(Q & ~(1 << p)):
                continue
            k = nivel(P, Q, p, kmax)
            hist[str(k)] = hist.get(str(k), 0) + 1
            if (k is None or k >= 3) and len(ejemplos) < 8:
                ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "modo": modo, "nivel": k})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "kmax": kmax, "histograma_de_niveles": hist,
           "ejemplos": ejemplos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "uc_k_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:4]:
        print("ej", x)


if __name__ == "__main__":
    main()
