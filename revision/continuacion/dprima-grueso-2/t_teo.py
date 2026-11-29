# Control propio de la Proposición 10.1, el Lema 10.4, los Teoremas 10.5, 10.7 y 10.8 y la Conjetura 10.9 sobre S°.
# Hipótesis, E, S', S°, D', pisos finos, reparto c_j, pisos gruesos e ideal: todo propio.
# Verificación: cierre, pureza y función de Hilbert contra h de N* calculado desde la geometría.
import sys, json, random, pickle, itertools
from collections import Counter
from geo import Esp, pg2, restringir, espacio_azar, h_dual
from pve import ideal, verificar
from dp2 import dprima, pisos_finos, chequeo_fino

def lineas_cat(m, trip):
    L = [frozenset(x) for x in trip]; cub = set()
    for x in L:
        for a, b in itertools.combinations(sorted(x), 2): cub.add((a, b))
    for a, b in itertools.combinations(range(m), 2):
        if (a, b) not in cub: L.append(frozenset((a, b)))
    return L

def datos(E, L0):
    U = {p for p in L0 if E.w[p] == 1}
    if not U or any(E.w[p] == 1 for p in range(E.m) if p not in L0):
        return None
    if any(E.wl(L) > 5 for L in E.lines if L != L0 and L & U):
        return None
    X = [p for p in range(E.m) if p not in L0]
    if any(E.w[p] != 2 for p in X):
        return None
    u0 = len(U); a0 = len(L0) - u0; x = len(X)
    traz = [L - U for L in E.lines if L != L0 and len(L - U) >= 2]
    E5 = sum(1 for L in E.lines if L != L0 and E.wl(L) == 5)
    pares = sum(1 for L in E.lines if L != L0 and not (L & U) and len(L) >= 2)
    L0p = L0 - U
    bext = sum(1 for T in traz if not (T & L0p))
    b2ext = sum(1 for T in traz if not (T & L0p) and len(T) == 2)
    return dict(U=U, u0=u0, a0=a0, x=x, traz=traz, E=E5, pares=pares, bext=bext, b2ext=b2ext)

def colas(fl):
    rs = [r for _, r, _, _ in fl]
    return [min(r, rp) for r, rp in zip(rs, [10 ** 9] + rs[:-1])]

def reparto_dp(v, Z, E, eps):
    """c_j <= v_j con suma Z que maximiza sum floor((2c_j+eps)/3); después s_j voraz."""
    NEG = -1
    best = [0] + [NEG] * Z; elec = []
    for vj in v:
        nb = [NEG] * (Z + 1); ch = [0] * (Z + 1)
        for z in range(Z + 1):
            if best[z] == NEG: continue
            for c in range(min(vj, Z - z) + 1):
                val = best[z] + (2 * c + eps) // 3
                if val > nb[z + c]: nb[z + c] = val; ch[z + c] = c
        best = nb; elec.append(ch)
    if best[Z] < E:
        return None
    c = []; z = Z
    for ch in reversed(elec):
        c.append(ch[z]); z -= ch[z]
    c.reverse()
    return c

def pila_107(fl, c, E, eps):
    s = []; r = E
    for cj in c:
        sj = min((2 * cj + eps) // 3, r); s.append(sj); r -= sj
    if r: return None
    pis = []
    for (comp, rr, _, _), cj, sj in zip(fl, c, s):
        assert cj <= rr
        base = [2 * y for y in comp]; base = base[:len(base) - cj]
        pis.append((2, base + [3] * sj + [1] * (2 * cj + eps - 3 * sj)))
    return pis

def instancia(E, L0, st, testigos, var="recorte"):
    d = datos(E, L0)
    if d is None or d["x"] < 2: return
    u0, a0, x, Ecnt = d["u0"], d["a0"], d["x"], d["E"]
    t = u0 // 2; eps = u0 - 2 * t
    st["N con unidades en L0 y rectas de unidad <= 5"] += 1
    # Proposición 10.1
    B = sum(min(u0, i) for i in range(x)); C = u0 * (x // 2)
    st["10.1 ok" if Ecnt <= min(B, C, d["b2ext"]) else "10.1 FALLA"] += 1
    h = None
    maxtr = max((len(T) for T in d["traz"]), default=0)
    # ---------- Teorema 9.1 y 10.5 ----------
    if a0 >= 2 and maxtr <= a0:
        st["hip 9.1"] += 1
        n1, K1 = x + a0, a0
        tam = [len(T) for T in d["traz"]]
        ch = dprima(n1, K1, tam, var)
        fl = pisos_finos(n1, K1, ch, orden10=True) if ch is not None else None
        if not chequeo_fino(n1, K1, tam, fl):
            st["9.1: pila fina MAL"] += 1
        else:
            v = colas(fl)
            lab = [l for c in ch for l in c if l < x]
            dist = len(lab) == len(set(lab))
            # Lema 10.4 (1) y (4)
            nn = Counter()
            for c in ch:
                for i, l in enumerate(c): nn[l] += 2 if i == 0 else 1
            Uf = [K1 + x - j - sum(nn[i] for i in nn if i >= j) for j in range(1, x + 1)]
            st["10.4(1) ok" if Uf == [U for _, _, U, _ in fl] else "10.4(1) FALLA"] += 1
            if dist:
                rs = [r for _, r, _, _ in fl]; Us = [U for _, _, U, _ in fl]
                ok4 = rs == Us and all(b - a in (-1, 0, 1) for a, b in zip(rs, rs[1:]))
                st["10.4(4) ok" if ok4 else "10.4(4) FALLA"] += 1
            if dist and u0 >= max(v):
                st["hip 10.5"] += 1
                A = sum(min(a, u0) for a in v)
                st["10.5 A>=b_ext+1" if A >= d["bext"] + 1 else "10.5 A<b_ext+1 FALLA"] += 1
                if A >= Ecnt:
                    sres = Ecnt; pis = []
                    for (comp, r, _, _), vj in zip(fl, v):
                        sj = min(vj, u0, sres); sres -= sj
                        cc = [2 * y for y in comp]
                        for i in range(sj): assert cc[-1 - i] == 2; cc[-1 - i] = 3
                        pis.append((2, cc + [1] * (u0 - sj)))
                    h = h or h_dual(E)
                    okk = verificar(ideal(E.n, pis), h)[1]
                    st["10.5 ideal " + okk] += 1
                else:
                    st["10.5 criterio FALLA"] += 1
    # ---------- Teorema 10.7 ----------
    if maxtr <= a0 + t and a0 + t >= 2:
        st["hip 10.7"] += 1
        n2, K2 = x + a0 + t, a0 + t
        tam2 = [len(T) for T in d["traz"]] + [2] * (t * x)
        ch = dprima(n2, K2, tam2, var)
        fl = pisos_finos(n2, K2, ch, orden10=True) if ch is not None else None
        if not chequeo_fino(n2, K2, tam2, fl):
            st["10.7: pila fina MAL"] += 1; return
        v = colas(fl); Z = Ecnt + t * x
        Us = [U for _, _, U, _ in fl]
        perd = sum(U - a for U, a in zip(Us, v))
        st["10.9 en S° ok" if perd <= x - 1 else "10.9 en S° FALLA"] += 1
        if perd > x - 1 and len(testigos) < 5:
            testigos.append(dict(tipo="10.9 S°", n=E.n, x=x, perd=perd, ch=ch))
        lab = [l for c in ch for l in c if l < x]
        dist = len(lab) == len(set(lab))
        c = reparto_dp(v, Z, Ecnt, eps) if sum(v) >= Z else None
        if c is None:
            st["10.7 criterio no se cumple"] += 1
            if len(testigos) < 5:
                testigos.append(dict(tipo="10.7 sin c_j", n=E.n, u0=u0, a0=a0, x=x, E=Ecnt, v=v, Z=Z))
        else:
            pis = pila_107(fl, c, Ecnt, eps)
            h = h or h_dual(E)
            okk = verificar(ideal(E.n, pis), h)[1]
            st["10.7 ideal " + okk] += 1
            if not (a0 >= 2 and maxtr <= a0): st["10.7 ok fuera de 9.1"] += 1
            if okk != "ok" and len(testigos) < 5:
                testigos.append(dict(tipo="10.7 MAL", n=E.n, pis=pis))
        # ---------- Teorema 10.8 ----------
        if u0 >= 6 and d["pares"] >= x - 1 and dist:
            st["hip 10.8"] += 1
            if sum(v) < Z:
                st["10.8 colas FALLA"] += 1; return
            cg = []; r = Z
            for a in v: cj = min(a, r); cg.append(cj); r -= cj
            pis = pila_107(fl, cg, Ecnt, eps)
            if pis is None:
                st["10.8 treses FALLA"] += 1; return
            h = h or h_dual(E)
            okk = verificar(ideal(E.n, pis), h)[1]
            st["10.8 ideal " + okk] += 1
            if not (a0 >= 2 and maxtr <= a0): st["10.8 ok fuera de 9.1"] += 1

def pesos_para(E0lines, m, L0, U):
    return [1 if p in U else 2 for p in range(m)]

def elegibles(lines, L0, m):
    X = set(range(m)) - L0
    return [p for p in L0 if all(len(L & X) <= 2 for L in lines if p in L and L != L0)]

def modo_catalogo(mmax, st, tes, tope=64):
    cat = pickle.load(open("../../../catalog3_10.pkl", "rb"))
    for m in range(5, mmax + 1):
        for trip in cat[m]:
            L = lineas_cat(m, trip)
            if any(len(y) == m for y in L): continue
            for L0 in L:
                el = elegibles(L, L0, m)
                subs = [S for r in range(1, len(el) + 1) for S in itertools.combinations(el, r)][:tope]
                for S in subs:
                    E = Esp(m, [y for y in L if len(y) >= 3], [1 if p in S else 2 for p in range(m)])
                    L0e = next(y for y in E.lines if y == L0)
                    instancia(E, L0e, st, tes)

def modo_azar(seed, N, st, tes, qs=(4, 5, 7, 8, 9, 11), nmax=60, u6=False):
    rng = random.Random(seed)
    pgs = {q: pg2(q) for q in qs}
    hechos = 0
    while hechos < N:
        q = rng.choice(qs); F, pts, idx, lines = pgs[q]
        L0g = rng.choice(lines)
        fuera = [p for p in range(len(pts)) if p not in L0g]
        tipo = rng.random()
        if tipo < 0.4:
            # arco más ruido: rectas de unidad con <= 2 puntos de X, u0 grande
            X = set()
            orden = fuera[:]; rng.shuffle(orden)
            for p in orden:
                if all(len((L & X)) < 2 for L in lines if p in L and L != L0g): X.add(p)
            X = list(X)
            X += rng.sample([p for p in fuera if p not in X], rng.randint(0, 4))
        else:
            X = rng.sample(fuera, rng.randint(3, min(len(fuera), 14)))
        D = rng.sample(sorted(L0g), rng.randint(2, len(L0g))) if not u6 else rng.sample(sorted(L0g), len(L0g) - rng.randint(0, 2))
        Xs = set(X)
        el = [p for p in D if all(len(L & Xs) <= 2 for L in lines if p in L and L != L0g)]
        if not el: continue
        if u6 and len(el) < 6: continue
        U = set(rng.sample(el, rng.randint(1, len(el)) if not u6 else rng.randint(6, len(el))))
        sub = X + D
        try:
            E = Esp(len(sub), restringir(sub, lines), [1 if g in U else 2 for g in sub])
        except AssertionError:
            continue
        if E.n > nmax: continue
        pos = {g: i for i, g in enumerate(sub)}
        L0 = frozenset(pos[g] for g in D)
        L0e = next((y for y in E.lines if y == L0), None)
        if L0e is None: continue
        antes = st["N con unidades en L0 y rectas de unidad <= 5"]
        instancia(E, L0e, st, tes)
        if st["N con unidades en L0 y rectas de unidad <= 5"] > antes: hechos += 1

if __name__ == "__main__":
    st = Counter(); tes = []
    if sys.argv[1] == "catalogo":
        modo_catalogo(int(sys.argv[2]), st, tes)
    elif sys.argv[1] == "u6":
        modo_azar(int(sys.argv[2]), int(sys.argv[3]), st, tes, qs=(7, 8, 9, 11), nmax=80, u6=True)
    else:
        modo_azar(int(sys.argv[2]), int(sys.argv[3]), st, tes)
    print(json.dumps(dict(sorted(st.items())), ensure_ascii=False, indent=0))
    for t in tes: print(json.dumps(t, default=str))
