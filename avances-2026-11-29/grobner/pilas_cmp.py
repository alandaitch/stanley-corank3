"""Item 6: los in_lex(K) puros, ¿son pilas (PVE: todas las secciones x_c = cte puras)?
Ademas compara con la pila real que da pilas.Buscador (rf='linea'), modulo permutar variables.
Uso: python3 pilas_cmp.py archivo.jsonl"""
import itertools, json, sys
from grob import Campo, Geo, Monos, gens_K, bases_por_grado, estandar, es_puro, transformar, matroide
from pilas import Buscador, ideal_de_pila

def secciones_puras(S, c):
    otros = [i for i in range(3) if i != c]
    for k in set(e[c] for e in S):
        sec = {(e[otros[0]], e[otros[1]]) for e in S if e[c] == k}
        top = max(u + v for u, v in sec)
        for u, v in sec:
            if u + v < top and (u + 1, v) not in sec and (u, v + 1) not in sec:
                return False
    return True

tot = pve = igual = 0
for l in open(sys.argv[1]):
    r = json.loads(l)
    if r["tipo"] != "K" or r["n"] > 13:
        continue
    F = Campo(r["q"]); vecs = [tuple(v) for v in r["vecs"]]
    g = Geo(r["m"], [tuple(L) for L in r["big"]], r["a"]); d = g.n - 3; MN = Monos(d + 1)
    pila = Buscador(g, rf="linea").resolver()
    Gp = ideal_de_pila(g, pila) if pila else None
    Gp_perm = [set(tuple(e[p[i]] for i in range(3)) for e in Gp) for p in itertools.permutations(range(3))] if Gp else []
    for kind, ident, puros, *rest in r["marcos"]:
        if kind != "P":
            continue
        lexp = [tuple(p) for o, p in puros if o == "lex"]
        if not lexp:
            continue
        b = [vecs[i] for i in ident]
        w = transformar(F, vecs, b)
        B = bases_por_grado(F, MN, gens_K(F, MN, g, w), d + 1)
        for p in lexp:
            S = estandar(F, MN, B, "lex", p, d)
            tot += 1
            if any(secciones_puras(S, c) for c in range(3)):
                pve += 1
            if any(S == G for G in Gp_perm):
                igual += 1
print({"archivo": sys.argv[1], "in_lex_puros": tot, "son_PVE": pve, "iguales_a_la_pila_de_Buscador": igual})
