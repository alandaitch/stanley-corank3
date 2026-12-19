#!/usr/bin/env python3
r"""
Control numérico de auditoría para el Teorema P13-Stanley (sección C de auditoria_p13.md).
Auditoría hecha por una IA. Ningún humano revisó este código.

No importa ni copia código de control_ideales_w2.py, verificar_w2.py ni control_coordinador_w2.py.
Solo biblioteca estándar.

Qué hace:
 1. Construye PG(2,3) con la numeración de los verificadores: puntos = vectores de F_3^3
    con primera coordenada no nula igual a 1, en orden lexicográfico. Calcula las rectas
    como spans de pares de puntos (método distinto al de los verificadores). Comprueba los
    axiomas de plano proyectivo de orden 3.
 2. Lee hojas de los certificados línea por línea. Recuerda las formas h del camino.
    Cada forma vale en coordenadas lambda: lambda_k = a(o_k) - a(o_{k+1}), lambda_10 = a(o_10).
    La celda de una hoja es {lambda >= 0 : h_i . lambda >= 0 en todo el camino}.
 3. Para cada hoja busca vectores de pesos enteros positivos en la celda.
    Primero baja por el árbol una lista de vectores chicos. Si la hoja no recibe ninguno,
    busca un punto interior entero (perceptrón) y lo escala hacia abajo.
 4. Construye Gamma en N^3 según la lectura propia de las secciones 2 y 3: una pila en 3 ejes
    de los 13 puntos (12, 11, [u], pila de P11) con losas desplazadas (Teorema 1' de R).
    Comprueba ideal de orden, pureza (todo maximal de grado n-3) y conteo por grado contra
    (a) la fórmula h_t = T(t) - sum_rectas T(t-n+a(l)) + sum_puntos 3 T(t-n+a_p), y
    (b) un cálculo independiente por Tutte: T(1,x)(x-1)^3 = sum_{S generador} prod (x^{a_p}-1).
 5. Control negativo: pesos del cono raíz que violan alguna desigualdad del camino.

Uso: python3 auditoria_p13.py RUTA_test_010_g3.jsonl RUTA_p13_4.jsonl > auditoria_p13.log
"""
import json
import random
import sys
import time
from itertools import product, combinations

SEMILLA = 20261203
POR_MODO = 36          # hojas por modo
VEC_POR_HOJA = 2
SUMA_P11_MAX = 37      # con a(11), a(12) <= 4 la suma total queda <= 45
N_MAX_GAMMA = 140      # tope de n para construir Gamma en el respaldo
LINEAS_P13_4_MAX = 24  # líneas de p13_4.jsonl a leer como máximo

X, Y, Z = 0, 1, 2


# ---------------------------------------------------------------- geometría
def normalizar(v):
    for c in v:
        if c:
            inv = 1 if c == 1 else 2
            return tuple((inv * t) % 3 for t in v)
    return None


def plano():
    puntos = [v for v in product(range(3), repeat=3) if normalizar(v) == v]
    idx = {p: i for i, p in enumerate(puntos)}
    rectas = set()
    for i, j in combinations(range(len(puntos)), 2):
        p, q = puntos[i], puntos[j]
        span = set()
        for s, t in product(range(3), repeat=2):
            w = normalizar(tuple((s * a + t * b) % 3 for a, b in zip(p, q)))
            if w is not None:
                span.add(idx[w])
        rectas.add(frozenset(span))
    rectas = sorted(rectas, key=lambda r: sorted(r))
    # axiomas
    assert len(puntos) == 13 and len(rectas) == 13
    assert all(len(r) == 4 for r in rectas)
    assert all(sum(1 for r in rectas if p in r) == 4 for p in range(13))
    assert all(sum(1 for r in rectas if p in r and q in r) == 1 for p, q in combinations(range(13), 2))
    assert all(len(r & s) == 1 for r, s in combinations(rectas, 2))
    cuadrangulo = any(all(not any(set(t) <= r for r in rectas) for t in combinations(c, 3))
                      for c in combinations(range(13), 4))
    assert cuadrangulo
    assert frozenset({0, 10, 11, 12}) in rectas
    return rectas


RECTAS = plano()
P13 = frozenset(range(13))
P11 = frozenset(range(11))
K0 = frozenset({0, 10})


def colineal(Q):
    return len(Q) <= 2 or any(Q <= r for r in RECTAS)


def clases_reales(j, Q):
    return {frozenset((r & Q) - {j}) for r in RECTAS if j in r and (r & Q) - {j}}


def conj(m):
    return frozenset(p for p in range(11) if m >> p & 1)


# ---------------------------------------------------------------- vector h
def T(j):
    return (j + 2) * (j + 1) // 2 if j >= 0 else 0


def h_formula(a):
    n = sum(a)
    return [T(t) - sum(T(t - n + sum(a[p] for p in r)) for r in RECTAS)
            + sum(3 * T(t - n + a[p]) for p in range(13)) for t in range(n - 2)]


COLINEAL_MASK = [colineal(frozenset(p for p in range(13) if m >> p & 1)) for m in range(1 << 13)]


def h_tutte(a):
    """h_i = coef. de x^{n-3-i} en T(1,x); T(1,x)(x-1)^3 = sum_{S no colineal} prod_{p in S}(x^{a_p}-1)."""
    n = sum(a)
    prod_ = [None] * (1 << 13)
    prod_[0] = [1]
    total = [0] * (n + 1)
    for m in range(1, 1 << 13):
        low = (m & -m).bit_length() - 1
        base = prod_[m & (m - 1)]
        ap = a[low]
        nuevo = [0] * (len(base) + ap)
        for i, c in enumerate(base):
            if c:
                nuevo[i + ap] += c
                nuevo[i] -= c
        prod_[m] = nuevo
        if not COLINEAL_MASK[m]:
            for i, c in enumerate(nuevo):
                total[i] += c
    # dividir por (x-1)^3 (división sintética tres veces)
    poly = total[:]
    for _ in range(3):
        # poly = (x-1) q ; coeficientes de menor a mayor grado
        deg = len(poly) - 1
        q = [0] * deg
        acc = 0
        for i in range(deg, 0, -1):
            acc = poly[i] + acc
            q[i - 1] = acc
        if poly[0] + acc != 0:
            raise AssertionError('Tutte: resto no nulo')
        poly = q
    # poly = T(1,x), grado n-3
    while len(poly) < n - 2:
        poly.append(0)
    return [poly[n - 3 - i] for i in range(n - 2)]


def bases(a):
    return sum(a[p] * a[q] * a[r] for p, q, r in combinations(range(13), 3)
               if not colineal(frozenset((p, q, r))))


# ---------------------------------------------------------------- Gamma
class Invalida(Exception):
    pass


def etapas_de_hoja(hoja):
    """Lista de etapas (eje, centro, [clases], eje_L, eje_U) según la lectura propia de §2 y §3."""
    modo = hoja['modo']
    B = [conj(m) for m in hoja['B_ord']]
    A = [conj(m) for m in hoja['A_ord']]
    K11 = K0 | {11}
    K12 = K0 | {12}
    if modo == 'y':
        e = [(Z, 12, B + [K11], Y, X), (X, 11, A + [K0], Y, Z)]
        e += [(Y, c, [conj(m) for m in ms], X, Z) for c, ms in hoja['tipo']]
    elif modo == 'x':
        e = [(Z, 12, [K11] + B, X, Y), (X, 11, [K0] + A, Z, Y)]
        e += [(X, c, [conj(m) for m in ms], Z, Y) for c, ms in hoja['tipo']]
    elif modo == 'z':
        e = [(X, 11, [K12] + A, Z, Y), (Z, 12, [K0] + B, X, Y)]
        e += [(Z, c, [conj(m) for m in ms], X, Y) for c, ms in hoja['tipo']]
    elif modo == 'wx':
        e = [(Z, 12, B + [K11], Y, X), (X, 11, A + [K0], Y, Z),
             (Y, hoja['u'], [conj(m) for m in hoja['u_cl']], X, Z)]
        e += [(X, c, [conj(m) for m in ms], Y, Z) for c, ms in hoja['tipo']]
    elif modo == 'wz':
        e = [(X, 11, A + [K12], Y, Z), (Z, 12, B + [K0], Y, X),
             (Y, hoja['u'], [conj(m) for m in hoja['u_cl']], Z, X)]
        e += [(Z, c, [conj(m) for m in ms], Y, X) for c, ms in hoja['tipo']]
    elif modo == 'g3':
        e = [(Z, 12, B + [K11], Y, X), (X, 11, A + [K0], Y, Z)]
        ejes = {'x': X, 'y': Y, 'z': Z}
        for ax, c, ms in hoja['etapas']:
            g = ejes[ax]
            e.append((g, c, [conj(m) for m in ms], (g + 1) % 3, (g + 2) % 3))
    else:
        raise Invalida('modo desconocido ' + str(modo))
    return e


def validar_geometria(etapas):
    Q = P13
    for ax, c, cl, eL, eU in etapas:
        if {ax, eL, eU} != {0, 1, 2}:
            raise Invalida('ejes')
        if c not in Q or colineal(Q):
            raise Invalida('centro fuera de Q o Q colineal')
        if len(cl) < 2 or len(set(cl)) != len(cl) or set(cl) != clases_reales(c, Q):
            raise Invalida('clases no son las rectas por el centro')
        Q = Q - {c}
    if not colineal(Q):
        raise Invalida('resto final no colineal')


def construir_gamma(etapas, a):
    G = set()
    sh = [0, 0, 0]
    for ax, c, cl, eL, eU in etapas:
        w = [sum(a[p] for p in C) for C in cl]
        tot = sum(w)
        rect = []
        acc = 0
        for wi in w[:-1]:
            acc += wi
            rect.append((acc, tot - acc))
        maxL = max(l for l, _ in rect)
        for l in range(maxL):
            umax = max(u for L, u in rect if L > l)
            for u in range(umax):
                for t in range(a[c]):
                    p = [0, 0, 0]
                    p[ax] = sh[ax] + t
                    p[eL] = sh[eL] + l
                    p[eU] = sh[eU] + u
                    p = tuple(p)
                    if p in G:
                        raise Invalida('losas superpuestas')
                    G.add(p)
        sh[ax] += a[c]
    return G


def controlar_gamma(G, a):
    n = sum(a)
    for p in G:
        for i in range(3):
            if p[i] > 0:
                q = list(p)
                q[i] -= 1
                if tuple(q) not in G:
                    return 'no es ideal'
    for p in G:
        maximal = True
        for i in range(3):
            q = list(p)
            q[i] += 1
            if tuple(q) in G:
                maximal = False
                break
        if maximal and sum(p) != n - 3:
            return 'maximal de grado %d != %d' % (sum(p), n - 3)
    cuenta = [0] * (n - 2)
    for p in G:
        d = sum(p)
        if d > n - 3:
            return 'grado mayor que n-3'
        cuenta[d] += 1
    hf = h_formula(a)
    if cuenta != hf:
        return 'conteo distinto de la fórmula'
    return None


# ---------------------------------------------------------------- pesos
def candidatos_chicos(smax):
    """Sucesiones a_0 >= ... >= a_10 >= 1 con suma <= smax, como tuplas lambda."""
    out = []
    def gen(pref, resto, tope):
        k = len(pref)
        if k == 11:
            lam = tuple(pref[i] - pref[i + 1] for i in range(10)) + (pref[10],)
            out.append(lam)
            return
        faltan = 11 - k - 1
        for v in range(min(tope, resto - faltan), 0, -1):
            gen(pref + [v], resto - v, v)
    gen([], smax, smax)
    return out


def dot(h, v):
    return sum(x * y for x, y in zip(h, v))


def en_celda(lam, camino):
    return all(x >= 0 for x in lam) and lam[10] >= 1 and all(dot(h, lam) >= 0 for h in camino)


def interior_perceptron(camino, iters=400000):
    restr = [list(h) for h in camino] + [[1 if i == k else 0 for i in range(11)] for k in range(11)]
    lam = [1] * 11
    for _ in range(iters):
        viol = None
        for v in restr:
            if dot(v, lam) <= 0:
                viol = v
                break
        if viol is None:
            return lam
        for i in range(11):
            lam[i] += viol[i]
    return None


def pesos_respaldo(camino, rng, cuantos):
    lam = interior_perceptron(camino)
    if lam is None:
        return []
    s = sum(lam)
    out = []
    for objetivo in range(11, 4000):
        mu = [max(0, round(x * objetivo / s)) for x in lam]
        if mu[10] == 0:
            mu[10] = 1
        mu = tuple(mu)
        if mu not in out and en_celda(mu, camino):
            out.append(mu)
            if len(out) >= cuantos:
                break
    if not out:
        out = [tuple(lam)]
    return out


def pesos_de(lam, orden, a11, a12):
    a = [0] * 13
    acc = 0
    for k in range(10, -1, -1):
        acc += lam[k]
        a[orden[k]] = acc
    a[11], a[12] = a11, a12
    return a


# ---------------------------------------------------------------- recorrido
def recorrer(nodo, cands, camino, salida):
    if 'h' in nodo:
        h = nodo['h']
        mayor, menor = [], []
        for c in cands:
            d = dot(h, c)
            if d >= 0:
                mayor.append(c)
            if d <= 0:
                menor.append(c)
        camino.append(tuple(h))
        recorrer(nodo['mayor'], mayor, camino, salida)
        camino.pop()
        camino.append(tuple(-x for x in h))
        recorrer(nodo['menor'], menor, camino, salida)
        camino.pop()
    else:
        salida.append((nodo, tuple(camino), cands))


def hojas_de_linea(linea, cands):
    obj = json.loads(linea)
    assert obj['N'] == 11
    orden = obj['orden']
    salida = []
    recorrer(obj['arbol'], cands, [], salida)
    return orden, salida


# ---------------------------------------------------------------- principal
def auditar_hoja(hoja, camino, cands, orden, rng, stats, negativos, todos):
    modo = hoja['modo']
    etapas = etapas_de_hoja(hoja)
    validar_geometria(etapas)
    elegidos = rng.sample(cands, min(VEC_POR_HOJA, len(cands)))
    origen = 'chico'
    if len(elegidos) < VEC_POR_HOJA:
        extra = pesos_respaldo(camino, rng, VEC_POR_HOJA)
        extra = [e for e in extra if e not in elegidos]
        elegidos += extra[:VEC_POR_HOJA - len(elegidos)]
        origen = 'respaldo'
        stats[modo]['respaldo'] += 1
    if len(elegidos) < VEC_POR_HOJA:
        stats[modo]['sin_pesos'] += 1
        print('  AVISO hoja %s sin %d vectores (tiene %d)' % (modo, VEC_POR_HOJA, len(elegidos)))
    hechos = 0
    for lam in elegidos:
        assert en_celda(lam, camino), 'vector fuera de la celda'
        a = pesos_de(lam, orden, rng.randint(1, 4), rng.randint(1, 4))
        n = sum(a)
        if n > N_MAX_GAMMA:
            stats[modo]['n_grande'] += 1
            print('  AVISO n=%d > %d, se omite Gamma' % (n, N_MAX_GAMMA))
            continue
        G = construir_gamma(etapas, a)
        err = controlar_gamma(G, a)
        ht = h_tutte(a)
        hf = h_formula(a)
        if ht != hf:
            err = (err or '') + ' | Tutte distinto de la fórmula'
        if len(G) != bases(a):
            err = (err or '') + ' | |Gamma| distinto de #bases'
        st = stats[modo]
        hechos += 1
        st['vectores'] += 1
        st['nmin'] = min(st['nmin'], n)
        st['nmax'] = max(st['nmax'], n)
        st['suma_total'] += n
        if err:
            st['fallas'] += 1
            print('  FALLA modo %s orden %s a=%s: %s' % (modo, orden, a, err))
        else:
            st['ok'] += 1
        if origen == 'chico' and n <= 45:
            st['n<=45'] += 1
    # control negativo: un vector del cono raíz que viola el camino
    if negativos is not None and len(negativos['hechos']) < negativos['tope'] and camino:
        malos = [c for c in rng.sample(todos, min(400, len(todos))) if not en_celda(c, camino)]
        if malos:
            lam = malos[0]
            a = pesos_de(lam, orden, rng.randint(1, 4), rng.randint(1, 4))
            try:
                G = construir_gamma(etapas, a)
                err = controlar_gamma(G, a)
            except Invalida as e:
                err = str(e)
            negativos['hechos'].append((modo, err))
    return hechos


def main():
    t0 = time.process_time()
    rng = random.Random(SEMILLA)
    print('Auditoría P13: control numérico propio (auditoria_p13.py)')
    print('PG(2,3): 13 puntos, 13 rectas de 4 puntos, axiomas de plano proyectivo de orden 3: OK')
    print('Rectas (numeración de los verificadores):', [sorted(r) for r in RECTAS])
    B_other = sorted(sorted(r - {12}) for r in RECTAS if 12 in r and 11 not in r)
    A_other = sorted(sorted(r - {11}) for r in RECTAS if 11 in r and 12 not in r)
    print('B_OTHER', B_other, 'A_OTHER', A_other)
    cands = candidatos_chicos(SUMA_P11_MAX)
    print('vectores chicos de P11 (orden no creciente, suma <= %d): %d' % (SUMA_P11_MAX, len(cands)))
    modos = ['y', 'x', 'z', 'g3', 'wx', 'wz']
    stats = {m: dict(hojas=0, vistas=0, vectores=0, ok=0, fallas=0, respaldo=0, sin_pesos=0, n_grande=0,
                     nmin=10 ** 9, nmax=0, suma_total=0, **{'n<=45': 0}) for m in modos}
    negativos = {'hechos': [], 'tope': 60}
    errores_geo = 0

    def procesar(lista_hojas, orden, quiero, etiqueta):
        nonlocal errores_geo
        por_modo = {}
        for hoja, camino, cs in lista_hojas:
            por_modo.setdefault(hoja['modo'], []).append((hoja, camino, cs))
        for m in quiero:
            disp = por_modo.get(m, [])
            falta = POR_MODO - stats[m]['hojas']
            if falta <= 0 or not disp:
                continue
            # Orden al azar sin sesgo. Una hoja cuenta como completa si se construyeron
            # VEC_POR_HOJA conjuntos Gamma (n <= N_MAX_GAMMA). Se sigue hasta POR_MODO completas.
            elegidas = rng.sample(disp, len(disp))
            vistas = 0
            for hoja, camino, cs in elegidas:
                if stats[m]['hojas'] >= POR_MODO:
                    break
                vistas += 1
                hechos = 0
                try:
                    hechos = auditar_hoja(hoja, list(camino), cs, orden, rng, stats, negativos, cands)
                except Invalida as e:
                    errores_geo += 1
                    print('  FALLA geométrica modo %s: %s' % (m, e))
                stats[m]['vistas'] += 1
                if hechos >= VEC_POR_HOJA:
                    stats[m]['hojas'] += 1
            print('%s orden %s modo %s: %d hojas disponibles, vistas %d, completas acumuladas %d' % (
                etiqueta, orden, m, len(disp), vistas, stats[m]['hojas']))

    sys.setrecursionlimit(20000)
    ruta1, ruta2 = sys.argv[1], sys.argv[2]
    with open(ruta1) as fh:
        for linea in fh:
            orden, hojas = hojas_de_linea(linea, cands)
            cuenta = {}
            for hj, _, _ in hojas:
                cuenta[hj['modo']] = cuenta.get(hj['modo'], 0) + 1
            print('test_010_g3: orden', orden, 'hojas', len(hojas), 'por modo', cuenta)
            con = sum(1 for _, _, cs in hojas if cs)
            print('  hojas con algún vector chico: %d de %d' % (con, len(hojas)))
            procesar(hojas, orden, ['y', 'x', 'z', 'g3'], 'test_010_g3')
    with open(ruta2) as fh:
        for nl, linea in enumerate(fh):
            if nl >= LINEAS_P13_4_MAX or (stats['wx']['hojas'] >= POR_MODO and stats['wz']['hojas'] >= POR_MODO):
                break
            orden, hojas = hojas_de_linea(linea, cands)
            cuenta = {}
            for hj, _, _ in hojas:
                cuenta[hj['modo']] = cuenta.get(hj['modo'], 0) + 1
            print('p13_4 línea %d: orden %s hojas %d por modo %s' % (nl + 1, orden, len(hojas), cuenta))
            procesar(hojas, orden, ['wx', 'wz'], 'p13_4')
            del hojas
    print()
    print('RESUMEN POR MODO')
    print('modo hojas_completas vectores ok fallas hojas_con_respaldo sin_pesos n_omitidos n_min n_max n_medio vectores_chicos(n<=45)')
    tot_v = tot_ok = tot_f = 0
    for m in modos:
        s = stats[m]
        media = s['suma_total'] / s['vectores'] if s['vectores'] else 0
        print('%-3s %5d %8d %5d %6d %18d %9d %10d %5s %5s %7.1f %d' % (
            m, s['hojas'], s['vectores'], s['ok'], s['fallas'], s['respaldo'], s['sin_pesos'], s['n_grande'],
            s['nmin'] if s['vectores'] else '-', s['nmax'] if s['vectores'] else '-', media, s['n<=45']))
        tot_v += s['vectores']
        tot_ok += s['ok']
        tot_f += s['fallas']
    print('TOTAL vectores %d ok %d fallas %d fallas_geometricas %d' % (tot_v, tot_ok, tot_f, errores_geo))
    neg = negativos['hechos']
    rech = sum(1 for _, e in neg if e)
    print('hojas vistas por modo:', {m: stats[m]['vistas'] for m in modos})
    print('CONTROL NEGATIVO: %d vectores fuera de la celda; Gamma inválido en %d (%s)' % (
        len(neg), rech, ', '.join(sorted({e for _, e in neg if e}))))
    print('CPU %.1f s' % (time.process_time() - t0))


if __name__ == '__main__':
    main()
