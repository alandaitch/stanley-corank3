"""verificador_indep_9p_v3: enumeración propia, filtro y prueba de escapes.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_9p_v3.py [N_MATROIDES] [SEMILLA]
(1) Enumera todas las configuraciones (T, {m_u}) con L sin orden.
(2) Aplica el filtro de invariante máximo (lexicográfico) y lo compara con
    los archivos. Prueba también lecturas alternativas del filtro.
(3) Genera matroides al azar de 9 puntos con recta máxima 3. Para cada
    terna de invariante máximo y pesos al azar, reetiqueta R por peso,
    busca la corrida y evalúa las regiones en ese vector de pesos.
"""
import gzip
import json
import os
import random
import sys
from collections import Counter
from itertools import combinations

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import verificador_indep_geo as G  # noqa: E402
import verificador_indep_9p as V  # noqa: E402

PARES = list(combinations(range(6), 2))
TERNAS = list(combinations(range(6), 3))


def todas_T():
    out = []

    def rec(i, act):
        if i == len(TERNAS):
            out.append(tuple(act))
            return
        rec(i + 1, act)
        t = set(TERNAS[i])
        if all(len(t & set(s)) <= 1 for s in act):
            rec(i + 1, act + [TERNAS[i]])
    rec(0, [])
    return out


def emparejamientos(perm):
    """Todos los conjuntos de pares disjuntos de la lista perm (con vacío)."""
    out = []

    def rec(i, act, usados):
        if i == len(perm):
            out.append(tuple(act))
            return
        rec(i + 1, act, usados)
        a, b = perm[i]
        if a not in usados and b not in usados:
            rec(i + 1, act + [perm[i]], usados | {a, b})
    rec(0, [], frozenset())
    return out


def clave(T, ms):
    return (tuple(sorted(tuple(sorted(t)) for t in T)),
            tuple(sorted(tuple(sorted(tuple(sorted(p)) for p in m))
                         for m in ms)))


def invariantes(T, ms):
    """Invariante de L y lista de invariantes de todas las ternas."""
    degR = Counter()
    for t in T:
        for x in t:
            degR[x] += 1
    for m in ms:
        for p in m:
            for x in p:
                degR[x] += 1
    degU = [1 + len(m) for m in ms]
    invL = tuple(sorted(degU, reverse=True))
    otras = [tuple(sorted((degR[x] for x in t), reverse=True)) for t in T]
    for du, m in zip(degU, ms):
        for x, y in m:
            otras.append(tuple(sorted((du, degR[x], degR[y]), reverse=True)))
    return invL, otras


def filtros(T, ms):
    invL, otras = invariantes(T, ms)
    lex = all(invL >= o for o in otras)
    suma = all(sum(invL) >= sum(o) for o in otras)
    comp = not any(o != invL and all(a >= b for a, b in zip(o, invL))
                   for o in otras)  # L no dominado coordenada a coordenada
    return lex, suma, comp


def enumerar():
    confs = {}
    for T in todas_T():
        perm = [p for p in PARES if not any(set(p) <= set(t) for t in T)]
        M = emparejamientos(perm)
        Ms = [frozenset(m) for m in M]
        n = len(M)
        for i in range(n):
            for j in range(i, n):
                if Ms[i] & Ms[j]:
                    continue
                for k in range(j, n):
                    if Ms[k] & (Ms[i] | Ms[j]):
                        continue
                    ms = (M[i], M[j], M[k])
                    confs[clave(T, ms)] = (T, ms)
    return confs


def clave_archivo(r):
    ms = [tuple(tuple(p) for p in g) for g in r["pos"]] + [()] * r["nfree"]
    return clave([tuple(t) for t in r["largas"]], ms)


def matroide_al_azar(rng):
    """Espacio lineal al azar en 9 puntos: ternas con a lo sumo 1 común."""
    ternas = list(combinations(range(9), 3))
    rng.shuffle(ternas)
    meta = rng.randint(1, 12)
    act = []
    for t in ternas:
        if len(act) >= meta:
            break
        if all(len(set(t) & set(s)) <= 1 for s in act):
            act.append(t)
    return act


def main():
    nmat = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
    confs = enumerar()
    cnt = Counter()
    filt = {"lex": set(), "suma": set(), "comp": set()}
    for k, (T, ms) in confs.items():
        lx, su, co = filtros(T, ms)
        if lx:
            filt["lex"].add(k)
        if su:
            filt["suma"].add(k)
        if co:
            filt["comp"].add(k)
    print("configuraciones=%d filtradas_lex=%d filtradas_suma=%d "
          "filtradas_no_dominado=%d" % (len(confs), len(filt["lex"]),
                                         len(filt["suma"]), len(filt["comp"])))
    arch = {}
    rep = 0
    malos = 0
    for g, r in V.leer():
        try:
            k = clave_archivo(r)
        except Exception:
            malos += 1
            continue
        if k in arch:
            rep += 1
        arch[k] = g
    A = set(arch)
    for nom, S in filt.items():
        print("filtro %s: en_archivos_y_filtro=%d solo_filtro=%d solo_archivos=%d"
              % (nom, len(A & S), len(S - A), len(A - S)))
    print("archivos: lineas_distintas=%d repetidas=%d ilegibles=%d fuera_de_enum=%d"
          % (len(A), rep, malos, len(A - set(confs))))
    # (3) escapes
    pedidos = {}
    casos = []
    for n in range(nmat):
        tern = matroide_al_azar(rng)
        lines = [set(t) for t in tern]
        deg = Counter(x for t in tern for x in t)
        inv = {t: tuple(sorted((deg[x] for x in t), reverse=True)) for t in tern}
        mx = max(inv.values())
        top = rng.choice([3, 5, 10, 40])
        w = {x: rng.randint(1, top) for x in range(9)}
        for L in [t for t in tern if inv[t] == mx]:
            Rp = [x for x in range(9) if x not in L]
            rng.shuffle(Rp)
            Rp.sort(key=lambda x: -w[x])  # empates en orden al azar
            lab = {x: i for i, x in enumerate(Rp)}
            T = [tuple(sorted(lab[x] for x in t)) for t in tern
                 if not set(t) & set(L)]
            ms = []
            for u in L:
                ms.append(tuple(tuple(sorted(lab[x] for x in t if x != u))
                                for t in tern if u in t and set(t) != set(L)))
            k = clave(T, ms)
            cnt["pares_probados"] += 1
            if k not in arch:
                cnt["ESCAPE_sin_corrida"] += 1
                print("ESCAPE", tern, L)
                continue
            g = arch[k]
            pedidos.setdefault(g, []).append(len(casos))
            casos.append((L, ms, lab, w))
    # evaluar regiones en el vector de pesos real
    for g, r in V.leer():
        if g not in pedidos:
            continue
        geo = V.geo_9p(r["largas"], r["pos"], r["nfree"])
        regs = [G.construir(geo, c)[0] for c in r["construcciones"]]
        for ci in pedidos[g]:
            L, ms, lab, w = casos[ci]
            a = {}
            for x, i in lab.items():
                a[G.rn(i)] = w[x]
            hosts = [frozenset(frozenset(p) for p in grp) for grp in r["pos"]]
            libres = []
            for u, m in zip(L, ms):
                fm = frozenset(frozenset(p) for p in m)
                if m and fm in hosts:
                    a["u%d" % hosts.index(fm)] = w[u]
                else:
                    libres.append(u)
            for j, u in enumerate(libres):
                a["f%d" % j] = w[u]
            assert set(a) == set(geo.points)
            if any(G.eval_f(f, a) for f in regs):
                cnt["cubiertos_por_region"] += 1
            else:
                cnt["NO_CUBIERTO"] += 1
                print("NO_CUBIERTO", g, a)
    print("RESUMEN_9P_V3 configuraciones=%d filtradas=%d archivos=%d "
          "coinciden=%s escapes: %s" % (
              len(confs), len(filt["lex"]), len(A), A == filt["lex"],
              dict(cnt)))


if __name__ == "__main__":
    main()
