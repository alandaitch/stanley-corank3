"""Reconstruye marcas tras extender una transversal sin modificar otras incidencias."""
from itertools import combinations
from random import Random
from collections import Counter
from cinco_espacios import espacio, contar
from verifica_prefijo_cinco import palabras


def main():
    rng = Random(745308)
    resumen = Counter()
    for q in (5, 7, 11, 13, 17):
        for restriccion in (0, 1, 2):
            for extra in (1, 3, 7):
                grupos, lineas = espacio(q, restriccion, rng)
                L = max(lineas, key=len)
                assert len(L) == 5
                puntos = set.union(*grupos)
                secundarios = [l for l in lineas if l != L]
                nuevos = {(5, i) for i in range(extra)}
                grupos.extend([{v} for v in sorted(nuevos)])
                secundarios.extend(frozenset((x,y)) for x in nuevos for y in puntos-L)
                lineas = secundarios + [L|nuevos]
                k = len(puntos)-len(L)
                assert all(sum({u,v} <= l for l in [*grupos,*lineas]) == 1
                           for u,v in combinations(puntos|nuevos,2))
                tam = [len(g) for g in grupos]
                rng.shuffle(tam)
                sufijo = tuple(range(len(L)+extra-1))
                fases = [tuple(map(int,w))+sufijo for w in palabras(k)]
                _, volumen = contar(tam, lineas, fases)
                resumen["espacios"] += 1
                resumen["quintuples secundarias"] += sum(len(l) == 5 for l in secundarios)
                resumen["monomios"] += volumen
    print(dict(resumen))


if __name__ == "__main__":
    main()
