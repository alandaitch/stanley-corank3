"""Callejones en AG(2,3) y en PG(2,3) sin el triangulo {0,4,7} (diez puntos).

Toma las paredes genericas registradas con distancia 'callejon', achica A sin cambiar el
patron de signos y verifica sin tope:
- T vale en A y en A - eps v, y no vale en A + eps v;
- ningun giro simple (seis clases) vale en A + eps v;
- la componente de T (giros gruesos G1x, G2x, G3, tipos validos en A) es cerrada y no toca V+.
No hace falta enumerar V_A: la busqueda en anchura recorre la componente entera.
Uso: python3 callejones_grandes.py > callejones_grandes.log
"""
import gzip
import json
from collections import deque

from busca_contraejemplos import achicar, formas, relacion_unica
from experimento import geometria, mostrar
from pilas import GIROS, anidada, pares_fallidos, peso_lex, relaciones, tabla, vecinos, ventana_minima

GRUESOS = ["G1x", "G2x", "G3"]
CLASES = ["G1t", "G1e", "G1x", "G2", "G2x", "G3"]


def leer_g(s):
    T = []
    for parte in s.split("|"):
        j, cl = parte.strip().split(":")
        clases = []
        for c in cl.split(","):
            # los puntos 10.. no aparecen: m <= 10 y se escriben con un digito (0..9)
            clases.append(sum(1 << int(ch) for ch in c))
        T.append((int(j), tuple(clases)))
    return tuple(T)


def verificar(G, A, v, T):
    wmas, wmen = peso_lex(A, v), peso_lex(A, [-x for x in v])
    WA, Wm, Wn = tabla(A), tabla(wmas), tabla(wmen)
    assert relaciones(A) == 1
    assert anidada(T, A, WA) and anidada(T, wmen, Wn) and not anidada(T, wmas, Wm)
    for c in CLASES:
        assert not any(anidada(U, wmas, Wm) for _, U in GIROS[c](G, T) if U != T)
    vistos = {T}
    cola = deque([T])
    while cola:
        U = cola.popleft()
        assert not anidada(U, wmas, Wm)
        for _, U2 in vecinos(G, U, GRUESOS):
            if U2 not in vistos and anidada(U2, A, WA):
                vistos.add(U2)
                cola.append(U2)
    r, s, X = ventana_minima(G, T, wmas)
    return len(vistos), r, pares_fallidos(T, wmas)


def main():
    for geom, archivos in (("ag23", ["giros_ag23_salidas_203.jsonl.gz", "giros_ag23_lejos_201.jsonl.gz",
                                     "giros_ag23_azar_202.jsonl.gz"]),
                           ("pg10", ["giros_pg10_salidas_303.jsonl.gz", "giros_pg10_lejos_301.jsonl.gz",
                                     "giros_pg10_azar_302.jsonl.gz"])):
        G = geometria(geom)
        C = formas(G.m)
        cands = []
        for f in archivos:
            for l in gzip.open(f, "rt"):
                e = json.loads(l)
                if e["relaciones"] == 1 and e["dist"] == "callejon" and max(e["A"]) < 2 ** 50:
                    cands.append(e)
        cands.sort(key=lambda e: sum(e["A"]))
        print(G.nombre, "paredes genericas con callejon registradas:", len(cands))
        hechos = 0
        for e in cands[:8]:
            B = achicar(e["A"], C)
            c0 = relacion_unica(C, B)
            s0 = sum(x * y for x, y in zip(c0, e["v"]))
            v = [x if s0 > 0 else -x for x in c0]
            T = leer_g(e["T"])
            tam, r, fallas = verificar(G, B, v, T)
            print("  A =", B, "v =", v)
            print("    T =", mostrar(T))
            print("    pares rotos en A+:", fallas, "| ningun giro simple sirve | componente cerrada de", tam,
                  "tipos, ninguno en V+ | ventana minima", r)
            hechos += 1
        print()


if __name__ == "__main__":
    main()
