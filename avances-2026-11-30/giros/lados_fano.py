"""Lados de las paredes genericas de Fano.

Para paredes genericas (una sola relacion c0.A = 0) tomadas de las mediciones:
- V+ y V-: tipos anidados en A + eps c0 y en A - eps c0 (enumeracion completa).
- Cuenta: V+ y V- con interseccion no vacia; pared de un solo lado (V+ en V- o V- en V+).
Uso: python3 lados_fano.py N > lados_fano.log
"""
import gzip
import json
import sys
from collections import Counter

from pilas import fano, peso_lex, todas


def main():
    N = int(sys.argv[1])
    G = fano()
    tot = Counter()
    vistos = set()
    ejemplos = []
    for f in ("giros_fano_salidas_103.jsonl.gz", "giros_fano_azar_102.jsonl.gz"):
        for l in gzip.open(f, "rt"):
            e = json.loads(l)
            if e["relaciones"] != 1:
                continue
            A = tuple(e["A"])
            if A in vistos:
                continue
            vistos.add(A)
            v = e["v"]
            Vmas = set(todas(G, peso_lex(list(A), v)))
            Vmen = set(todas(G, peso_lex(list(A), [-x for x in v])))
            tot["paredes"] += 1
            tot["interseccion_no_vacia"] += bool(Vmas & Vmen)
            un_lado = Vmas <= Vmen or Vmen <= Vmas
            tot["un_solo_lado"] += un_lado
            if not un_lado and len(ejemplos) < 3:
                ejemplos.append((A, v, len(Vmas - Vmen), len(Vmen - Vmas)))
            if tot["paredes"] >= N:
                break
        if tot["paredes"] >= N:
            break
    print(dict(tot))
    for A, v, a, b in ejemplos:
        print("pared de dos lados: A =", list(A), "v =", v, "|V+ - V-| =", a, "|V- - V+| =", b)


if __name__ == "__main__":
    main()
