"""Item 6 dirigido: marco = (ultimo punto borrado de la pila, dos puntos de la recta final).
Compara in_lex(K) (6 permutaciones) con el ideal de la pila de Buscador(rf='linea'), modulo permutar variables.
Uso: PYTHONPATH=../../avances-2026-11-28/estrategia python3 pila_marco.py archivos.jsonl"""
import itertools, json, sys
from grob import Campo, Geo, Monos, gens_K, bases_por_grado, estandar, es_puro, transformar, det3
from pilas import Buscador, ideal_de_pila
tot = con_pila = puro_marco = igual = 0
for fn in sys.argv[1:]:
    for l in open(fn):
        r = json.loads(l)
        if r["tipo"] != "K" or r["n"] > 13:
            continue
        tot += 1
        F = Campo(r["q"]); vecs = [tuple(v) for v in r["vecs"]]
        g = Geo(r["m"], [tuple(L) for L in r["big"]], r["a"]); d = g.n - 3; MN = Monos(d + 1)
        pila = Buscador(g, rf="linea").resolver()
        if not pila:
            continue
        con_pila += 1
        G = ideal_de_pila(g, pila)
        Gs = [set(tuple(e[p[i]] for i in range(3)) for e in G) for p in itertools.permutations(range(3))]
        borrados = [j for j, _ in pila]
        L = [i for i in range(g.m) if i not in borrados]
        jk = borrados[-1]
        hp = hi = False
        for a, b in itertools.combinations(L, 2):
            B = [vecs[jk], vecs[a], vecs[b]]
            if det3(F, *B) == 0:
                continue
            w = transformar(F, vecs, B)
            BB = bases_por_grado(F, MN, gens_K(F, MN, g, w), d + 1)
            for p in itertools.permutations(range(3)):
                S = estandar(F, MN, BB, "lex", p, d)
                if es_puro(S, d):
                    hp = True
                if S in Gs:
                    hi = True
        puro_marco += hp; igual += hi
print({"N": tot, "con_pila_rf_linea": con_pila, "marco_pila_da_puro": puro_marco, "in_lex_igual_a_la_pila": igual})
