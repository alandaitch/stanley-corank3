# Lema 10.6 (migración de unidades): ataque.
# (a) Ejemplo abstracto de un paso fino con tres perdedores.
# (b) Búsqueda en pilas finas reales de D' (catálogo y PG(2,q)): en cada paso con perdedores,
#     corremos una unidad del medio a la derecha hasta justo antes del último perdedor
#     (o justo después) y miramos la ventana contra el piso anterior.
import sys, json, random, pickle, itertools
from collections import Counter
from dp2 import dprima
from geo import pg2, restringir
from t_conj import lineas_todas, todas_L0

def cortes(c):
    s = set(); a = 0
    for x in c[:-1]:
        a += x; s.add(a)
    return s

def ventana(prev, nuevo):
    P = cortes(prev)
    return all((l in P) or (l + 1 in P) for l in cortes(nuevo))

def ejemplo():
    prev = [3, 3, 3, 1]                 # tres ladrillos que pierden y una unidad
    nuevo = [2, 1, 2, 1, 2, 1]          # sección 4: (w-1,1), (w-1,1), w-1, unidad
    movido = [2, 2, 1, 1, 2, 1]         # la primera unidad del medio, justo antes del último perdedor
    return dict(prev=prev, nuevo=nuevo, v_nuevo=ventana(prev, nuevo), movido=movido, v_movido=ventana(prev, movido))

def pasos(n, K, cad, orden10):
    k = n - K
    tam = lambda c, s: 1 + sum(1 for l in c if l >= s)
    ids = list(range(len(cad)))
    if orden10: ids.sort(key=lambda i: -cad[i][0])
    comp = [("b", i, tam(cad[i], 1)) for i in ids if tam(cad[i], 1) >= 2]
    comp += [("u", None, 1)] * (n - 1 - sum(e[2] for e in comp))
    for s in range(1, k):
        perd = [i for i, e in enumerate(comp) if e[0] == "b" and s in cad[e[1]]]
        if not perd:
            r = 0
            for e in reversed(comp):
                if e[0] == "u": r += 1
                else: break
            medio = [i for i, e in enumerate(comp[:len(comp) - r]) if e[0] == "u"]
            j = medio[0] if medio else len(comp) - 1
            comp = comp[:j] + comp[j + 1:]; continue
        nuevo = []; pos_ult = None
        for i, e in enumerate(comp):
            if i in perd:
                t = e[2] - 1
                if i == perd[-1]: pos_ult = len(nuevo)
                nuevo.append(("u", None, 1) if t == 1 else ("b", e[1], t))
                if i != perd[-1]: nuevo.append(("u", None, 1))
            else:
                nuevo.append(e)
        yield [e[2] for e in comp], nuevo, pos_ult, len(perd)
        comp = nuevo

def buscar(fuente, st, tes):
    for (m, L, L0) in fuente:
        tam = [len(y) for y in L if y != L0]
        ch = dprima(m, len(L0), tam)
        if not ch: continue
        for o in (False, True):
            for prev, nuevo, pu, npd in pasos(m, len(L0), ch, o):
                vals = [e[2] for e in nuevo]
                for i in range(pu):
                    if nuevo[i][0] != "u": continue
                    for destino in (pu - 1, pu):   # justo antes / justo después del último perdedor
                        c = nuevo[:i] + nuevo[i + 1:]
                        c = c[:destino] + [nuevo[i]] + c[destino:]
                        ok = ventana(prev, [e[2] for e in c])
                        st[f"perdedores={min(npd,3)} destino={'antes' if destino == pu - 1 else 'despues'} {'ok' if ok else 'FALLA'}"] += 1
                        if not ok and destino == pu - 1 and len(tes) < 3:
                            tes.append(dict(m=m, L0=sorted(L0), L=sorted(sorted(y) for y in L if len(y) >= 3), cadenas=ch, orden10=o, prev=prev, nuevo=vals, movido=[e[2] for e in c]))

def fuente_cat():
    cat = pickle.load(open("../../../catalog3_10.pkl", "rb"))
    for m in range(5, 11):
        for trip in cat[m]:
            L = lineas_todas(m, trip)
            if any(len(y) == m for y in L): continue
            for L0 in todas_L0(m, L)[:2]:
                yield m, L, L0

def fuente_pg(N):
    rng = random.Random(5)
    pgs = {q: pg2(q) for q in (5, 7, 8)}
    for _ in range(N):
        q = rng.choice(list(pgs)); F, pts, idx, lines = pgs[q]
        S = set()
        for _ in range(rng.randint(2, 5)): S |= set(rng.choice(lines))
        S |= set(rng.sample(range(len(pts)), rng.randint(0, 6)))
        sub = sorted(S); L = lineas_todas(len(sub), restringir(sub, lines))
        if any(len(y) == len(sub) for y in L): continue
        yield len(sub), L, todas_L0(len(sub), L)[0]

if __name__ == "__main__":
    print(json.dumps(ejemplo()))
    st = Counter(); tes = []
    buscar(fuente_cat(), st, tes); buscar(fuente_pg(1500), st, tes)
    print(json.dumps(dict(sorted(st.items())), indent=0))
    for t in tes: print(json.dumps(t))
