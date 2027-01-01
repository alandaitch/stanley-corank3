r"""
Verificador exacto independiente de los árboles 11D (Teoremas W2-Y, W2-X, W2-Z, W3-X, W3-Z + Lema EC)
para PG(2,3) completo (10.080 órbitas de P11).
No importa ningún programa del constructor. Usa enteros y fracciones exactas.

Controles por árbol:
 1. Geometría de PG(2,3): 13 puntos, 13 rectas de 4 puntos. L12 = {0, 10, 11, 12}, K0 = {0, 10}.
    B_OTHER = 3 rectas por 12 sin 11 (menos 12). A_OTHER = 3 rectas por 11 sin 12 (menos 11).
 2. Orden de 11 puntos empezando con [0, 10], permutación de {0..10}.
 3. Cada nodo interno tiene forma h entera de largo 11 y dos ramas (mayor: +h, menor: -h).
 4. Cada hoja verifica su modo ('y', 'x', 'z', 'wx' o 'wz'):
    - B_ord es permutación de B_OTHER; A_ord es permutación de A_OTHER.
    - tipo es una pila válida de P11 (o de P11 \ {u} en wx/wz) que termina en resto colineal.
    - Certificados Lema C / Lema EC para cada transición t -> t+1.
    - En modo 'y' (Teorema W2-Y, pila en y):
      * pared x=0 en cada etapa s: (C_s, Q_{s+1} \ F_s) cubierto por cortes de A_ord (K0 último);
      * pared z=0 en cada etapa s: (C_s, Q_{s+1} \ G_s) cubierto por cortes de B_ord (K0 último).
    - En modo 'x' (Teorema W2-X, pila en x):
      * etapa 0 (e0_tes, e0_mult): cortes de etapa 0 cubiertos por (K0, K0 u A_1, K0 u A_1 u A_2);
      * pared z=0 en cada etapa s: (C_s, Q_{s+1} \ F_s) cubierto por (K0, K0 u B_1, K0 u B_1 u B_2).
    - En modo 'z' (Teorema W2-Z, simétrico 11 <-> 12): análogo intercambiando A_ord y B_ord.
    - En modo 'wx' (Teorema W3-X, quita 12 por z, 11 por x, u por y, pila de P11\{u} por x):
      * paredes de E_u x [0, a_u): u_pz en B_ord y u_px en A_ord (ambos K0 último);
      * etapa 0 desplazada +a_u en y: ({u} u L_k, U_k) cubierto por A_ord;
      * pared y'=0 (py): (C_s, Q_{s+1} \ F_s) en E_u; pared z=0 (pz): ({u} u (Q_{s+1} \ G_s), C_s) en B_ord.
    - En modo 'wz' (Teorema W3-Z, simétrico 11 <-> 12): análogo intercambiando A_ord y B_ord.

Controles globales (modo --lista):
 - |Aut(PG(2,3))| = 5.616 (por vuelta atrás), acción 2-transitiva en los 13 puntos.
 - |G_{0,10}| = 36, acción libre sobre los 9! órdenes de {1..9}.
 - Los certificados cubren exactamente los 10.080 representantes canónicos distintos (362.880 órdenes).

Uso: python3 verificar_w2.py --arboles archivo.jsonl
     python3 verificar_w2.py --lista archivo1.jsonl ...
"""
import json
import sys
from fractions import Fraction
from itertools import combinations, product
from math import lcm


class Falla(Exception):
    pass


def geometria_pg23():
    pts = [v for v in product(range(3), repeat=3) if any(v) and [x for x in v if x][0] == 1]
    assert len(pts) == 13
    rectas13 = []
    for u in pts:
        R = frozenset(i for i in range(13) if sum(x * y for x, y in zip(u, pts[i])) % 3 == 0)
        assert len(R) == 4
        rectas13.append(R)
    for x, y in combinations(range(13), 2):
        assert sum(1 for R in rectas13 if x in R and y in R) == 1
    rectas11 = [R - {11, 12} for R in rectas13 if len(R - {11, 12}) >= 2]
    B_other = {R - {12} for R in rectas13 if 12 in R and 11 not in R}
    A_other = {R - {11} for R in rectas13 if 11 in R and 12 not in R}
    L12 = [R for R in rectas13 if 11 in R and 12 in R][0]
    assert L12 == frozenset({0, 10, 11, 12})
    assert len(B_other) == 3 and len(A_other) == 3
    return rectas13, rectas11, B_other, A_other


def colineal(Q, rectas):
    return len(Q) <= 2 or any(Q <= R for R in rectas)


def clases_en(j, Q, rectas):
    return {frozenset((R & Q) - {j}) for R in rectas if j in R and (R & Q) - {j}}


def es_entero(x):
    return type(x) is int


def fraccion(x):
    if type(x) is int or type(x) is str:
        return Fraction(x)
    raise Falla('número no exacto')


def vector_c(X, pos):
    v = [0] * 11
    for x in X:
        for k in range(pos[x], 11):
            v[k] += 1
    return v


def cortes(clases):
    total = frozenset().union(*clases)
    out, L = [], frozenset()
    for C in clases[:-1]:
        L = L | C
        out.append((L, total - L))
    return out


def revisar_comb(formas, mu, camino):
    if type(mu) is not list:
        raise Falla('μ inválido')
    terminos = []
    for item in mu:
        if type(item) is not list or len(item) != 2 or not es_entero(item[0]):
            raise Falla('multiplicador mal formado')
        idx, val = item
        if not (0 <= idx < len(camino)):
            raise Falla('índice de camino fuera de rango')
        m = fraccion(val)
        if m < 0:
            raise Falla('μ negativo')
        terminos.append((-m, camino[idx]))
    den = lcm(*(x.denominator for x, _ in formas + terminos))
    acc = [0] * 11
    for x, v in formas + terminos:
        k = x.numerator * (den // x.denominator)
        if k:
            for i in range(11):
                acc[i] += k * v[i]
    if min(acc) < 0:
        raise Falla('coeficiente negativo en certificado')


def revisar_corte(L2, U2, previos, w, m, camino, c_fn, cuenta):
    r = len(previos)
    if not es_entero(w):
        raise Falla('testigo inválido')
    f = [[a - b for a, b in zip(c_fn(L1), c_fn(L2))] for L1, _ in previos]
    g = [[a - b for a, b in zip(c_fn(U1), c_fn(U2))] for _, U1 in previos]
    if 0 <= w < r:
        if type(m) is not list or len(m) != 2:
            raise Falla('multiplicadores de testigo fijo')
        revisar_comb([(Fraction(1), f[w])], m[0], camino)
        revisar_comb([(Fraction(1), g[w])], m[1], camino)
        cuenta['desig'] += 2
    elif w == -1:
        if type(m) is not dict or set(m) != {'ec'} or type(m['ec']) is not list or len(m['ec']) != 2 ** r:
            raise Falla('certificado EC inválido')
        for sg, par in enumerate(m['ec']):
            if type(par) is not list or len(par) != 2 or type(par[0]) is not list or len(par[0]) != r:
                raise Falla('selección EC inválida')
            lam = [fraccion(x) for x in par[0]]
            if min(lam) < 0 or max(lam) <= 0:
                raise Falla('λ negativo o nulo')
            formas = [(lam[v], g[v] if sg >> v & 1 else f[v]) for v in range(r) if lam[v]]
            revisar_comb(formas, par[1], camino)
            cuenta['desig'] += 1
            cuenta['sel_ec'] += 1
        cuenta['cortes_ec'] += 1
    else:
        raise Falla('testigo fuera de rango')


def mascara_a_set(m):
    if not es_entero(m) or m <= 0 or (m >> 11):
        raise Falla('máscara inválida')
    return frozenset(p for p in range(11) if m >> p & 1)


def controlar_hoja(hoja, camino, pos, rectas11, B_other, A_other, cuenta):
    modo = hoja.get('modo')
    if modo == 'y':
        req = {'modo', 'B_ord', 'A_ord', 'tipo', 'testigos', 'mult', 'px_tes', 'px_mult', 'pz_tes', 'pz_mult'}
    elif modo in ('x', 'z'):
        req = {'modo', 'B_ord', 'A_ord', 'tipo', 'e0_tes', 'e0_mult', 'testigos', 'mult', 'pz_tes', 'pz_mult'}
    elif modo in ('wx', 'wz'):
        req = {'modo', 'B_ord', 'A_ord', 'u', 'u_cl', 'u_pz_tes', 'u_pz_mult', 'u_px_tes', 'u_px_mult',
               'tipo', 'e0_tes', 'e0_mult', 'testigos', 'mult', 'py_tes', 'py_mult', 'pz_tes', 'pz_mult'}
    elif modo == 'g3':
        req = {'modo', 'B_ord', 'A_ord', 'etapas', 'f1_tes', 'f1_mult', 'f2_tes', 'f2_mult', 'fc_tes', 'fc_mult'}
    else:
        raise Falla(f'modo inválido: {modo}')
    if set(hoja) != req:
        raise Falla('claves de hoja inválidas')

    B_ord = [mascara_a_set(m) for m in hoja['B_ord']]
    A_ord = [mascara_a_set(m) for m in hoja['A_ord']]
    if len(B_ord) != 3 or set(B_ord) != B_other:
        raise Falla('B_ord no es permutación de B_OTHER')
    if len(A_ord) != 3 or set(A_ord) != A_other:
        raise Falla('A_ord no es permutación de A_OTHER')

    P11 = frozenset(range(11))
    K0 = frozenset({0, 10})
    if modo == 'g3':
        cache_c = {}
        def c_fn(X):
            if X not in cache_c:
                cache_c[X] = vector_c(X, pos)
            return cache_c[X]
        wx, wz = [], []
        acc = frozenset()
        for A in A_ord:
            acc = acc | A
            wx.append((acc, P11 - acc))
        acc = frozenset()
        for B in B_ord:
            acc = acc | B
            wz.append((P11 - acc, acc))
        walls = [wx, None, wz]
        C = [frozenset(), frozenset(), frozenset()]
        Q = P11
        etapas_raw = hoja['etapas']
        if type(etapas_raw) is not list or not etapas_raw:
            raise Falla('etapas g3 inválidas')
        k = len(etapas_raw)
        for campo in ('f1_tes', 'f1_mult', 'f2_tes', 'f2_mult', 'fc_tes', 'fc_mult'):
            if type(hoja[campo]) is not list or len(hoja[campo]) != k:
                raise Falla(f'largo inválido en {campo}')
        ax_map = {'x': 0, 'y': 1, 'z': 2}
        for s, paso in enumerate(etapas_raw):
            if type(paso) is not list or len(paso) != 3 or paso[0] not in ax_map:
                raise Falla('etapa g3 mal formada')
            ax = ax_map[paso[0]]
            a1, a2 = (ax + 1) % 3, (ax + 2) % 3
            centro, ms = paso[1], paso[2]
            if not es_entero(centro) or centro not in Q or colineal(Q, rectas11):
                raise Falla('centro g3 inválido o Q colineal')
            cl = [mascara_a_set(m) for m in ms]
            if len(cl) < 2 or len(set(cl)) != len(cl) or set(cl) != clases_en(centro, Q, rectas11):
                raise Falla('clases g3 inválidas')
            Q = Q - {centro}
            C[ax] = C[ax] | {centro}
            F, G = cl[0], cl[-1]
            if walls[a1] is None:
                if hoja['f1_tes'][s] is not None or hoja['f1_mult'][s] is not None:
                    raise Falla('f1 debe ser null sin pared')
            else:
                revisar_corte(C[a2] | (Q - F), C[ax], walls[a1], hoja['f1_tes'][s], hoja['f1_mult'][s], camino, c_fn, cuenta)
            if walls[a2] is None:
                if hoja['f2_tes'][s] is not None or hoja['f2_mult'][s] is not None:
                    raise Falla('f2 debe ser null sin pared')
            else:
                revisar_corte(C[ax], C[a1] | (Q - G), walls[a2], hoja['f2_tes'][s], hoja['f2_mult'][s], camino, c_fn, cuenta)
            loc = cortes(cl)
            new_w = [(C[a1] | L, C[a2] | U) for L, U in loc]
            if walls[ax] is None:
                if hoja['fc_tes'][s] != [] or hoja['fc_mult'][s] != []:
                    raise Falla('fc debe ser vacío sin pared')
            else:
                if type(hoja['fc_tes'][s]) is not list or type(hoja['fc_mult'][s]) is not list:
                    raise Falla('fc mal formado')
                if len(hoja['fc_tes'][s]) != len(new_w) or len(hoja['fc_mult'][s]) != len(new_w):
                    raise Falla('largo fc inválido')
                for i, (cL, cU) in enumerate(new_w):
                    revisar_corte(cL, cU, walls[ax], hoja['fc_tes'][s][i], hoja['fc_mult'][s][i], camino, c_fn, cuenta)
            walls[ax] = new_w
        if not colineal(Q, rectas11):
            raise Falla('resto final g3 no colineal')
        cuenta['hojas_g3'] += 1
        return
    if modo in ('wx', 'wz'):
        u = hoja['u']
        if not es_entero(u) or not (0 <= u < 11):
            raise Falla('u inválido')
        u_cl = [mascara_a_set(m) for m in hoja['u_cl']]
        if len(u_cl) != 4 or len(set(u_cl)) != 4 or set(u_cl) != clases_en(u, P11, rectas11):
            raise Falla('u_cl inválido')
        Q0 = P11 - {u}
    else:
        u, u_cl, Q0 = None, None, P11

    Q = Q0
    etapas = []
    for centro, ms in hoja['tipo']:
        if not es_entero(centro) or centro not in Q or colineal(Q, rectas11):
            raise Falla('centro inválido o Q colineal')
        cl = [mascara_a_set(m) for m in ms]
        if len(cl) < 2 or len(set(cl)) != len(cl) or set(cl) != clases_en(centro, Q, rectas11):
            raise Falla('clases inválidas')
        etapas.append((centro, cl))
        Q = Q - {centro}
    if not colineal(Q, rectas11):
        raise Falla('resto final no colineal')

    k = len(etapas)
    testigos, mult = hoja['testigos'], hoja['mult']
    if len(testigos) != k - 1 or len(mult) != k - 1:
        raise Falla('cantidad de transiciones')

    cache_c = {}
    def c_fn(X):
        if X not in cache_c:
            cache_c[X] = vector_c(X, pos)
        return cache_c[X]

    cps = [cortes(cl) for _, cl in etapas]
    for t in range(k - 1):
        previos, nuevos = cps[t], cps[t + 1]
        if len(testigos[t]) != len(nuevos) or len(mult[t]) != len(nuevos):
            raise Falla('cantidad de cortes')
        for i, (L2, U2) in enumerate(nuevos):
            for L1, U1 in previos:
                if (L1 | U1) != (L2 | U2 | {etapas[t + 1][0]}):
                    raise Falla('identidad de conjuntos en transición')
            revisar_corte(L2, U2, previos, testigos[t][i], mult[t][i], camino, c_fn, cuenta)

    if modo == 'y':
        px_tes, px_mult = hoja['px_tes'], hoja['px_mult']
        pz_tes, pz_mult = hoja['pz_tes'], hoja['pz_mult']
        if len(px_tes) != k or len(px_mult) != k or len(pz_tes) != k or len(pz_mult) != k:
            raise Falla('cantidad de paredes y')
        A_cortes, B_cortes = [], []
        acc = frozenset()
        for A in A_ord:
            acc = acc | A
            A_cortes.append((acc, P11 - acc))
        acc = frozenset()
        for B in B_ord:
            acc = acc | B
            B_cortes.append((acc, P11 - acc))
        Q, C = P11, frozenset()
        for s, (centro, cl) in enumerate(etapas):
            Q = Q - {centro}
            C = C | {centro}
            F, G = cl[0], cl[-1]
            assert (C | F | (Q - F)) == P11 and (C | G | (Q - G)) == P11
            revisar_corte(C, Q - F, A_cortes, px_tes[s], px_mult[s], camino, c_fn, cuenta)
            revisar_corte(C, Q - G, B_cortes, pz_tes[s], pz_mult[s], camino, c_fn, cuenta)
        cuenta['hojas_y'] += 1
    elif modo in ('x', 'z'):
        W_ord = B_ord if modo == 'x' else A_ord
        S_ord = A_ord if modo == 'x' else B_ord
        W_cortes = [(K0, P11 - K0), (K0 | W_ord[0], P11 - (K0 | W_ord[0])),
                    (K0 | W_ord[0] | W_ord[1], P11 - (K0 | W_ord[0] | W_ord[1]))]
        S_cortes = [(K0, P11 - K0), (K0 | S_ord[0], P11 - (K0 | S_ord[0])),
                    (K0 | S_ord[0] | S_ord[1], P11 - (K0 | S_ord[0] | S_ord[1]))]
        e0_tes, e0_mult = hoja['e0_tes'], hoja['e0_mult']
        pz_tes, pz_mult = hoja['pz_tes'], hoja['pz_mult']
        if len(e0_tes) != len(cps[0]) or len(e0_mult) != len(cps[0]):
            raise Falla('cantidad de cortes etapa 0')
        if len(pz_tes) != k or len(pz_mult) != k:
            raise Falla('cantidad de paredes xz')
        for i, (L2, U2) in enumerate(cps[0]):
            for L1, U1 in S_cortes:
                if (L1 | U1) != (L2 | U2 | {etapas[0][0]}):
                    raise Falla('identidad de conjuntos etapa 0')
            revisar_corte(L2, U2, S_cortes, e0_tes[i], e0_mult[i], camino, c_fn, cuenta)
        Q, C = P11, frozenset()
        for s, (centro, cl) in enumerate(etapas):
            Q = Q - {centro}
            C = C | {centro}
            F = cl[0]
            assert (C | F | (Q - F)) == P11
            revisar_corte(C, Q - F, W_cortes, pz_tes[s], pz_mult[s], camino, c_fn, cuenta)
        cuenta['hojas_' + modo] += 1
    else:
        W_ord = B_ord if modo == 'wx' else A_ord
        S_ord = A_ord if modo == 'wx' else B_ord
        W_cortes, S_cortes = [], []
        acc = frozenset()
        for Wc in W_ord:
            acc = acc | Wc
            W_cortes.append((acc, P11 - acc))
        acc = frozenset()
        for Sc in S_ord:
            acc = acc | Sc
            S_cortes.append((acc, P11 - acc))
        U_cortes = cortes(u_cl)
        su = frozenset({u})
        revisar_corte(su, Q0 - u_cl[-1], W_cortes, hoja['u_pz_tes'], hoja['u_pz_mult'], camino, c_fn, cuenta)
        revisar_corte(su, Q0 - u_cl[0], S_cortes, hoja['u_px_tes'], hoja['u_px_mult'], camino, c_fn, cuenta)
        e0_tes, e0_mult = hoja['e0_tes'], hoja['e0_mult']
        py_tes, py_mult = hoja['py_tes'], hoja['py_mult']
        pz_tes, pz_mult = hoja['pz_tes'], hoja['pz_mult']
        if len(e0_tes) != len(cps[0]) or len(e0_mult) != len(cps[0]):
            raise Falla('cantidad de cortes e0 w3')
        if len(py_tes) != k or len(py_mult) != k or len(pz_tes) != k or len(pz_mult) != k:
            raise Falla('cantidad de paredes w3')
        for i, (L2, U2) in enumerate(cps[0]):
            if (L2 | U2 | {etapas[0][0]}) != Q0:
                raise Falla('identidad etapa 0 w3')
            revisar_corte(su | L2, U2, S_cortes, e0_tes[i], e0_mult[i], camino, c_fn, cuenta)
        Q, C = Q0, frozenset()
        for s, (centro, cl) in enumerate(etapas):
            Q = Q - {centro}
            C = C | {centro}
            F, G = cl[0], cl[-1]
            assert (C | F | (Q - F)) == Q0 and (C | G | (Q - G)) == Q0
            revisar_corte(C, Q - F, U_cortes, py_tes[s], py_mult[s], camino, c_fn, cuenta)
            revisar_corte(su | (Q - G), C, W_cortes, pz_tes[s], pz_mult[s], camino, c_fn, cuenta)
        cuenta['hojas_' + modo] += 1


def recorrer(nodo, camino, pos, rectas11, B_other, A_other, cuenta):
    if type(nodo) is not dict:
        raise Falla('nodo inválido')
    if 'h' in nodo:
        if set(nodo) != {'h', 'mayor', 'menor'}:
            raise Falla('nodo interno inválido')
        h = nodo['h']
        if type(h) is not list or len(h) != 11 or not all(es_entero(x) for x in h):
            raise Falla('forma h inválida')
        recorrer(nodo['mayor'], camino + [h], pos, rectas11, B_other, A_other, cuenta)
        recorrer(nodo['menor'], camino + [[-x for x in h]], pos, rectas11, B_other, A_other, cuenta)
    else:
        cuenta['hojas'] += 1
        cuenta['prof'] = max(cuenta['prof'], len(camino))
        controlar_hoja(nodo, camino, pos, rectas11, B_other, A_other, cuenta)


def modo_arboles(ruta):
    _, rectas11, B_other, A_other = geometria_pg23()
    cuenta = dict(arboles=0, hojas=0, hojas_y=0, hojas_x=0, hojas_z=0, hojas_wx=0, hojas_wz=0, hojas_g3=0,
                  desig=0, cortes_ec=0, sel_ec=0, prof=0, errores=0)
    with open(ruta) as fh:
        for n, linea in enumerate(fh):
            try:
                obj = json.loads(linea)
                if obj.get('N') != 11:
                    raise Falla('N != 11')
                orden = obj['orden']
                if len(orden) != 11 or orden[0] != 0 or orden[1] != 10 or sorted(orden) != list(range(11)):
                    raise Falla('orden inválido')
                pos = {x: i for i, x in enumerate(orden)}
                recorrer(obj['arbol'], [], pos, rectas11, B_other, A_other, cuenta)
            except (Falla, ValueError, TypeError, KeyError, IndexError) as e:
                cuenta['errores'] += 1
                print('FALLA línea', n + 1, type(e).__name__, e)
            cuenta['arboles'] += 1
    print('archivo', ruta.split('/')[-1], ' '.join(f'{k} {v}' for k, v in cuenta.items()))


def automorfismos_pg23(rectas13):
    col = set()
    for R in rectas13:
        for t in combinations(sorted(R), 3):
            col.add(frozenset(t))
    out = []
    def ext(img):
        k = len(img)
        if k == 13:
            out.append(tuple(img))
            return
        for y in range(13):
            if y in img:
                continue
            ok = True
            for a, b in combinations(range(k), 2):
                if (frozenset((a, b, k)) in col) != (frozenset((img[a], img[b], y)) in col):
                    ok = False
                    break
            if ok:
                ext(img + [y])
    ext([])
    return out


def modo_lista(rutas):
    rectas13, _, _, _ = geometria_pg23()
    auts = automorfismos_pg23(rectas13)
    assert len(auts) == 5616
    assert len({(g[0], g[10]) for g in auts}) == 13 * 12
    G = [g for g in auts if g[0] == 0 and g[10] == 10]
    assert len(G) == 36
    vistos = []
    for ruta in rutas:
        for linea in open(ruta):
            obj = json.loads(linea)
            o = tuple(obj['orden'])
            assert o[0] == 0 and o[1] == 10 and sorted(o) == list(range(11))
            vistos.append(o[2:])
    assert len(vistos) == len(set(vistos)), 'representantes repetidos'
    for r in vistos:
        orb = {tuple(g[x] for x in r) for g in G}
        assert len(orb) == 36
        assert min(orb) == r, f'no canónico: {r}'
    print(f'certificados {len(vistos)} distintos {len(set(vistos))} |Aut| {len(auts)} |G_0,10| {len(G)} órdenes_cubiertos {len(vistos)*36} completo {len(vistos)==10080}')


if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    if sys.argv[1] == '--arboles':
        modo_arboles(sys.argv[2])
    elif sys.argv[1] == '--lista':
        modo_lista(sys.argv[2:])
    else:
        raise SystemExit('uso: --arboles archivo | --lista archivos...')
