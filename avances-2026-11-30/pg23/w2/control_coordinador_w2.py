"""
Control coordinador independiente para los árboles 11D (W2-Y, W2-X, W2-Z, W3-X, W3-Z + Lema EC)
en PG(2,3) completo. Escrito desde cero sin compartir código con verificar_w2.py ni arbol_w2xyz.cpp.

Uso:
  python3 control_coordinador_w2.py archivo.jsonl
  python3 control_coordinador_w2.py --lista archivo1.jsonl ...
"""
import json
import sys
from fractions import Fraction


def construir_pg23_independiente():
    puntos = []
    for x in range(3):
        for y in range(3):
            for z in range(3):
                v = (x, y, z)
                for c in v:
                    if c != 0:
                        if c == 1:
                            puntos.append(v)
                        break
    assert len(puntos) == 13
    rectas13 = []
    for u in puntos:
        r = frozenset(i for i, p in enumerate(puntos) if (u[0]*p[0] + u[1]*p[1] + u[2]*p[2]) % 3 == 0)
        assert len(r) == 4
        rectas13.append(r)
    assert len(set(rectas13)) == 13
    l_11_12 = [r for r in rectas13 if 11 in r and 12 in r]
    assert len(l_11_12) == 1 and l_11_12[0] == frozenset({0, 10, 11, 12})
    rectas11 = [r - {11, 12} for r in rectas13 if len(r - {11, 12}) >= 2]
    b_other = frozenset(r - {12} for r in rectas13 if 12 in r and 11 not in r)
    a_other = frozenset(r - {11} for r in rectas13 if 11 in r and 12 not in r)
    assert len(b_other) == 3 and len(a_other) == 3
    return puntos, rectas13, rectas11, b_other, a_other


def mascara_valida(m):
    if type(m) is not int or m <= 0 or m >= (1 << 11):
        raise ValueError(f'máscara fuera de rango: {m}')
    return frozenset(i for i in range(11) if (m >> i) & 1)


def es_colineal(conj, rectas):
    return len(conj) <= 2 or any(conj.issubset(r) for r in rectas)


def particion_rectas(centro, resto, rectas):
    return {frozenset((r & resto) - {centro}) for r in rectas if centro in r and (r & resto) - {centro}}


def a_fraccion(val):
    if type(val) is int:
        return Fraction(val, 1)
    if type(val) is str:
        return Fraction(val)
    raise ValueError(f'valor no racional exacto: {val!r}')


def forma_conjunto(conj, rango):
    v = [0] * 11
    for x in conj:
        for k in range(rango[x], 11):
            v[k] += 1
    return v


def chequear_farkas(forma_objetivo, mults, camino):
    if type(mults) is not list:
        raise ValueError('lista de multiplicadores inválida')
    res = [Fraction(x) for x in forma_objetivo]
    for par in mults:
        if type(par) is not list or len(par) != 2 or type(par[0]) is not int:
            raise ValueError('par de multiplicador mal formado')
        idx, coef = par[0], a_fraccion(par[1])
        if idx < 0 or idx >= len(camino) or coef < 0:
            raise ValueError('multiplicador fuera de rango o negativo')
        h = camino[idx]
        if coef != 0:
            for k in range(11):
                res[k] -= coef * h[k]
    for k in range(11):
        if res[k] < 0:
            raise ValueError(f'residuo negativo en coordenada {k}')


def chequear_corte_ventana(L_nuevo, U_nuevo, ventanas, testigo, cert, camino, rango, stats):
    r = len(ventanas)
    if type(testigo) is not int:
        raise ValueError('testigo no entero')
    cLn = forma_conjunto(L_nuevo, rango)
    cUn = forma_conjunto(U_nuevo, rango)
    fs, gs = [], []
    for Lv, Uv in ventanas:
        cLv = forma_conjunto(Lv, rango)
        cUv = forma_conjunto(Uv, rango)
        fs.append([cLv[k] - cLn[k] for k in range(11)])
        gs.append([cUv[k] - cUn[k] for k in range(11)])
    if 0 <= testigo < r:
        if type(cert) is not list or len(cert) != 2:
            raise ValueError('multiplicadores de testigo fijo inválidos')
        chequear_farkas(fs[testigo], cert[0], camino)
        chequear_farkas(gs[testigo], cert[1], camino)
        stats['cortes_fijos'] += 1
        stats['desig'] += 2
    elif testigo == -1:
        if type(cert) is not dict or set(cert.keys()) != {'ec'}:
            raise ValueError('estructura EC inválida')
        lista_ec = cert['ec']
        if type(lista_ec) is not list or len(lista_ec) != (1 << r):
            raise ValueError('cantidad de selecciones EC incorrecta')
        for mask, entrada in enumerate(lista_ec):
            if type(entrada) is not list or len(entrada) != 2:
                raise ValueError('entrada EC mal formada')
            lams_raw, mults = entrada
            if type(lams_raw) is not list or len(lams_raw) != r:
                raise ValueError('vector lambda inválido')
            lams = [a_fraccion(x) for x in lams_raw]
            if any(x < 0 for x in lams) or not any(x > 0 for x in lams):
                raise ValueError('lambda negativo o nulo')
            comb = [Fraction(0)] * 11
            for w in range(r):
                if lams[w] == 0:
                    continue
                vec = gs[w] if ((mask >> w) & 1) else fs[w]
                for k in range(11):
                    comb[k] += lams[w] * vec[k]
            chequear_farkas(comb, mults, camino)
            stats['selecciones_ec'] += 1
            stats['desig'] += 1
        stats['cortes_ec'] += 1
    else:
        raise ValueError(f'testigo fuera de rango: {testigo}')


def cortes_de_clases(clases):
    union_tot = frozenset().union(*clases)
    salida, acum = [], frozenset()
    for c in clases[:-1]:
        acum = acum | c
        salida.append((acum, union_tot - acum))
    return salida


def verificar_hoja(hoja, camino, rango, geom, stats):
    _, _, rectas11, b_other, a_other = geom
    modo = hoja.get('modo')
    if modo == 'y':
        esperado = {'modo', 'B_ord', 'A_ord', 'tipo', 'testigos', 'mult', 'px_tes', 'px_mult', 'pz_tes', 'pz_mult'}
    elif modo in ('x', 'z'):
        esperado = {'modo', 'B_ord', 'A_ord', 'tipo', 'e0_tes', 'e0_mult', 'testigos', 'mult', 'pz_tes', 'pz_mult'}
    elif modo in ('wx', 'wz'):
        esperado = {'modo', 'B_ord', 'A_ord', 'u', 'u_cl', 'u_pz_tes', 'u_pz_mult', 'u_px_tes', 'u_px_mult',
                    'tipo', 'e0_tes', 'e0_mult', 'testigos', 'mult', 'py_tes', 'py_mult', 'pz_tes', 'pz_mult'}
    elif modo == 'g3':
        esperado = {'modo', 'B_ord', 'A_ord', 'etapas', 'f1_tes', 'f1_mult', 'f2_tes', 'f2_mult', 'fc_tes', 'fc_mult'}
    else:
        raise ValueError(f'modo desconocido: {modo}')
    if set(hoja.keys()) != esperado:
        raise ValueError('claves de hoja inválidas')

    b_ord = [mascara_valida(m) for m in hoja['B_ord']]
    a_ord = [mascara_valida(m) for m in hoja['A_ord']]
    if len(b_ord) != 3 or frozenset(b_ord) != b_other:
        raise ValueError('B_ord inválido')
    if len(a_ord) != 3 or frozenset(a_ord) != a_other:
        raise ValueError('A_ord inválido')

    P11 = frozenset(range(11))
    K0 = frozenset({0, 10})
    if modo == 'g3':
        # Verificación independiente de Teorema W2-3E: muros explícitos (wx, wy, wz) por eje
        vent_x, vent_z = [], []
        ac = frozenset()
        for a in a_ord:
            ac = ac | a
            vent_x.append((ac, P11 - ac))
        ac = frozenset()
        for b in b_ord:
            ac = ac | b
            vent_z.append((P11 - ac, ac))
        muros = {'x': vent_x, 'y': None, 'z': vent_z}
        ciclo = {'x': ('y', 'z'), 'y': ('z', 'x'), 'z': ('x', 'y')}
        acum = {'x': frozenset(), 'y': frozenset(), 'z': frozenset()}
        Q = P11
        etapas_g3 = hoja['etapas']
        if type(etapas_g3) is not list or len(etapas_g3) == 0:
            raise ValueError('etapas g3 vacías')
        k = len(etapas_g3)
        for c_k in ('f1_tes', 'f1_mult', 'f2_tes', 'f2_mult', 'fc_tes', 'fc_mult'):
            if type(hoja[c_k]) is not list or len(hoja[c_k]) != k:
                raise ValueError(f'largo incorrecto en {c_k}')
        for s, item in enumerate(etapas_g3):
            if type(item) is not list or len(item) != 3 or item[0] not in ciclo:
                raise ValueError('paso g3 mal formado')
            eje, centro, mascaras = item
            e1, e2 = ciclo[eje]
            if type(centro) is not int or centro not in Q or es_colineal(Q, rectas11):
                raise ValueError('centro g3 inválido o Q colineal')
            clases = [mascara_valida(m) for m in mascaras]
            if len(clases) < 2 or len(set(clases)) != len(clases) or set(clases) != particion_rectas(centro, Q, rectas11):
                raise ValueError('clases g3 inválidas')
            Q = Q - {centro}
            acum[eje] = acum[eje] | {centro}
            if (acum['x'] | acum['y'] | acum['z'] | Q) != P11:
                raise ValueError('partición P11 en g3 rota')
            if len(acum['x']) + len(acum['y']) + len(acum['z']) + len(Q) != 11:
                raise ValueError('conjuntos no disjuntos en g3')
            F, G = clases[0], clases[-1]
            if muros[e1] is None:
                if hoja['f1_tes'][s] is not None or hoja['f1_mult'][s] is not None:
                    raise ValueError('f1 esperado null')
            else:
                chequear_corte_ventana(acum[e2] | (Q - F), acum[eje], muros[e1], hoja['f1_tes'][s], hoja['f1_mult'][s], camino, rango, stats)
            if muros[e2] is None:
                if hoja['f2_tes'][s] is not None or hoja['f2_mult'][s] is not None:
                    raise ValueError('f2 esperado null')
            else:
                chequear_corte_ventana(acum[eje], acum[e1] | (Q - G), muros[e2], hoja['f2_tes'][s], hoja['f2_mult'][s], camino, rango, stats)
            nuevos = [(acum[e1] | L, acum[e2] | U) for L, U in cortes_de_clases(clases)]
            if muros[eje] is None:
                if hoja['fc_tes'][s] != [] or hoja['fc_mult'][s] != []:
                    raise ValueError('fc esperado vacío')
            else:
                if type(hoja['fc_tes'][s]) is not list or type(hoja['fc_mult'][s]) is not list:
                    raise ValueError('fc no es lista')
                if len(hoja['fc_tes'][s]) != len(nuevos) or len(hoja['fc_mult'][s]) != len(nuevos):
                    raise ValueError('largo fc no coincide')
                for idx_c, (cL, cU) in enumerate(nuevos):
                    chequear_corte_ventana(cL, cU, muros[eje], hoja['fc_tes'][s][idx_c], hoja['fc_mult'][s][idx_c], camino, rango, stats)
            muros[eje] = nuevos
        if not es_colineal(Q, rectas11):
            raise ValueError('resto final g3 no colineal')
        stats['hojas_g3'] += 1
        return
    if modo in ('wx', 'wz'):
        u = hoja['u']
        if type(u) is not int or not (0 <= u < 11):
            raise ValueError('u inválido')
        u_cl = [mascara_valida(m) for m in hoja['u_cl']]
        if len(u_cl) != 4 or len(set(u_cl)) != 4 or set(u_cl) != particion_rectas(u, P11, rectas11):
            raise ValueError('u_cl inválido')
        Q0 = P11 - {u}
    else:
        u, u_cl, Q0 = None, None, P11

    Q = Q0
    etapas = []
    for paso in hoja['tipo']:
        if type(paso) is not list or len(paso) != 2:
            raise ValueError('etapa mal formada')
        centro, mascaras = paso
        if type(centro) is not int or centro not in Q or es_colineal(Q, rectas11):
            raise ValueError('centro inválido o Q colineal')
        clases = [mascara_valida(m) for m in mascaras]
        if len(clases) < 2 or len(set(clases)) != len(clases) or set(clases) != particion_rectas(centro, Q, rectas11):
            raise ValueError('clases inválidas')
        etapas.append((centro, clases))
        Q = Q - {centro}
    if not es_colineal(Q, rectas11):
        raise ValueError('resto final no colineal')

    k = len(etapas)
    if len(hoja['testigos']) != k - 1 or len(hoja['mult']) != k - 1:
        raise ValueError('cantidad de transiciones')
    cortes_et = [cortes_de_clases(cl) for _, cl in etapas]
    for t in range(k - 1):
        prev_c, nuev_c = cortes_et[t], cortes_et[t + 1]
        if len(hoja['testigos'][t]) != len(nuev_c) or len(hoja['mult'][t]) != len(nuev_c):
            raise ValueError('cantidad de cortes en transición')
        c_sig = etapas[t + 1][0]
        for i, (L2, U2) in enumerate(nuev_c):
            for L1, U1 in prev_c:
                if (L1 | U1) != (L2 | U2 | {c_sig}):
                    raise ValueError('identidad de conjuntos en transición')
            chequear_corte_ventana(L2, U2, prev_c, hoja['testigos'][t][i], hoja['mult'][t][i], camino, rango, stats)

    if modo == 'y':
        if any(len(hoja[c]) != k for c in ('px_tes', 'px_mult', 'pz_tes', 'pz_mult')):
            raise ValueError('cantidad de paredes y')
        vent_a, vent_b = [], []
        acc = frozenset()
        for a in a_ord:
            acc = acc | a
            vent_a.append((acc, P11 - acc))
        acc = frozenset()
        for b in b_ord:
            acc = acc | b
            vent_b.append((acc, P11 - acc))
        Q, C = P11, frozenset()
        for s, (centro, cl) in enumerate(etapas):
            Q = Q - {centro}
            C = C | {centro}
            F, G = cl[0], cl[-1]
            if (C | F | (Q - F)) != P11 or (C | G | (Q - G)) != P11:
                raise ValueError('partición P11 falló')
            chequear_corte_ventana(C, Q - F, vent_a, hoja['px_tes'][s], hoja['px_mult'][s], camino, rango, stats)
            chequear_corte_ventana(C, Q - G, vent_b, hoja['pz_tes'][s], hoja['pz_mult'][s], camino, rango, stats)
        stats['hojas_y'] += 1
    elif modo in ('x', 'z'):
        w_ord = b_ord if modo == 'x' else a_ord
        s_ord = a_ord if modo == 'x' else b_ord
        vent_w = [(K0, P11 - K0), (K0 | w_ord[0], P11 - (K0 | w_ord[0])),
                  (K0 | w_ord[0] | w_ord[1], P11 - (K0 | w_ord[0] | w_ord[1]))]
        vent_s = [(K0, P11 - K0), (K0 | s_ord[0], P11 - (K0 | s_ord[0])),
                  (K0 | s_ord[0] | s_ord[1], P11 - (K0 | s_ord[0] | s_ord[1]))]
        if len(hoja['e0_tes']) != len(cortes_et[0]) or len(hoja['e0_mult']) != len(cortes_et[0]):
            raise ValueError('cantidad de cortes e0')
        if len(hoja['pz_tes']) != k or len(hoja['pz_mult']) != k:
            raise ValueError('cantidad de paredes xz')
        for i, (L2, U2) in enumerate(cortes_et[0]):
            for L1, U1 in vent_s:
                if (L1 | U1) != (L2 | U2 | {etapas[0][0]}):
                    raise ValueError('identidad etapa 0')
            chequear_corte_ventana(L2, U2, vent_s, hoja['e0_tes'][i], hoja['e0_mult'][i], camino, rango, stats)
        Q, C = P11, frozenset()
        for s, (centro, cl) in enumerate(etapas):
            Q = Q - {centro}
            C = C | {centro}
            F = cl[0]
            if (C | F | (Q - F)) != P11:
                raise ValueError('partición P11 falló')
            chequear_corte_ventana(C, Q - F, vent_w, hoja['pz_tes'][s], hoja['pz_mult'][s], camino, rango, stats)
        stats['hojas_' + modo] += 1
    else:
        w_ord = b_ord if modo == 'wx' else a_ord
        s_ord = a_ord if modo == 'wx' else b_ord
        vent_w, vent_s = [], []
        acc = frozenset()
        for wc in w_ord:
            acc = acc | wc
            vent_w.append((acc, P11 - acc))
        acc = frozenset()
        for sc in s_ord:
            acc = acc | sc
            vent_s.append((acc, P11 - acc))
        vent_u = cortes_de_clases(u_cl)
        su = frozenset({u})
        chequear_corte_ventana(su, Q0 - u_cl[-1], vent_w, hoja['u_pz_tes'], hoja['u_pz_mult'], camino, rango, stats)
        chequear_corte_ventana(su, Q0 - u_cl[0], vent_s, hoja['u_px_tes'], hoja['u_px_mult'], camino, rango, stats)
        if len(hoja['e0_tes']) != len(cortes_et[0]) or len(hoja['e0_mult']) != len(cortes_et[0]):
            raise ValueError('cantidad de cortes e0 w3')
        if any(len(hoja[c]) != k for c in ('py_tes', 'py_mult', 'pz_tes', 'pz_mult')):
            raise ValueError('cantidad de paredes w3')
        for i, (L2, U2) in enumerate(cortes_et[0]):
            if (L2 | U2 | {etapas[0][0]}) != Q0:
                raise ValueError('identidad etapa 0 w3')
            chequear_corte_ventana(su | L2, U2, vent_s, hoja['e0_tes'][i], hoja['e0_mult'][i], camino, rango, stats)
        Q, C = Q0, frozenset()
        for s, (centro, cl) in enumerate(etapas):
            Q = Q - {centro}
            C = C | {centro}
            F, G = cl[0], cl[-1]
            if (C | F | (Q - F)) != Q0 or (C | G | (Q - G)) != Q0:
                raise ValueError('partición Q0 falló')
            chequear_corte_ventana(C, Q - F, vent_u, hoja['py_tes'][s], hoja['py_mult'][s], camino, rango, stats)
            chequear_corte_ventana(su | (Q - G), C, vent_w, hoja['pz_tes'][s], hoja['pz_mult'][s], camino, rango, stats)
        stats['hojas_' + modo] += 1


def verificar_arbol(nodo, camino, rango, geom, stats):
    if type(nodo) is not dict:
        raise ValueError('nodo no es objeto')
    if 'h' in nodo:
        if set(nodo.keys()) != {'h', 'mayor', 'menor'}:
            raise ValueError('nodo interno mal formado')
        h = nodo['h']
        if type(h) is not list or len(h) != 11 or not all(type(x) is int for x in h):
            raise ValueError('vector h inválido')
        verificar_arbol(nodo['mayor'], camino + [h], rango, geom, stats)
        verificar_arbol(nodo['menor'], camino + [[-x for x in h]], rango, geom, stats)
    else:
        stats['hojas'] += 1
        if len(camino) > stats['profundidad']:
            stats['profundidad'] = len(camino)
        verificar_hoja(nodo, camino, rango, geom, stats)


def pgl33_desde_matrices(puntos):
    idx_de = {p: i for i, p in enumerate(puntos)}
    def norm(v):
        for c in v:
            if c != 0:
                inv = 1 if c == 1 else 2
                return ((v[0]*inv) % 3, (v[1]*inv) % 3, (v[2]*inv) % 3)
        return None
    perms = set()
    filas_todas = [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a, b, c) != (0, 0, 0)]
    for f0 in puntos:
        for f1 in filas_todas:
            for f2 in filas_todas:
                det = (f0[0]*(f1[1]*f2[2] - f1[2]*f2[1])
                       - f0[1]*(f1[0]*f2[2] - f1[2]*f2[0])
                       + f0[2]*(f1[0]*f2[1] - f1[1]*f2[0])) % 3
                if det == 0:
                    continue
                img = [idx_de[norm(((f0[0]*p[0] + f0[1]*p[1] + f0[2]*p[2]) % 3,
                                    (f1[0]*p[0] + f1[1]*p[1] + f1[2]*p[2]) % 3,
                                    (f2[0]*p[0] + f2[1]*p[1] + f2[2]*p[2]) % 3))] for p in puntos]
                perms.add(tuple(img))
    return perms


def correr_archivo(ruta):
    geom = construir_pg23_independiente()
    stats = dict(arboles=0, hojas=0, hojas_y=0, hojas_x=0, hojas_z=0, hojas_wx=0, hojas_wz=0, hojas_g3=0,
                 cortes_fijos=0, cortes_ec=0, selecciones_ec=0, desig=0, profundidad=0, errores=0)
    with open(ruta) as fh:
        for n, linea in enumerate(fh, 1):
            try:
                reg = json.loads(linea)
                if reg.get('N') != 11:
                    raise ValueError('N != 11')
                orden = reg['orden']
                if type(orden) is not list or len(orden) != 11 or orden[0] != 0 or orden[1] != 10 or sorted(orden) != list(range(11)):
                    raise ValueError('orden inválido')
                rango = {p: i for i, p in enumerate(orden)}
                verificar_arbol(reg['arbol'], [], rango, geom, stats)
            except Exception as exc:
                stats['errores'] += 1
                print(f'ERROR línea {n}: {exc}')
            stats['arboles'] += 1
    nombre = ruta.split('/')[-1]
    print(f'N 11 archivo {nombre} ' + ' '.join(f'{k} {v}' for k, v in stats.items()))


def correr_lista(rutas):
    puntos, rectas13, _, _, _ = construir_pg23_independiente()
    pgl = pgl33_desde_matrices(puntos)
    assert len(pgl) == 5616
    rset = set(rectas13)
    pares = set()
    for g in pgl:
        pares.add((g[0], g[10]))
        for r in rectas13:
            assert frozenset(g[x] for x in r) in rset
    assert len(pares) == 13 * 12
    stab = [g for g in pgl if g[0] == 0 and g[10] == 10]
    assert len(stab) == 36
    vistos = []
    for ruta in rutas:
        for linea in open(ruta):
            o = tuple(json.loads(linea)['orden'])
            assert o[0] == 0 and o[1] == 10 and sorted(o) == list(range(11))
            vistos.append(o[2:])
    assert len(vistos) == len(set(vistos))
    for r in vistos:
        orb = {tuple(g[x] for x in r) for g in stab}
        assert len(orb) == 36 and min(orb) == r
    print(f'PGL(3,3) {len(pgl)} |G_0,10| {len(stab)} arboles {len(vistos)} '
          f'ordenes_cubiertos {len(vistos) * 36} completo {len(vistos) == 10080}')


if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    if sys.argv[1] == '--lista':
        correr_lista(sys.argv[2:])
    else:
        correr_archivo(sys.argv[1])
