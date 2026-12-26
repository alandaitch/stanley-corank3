#!/usr/bin/env python3
"""Revision independiente de FORMA_NORMAL.md, seccion 8 (Teorema U0).

Escrito desde el texto de la seccion 8. No usa programas del autor.

  python3 cota.py candidatos     candidatos, estructuras, estructuras minimas, palabras, casos minimos
  python3 cota.py bruta KMAX     fuerza bruta: toda palabra sin parejas con hasta KMAX letras de mas
  python3 cota.py cruce KMAX [PASO]  «tiene continuacion» contra «estructura mayor o igual que una minima»;
                                 con KMAX letras de mas mira una palabra de cada PASO
  python3 cota.py literal        los casos minimos de `candidatos`, con pesos y la definicion textual

Rangos: especiales 1, 3, 5, 7; letras de mas 0, 2, 4, 6, 8; letra nueva 9.
Una palabra sin parejas es una tupla de rangos.
"""
import sys, os, itertools, collections, time
from lemas import continua_literal, fallo, FALLAS
from minimos import INC, le, tabla, perms, tiene

REG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reg')
G144 = sum(8 << (4 * i) for i in range(36))
_M = {}


def tiene_sp(seq, guardar=True):
    """Busqueda directa de una continuacion por clases, para una palabra sin parejas."""
    k = bytes(seq)
    r = _M.get(k)
    if r is None:
        N = len(seq)
        SP, cl = [0], [0] * 5
        for x in seq:
            SP.append(SP[-1] + INC[x])
            if not x & 1:
                cl[x >> 1] += 1
        nst, lens, vecs, trans = tabla(tuple(cl))
        feas = bytearray(nst)
        feas[nst - 1] = 1
        for idx in range(nst - 2, -1, -1):
            n = lens[idx]
            okI = not (1 <= n <= N - 1) or le(vecs[idx], SP[n])
            for j, sz in trans[idx]:
                if feas[j]:
                    if sz == 1:
                        if okI or le(SP[n], vecs[j]):
                            feas[idx] = 1
                            break
                    elif okI and (n + 1 >= N or le(SP[n + 1], vecs[j])):
                        feas[idx] = 1
                        break
        r = bool(feas[0])
        if guardar:
            _M[k] = r
    return r


def borrados(seq):
    return {seq[:i] + seq[i + 1:] for i in range(len(seq)) if not seq[i] & 1}


def tipo_regimen(seq):
    a, b, e, f = seq.index(1), seq.index(3), seq.index(5), seq.index(7)
    if a < e < b and a < f < b:
        return 'regimen_a_antes_de_b'
    if b < e < a and b < f < a:
        return 'regimen_b_antes_de_a'
    return 'fuera_del_regimen'


def informe(titulo, t0, st):
    print(titulo)
    for k in sorted(st, key=str):
        print('  %-52s %d' % (k, st[k]))
    print('  fallas: %d %s' % (sum(FALLAS.values()), dict(FALLAS)))
    print('  segundos: %.1f' % (time.time() - t0), flush=True)


# ---------- candidatos de la seccion 8 ----------
def recorre(P1, P2, c1, c2, c3, sale):
    """Todos los candidatos con ese orden de parejas y esos cortes. Avanza rango por rango.

    En el rango r elige d1, d2, d3: los saltos de Delta_1, Delta_2, Delta_3. El salto d4 de Delta_4 sale solo.
    Lleva los seis vectores F1, E1, E2, F2, F3, E3 en el umbral t = r + 1 y pide que sean >= 0.
    """
    A1 = [(r in P1) - (c1 == r) for r in range(9)]
    A2 = [int(c2 == r) for r in range(9)]
    A3 = [(r in P2) - (c3 == r) for r in range(9)]
    D = [[0] * 9 for _ in range(4)]

    def rec(r, f1, e1, e2, f2, f3, e3):
        if r == 9:
            # rango 9: delta_9 = -Delta_9 debe ser 0 o -1 en los cuatro vectores
            if f1 <= 1 and 0 <= e1 - e2 <= 1 and 0 <= f3 - f2 <= 1 and e3 <= 1:
                sale(D, (f1, e1 - e2, f3 - f2, e3))
            return
        a1, a2, a3 = A1[r], A2[r], A3[r]
        esp = r & 1
        for d1 in range(-f1, e1 + a1 + 1):
            if esp and not 0 <= d1 <= 1:
                continue
            i1 = a1 - d1
            for d2 in range(i1 - a2 - f2, e2 + i1 + 1):
                if esp and not 0 <= d2 <= 1:
                    continue
                i2 = i1 - d2
                j2 = a2 - i2
                for d3 in range(-f3 - j2, e3 + a3 - j2 + 1):
                    d4 = a3 - j2 - d3
                    if esp and not (0 <= d3 <= 1 and 0 <= d4 <= 1):
                        continue
                    D[0][r], D[1][r], D[2][r], D[3][r] = d1, d2, d3, d4
                    rec(r + 1, f1 + d1, e1 + i1, e2 + i2, f2 + j2, f3 + j2 + d3, e3 + d4)
    rec(0, 0, 0, 0, 0, 0, 0)


def desempaca(s):
    """Los cuatro segmentos de una estructura empaquetada, como listas de rangos ordenadas."""
    return [[r for r in range(9) for _ in range((s >> (4 * (9 * i + r))) & 15)] for i in range(4)]


def corre_candidatos():
    t0 = time.time()
    st = collections.Counter()
    grupos = collections.defaultdict(set)
    cortes = [None]

    def sale(D, g9):
        st['candidatos'] += 1
        c = cortes[0]
        # control: la estructura es valida
        if sum(g9) != 1:
            fallo('candidato: la letra nueva no sale una vez', c, D)
        for r in (1, 3, 5, 7):
            if c.count(r) + sum(max(D[i][r], 0) for i in range(4)) != 1 or min(D[i][r] for i in range(4)) < 0:
                fallo('candidato: una especial no sale una vez', c, D)
        for r in (0, 2, 4, 6, 8):
            if c.count(r) + sum(D[i][r] for i in range(4)) != 0:
                fallo('candidato: letras de mas distintas en S y en Y', c, D)
        s = 0
        for i in range(4):
            Di = D[i]
            for r in range(9):
                if Di[r] > 0:
                    s |= Di[r] << (4 * (9 * i + r))
        grupos[c].add(s)

    for P1, P2 in (((1, 3), (5, 7)), ((5, 7), (1, 3))):
        for c in itertools.product(range(9), repeat=3):
            cortes[0] = c
            recorre(P1, P2, c[0], c[1], c[2], sale)
    st['estructuras_distintas'] = sum(len(v) for v in grupos.values())
    st['ternas_de_cortes_con_candidatos'] = len(grupos)
    minimas = []
    for c in sorted(grupos):
        ms = []
        for s in sorted(grupos[c], key=lambda s: sum((s >> (4 * i)) & 15 for i in range(36))):
            sg = s | G144
            if not any((sg - m) & G144 == G144 for m in ms):
                ms.append(s)
        minimas += [(c, s) for s in ms]
    st['estructuras_minimas'] = len(minimas)
    with open(os.path.join(REG, 'estructuras_minimas.txt'), 'w') as f:
        for c, s in minimas:
            f.write('%d %d %d %d\n' % (c[0], c[1], c[2], s))
    palabras = set()
    for c, s in minimas:
        B = desempaca(s)
        kmas = sum(1 for x in c if not x & 1) + sum(1 for b in B for x in b if not x & 1)
        st['estructuras_minimas_con_%d_letras_de_mas' % kmas] += 1
        ps = [list(perms(collections.Counter(b), len(b))) for b in B]
        for q in itertools.product(*ps):
            st['palabras_contadas_por_estructura'] += 1
            palabras.add(q[0] + (c[0],) + q[1] + (c[1],) + q[2] + (c[2],) + q[3])
    st['palabras_distintas'] = len(palabras)
    lista = []
    for w in sorted(palabras):
        k = len(w) - 4
        t = tiene_sp(w)
        st['palabras_con_%d_letras_de_mas' % k] += 1
        if not t:
            st['palabras_sin_continuacion'] += 1
            fallo('una palabra de una estructura minima no tiene continuacion', w)
        if t and not any(tiene_sp(d) for d in borrados(w)):
            st['casos_minimos'] += 1
            st['casos_minimos_con_%d_letras_de_mas' % k] += 1
            st['casos_minimos_%s' % tipo_regimen(w)] += 1
            st['casos_minimos_%s_con_%d_letras_de_mas' % (tipo_regimen(w), k)] += 1
            lista.append(w)
    with open(os.path.join(REG, 'casos_minimos_sin_parejas.txt'), 'w') as f:
        for w in lista:
            f.write(' '.join(map(str, w)) + '\n')
    informe('candidatos de la seccion 8', t0, st)


# ---------- fuerza bruta ----------
def todas(K):
    for ms in itertools.combinations_with_replacement(range(5), K):
        yield from perms(collections.Counter([1, 3, 5, 7] + [2 * c for c in ms]), K + 4)


def corre_bruta(kmax):
    t0 = time.time()
    st = collections.Counter()
    lista = []
    for K in range(kmax + 1):
        for seq in todas(K):
            st['k=%d palabras' % K] += 1
            if K >= 5:
                # un caso minimo no tiene borrados con continuacion: se miran primero
                if any(tiene_sp(d) for d in borrados(seq)):
                    continue
                st['k=%d sin borrados con continuacion' % K] += 1
                minimal = tiene_sp(seq, False)
            else:
                t = tiene_sp(seq)
                st['k=%d con continuacion' % K] += t
                hd = any(tiene_sp(d) for d in borrados(seq))
                if hd and not t:
                    fallo('lema H', seq)
                minimal = t and not hd
            if minimal:
                st['k=%d casos minimos' % K] += 1
                st['k=%d casos minimos %s' % (K, tipo_regimen(seq))] += 1
                lista.append(seq)
        st['k=%d casos minimos' % K] += 0
    arch = os.path.join(REG, 'casos_minimos_sin_parejas.txt')
    if os.path.exists(arch):
        otros = sorted(tuple(map(int, l.split())) for l in open(arch))
        st['coincide con la lista de `candidatos` (1 = si)'] = int(otros == sorted(lista))
        if otros != sorted(lista):
            fallo('las dos listas de casos minimos difieren')
    for seq in lista[:40]:
        if tiene_sp(seq) != tiene(tuple((r,) for r in seq)):
            fallo('dos decisiones difieren', seq)
    informe('fuerza bruta sin parejas, hasta %d letras de mas' % kmax, t0, st)


# ---------- cruce ----------
def corre_cruce(kmax, paso=1):
    t0 = time.time()
    st = collections.Counter()
    MIN = collections.defaultdict(list)
    for l in open(os.path.join(REG, 'estructuras_minimas.txt')):
        c1, c2, c3, s = map(int, l.split())
        MIN[(c1, c2, c3)].append(s)
    for K in range(kmax + 1):
        for num, seq in enumerate(todas(K)):
            if K == kmax and num % paso:
                continue
            N = K + 4
            t = tiene_sp(seq, False)
            PS = [0]
            for x in seq:
                PS.append(PS[-1] + (1 << (4 * x)))
            e = False
            for i in range(N - 2):
                for j in range(i + 1, N - 1):
                    for k in range(j + 1, N):
                        lst = MIN.get((seq[i], seq[j], seq[k]))
                        if lst:
                            sg = (PS[i] | (PS[j] - PS[i + 1]) << 36 | (PS[k] - PS[j + 1]) << 72
                                  | (PS[N] - PS[k + 1]) << 108) | G144
                            for m in lst:
                                if (sg - m) & G144 == G144:
                                    e = True
                                    break
                        if e:
                            break
                    if e:
                        break
                if e:
                    break
            st['k=%d palabras' % K] += 1
            st['k=%d con continuacion' % K] += t
            st['k=%d con estructura mayor o igual que una minima' % K] += e
            if e != t:
                fallo('cruce', seq, t, e)
    informe('cruce: busqueda directa contra estructuras minimas, hasta %d letras de mas; '
            'con %d letras, una palabra de cada %d' % (kmax, kmax, paso), t0, st)


# ---------- definicion textual, con pesos ----------
def con_pesos(seq):
    """Todos los repartos de pesos distintos con esos rangos."""
    N = len(seq)
    gr = collections.defaultdict(list)
    for i, r in enumerate(seq):
        gr[r].append(i)
    for combo in itertools.product(*[itertools.permutations(gr[r]) for r in sorted(gr)]):
        peso = [0] * N
        for w, i in enumerate(i for g in combo for i in g):
            peso[i] = w
        yield tuple(peso), tuple(peso[seq.index(r)] for r in (1, 3, 5, 7))


def existe_literal(letras, esp, g):
    S = tuple((x,) for x in letras)
    bl = [(esp[0], esp[1]), (esp[2], esp[3])] + [(x,) for x in letras if x not in esp] + [(g,)]
    return any(continua_literal(S, Y, g) for Y in itertools.permutations(bl))


def corre_literal():
    t0 = time.time()
    st = collections.Counter()
    for l in open(os.path.join(REG, 'casos_minimos_sin_parejas.txt')):
        seq = tuple(map(int, l.split()))
        st['palabras'] += 1
        for peso, esp in con_pesos(seq):
            st['repartos_de_pesos'] += 1
            g = len(seq)
            if not existe_literal(peso, esp, g):
                fallo('literal: no tiene continuacion', seq, peso)
            for i, x in enumerate(peso):
                if x not in esp:
                    st['reducciones'] += 1
                    if existe_literal(peso[:i] + peso[i + 1:], esp, g):
                        fallo('literal: una reduccion tiene continuacion', seq, peso, i)
    informe('casos minimos sin parejas con la definicion textual y pesos', t0, st)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'candidatos':
        corre_candidatos()
    elif a[0] == 'bruta':
        corre_bruta(int(a[1]))
    elif a[0] == 'cruce':
        corre_cruce(int(a[1]), int(a[2]) if len(a) > 2 else 1)
    elif a[0] == 'literal':
        corre_literal()
    sys.exit(1 if FALLAS else 0)
