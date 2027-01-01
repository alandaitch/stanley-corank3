#!/usr/bin/env python3
"""Control de FILAS_SUELTAS.md. Solo usa la biblioteca estandar.

Construye las pilas de los Teoremas 1 a 4 como las describe la prueba.
Comprueba cada ventana por la definicion.
Compara la serie de la pila con T(1,y) de la expansion, calculada por rectas.
En casos chicos arma el conjunto de monomios y revisa cierre, pureza y grados.
Es un control finito de las construcciones. No reemplaza las pruebas.
"""
import itertools, random
from collections import Counter, defaultdict

# ---------- polinomios: listas de coeficientes ----------
def suma(p, q, s=1):
    r = [0] * max(len(p), len(q))
    for i, c in enumerate(p): r[i] += c
    for i, c in enumerate(q): r[i] += s * c
    return r

def recorta(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p

def pot(n):                                  # y^n - 1
    r = [0] * (n + 1); r[n] += 1; r[0] -= 1
    return r

def divide(p):                               # division exacta por y - 1
    p = recorta(p)
    if not p: return []
    q = [0] * (len(p) - 1); acc = 0
    for i in range(len(p) - 1, 0, -1):
        acc += p[i]; q[i - 1] = acc
    assert acc + p[0] == 0, "division no exacta"
    return q

def por_corchete(w, p):                      # (1 + y + ... + y^(w-1)) p
    r = [0] * (len(p) + w - 1 if p else 0); acc = 0
    for i in range(len(r)):
        if i < len(p): acc += p[i]
        if i - w >= 0 and i - w < len(p): acc -= p[i - w]
        r[i] = acc
    return r

def serie_matroide(pesos, rectas):
    """T(1,y) de la expansion. rectas: las de tres o mas puntos."""
    r = pot(sum(pesos.values()))
    for p in pesos: r = suma(r, pot(pesos[p]), -1)
    pares = set(); todas = [tuple(l) for l in rectas]
    for l in todas:
        for e in itertools.combinations(sorted(l, key=str), 2):
            assert e not in pares, "par repetido"
            pares.add(e)
    for e in itertools.combinations(sorted(pesos, key=str), 2):
        if e not in pares: todas.append(e)
    for l in todas:
        t = pot(sum(pesos[p] for p in l))
        for p in l: t = suma(t, pot(pesos[p]), -1)
        r = suma(r, t, -1)
    return recorta(divide(divide(divide(r))))

def serie_pila(filas):
    """filas: (peso del centro, palabra). La palabra es una lista de bloques de pesos."""
    r = []
    for w, pal in filas:
        if len(pal) < 2: continue
        t = pot(sum(map(sum, pal)))
        for b in pal: t = suma(t, pot(sum(b)), -1)
        r = suma(r, por_corchete(w, divide(divide(t))))
    return recorta(r)

def cortes(pal):
    c = [0]
    for b in pal: c.append(c[-1] + sum(b))
    return c

def ventanas(filas):
    total = 0
    for k in range(1, len(filas)):
        w, P = filas[k - 1]; V = filas[k][1]
        assert Counter(x for b in P for x in b) + Counter([w]) == Counter(x for b in V for x in b), "letras"
        cv = set(cortes(V))
        for c in cortes(P):
            assert any(d in cv for d in range(c, c + w + 1)), ("ventana", k, w, P, V)
            total += 1
    return total

def vector_h(filas):
    """Arma el ideal. Revisa cierre y pureza. Devuelve la cuenta por grados."""
    n = sum(w for w, _ in filas); S = set(); z0 = 0
    for w, pal in reversed(filas):           # el ultimo centro ocupa z = 0, ..., w-1
        T = sum(map(sum, pal))
        for c in cortes(pal)[1:-1]:
            S.update(itertools.product(range(c), range(T - c), range(z0, z0 + w)))
        z0 += w
    g = [0] * (n - 2)
    for m in S:
        g[sum(m)] += 1; sube = False
        for i in range(3):
            d = list(m); d[i] -= 1
            assert d[i] < 0 or tuple(d) in S, "no es ideal de orden"
            d[i] += 2; sube = sube or tuple(d) in S
        assert sube or sum(m) == n - 3, "maximo de grado bajo"
    return g, len(S)

def revisa(pesos, rectas, filas, reg, nombre, tope=45):
    assert len(filas) == len(pesos)
    assert Counter(w for w, _ in filas) == Counter(pesos.values())
    reg[nombre, "cortes"] += ventanas(filas)
    T = serie_matroide(pesos, rectas)
    assert serie_pila(filas) == T, "serie"
    n = sum(pesos.values())
    if n <= tope:
        g, c = vector_h(filas)
        assert g == [T[n - 3 - i] if n - 3 - i < len(T) else 0 for i in range(n - 2)], "vector h"
        reg[nombre, "ideales"] += 1; reg[nombre, "monomios"] += c
    reg[nombre, "casos"] += 1

# ---------- geometrias ----------
def sts(v, rng):
    """Sistema de Steiner de ternas por ascenso aleatorio."""
    par = {}; viv = {x: set(range(v)) - {x} for x in range(v)}; n = 0
    while n < v * (v - 1) // 6:
        x = rng.choice([x for x in range(v) if viv[x]]); y, z = rng.sample(sorted(viv[x]), 2)
        k = frozenset((y, z))
        if k in par:
            w = par[k]
            for a, b in ((y, w), (z, w), (y, z)):
                viv[a].add(b); viv[b].add(a); del par[frozenset((a, b))]
            n -= 1
        for a, b, c in ((x, y, z), (x, z, y), (y, z, x)):
            par[frozenset((a, b))] = c; viv[a].discard(b); viv[b].discard(a)
        n += 1
    return sorted({tuple(sorted((*k, c))) for k, c in par.items()})

def parcial(v, rng, frac=1.0, usados=()):
    ts = list(itertools.combinations(range(v), 3)); rng.shuffle(ts)
    us = set(usados); r = []
    for t in ts[:int(len(ts) * frac)]:
        e = set(itertools.combinations(t, 2))
        if not e & us: us |= e; r.append(t)
    return r

# ---------- Lema 3: dos emparejamientos ----------
def dos_palabras(peso, letras, M, M2, g=None):
    """M en las letras, M2 en las letras y quiza g. Devuelve P (bloques M) y V (bloques M2).
    La componente de g va al final y termina en g."""
    v1 = {}; v2 = {}
    for x, y in M: v1[x] = y; v1[y] = x
    for x, y in M2: v2[x] = y; v2[y] = x
    todas = list(letras) + ([g] if g is not None else []); visto = set(); P = []; V = []
    def camino(x):
        r = [x]; visto.add(x); prox = v1 if x in v1 else v2
        while r[-1] in prox and prox[r[-1]] not in visto:
            r.append(prox[r[-1]]); visto.add(r[-1]); prox = v2 if prox is v1 else v1
        return r
    def corta(r, v):
        s = []; i = 0
        while i < len(r):
            k = 2 if i + 1 < len(r) and v.get(r[i]) == r[i + 1] else 1
            s.append(r[i:i + k]); i += k
        return s
    fin = None
    if g is not None: fin = camino(g)[::-1]
    for x in todas:
        if x not in visto and (x in v1) + (x in v2) < 2:
            r = camino(x); P += corta(r, v1); V += corta(r, v2)
    for x in todas:
        if x in visto: continue
        r = camino(x)                        # ciclo: empieza con una arista de M
        i = min(range(len(r)), key=lambda j: peso[r[j]]); r = r[i:] + r[:i]
        if v1[r[0]] != r[1]: r = [r[0]] + r[:0:-1]
        P += [[r[j], r[j + 1]] for j in range(0, len(r), 2)]
        V += [[r[j], r[j + 1]] for j in range(1, len(r) - 1, 2)] + [[r[-1], r[0]]]
    if fin: P += corta([x for x in fin if x != g], v1); V += corta(fin, v2)
    return P, V

# ---------- Teorema 1 ----------
def pila_dominante(pesos, rectas, b, A):
    """Devuelve la pila, o None si dos pesados seguidos son terminales de ternas altas."""
    esA = set(A); a = len(A)
    X = sorted((p for p in pesos if p not in esA), key=lambda p: pesos[p])
    E = [p for p in X if pesos[p] <= b]; H = X[len(E):]; s, u, S = len(E), len(H), len(X)
    pos = {p: i for i, p in enumerate(X)}; W = {p: pesos[p] for p in X}
    F = 0; dos = Counter(); cierra = set()
    for l in rectas:
        k = sum(p in esA for p in l)
        if k == 3: F += 1
        if k == 2: dos[next(p for p in l if p not in esA)] += 1
        if k >= 2: assert len(l) == 3
        elif sum(sorted(pesos[p] for p in l)[:-2]) > b:
            assert len(l) == 3 and k == 0; cierra.add(max(l, key=lambda p: pos[p]))
    if any(H[j] in cierra and H[j + 1] in cierra for j in range(u - 1)): return None
    filas = []; letras = []; na = 0
    def pon(c, pal): filas.append((b if c is None else W[c], [[W[x] for x in B] for B in pal]))
    def entra_a():
        nonlocal na
        x = ("a", na); na += 1; W[x] = b; letras.append(x); return x
    def bloques(q):
        r = []; usada = 0
        for l in rectas:
            if q not in l: continue
            k = sum(p in esA for p in l)
            if k >= 2: continue
            B = [p for p in l if p not in esA and pos[p] < pos[q]]
            if B and k: B.append(("a", usada)); usada += 1
            if len(B) >= 2: r.append(B)
        assert usada <= na
        return r
    def completa(bl):
        us = {x for B in bl for x in B}; return bl + [[x] for x in letras if x not in us]
    def abierta(pal): return [[x] for B in pal for x in B]
    def prepara(pal, nueva):
        """Orden de la fila anterior: sin la letra nueva y con las parejas abiertas."""
        r = []; antes = True
        for B in pal:
            if nueva in B: r += [[x] for x in B if x != nueva]; antes = False
            else: r += [[x] for x in sorted(B, key=lambda x: -W[x] if antes else W[x])]
        return r
    def marca(q):
        """Fila de A preparada y fila de q, con la A nueva al final."""
        bl = [sorted(B, key=lambda x: -W[x]) for B in bloques(q)]; antes = completa(bl)
        pon(None, abierta(antes)); x = entra_a(); fila = antes + [[x]]; pon(q, fila); letras.append(q)
        return abierta(fila) + [[q]]
    ult = []
    for q in E:
        pon(None, ult); entra_a(); ult = marca(q)
    pon(None, ult); entra_a(); j = 0
    while j < u:
        q = H[j]
        if j + 1 < u and H[j + 1] in cierra:
            x = entra_a(); y = entra_a(); q2 = H[j + 1]
            M = bloques(q); M2 = bloques(q2)
            assert all(len(B) == 2 for B in M + M2)
            P, V = dos_palabras(W, letras, M, M2, q); antes = prepara(P, y)
            pon(None, [B for B in antes if B != [x]]); pon(None, antes)
            pon(q, P); pon(q2, V); letras += [q, q2]; j += 2
        else: marca(q); j += 1
    def maestra(act, parejas):
        ls = [("a", i) for i in range(na)]; pal = []
        for i, x in enumerate(X): pal += [[x, ls[i]]] if x in act else [[x], [ls[i]]]
        lib = ls[S:]
        return pal + [lib[2 * i:2 * i + 2] for i in range(parejas)] + [[x] for x in lib[2 * parejas:]]
    pon(None, maestra((), 0)); entra_a()
    assert na == 2 * s + u + 2
    while na < a:
        act = {x for x in X if dos[x] > 0}
        for x in act: dos[x] -= 1
        k = min(F, (na - S) // 2); F -= k
        pon(None, maestra(act, k)); entra_a()
    assert F == 0 and not any(dos.values()), "capacidad"
    return filas

# ---------- Teorema 4 ----------
def pila_cimas(pesos, ternas, orden):
    """Pila real en el orden dado, no decreciente. None si falla la regla."""
    m = len(orden); pos = {p: i for i, p in enumerate(orden)}; par = [[] for _ in range(m)]
    for t in ternas:
        x, y, z = sorted(t, key=lambda p: pos[p]); par[pos[z]].append((x, y))
    tipo = []
    for k in range(m):
        t = 0
        for x, y in par[k]:
            if pesos[x] + pesos[y] > pesos[orden[k - 1]] + 1: t = max(t, 1 if y == orden[k - 1] else 2)
        tipo.append(t)                       # 0 liviana, 1 simple, 2 pesada
    for k in range(m):
        if tipo[k] == 2 and tipo[k - 1] != 0 and par[k - 2]: return None
    pal = [None] * m; k = m - 1
    while k >= 0:
        if tipo[k] == 2:
            j = k - 1 if tipo[k - 1] != 0 else k
            pal[k - 1], pal[k] = dos_palabras(pesos, orden[:k - 1], par[k - 1], par[k], orden[k - 1])
            if j < k: pal[k - 2] = [[x] for B in pal[k - 1] for x in B if x != orden[k - 2]]
            k = j - 2
        else:
            us = {x for e in par[k] for x in e}
            bl = [list(e) for e in par[k]] + [[x] for x in orden[:k] if x not in us]
            pal[k] = sorted(bl, key=lambda B: orden[k - 1] in B) if k else []
            k -= 1
    return [(pesos[orden[k]], [[pesos[x] for x in B] for B in pal[k]]) for k in range(m)]

# ---------- Teorema 2, parte general ----------
def pila_libre(pesos, rectas, c):
    """Dos puntos libres de peso c antes de cada punto que agrupa."""
    X = sorted(pesos, key=lambda p: pesos[p]); pos = {p: i for i, p in enumerate(X)}
    W = dict(pesos); filas = []; letras = []; ult = []; nl = 0
    def pon(q, pal): filas.append((W[q], [[W[x] for x in B] for B in pal]))
    for q in X:
        bl = [[p for p in l if pos[p] < pos[q]] for l in rectas if q in l]
        bl = [sorted(B, key=lambda x: -W[x]) for B in bl if len(B) >= 2]
        if not bl: pon(q, ult); ult = ult + [[q]]; letras.append(q); continue
        f1, f2 = ("f", nl), ("f", nl + 1); nl += 2; W[f1] = W[f2] = c
        pon(f1, ult); letras.append(f1); us = {x for B in bl for x in B}
        fila = bl + [[x] for x in letras if x not in us]
        pon(f2, [[x] for B in fila for x in B]); letras.append(f2); fila = fila + [[f2]]
        pon(q, fila); ult = [[x] for B in fila for x in B] + [[q]]; letras.append(q)
    return filas, W

# ---------- Teorema 3 ----------
def colorea(aristas, K, rng):
    """Coloreo propio por cadenas de Kempe. Despues iguala las colgantes."""
    while True:
        en = defaultdict(dict); col = {}; lista = list(aristas); rng.shuffle(lista); bien = True
        def cambia(es, a, b):
            for e in es:
                for x in e[:2]: en[x].pop(col[e], None)
            for e in es:
                col[e] = a + b - col[e]
                for x in e[:2]: en[x][col[e]] = e
        for e in lista:
            u, v = e[:2]; fu = [c for c in range(K) if c not in en[u]]; fv = [c for c in range(K) if c not in en[v]]
            com = [c for c in fu if c in fv]; c = rng.choice(com) if com else None
            if c is None:
                for a, b in itertools.product(fu, fv):
                    x, t, cad = v, a, []
                    while t in en[x]: cad.append(en[x][t]); x = cad[-1][0] if cad[-1][1] == x else cad[-1][1]; t = a + b - t
                    if x != u: cambia(cad, a, b); c = a; break
            if c is None: bien = False; break
            col[e] = c; en[u][c] = e; en[v][c] = e
        if not bien: continue
        cg = [e for e in aristas if e[2]]
        while cg:
            n = Counter({c: 0 for c in range(K)}); n.update(col[e] for e in cg)
            s = max(n, key=n.get); t = min(n, key=n.get)
            if n[s] - n[t] <= 2: break
            for e in cg:
                if col[e] != s: continue
                comp = {e}; pila = [e]
                while pila:
                    for x in pila.pop()[:2]:
                        for c in (s, t):
                            f = en[x].get(c)
                            if f is not None and f not in comp: comp.add(f); pila.append(f)
                if sum((col[f] == s) - (col[f] == t) for f in comp if f[2]) > 0: cambia(comp, s, t); break
            else: raise AssertionError("no hay componente")
        return col

def pila_margen(clases, ternas, rng):
    pesos = {p: w for w, ps in clases for p in ps}; cl = {p: i for i, (_, ps) in enumerate(clases) for p in ps}
    filas = []; L = []
    for i, (g, ps) in enumerate(clases):
        m = len(ps); F = 0; ar = []; np = 0
        for t in ternas:
            if max(cl[p] for p in t) != i: continue
            baj = [(p,) for p in sorted(t) if cl[p] < i]
            if not baj: F += 1
            elif len(baj) == 2: ar.append((baj[0], baj[1], False))
            else: ar.append((baj[0], ("c", np), True)); np += 1
        bajas = [(p,) for p in L]; T0 = (m + 1) // 2; h = m - T0; R = [("r", j) for j in range(T0)]
        W = {x: pesos[x[0]] for x in bajas}; W.update({x: g for x in R})
        for t in range(T0):
            k = min(F, t // 2); F -= k
            filas.append((g, [[W[x]] for x in bajas] + [[g, g]] * k + [[g]] * (t - 2 * k)))
        assert F == 0
        ocup = [s for s in range(h) if s % 3]; K = len(ocup); M = {s: [] for s in range(-1, h + 2)}
        if ar:
            col = colorea(ar, K, rng); usada = Counter()
            for e, c in col.items():
                y = e[1]
                if e[2]: y = R[usada[c]]; usada[c] += 1
                M[ocup[c]].append((e[0], y))
        base = bajas + R; pal = {}
        for s in range(1, h, 3):
            pal[s], pal[s + 1] = dos_palabras(W, base, M[s], M[s + 1]); pal[s - 1] = [[x] for B in pal[s] for x in B]
        for s in range(h):
            p = pal.get(s, [[x] for x in base])
            filas.append((g, [[W[x] for x in B] for B in p] + [[g]] * s))
        L += ps
    return filas, pesos

# ---------- muestras ----------
def peso_al_azar(rng, b): return rng.choice((rng.randint(1, b), rng.randint(1, 3 * b), rng.randint(1, 400), max(1, b - 1), b + 1))

def main():
    rng = random.Random(20261219); reg = Counter()
    for v in (4, 11, 12, 13, 14, 18, 19, 20, 21, 25, 26, 27, 32, 33):
        for rep in range(80):                # Teorema 1 con ternas, incluido el umbral exacto
            ts = sts(v, rng) if v % 6 in (1, 3) else parcial(v, rng)
            S = (v - 4) // 7 if rep % 2 else rng.randint(0, (v - 4) // 7); a = v - S; assert a >= 6 * S + 4
            b = rng.choice((1, 2, 3, 7, 50)); X = rng.sample(range(v), S)
            if rep % 4 == 3:                 # excepciones pesadas con ternas entre ellas
                X = list(dict.fromkeys(x for t in rng.sample(ts, min(len(ts), 2)) for x in t))[:S]
                X += rng.sample([x for x in range(v) if x not in X], S - len(X))
            pesos = {p: b for p in range(v)}; pesos.update({x: peso_al_azar(rng, b) for x in X})
            if rep % 4 == 3: pesos.update({x: b + rng.randint(1, 5 * b) for x in X})
            f = pila_dominante(pesos, ts, b, [p for p in range(v) if p not in X])
            reg["T1 ternas", "pesados"] += sum(pesos[x] > b for x in X)
            if f is None: reg["T1 ternas", "fuera de la hipotesis"] += 1; continue
            reg["T1 ternas", "ternas altas"] += sum(min(pesos[p] for p in t) > b for t in ts)
            revisa(pesos, ts, f, reg, "T1 ternas")
    for rep in range(500):                   # Teorema 1 con rectas largas fuera de la clase dominante
        S = rng.randint(3, 8); v = 7 * S + 4 + rng.randint(0, 3); b = rng.randint(1, 40); us = set(); rs = []
        pesos = {p: b for p in range(v)}; pesos.update({x: peso_al_azar(rng, b) for x in range(S)})
        for _ in range(rng.randint(1, 6)):
            l = rng.sample(range(S), rng.randint(3, S)) + ([rng.randrange(S, v)] if rng.random() < .6 else [])
            e = set(itertools.combinations(sorted(l), 2))
            if e & us or sum(sorted(pesos[p] for p in l)[:-2]) > b: continue
            us |= e; rs.append(tuple(sorted(l)))
        rs += [t for t in parcial(v, rng, .5, us) if min(pesos[p] for p in t) <= b]
        revisa(pesos, rs, pila_dominante(pesos, rs, b, range(S, v)), reg, "T1 rectas largas")
    for rep in range(4000):                  # Teoremas 4 y 2 con ternas
        m = rng.randint(3, 14); esc = rng.choice((2, 5, 20, 300)); r = rng.choice((1.2, 1.45, 1.7))
        ws = sorted(rng.choice((rng.randint(1, esc), int(r ** rng.randint(0, 14)) + 1)) for _ in range(m))
        pesos = dict(enumerate(ws)); ts = parcial(m, rng, rng.choice((1, 1, .4, .15, .05)))
        f = pila_cimas(pesos, ts, list(range(m)))
        if f is None: reg["T4", "fuera de la hipotesis"] += 1
        else: revisa(pesos, ts, f, reg, "T4", 34)
        orden = []
        for k in range(m):
            if k >= 5 and k % 2 == 1:        # antes de p_6, p_8, ...
                x = ("f", k); pesos[x] = rng.randint(ws[k - 1], ws[k]); orden.append(x)
            orden.append(k)
        assert len(orden) - m == max(0, (m - 4) // 2)
        f = pila_cimas(pesos, ts, orden); assert f is not None
        revisa(pesos, ts, f, reg, "T2 ternas", 34)
    for rep in range(1500):                  # Teorema 2 con rectas cualesquiera
        m = rng.randint(4, 10); pesos = {p: rng.randint(1, rng.choice((2, 6, 60))) for p in range(m)}; us = set(); rs = []
        for _ in range(rng.randint(1, 12)):
            l = sorted(rng.sample(range(m), rng.randint(3, max(3, m - 1)))); e = set(itertools.combinations(l, 2))
            if not e & us: us |= e; rs.append(tuple(l))
        pos = sorted(pesos, key=lambda p: pesos[p]); c = pesos[pos[-1]]
        for l in rs: c = max(c, sum(sorted(pesos[p] for p in l)[:-2]))
        f, W = pila_libre(pesos, rs, c + rng.randint(0, 3)); assert len(f) <= m + 2 * (m - 3)
        revisa(W, rs, f, reg, "T2 rectas", 34)
    for rep in range(220):                   # Teorema 3
        clases = []; p0 = 0; w = 0
        for _ in range(rng.randint(1, 5)):
            w += rng.randint(0, 9) if w else rng.randint(1, 9); k = rng.choice((rng.randint(1, 9), rng.randint(10, 28)))
            clases.append((w, list(range(p0, p0 + k)))); p0 += k
        cl = {p: i for i, (_, ps) in enumerate(clases) for p in ps}; d = Counter(); ts = []
        for t in parcial(p0, rng, rng.choice((1, .6, .3))):
            i = max(cl[p] for p in t); inc = {x: sum(y != x and cl[y] == i for y in t) for x in t}
            if any(3 * (d[x, i] + inc[x]) > len(clases[i][1]) - 7 for x in t if inc[x]): continue
            for x in t: d[x, i] += inc[x]
            ts.append(t)
        f, pesos = pila_margen(clases, ts, rng); reg["T3", "ternas"] += len(ts)
        revisa(pesos, ts, f, reg, "T3")
    for k in sorted(reg): print(*k, reg[k])
    print("Sin fallas.")

if __name__ == "__main__": main()
