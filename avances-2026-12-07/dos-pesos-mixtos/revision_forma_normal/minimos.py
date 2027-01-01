#!/usr/bin/env python3
"""Revision independiente de FORMA_NORMAL.md, secciones 3 y 5 a 7, por palabras de rangos.

Verificador escrito desde el texto de la nota. No usa programas del autor.

  python3 minimos.py autoprueba
  python3 minimos.py minimos K todo|regimen PARTE DE
  python3 minimos.py criterio K PARTE DE
  python3 minimos.py orden

Una palabra de rangos es una tupla de bloques. Un bloque es (r,) o (r1, r2) con r1 <= r2.
Rangos: especiales 1, 3, 5, 7; letras de mas 0, 2, 4, 6, 8; letra nueva 9.
"""
import sys, itertools, collections, time
from lemas import cuentas, men, frontera, continua, suelta_de, fallo, FALLAS

B = 5
INC = [sum(1 << (B * (t - 1)) for t in range(1, 10) if r < t) for r in range(10)]
G = sum(16 << (B * (t - 1)) for t in range(1, 10))
ID = list(range(10))
T9 = list(range(1, 10))


def le(a, b):
    """a <= b en las nueve cuentas, empaquetadas de a cinco bits."""
    return ((b | G) - a) & G == G


def datos(w):
    SP, need, cl = [0], [False], [0] * 5
    for b in w:
        for i, r in enumerate(b):
            SP.append(SP[-1] + INC[r])
            need.append(i == len(b) - 1)
            if r % 2 == 0:
                cl[r // 2] += 1
    N = len(SP) - 1
    need[N] = False
    need.append(False)
    return N, SP, need, tuple(cl)


_tabs = {}


def tabla(cl):
    """Estados del destino: cuantos bloques de cada tipo ya salieron."""
    if cl not in _tabs:
        tipos = [(2, INC[1] + INC[3], 1), (2, INC[5] + INC[7], 1), (1, INC[9], 1)]
        tipos += [(1, INC[2 * c], cl[c]) for c in range(5) if cl[c]]
        radios = [m + 1 for (_, _, m) in tipos]
        pasos, s = [], 1
        for r in radios:
            pasos.append(s)
            s *= r
        lens, vecs, trans = [0] * s, [0] * s, [None] * s
        for idx in range(s):
            dig = [(idx // pasos[j]) % radios[j] for j in range(len(tipos))]
            lens[idx] = sum(d * tipos[j][0] for j, d in enumerate(dig))
            vecs[idx] = sum(d * tipos[j][1] for j, d in enumerate(dig))
            trans[idx] = [(idx + pasos[j], tipos[j][0]) for j, d in enumerate(dig) if d < tipos[j][2]]
        _tabs[cl] = (s, lens, vecs, trans)
    return _tabs[cl]


_memo = {}


def tiene(w):
    """Decide si la palabra tiene continuacion por clases. Recorre los prefijos del destino."""
    r = _memo.get(w)
    if r is None:
        N, SP, need, cl = datos(w)
        nst, lens, vecs, trans = tabla(cl)
        feas = bytearray(nst)
        feas[nst - 1] = 1
        for idx in range(nst - 2, -1, -1):
            n = lens[idx]
            okI = (not need[n]) or le(vecs[idx], SP[n])
            for j, sz in trans[idx]:
                if feas[j]:
                    if sz == 1:
                        if okI or le(SP[n], vecs[j]):
                            feas[idx] = 1
                            break
                    elif okI and ((not need[n + 1]) or le(SP[n + 1], vecs[j])):
                        feas[idx] = 1
                        break
        if len(_memo) > 400000:
            _memo.clear()
        r = _memo[w] = bool(feas[0])
    return r


def continuaciones(w):
    """Todas las continuaciones por clases, como tuplas de bloques de rangos."""
    N, SP, need, cl = datos(w)
    tipos = [(1, 3), (5, 7), (9,)] + [(2 * c,) for c in range(5) if cl[c]]
    rest = [1, 1, 1] + [cl[c] for c in range(5) if cl[c]]
    res, seq = [], []

    def rec(n, vec):
        if n == N + 1:
            res.append(tuple(seq))
            return
        okI = (not need[n]) or le(vec, SP[n])
        for j, b in enumerate(tipos):
            if rest[j]:
                v2 = vec + sum(INC[r] for r in b)
                if len(b) == 1:
                    if not (okI or le(SP[n], v2)):
                        continue
                elif not (okI and ((not need[n + 1]) or le(SP[n + 1], v2))):
                    continue
                rest[j] -= 1
                seq.append(b)
                rec(n + len(b), v2)
                seq.pop()
                rest[j] += 1
    rec(0, 0)
    return res


def bruta(w):
    """Las mismas continuaciones, por fuerza bruta, con la definicion de la nota."""
    N = sum(len(b) for b in w)
    sig = tuple(x for b in w for x in b)
    LS, dS = cuentas(sig, ID, T9), frontera(w)
    bl = [(1, 3), (5, 7), (9,)] + [(r,) for r in sig if r % 2 == 0]
    res = set()
    for Y in set(itertools.permutations(bl)):
        eta = tuple(x for b in Y for x in b)
        if continua(LS, dS, cuentas(eta, ID, T9), frontera(Y), N):
            res.add(Y)
    return res


def reducciones(w):
    out = []
    for i, b in enumerate(w):
        if len(b) == 2:
            out.append(w[:i] + ((b[0],), (b[1],)) + w[i + 1:])
            if b[0] != b[1]:
                out.append(w[:i] + ((b[1],), (b[0],)) + w[i + 1:])
        elif b[0] % 2 == 0:
            out.append(w[:i] + w[i + 1:])
    return out


def perms(cnt, n):
    claves, seq = sorted(cnt), []

    def rec():
        if len(seq) == n:
            yield tuple(seq)
            return
        for k in claves:
            if cnt[k]:
                cnt[k] -= 1
                seq.append(k)
                yield from rec()
                seq.pop()
                cnt[k] += 1
    yield from rec()


def palabras(seq):
    n, acc = len(seq), []

    def rec(i):
        if i == n:
            yield tuple(acc)
            return
        acc.append((seq[i],))
        yield from rec(i + 1)
        acc.pop()
        if i + 1 < n and seq[i] <= seq[i + 1] and (seq[i], seq[i + 1]) not in ((1, 3), (5, 7)):
            acc.append((seq[i], seq[i + 1]))
            yield from rec(i + 2)
            acc.pop()
    yield from rec(0)


def regimen(w):
    bi = {}
    for i, b in enumerate(w):
        for r in b:
            bi[r] = i
    return bi[1] < bi[5] < bi[3] and bi[1] < bi[7] < bi[3]


def regimen_ba(w):
    """El regimen con b anterior a a."""
    bi = {}
    for i, b in enumerate(w):
        for r in b:
            bi[r] = i
    return bi[3] < bi[5] < bi[1] and bi[3] < bi[7] < bi[1]


def texto(w):
    return ' '.join(str(b[0]) if len(b) == 1 else '[%d %d]' % b for b in w)


def prueba_ML(w, Y, st, viol):
    """Proposicion M y Corolario L en la continuacion Y de w. Prueba los dos ordenes de cada pareja de S."""
    N = sum(len(b) for b in w)
    eta = tuple(x for b in Y for x in b)
    dY = frontera(Y)
    su = suelta_de(dY, N)
    LY = cuentas(eta, ID, T9)
    ops = [[b] if len(b) == 1 or b[0] == b[1] else [b, b[::-1]] for b in w]
    for combo in itertools.product(*ops):
        sig = tuple(x for b in combo for x in b)
        dS = frontera(combo)
        LS = cuentas(sig, ID, T9)
        st['pares_S_Y'] += 1
        if not continua(LS, dS, LY, dY, N):
            viol['no-continua'] += 1
            continue
        for m in range(1, N + 1):
            r = sig[m - 1]
            if r % 2 or not (m - 1 in dS and m in dS):
                continue
            st['letras_sueltas_de_mas'] += 1
            if eta[m - 1] == r or eta[m] == r:
                viol['M1'] += 1
            if su[m] and men(LY[m - 1], LS[m - 1]):
                for n2 in range(m + 1, N + 2):
                    if not su[n2]:
                        break
                    st['M2_sin_I(n2-1)_hipotesis'] += 1
                    if eta[n2 - 1] == r:
                        viol['M2_sin_I(n2-1)'] += 1
                    if not men(LY[n2 - 1], LS[n2 - 1]):
                        break
                    st['M2_hipotesis'] += 1
                    if eta[n2 - 1] == r:
                        viol['M2'] += 1
            if su[m + 1] and men(LS[m - 1], LY[m]) and men(LS[m], LY[m + 1]):
                for n2 in range(m + 2, N + 2):
                    if not su[n2] or not men(LS[n2 - 1], LY[n2]):
                        break
                    st['M3_hipotesis'] += 1
                    if eta[n2 - 1] == r:
                        viol['M3'] += 1
        fr = sorted(dS)
        F = {v: tuple(x - y for x, y in zip(LS[v], LY[v])) for v in fr}
        E = {v: tuple(x - y for x, y in zip(LY[v + 1], LS[v])) for v in fr}
        for i, v1 in enumerate(fr):
            for v2 in fr[i + 1:]:
                if any(x % 2 for x in sig[v1:v2]):
                    break
                st['L_pares'] += 1
                if F[v1] == F[v2]:
                    viol['L_F'] += 1
                if E[v1] == E[v2]:
                    viol['L_E'] += 1


def informe(titulo, t0, *contadores):
    print(titulo)
    for nombre, st in contadores:
        for k in sorted(st):
            print('  %s%-36s %d' % (nombre, k, st[k]))
    print('  fallas: %d %s' % (sum(FALLAS.values()), dict(FALLAS)))
    print('  segundos: %.1f' % (time.time() - t0), flush=True)


def corre_minimos(K, modo, parte, de):
    t0 = time.time()
    st, viol, stc, ctrl = (collections.Counter() for _ in range(4))
    multis = list(itertools.combinations_with_replacement(range(5), K))
    for i, ms in enumerate(multis):
        if i % de != parte:
            continue
        cnt = collections.Counter([1, 3, 5, 7] + [2 * c for c in ms])
        for seq in perms(cnt, K + 4):
            regl = seq.index(1) < seq.index(5) < seq.index(3) and seq.index(1) < seq.index(7) < seq.index(3)
            if modo == 'regimen' and not regl:
                continue
            for w in palabras(seq):
                reg = regl and regimen(w)
                if modo == 'regimen' and not reg:
                    continue
                npar = sum(1 for b in w if len(b) == 2)
                t = tiene(w)
                reds = reducciones(w)
                minimal = False
                if t:
                    minimal = not any(tiene(r) for r in reds)
                elif any(tiene(r) for r in reds):
                    fallo('lemaH', texto(w))
                pref = ['todo'] if modo == 'todo' else []
                if reg:
                    pref.append('reg' if npar <= 3 else 'reg_4parejas')
                elif modo == 'todo':
                    pref.append('reg_b_antes_de_a' if regimen_ba(w) else 'fuera_del_regimen')
                for q in pref:
                    st[q + ':palabras'] += 1
                    st[q + ':con_continuacion'] += t
                    if minimal:
                        st['%s:minimas_con_%d_parejas' % (q, npar)] += 1
                if minimal:
                    conts = continuaciones(w)
                    for q in pref:
                        st[q + ':continuaciones_de_minimas'] += len(conts)
                        st[q + ':reducciones_de_minimas'] += len(reds)
                    if reg:
                        print('MINIMA k=%d parejas=%d  %s' % (K, npar, texto(w)))
                    for Y in conts:
                        prueba_ML(w, Y, st, viol)
                elif t and modo == 'todo' and K <= 2:
                    stc['palabras_no_minimas'] += 1
                    for Y in continuaciones(w):
                        prueba_ML(w, Y, stc, ctrl)
    for k in viol:
        fallo('minimas:' + k, viol[k])
    informe('minimos K=%d modo=%s parte=%d/%d' % (K, modo, parte, de), t0,
            ('', st), ('control_no_minimas:', stc), ('control_no_minimas:incumple_', ctrl))


def criterio_rangos(seq):
    """Corolario N por rangos, para una palabra sin parejas."""
    SP = [0]
    for r in seq:
        SP.append(SP[-1] + INC[r])
    U = [9] + [r for r in seq if r % 2 == 0]
    PA, PE = INC[1] + INC[3], INC[5] + INC[7]
    for P1, P2 in ((PA, PE), (PE, PA)):
        for asg in itertools.product(range(4), repeat=len(U)):
            v, s = [0, 0, 0, 0], [0, 0, 0, 0]
            for u, c in zip(U, asg):
                v[c] += INC[u]
                s[c] += 1
            h1 = s[0] + 1
            p = h1 + 1 + s[1]
            h2 = p + 1 + s[2]
            A1 = v[0]
            if not le(A1, SP[h1 - 1]):
                continue
            A2 = A1 + P1
            if not le(SP[h1], A2):
                continue
            A3 = A2 + v[1]
            if not (le(SP[p - 1], A3) and le(A3, SP[p])):
                continue
            A4 = A3 + v[2]
            if le(A4, SP[h2 - 1]) and le(SP[h2], A4 + P2):
                return True
    return False


def corre_criterio(K, parte, de):
    t0 = time.time()
    st = collections.Counter()
    multis = list(itertools.combinations_with_replacement(range(5), K))
    for i, ms in enumerate(multis):
        if i % de != parte:
            continue
        cnt = collections.Counter([1, 3, 5, 7] + [2 * c for c in ms])
        for seq in perms(cnt, K + 4):
            t = tiene(tuple((r,) for r in seq))
            c = criterio_rangos(seq)
            st['palabras_sin_parejas'] += 1
            st['con_continuacion'] += t
            st['criterio_si'] += c
            if t != c:
                fallo('criterio-rangos', seq)
    informe('criterio K=%d parte=%d/%d' % (K, parte, de), t0, ('', st))


def corre_orden():
    """Proposicion F: w <= w' da un camino de reducciones. Palabras de bloques libres chicas."""
    t0 = time.time()
    st = collections.Counter()
    alf = [(0,), (2,), (0, 0), (0, 2), (2, 2)]
    for largo in range(1, 5):
        for w in itertools.product(alf, repeat=largo):
            ops = [[None, b] + ([(b[0],), (b[1],)] if len(b) == 2 else []) for b in w]
            menores = {tuple(x for x in c if x is not None) for c in itertools.product(*ops)}
            vis, cola = {w}, [w]
            while cola:
                for r in reducciones(cola.pop()):
                    if r not in vis:
                        vis.add(r)
                        cola.append(r)
            st['palabras'] += 1
            st['pares_menor_mayor'] += len(menores)
            st['alcanzables_por_reducciones'] += len(vis)
            if not menores <= vis:
                fallo('orden', texto(w))
    informe('orden: menor por tramos implica camino de reducciones', t0, ('', st))


def corre_autoprueba():
    t0 = time.time()
    st = collections.Counter()
    for K in (1, 2):
        n = 0
        for ms in itertools.combinations_with_replacement(range(5), K):
            cnt = collections.Counter([1, 3, 5, 7] + [2 * c for c in ms])
            for seq in perms(cnt, K + 4):
                for w in palabras(seq):
                    n += 1
                    if K == 2 and n % 7:
                        continue
                    b = bruta(w)
                    st['palabras'] += 1
                    st['continuaciones'] += len(b)
                    c = continuaciones(w)
                    if set(c) != b or len(c) != len(b) or tiene(w) != bool(b):
                        fallo('autoprueba', texto(w))
    informe('autoprueba: decision y lista de continuaciones contra la fuerza bruta', t0, ('', st))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'autoprueba':
        corre_autoprueba()
    elif a[0] == 'minimos':
        corre_minimos(int(a[1]), a[2], int(a[3]), int(a[4]))
    elif a[0] == 'criterio':
        corre_criterio(int(a[1]), int(a[2]), int(a[3]))
    elif a[0] == 'orden':
        corre_orden()
    sys.exit(1 if FALLAS else 0)
