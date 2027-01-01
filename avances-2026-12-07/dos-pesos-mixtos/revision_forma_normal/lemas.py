#!/usr/bin/env python3
"""Revision independiente de FORMA_NORMAL.md, secciones 1 a 5 y cuentas J1, J2.

Verificador escrito desde el texto de la nota. No usa programas del autor.

  python3 lemas.py autoprueba
  python3 lemas.py exhaustivo N TIPO [PARTE DE]
  python3 lemas.py azar N TIPO SEMILLA CASOS

Letras: pesos 0..N-1. Letra nueva: g = N. TIPO elige las parejas del destino
entre las cuatro especiales s0<s1<s2<s3:
  0: {s0,s1},{s2,s3} (marco de la nota)   1: {s0,s2},{s1,s3}   2: {s0,s3},{s1,s2}
Dos vistas. 'r': rangos y nueve umbrales. 'w': pesos y todos los umbrales.
"""
import sys, itertools, random, collections, time

FALLAS = collections.Counter()


def fallo(nombre, *info):
    FALLAS[nombre] += 1
    if FALLAS[nombre] <= 3:
        print('FALLA', nombre, *info, flush=True)


# ---------- definicion textual ----------
def gale(A, B):
    """A precede a B: se comparan las letras ordenadas, una a una."""
    return len(A) == len(B) and all(x <= y for x, y in zip(sorted(A), sorted(B)))


def prefijos(bloques):
    """Prefijos propios: union de los primeros bloques, ni vacia ni total."""
    out, acc = [], []
    for b in bloques[:-1]:
        acc = acc + list(b)
        out.append(acc)
    return out


def continua_literal(S, Y, g):
    """Todo prefijo propio de S tiene un prefijo propio de Y que lo sirve por (i) o (ii)."""
    PY = prefijos(Y)
    for P in prefijos(S):
        if not any((len(V) == len(P) and gale(P, V)) or
                   (len(V) == len(P) + 1 and gale(V, P + [g])) for V in PY):
            return False
    return True


# ---------- cuentas, modos, frontera ----------
def cuentas(seq, val, T):
    cur = [0] * len(T)
    out = [tuple(cur)]
    for x in seq:
        v = val[x]
        for i, t in enumerate(T):
            if v < t:
                cur[i] += 1
        out.append(tuple(cur))
    return out


def men(u, v):
    for x, y in zip(u, v):
        if x > y:
            return False
    return True


def frontera(bloques):
    s, n = {0}, 0
    for b in bloques:
        n += len(b)
        s.add(n)
    return s


def suelta_de(dY, N):
    """suelta[n], n = 1..N+1: el lugar n de Y es de una letra suelta."""
    return [False] + [(n - 1 in dY and n in dY) for n in range(1, N + 2)]


def bloques_de(seq, fr):
    out, i = [], 0
    for n in sorted(fr)[1:]:
        out.append(tuple(seq[i:n]))
        i = n
    return tuple(out)


def continua(LS, dS, LY, dY, N):
    """Continuacion por cuentas: todo m de la frontera de S, 1 <= m <= N-1, cumple (i) o (ii)."""
    for m in dS:
        if 1 <= m <= N - 1:
            if not ((m in dY and men(LY[m], LS[m])) or (m + 1 in dY and men(LS[m], LY[m + 1]))):
                return False
    return True


class Vista:
    def __init__(self, nombre, N, sig, dS, val, T, esp, g):
        self.nombre, self.N, self.sig, self.dS = nombre, N, sig, dS
        self.val, self.T, self.esp, self.g = val, T, esp, g
        self.LS = cuentas(sig, val, T)


def reordena(s2, e2, val, esp, g):
    """Y^S: cada clase en sus lugares, con las letras de S en el orden de S."""
    colas = collections.defaultdict(list)
    for x in s2:
        if x not in esp:
            colas[val[x]].append(x)
    pos = collections.Counter()
    out = []
    for y in e2:
        if y in esp or y == g:
            out.append(y)
        else:
            r = val[y]
            out.append(colas[r][pos[r]])
            pos[r] += 1
    return tuple(out)


# ---------- lemas del puente (seccion 2) ----------
def t_puentes(V, eta, dY, su, LY, cont, st, info):
    N, LS, dS, val, T, k = V.N, V.LS, V.dS, V.val, V.T, V.nombre
    for p0 in range(N):
        if men(LY[p0], LS[p0]):
            for p in range(p0 + 1, N + 1):
                if not su[p]:
                    break
                if men(LY[p], LS[p]):
                    e2 = eta[:p0] + tuple(sorted(eta[p0:p], key=lambda x: -val[x])) + eta[p:]
                    st[k + ':puenteI'] += 1
                    L2 = LY
                    if e2 != eta:
                        st[k + ':puenteI_mueve'] += 1
                        L2 = cuentas(e2, val, T)
                    if not all(men(L2[n], LS[n]) for n in range(p0, p + 1)):
                        fallo(k + ':puenteI-modos', info, eta, p0, p)
                    elif cont and not continua(LS, dS, L2, dY, N):
                        fallo(k + ':puenteI-continua', info, eta, p0, p)
        if men(LS[p0], LY[p0 + 1]):
            for p in range(p0 + 1, N + 1):
                if not su[p + 1]:
                    break
                if men(LS[p], LY[p + 1]):
                    e2 = eta[:p0 + 1] + tuple(sorted(eta[p0 + 1:p + 1], key=lambda x: val[x])) + eta[p + 1:]
                    st[k + ':puenteII'] += 1
                    L2 = LY
                    if e2 != eta:
                        st[k + ':puenteII_mueve'] += 1
                        L2 = cuentas(e2, val, T)
                    if not all(men(LS[m], L2[m + 1]) for m in range(p0, p + 1)):
                        fallo(k + ':puenteII-modos', info, eta, p0, p)
                    elif cont and not continua(LS, dS, L2, dY, N):
                        fallo(k + ':puenteII-continua', info, eta, p0, p)


# ---------- lemas de emparejar y corolarios E (seccion 4) ----------
def t_emparejar(V, eta, dY, su, LY, cont, st, info):
    N, LS, dS, val, T, sig, k = V.N, V.LS, V.dS, V.val, V.T, V.sig, V.nombre
    for n in range(1, N + 1):
        if not su[n] or not men(LY[n - 1], LS[n - 1]):
            continue
        r = val[sig[n - 1]]
        x, ys = eta[n - 1], []
        for n2 in range(n + 1, N + 2):
            if not su[n2]:
                break
            if val[eta[n2 - 1]] == r:
                e2 = eta[:n - 1] + (eta[n2 - 1],) + tuple(ys) + (x,) + eta[n2:]
                L2 = cuentas(e2, val, T)
                st[k + ':emparejarI'] += 1
                if n2 == N + 1:
                    st[k + ':emparejarI_ultimo_lugar'] += 1
                todos = True
                for v in range(n, n2):
                    if men(LY[v], LS[v]):
                        if not men(L2[v], LS[v]):
                            fallo(k + ':emparejarI', info, eta, n, n2, v)
                    else:
                        todos = False
                if todos and cont:
                    st[k + ':corolarioEI'] += 1
                    if not continua(LS, dS, L2, dY, N) or val[e2[n - 1]] != r:
                        fallo(k + ':corolarioEI', info, eta, n, n2)
                # variante: sin pedir I(n'-1)
                if cont and all(men(LY[v], LS[v]) for v in range(n, n2 - 1)):
                    st[k + ':corolarioEI_sin_I(n2-1)'] += 1
                    if not continua(LS, dS, L2, dY, N):
                        fallo(k + ':corolarioEI_sin_I(n2-1)', info, eta, n, n2)
            h = eta[n2 - 1]
            if val[h] < val[x]:
                ys.append(x)
                x = h
            else:
                ys.append(h)
    for m in range(1, N):
        if not su[m + 1] or not men(LS[m - 1], LY[m]):
            continue
        r = val[sig[m - 1]]
        X, ys = eta[m], []
        for n2 in range(m + 2, N + 2):
            if not su[n2]:
                break
            if val[eta[n2 - 1]] == r:
                e2 = eta[:m] + (eta[n2 - 1],) + tuple(ys) + (X,) + eta[n2:]
                L2 = cuentas(e2, val, T)
                st[k + ':emparejarII'] += 1
                if n2 == N + 1:
                    st[k + ':emparejarII_ultimo_lugar'] += 1
                todos = True
                for v in range(m + 1, n2):
                    if men(LS[v - 1], LY[v]):
                        if not men(LS[v - 1], L2[v]):
                            fallo(k + ':emparejarII', info, eta, m, n2, v)
                    else:
                        todos = False
                if todos and cont and men(LS[n2 - 1], LY[n2]):
                    st[k + ':corolarioEII'] += 1
                    if not continua(LS, dS, L2, dY, N) or val[e2[m]] != r:
                        fallo(k + ':corolarioEII', info, eta, m, n2)
            h = eta[n2 - 1]
            if val[h] > val[X]:
                ys.append(X)
                X = h
            else:
                ys.append(h)


# ---------- lema del lazo (seccion 5) ----------
def t_lazo(V, eta, dY, su, st, info):
    N, sig, dS, val, T, k, g = V.N, V.sig, V.dS, V.val, V.T, V.nombre, V.g
    fr = sorted(dS)
    for i, v1 in enumerate(fr):
        for v2 in fr[i + 1:]:
            if any(x in V.esp for x in sig[v1:v2]):
                break
            d = v2 - v1
            ms = sorted(val[x] for x in sig[v1:v2])
            for forma, c in (('A', v1), ('B', v1 + 1)):
                if sorted(val[x] for x in eta[c:c + d]) != ms:
                    continue
                if not all(su[n] for n in range(c + 1, c + d + 1)):
                    fallo(k + ':lazo-no-sueltas', info, eta, v1, v2, forma)
                    continue
                s2 = sig[:v1] + sig[v2:]
                e2 = eta[:c] + eta[c + d:]
                dS2 = {m for m in dS if m <= v1} | {m - d for m in dS if m >= v2}
                dY2 = {n for n in dY if n <= c} | {n - d for n in dY if n >= c + d}
                clave = k + ':lazo' + forma + ('_d1' if d == 1 else '_d2mas')
                st[clave] += 1
                if len(dS2) > len(dS) - d:
                    st[k + ':lazo_con_pareja_de_S'] += 1
                if not continua(cuentas(s2, val, T), dS2, cuentas(e2, val, T), dY2, N - d):
                    fallo(clave, info, eta, v1, v2)
                    continue
                e3 = e2 if k == 'w' else reordena(s2, e2, val, V.esp, g)
                if not continua_literal(bloques_de(s2, dS2), bloques_de(e3, dY2), g):
                    fallo(clave + '-literal', info, eta, v1, v2)


# ---------- cuentas J1 y J2 (seccion 7) ----------
def t_juntas(V, eta, LY, st, info):
    N, LS, val, T, sig = V.N, V.LS, V.val, V.T, V.sig
    I = [men(LY[m], LS[m]) for m in range(N + 1)]
    II = [men(LS[m], LY[m + 1]) for m in range(N + 1)]
    for q in range(N):
        if I[q] and II[q + 1]:
            st['r:J1'] += 1
            for i, t in enumerate(T):
                F = LS[q][i] - LY[q][i]
                cota = (val[eta[q]] < t) + (val[eta[q + 1]] < t) - (val[sig[q]] < t)
                if not 0 <= F <= cota <= 2:
                    fallo('r:J1', info, eta, q, t)
        if q >= 1 and II[q - 1] and I[q]:
            st['r:J2'] += 1
            for i, t in enumerate(T):
                F = LS[q][i] - LY[q][i]
                if not 0 <= F <= (val[sig[q - 1]] < t) <= 1:
                    fallo('r:J2', info, eta, q, t)


# ---------- Proposicion N (seccion 3) ----------
def t_propN(V, eta, dY, st, info):
    N, LS, dS, val, T, k = V.N, V.LS, V.dS, V.val, V.T, V.nombre
    h1, h2 = [n for n in range(1, N + 1) if n not in dY]
    I = lambda L, m: men(L[m], LS[m])
    II = lambda L, m: men(LS[m], L[m + 1])
    L = cuentas(eta, val, T)
    st[k + ':propN'] += 1
    if h1 == 1:
        st[k + ':propN_h1=1'] += 1
    if h2 == N:
        st[k + ':propN_h2=N'] += 1
    if not (I(L, h1 - 1) and II(L, h1) and I(L, h2 - 1) and II(L, h2)):
        fallo(k + ':propN-forzados', info, eta)
        return
    e = list(eta)
    e[0:h1 - 1] = sorted(e[0:h1 - 1], key=lambda x: -val[x])
    e[h2 + 1:N + 1] = sorted(e[h2 + 1:N + 1], key=lambda x: val[x])
    L = cuentas(e, val, T)
    p = next(m for m in range(h1 + 1, h2) if I(L, m))
    if not all(II(L, m) for m in range(h1, p)):
        fallo(k + ':propN-medio', info, eta, p)
        return
    e[h1 + 1:p] = sorted(e[h1 + 1:p], key=lambda x: val[x])
    e[p:h2 - 1] = sorted(e[p:h2 - 1], key=lambda x: -val[x])
    L = cuentas(e, val, T)
    if tuple(e) != eta:
        st[k + ':propN_mueve'] += 1
    ok = (continua(LS, dS, L, dY, N) and all(I(L, m) for m in range(0, h1))
          and all(II(L, m) for m in range(h1, p)) and all(I(L, m) for m in range(p, h2))
          and all(II(L, m) for m in range(h2, N + 1)))
    if not ok:
        fallo(k + ':propN', info, eta, tuple(e), p)


# ---------- Corolario N (seccion 3) ----------
def t_criterio(V, hay, par, st, info):
    """Busca los datos del criterio con Gale textual. Compara con la busqueda de continuaciones."""
    N, sig, dS, val, T, k, g, LS = V.N, V.sig, V.dS, V.val, V.T, V.nombre, V.g, V.LS
    U = [x for x in range(N + 1) if x not in V.esp]
    vs = [val[x] for x in sig]
    vg = [val[g]]
    datos = 0
    for P1, P2 in (par, par[::-1]):
        v1 = [val[x] for x in P1]
        v2 = [val[x] for x in P2]
        for asg in itertools.product(range(4), repeat=len(U)):
            A1 = [u for u, c in zip(U, asg) if c == 0]
            B = [u for u, c in zip(U, asg) if c == 1]
            C = [u for u, c in zip(U, asg) if c == 2]
            h1 = len(A1) + 1
            p = h1 + 1 + len(B)
            h2 = p + 1 + len(C)
            a1 = [val[x] for x in A1]
            if not gale(vs[:h1 - 1], a1):
                continue
            a2 = a1 + v1
            if not gale(a2, vs[:h1] + vg):
                continue
            a3 = a2 + [val[x] for x in B]
            if not gale(a3, vs[:p - 1] + vg) or not gale(vs[:p], a3):
                continue
            a4 = a3 + [val[x] for x in C]
            if not gale(vs[:h2 - 1], a4):
                continue
            if not gale(a4 + v2, vs[:h2] + vg):
                continue
            datos += 1
            R = [u for u, c in zip(U, asg) if c == 3]
            Y = ([(x,) for x in sorted(A1, key=lambda x: -val[x])] + [tuple(P1)]
                 + [(x,) for x in sorted(B, key=lambda x: val[x])]
                 + [(x,) for x in sorted(C, key=lambda x: -val[x])] + [tuple(P2)]
                 + [(x,) for x in sorted(R, key=lambda x: val[x])])
            eta = tuple(x for b in Y for x in b)
            dY = frontera(Y)
            L = cuentas(eta, val, T)
            ok = (continua(LS, dS, L, dY, N) and all(men(L[m], LS[m]) for m in range(0, h1))
                  and all(men(LS[m], L[m + 1]) for m in range(h1, p))
                  and all(men(L[m], LS[m]) for m in range(p, h2))
                  and all(men(LS[m], L[m + 1]) for m in range(h2, N + 1)))
            if k == 'w' and ok:
                ok = continua_literal(bloques_de(sig, dS), tuple(Y), g)
            if not ok:
                fallo(k + ':criterio-vuelta', info, eta, h1, p, h2)
    st[k + ':criterio_datos'] += datos
    st[k + (':criterio_si' if datos else ':criterio_no')] += 1
    if bool(datos) != hay:
        fallo(k + ':criterio', info, datos, hay)


# ---------- contexto: especiales, parejas y todas las Y ----------
class Ctx:
    pass


def prepara(N, esp, tipo):
    s = sorted(esp)
    par = [((s[0], s[1]), (s[2], s[3])), ((s[0], s[2]), (s[1], s[3])),
           ((s[0], s[3]), (s[1], s[2]))][tipo]
    rg = [0] * (N + 1)
    for x in range(N):
        rg[x] = 2 * s.index(x) + 1 if x in s else 2 * sum(1 for y in s if y < x)
    rg[N] = 9
    c = Ctx()
    c.N, c.g, c.esp, c.par, c.rg, c.tipo = N, N, frozenset(s), par, rg, tipo
    c.prohib = {frozenset(par[0]), frozenset(par[1])}
    c.pw = list(range(N + 1))
    c.Tw = list(range(1, N + 1))
    c.Tr = list(range(1, 10))
    bl = [par[0], par[1]] + [(x,) for x in range(N + 1) if x not in c.esp]
    c.Ys = []
    for Y in itertools.permutations(bl):
        eta = tuple(x for b in Y for x in b)
        dY = frozenset(frontera(Y))
        pl, acc = {}, []
        for b in Y[:-1]:
            acc.extend(b)
            pl[len(acc)] = tuple(sorted(acc))
        c.Ys.append((Y, eta, dY, pl, cuentas(eta, c.pw, c.Tw), cuentas(eta, rg, c.Tr),
                     suelta_de(dY, N)))
    return c


def procesa(S, c, st, rng, p_textual, p_nocont):
    N, g = c.N, c.g
    sig = tuple(x for b in S for x in b)
    dS = frontera(S)
    Vr = Vista('r', N, sig, dS, c.rg, c.Tr, c.esp, g)
    Vw = Vista('w', N, sig, dS, c.pw, c.Tw, c.esp, g)
    Sl, acc = [], []
    for b in S[:-1]:
        acc.extend(b)
        Sl.append((len(acc), tuple(sorted(acc))))
    sinpar = len(S) == N
    hl = hc = False
    info = (N, sorted(c.esp), c.tipo, S)
    st['origenes'] += 1
    st['origenes_sin_parejas' if sinpar else 'origenes_con_parejas'] += 1
    for (Y, eta, dY, pl, LYw, LYr, su) in c.Ys:
        lit = True
        for sz, sp in Sl:
            W = pl.get(sz)
            if W is not None and all(x <= y for x, y in zip(sp, W)):
                continue
            W = pl.get(sz + 1)
            if W is not None and all(x <= y for x, y in zip(W, sp + (g,))):
                continue
            lit = False
            break
        cls = continua(Vr.LS, dS, LYr, dY, N)
        st['pares_S_Y'] += 1
        if lit != continua(Vw.LS, dS, LYw, dY, N):
            fallo('cuentas-contra-literal', info, eta)
        if rng.random() < p_textual:
            st['control_textual'] += 1
            if lit != continua_literal(S, Y, g):
                fallo('rapida-contra-textual', info, eta)
        if lit and not cls:
            fallo('borde-a', info, eta)
        if cls:
            hc = True
            st['continuaciones_por_clases'] += 1
            e2 = reordena(sig, eta, c.rg, c.esp, g)
            if not continua_literal(S, bloques_de(e2, dY), g):
                fallo('borde-b', info, eta)
            t_puentes(Vr, eta, dY, su, LYr, True, st, info)
            t_emparejar(Vr, eta, dY, su, LYr, True, st, info)
            t_lazo(Vr, eta, dY, su, st, info)
            t_juntas(Vr, eta, LYr, st, info)
            if sinpar:
                t_propN(Vr, eta, dY, st, info)
        elif rng.random() < p_nocont:
            st['no_continuaciones_probadas'] += 1
            t_puentes(Vr, eta, dY, su, LYr, False, st, info)
            t_emparejar(Vr, eta, dY, su, LYr, False, st, info)
            t_juntas(Vr, eta, LYr, st, info)
        if lit:
            hl = True
            st['continuaciones_literales'] += 1
            t_puentes(Vw, eta, dY, su, LYw, True, st, info)
            t_emparejar(Vw, eta, dY, su, LYw, True, st, info)
            t_lazo(Vw, eta, dY, su, st, info)
            if sinpar:
                t_propN(Vw, eta, dY, st, info)
        elif rng.random() < p_nocont:
            t_puentes(Vw, eta, dY, su, LYw, False, st, info)
    if hl != hc:
        fallo('existencia', info)
    if hl:
        st['origenes_con_continuacion'] += 1
    if sinpar:
        t_criterio(Vr, hc, c.par, st, info)
        t_criterio(Vw, hl, c.par, st, info)


def todas_S(c):
    N = c.N
    for perm in itertools.permutations(range(N)):
        pila = [(0, ())]
        while pila:
            i, acc = pila.pop()
            if i == N:
                yield acc
                continue
            pila.append((i + 1, acc + ((perm[i],),)))
            if i + 1 < N and frozenset(perm[i:i + 2]) not in c.prohib:
                pila.append((i + 2, acc + ((perm[i], perm[i + 1]),)))


def sortea(c, rng):
    N = c.N
    perm = list(range(N))
    rng.shuffle(perm)
    q = rng.choice([0.0, 0.0, 0.25, 0.5])
    S, i = [], 0
    while i < N:
        if i + 1 < N and rng.random() < q and frozenset(perm[i:i + 2]) not in c.prohib:
            S.append((perm[i], perm[i + 1]))
            i += 2
        else:
            S.append((perm[i],))
            i += 1
    return tuple(S)


def informe(st, t0, titulo):
    print(titulo)
    for k in sorted(st):
        print('  %-34s %d' % (k, st[k]))
    print('  fallas: %d %s' % (sum(FALLAS.values()), dict(FALLAS)))
    print('  segundos: %.1f' % (time.time() - t0), flush=True)


def main():
    a = sys.argv[1:]
    st = collections.Counter()
    t0 = time.time()
    if a[0] == 'autoprueba':
        rng = random.Random(7)
        for N in (5, 6):
            for tipo in (0, 1, 2):
                for esp in itertools.combinations(range(N), 4):
                    c = prepara(N, esp, tipo)
                    for _ in range(12 if N == 5 else 4):
                        procesa(sortea(c, rng), c, st, rng, 1.0, 0.2)
        informe(st, t0, 'autoprueba: rapida contra textual en todos los pares')
    elif a[0] == 'exhaustivo':
        N, tipo = int(a[1]), int(a[2])
        parte, de = (int(a[3]), int(a[4])) if len(a) > 3 else (0, 1)
        rng = random.Random(1000 * N + 10 * tipo + parte)
        for i, esp in enumerate(itertools.combinations(range(N), 4)):
            if i % de != parte:
                continue
            c = prepara(N, esp, tipo)
            for S in todas_S(c):
                procesa(S, c, st, rng, 0.02, 1.0 if N <= 5 else 0.02)
        informe(st, t0, 'exhaustivo N=%d tipo=%d parte=%d/%d' % (N, tipo, parte, de))
    elif a[0] == 'azar':
        N, tipo, semilla, casos = int(a[1]), int(a[2]), int(a[3]), int(a[4])
        rng = random.Random(semilla)
        c = None
        for i in range(casos):
            if i % 4 == 0:
                c = prepara(N, tuple(sorted(rng.sample(range(N), 4))), tipo)
            procesa(sortea(c, rng), c, st, rng, 0.005, 0.01)
        informe(st, t0, 'azar N=%d tipo=%d semilla=%d casos=%d' % (N, tipo, semilla, casos))
    sys.exit(1 if FALLAS else 0)


if __name__ == '__main__':
    main()
