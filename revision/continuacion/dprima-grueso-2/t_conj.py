# Control propio de las Conjeturas 10.2 y 10.9 y de sus versiones falsas (sección 10.2).
# Espacio simple S' de rango tres, recta máxima L0'. D' propio (dp2.py), pisos finos propios.
# Se prueban 8 combinaciones: variante de D' (recorte, literal) x regla de orden 10.3 (no, sí)
# x unidad quitada sin perdedores (primera o última del medio).
import sys, json, random, pickle, itertools
from collections import Counter
from math import comb
from geo import pg2, restringir, espacio_azar
from dp2 import dprima, pisos_finos, chequeo_fino

COMB = [(v, o, qq) for v in ("recorte", "literal") for o in (False, True) for qq in ("primera", "ultima")]

def lineas_todas(m, bloques):
    L = [frozenset(b) for b in bloques if len(b) >= 2]; cub = set()
    for B in L:
        for a, b in itertools.combinations(sorted(B), 2):
            assert (a, b) not in cub; cub.add((a, b))
    for a, b in itertools.combinations(range(m), 2):
        if (a, b) not in cub: L.append(frozenset((a, b)))
    return L

def evaluar(m, L, L0, st, tes, etiqueta, combos=COMB):
    x = m - len(L0)
    tam = [len(y) for y in L if y != L0]
    bext = sum(1 for y in L if y != L0 and not (y & L0))
    b2ext = sum(1 for y in L if y != L0 and not (y & L0) and len(y) == 2)
    psi = comb(x, 2) - sum(comb(len(y) - 1, 2) for y in L if y != L0)
    for (var, o, qq) in combos:
        key = f"{var}/{'orden' if o else 'sin orden'}/{qq}"
        ch = dprima(m, len(L0), tam, var)
        if ch is None:
            st[key + ": D' sin cadenas"] += 1; continue
        fl = pisos_finos(m, len(L0), ch, o, qq)
        if not chequeo_fino(m, len(L0), tam, fl):
            st[key + ": pila fina MAL"] += 1; continue
        rs = [r for _, r, _, _ in fl]; Us = [U for _, _, U, _ in fl]
        v = [min(r, rp) for r, rp in zip(rs, [10 ** 9] + rs[:-1])]
        st[key + ": espacios"] += 1
        # Conjetura 10.9
        perd = sum(U - a for U, a in zip(Us, v))
        if perd > x - 1:
            st[key + ": 10.9 FALLA"] += 1
            tes.append(dict(c="10.9", key=key, et=etiqueta, m=m, L0=sorted(L0), perd=perd, x=x,
                            L=sorted(sorted(y) for y in L if len(y) >= 3)))
        # Conjetura 10.2 y versiones
        for u0 in range(1, x + 2):
            A = sum(min(a, u0) for a in v)
            B = sum(min(u0, i) for i in range(x)); C = u0 * (x // 2)
            st[key + ": 10.2 casos"] += 1
            for nom, obj in (("10.2", min(B, C, bext)), ("10.2 con b2ext", min(B, C, b2ext)), ("psi", min(B, C, psi)),
                             ("sin bext", min(B, C)), ("sin C", min(B, bext))):
                if A < obj:
                    st[key + f": {nom} FALLA"] += 1
                    if nom in ("10.2", "10.2 con b2ext") or sum(1 for t in tes if t["c"] == nom and t["key"] == key) < 1:
                        tes.append(dict(c=nom, key=key, et=etiqueta, m=m, u0=u0, A=A, obj=obj, x=x,
                                        L0=sorted(L0), L=sorted(sorted(y) for y in L if len(y) >= 3)))
        # versión por niveles
        okn = all(sum(1 for a in v if a >= t) >= min(x // 2, bext // t) for t in range(1, x + 2))
        if not okn:
            st[key + ": niveles FALLA"] += 1
            if sum(1 for t in tes if t["c"] == "niveles" and t["key"] == key) < 1:
                tes.append(dict(c="niveles", key=key, et=etiqueta, m=m, x=x, rs=rs, bext=bext,
                                L0=sorted(L0), L=sorted(sorted(y) for y in L if len(y) >= 3)))
        # pisos
        for j, r in enumerate(rs, 1):
            st[key + ": pisos"] += 1
            if r < x - j: st[key + ": r_j<x-j"] += 1
            if v[j - 1] < (x - j) // 2: st[key + ": min<(x-j)/2"] += 1

def todas_L0(m, L):
    big = max(len(y) for y in L)
    return [y for y in L if len(y) == big]

def modo_catalogo(mmax, st, tes):
    cat = pickle.load(open("../../../catalog3_10.pkl", "rb"))
    for m in range(4, mmax + 1):
        for i, trip in enumerate(cat[m]):
            L = lineas_todas(m, trip)
            if any(len(y) == m for y in L): continue
            for L0 in todas_L0(m, L):
                evaluar(m, L, L0, st, tes, f"cat{m}#{i}")

def modo_azar(seed, N, st, tes):
    rng = random.Random(seed)
    pgs = {q: pg2(q) for q in (4, 5, 7, 8, 9)}
    hechos = 0
    while hechos < N:
        m = rng.randint(11, 16)
        if rng.random() < 0.5:
            q = rng.choice(list(pgs)); F, pts, idx, lines = pgs[q]
            if len(pts) < m: continue
            sub = rng.sample(range(len(pts)), m)
            bl = restringir(sub, lines); et = f"PG{q}"
        else:
            bl = espacio_azar(m, rng, p3=rng.uniform(0.3, 0.9), p4=rng.uniform(0, 0.6)); et = "abs"
            # rectas de 5 puntos a veces
            if rng.random() < 0.3:
                S = rng.sample(range(m), 5); pa = {tuple(sorted(z)) for z in itertools.combinations(S, 2)}
                bl = [b for b in bl if not ({tuple(sorted(z)) for z in itertools.combinations(b, 2)} & pa)] + [S]
        try:
            L = lineas_todas(m, bl)
        except AssertionError:
            continue
        if any(len(y) == m for y in L): continue
        hechos += 1
        L0s = todas_L0(m, L)
        for L0 in rng.sample(L0s, min(3, len(L0s))):
            evaluar(m, L, L0, st, tes, et)

def modo_planos(st, tes):
    rng = random.Random(7)
    for q in (4, 5, 7):
        F, pts, idx, lines = pg2(q); P = len(pts)
        # plano completo (transitivo en rectas)
        L = lineas_todas(P, [sorted(y) for y in lines])
        evaluar(P, L, L[0], st, tes, f"PG({q},completo)")
        # plano afín: quitar una recta
        lin = lines[0]; sub = [p for p in range(P) if p not in lin]
        L = lineas_todas(len(sub), restringir(sub, lines))
        evaluar(len(sub), L, todas_L0(len(sub), L)[0], st, tes, f"AG({q})")
        # quitar k puntos al azar, varias veces
        for kq in range(1, 2 * q + 2):
            for rep in range(12):
                sub = sorted(rng.sample(range(P), P - kq))
                L = lineas_todas(len(sub), restringir(sub, lines))
                if any(len(y) == len(sub) for y in L): continue
                L0s = todas_L0(len(sub), L)
                for L0 in rng.sample(L0s, min(2, len(L0s))):
                    evaluar(len(sub), L, L0, st, tes, f"PG({q})-{kq}")
        # subconjuntos de 11 a 16 puntos de estos planos
        for rep in range(400):
            m = rng.randint(11, 16)
            sub = sorted(rng.sample(range(P), m))
            L = lineas_todas(m, restringir(sub, lines))
            if any(len(y) == m for y in L): continue
            for L0 in todas_L0(m, L):
                evaluar(m, L, L0, st, tes, f"PG({q})sub{m}")
        # uniones de rectas (ladrillos grandes)
        for rep in range(150):
            S = set()
            for _ in range(rng.randint(2, 4)):
                S |= set(rng.choice(lines))
            S |= set(rng.sample(range(P), rng.randint(0, 4)))
            sub = sorted(S)
            L = lineas_todas(len(sub), restringir(sub, lines))
            if any(len(y) == len(sub) for y in L): continue
            for L0 in todas_L0(len(sub), L)[:3]:
                evaluar(len(sub), L, L0, st, tes, f"PG({q})rectas")

def modo_redes(st, tes):
    """Redes de AG(2,q): r clases paralelas como rectas, los demás pares como rectas de dos puntos.
    También grillas a x b y subconjuntos de redes. Muchas rectas iguales: etiquetas repetidas en D'."""
    rng = random.Random(11)
    for q in (3, 4, 5, 7):
        F, pts, idx, lines = pg2(q)
        inf = [i for i, p in enumerate(pts) if p[0] == 0]
        af = [i for i, p in enumerate(pts) if p[0] != 0]
        pos = {g: i for i, g in enumerate(af)}
        for r in range(1, q + 2):
            for rep in range(3 if r < q + 1 else 1):
                dirs = rng.sample(inf, r)
                bl = [sorted(pos[g] for g in L if g in pos) for L in lines if (L & set(dirs))]
                bl = [b for b in bl if len(b) >= 2]
                L = lineas_todas(len(af), bl)
                if any(len(y) == len(af) for y in L): continue
                for L0 in todas_L0(len(af), L)[:2]:
                    evaluar(len(af), L, L0, st, tes, f"red AG({q}) r={r}")
                # subconjuntos de 11 a 16 puntos de la red
                for rep2 in range(20 if q >= 4 else 0):
                    m = rng.randint(11, min(16, len(af) - 1))
                    sub = sorted(rng.sample(range(len(af)), m)); sp = {g: i for i, g in enumerate(sub)}
                    bl2 = [sorted(sp[g] for g in b if g in sp) for b in bl]
                    bl2 = [b for b in bl2 if len(b) >= 2]
                    L2 = lineas_todas(m, bl2)
                    if any(len(y) == m for y in L2): continue
                    for L0 in todas_L0(m, L2)[:2]:
                        evaluar(m, L2, L0, st, tes, f"subred AG({q}) r={r}")
    for a in range(2, 7):
        for b in range(a, 7):
            if a * b < 6: continue
            bl = [[i * b + j for j in range(b)] for i in range(a)] + [[i * b + j for i in range(a)] for j in range(b)]
            bl = [x for x in bl if len(x) >= 2]
            L = lineas_todas(a * b, bl)
            for L0 in todas_L0(a * b, L)[:1]:
                evaluar(a * b, L, L0, st, tes, f"grilla {a}x{b}")

if __name__ == "__main__":
    st = Counter(); tes = []
    if sys.argv[1] == "catalogo": modo_catalogo(int(sys.argv[2]), st, tes)
    elif sys.argv[1] == "planos": modo_planos(st, tes)
    elif sys.argv[1] == "redes": modo_redes(st, tes)
    else: modo_azar(int(sys.argv[2]), int(sys.argv[3]), st, tes)
    print(json.dumps(dict(sorted(st.items())), ensure_ascii=False, indent=0))
    vistos = Counter()
    for t in tes:
        k = (t["c"], t["key"]); vistos[k] += 1
        if vistos[k] <= 2: print(json.dumps(t))
