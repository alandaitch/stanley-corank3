# Construcción del Teorema P (borrador de secciones, §8).
# Escrita desde el texto del borrador. No usa el código del autor.
# Entrada: n par, m, los valores k_q y V3. Salida: una solución de DS′.
# Cada paso comprueba lo que el borrador afirma. Una afirmación falsa queda en la traza.
import sys, os, random
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
from lib_seg import (construye, enfrentamiento_ok, multiconjunto, multiconjunto_M,
                     conteos, verifica, dibuja)

DESP = {'Z': 0, 'U': 2, 'G': 1, 'F': 4}


class Falla(Exception):
    """Una afirmación del borrador no vale en este caso."""


def tipo(m, s):
    E = m - 2 * s
    r = E % 3
    if r == 0:
        return 'Z'
    if r == 1:
        return 'U'
    return 'G' if s >= 1 else 'F'


def exige(cond, que):
    if not cond:
        raise Falla(que)


# ---------------------------------------------------------------------------
# Paso 1: parejas
# ---------------------------------------------------------------------------

def parejas(ks, modo='orden', rng=None):
    """Forma las parejas con igual paridad de k.
    modo 'orden': vecinos en la lista ordenada. modo 'azar': al azar."""
    out = []
    for par in (0, 1):
        lista = sorted(k for k in ks if k % 2 == par)
        exige(len(lista) % 2 == 0, 'paridad: cantidad impar de k con paridad %d' % par)
        if modo == 'azar':
            rng.shuffle(lista)
        out += [(lista[i], lista[i + 1]) for i in range(0, len(lista), 2)]
    if modo == 'azar':
        rng.shuffle(out)
    return out


def todas_parejas(ks):
    """Todas las formas distintas de armar las parejas, como multiconjuntos de pares."""
    def emparejar(lst):
        if not lst:
            yield ()
            return
        a, resto = lst[0], lst[1:]
        vistos = set()
        for i, b in enumerate(resto):
            if b in vistos:
                continue
            vistos.add(b)
            for mm in emparejar(resto[:i] + resto[i + 1:]):
                yield ((a, b),) + mm
    pares = tuple(sorted(k for k in ks if k % 2 == 0))
    impares = tuple(sorted(k for k in ks if k % 2 == 1))
    res = set()
    for m1 in emparejar(pares):
        for m2 in emparejar(impares):
            res.add(tuple(sorted(m1 + m2)))
    return sorted(res)


# ---------------------------------------------------------------------------
# Pasos 2 a 5: tipos, movidas, orden y disposición máxima
# ---------------------------------------------------------------------------

def disposicion_maxima(n, m, prs, modo='orden', rng=None, traza=None):
    """prs: lista de p parejas (k, k'). Devuelve la disposición máxima.
    modo 'azar' elige al azar donde el borrador deja libertad."""
    if traza is None:
        traza = Counter()
    p = n // 2
    S = m // 2
    exige(len(prs) == p, 'cantidad de parejas')
    s = []
    for (k1, k2) in prs:
        exige((k1 + k2) % 2 == 0, 'pareja con paridad distinta')
        si = (k1 + k2) // 2
        exige(0 <= si <= S, 'Paso 1: s fuera de [0, S]')
        s.append(si)
    # Lema de desperdicio. Usa el menor D posible: x_q máximo en cada q.
    for (k1, k2), si in zip(prs, s):
        tp = tipo(m, si)
        w = 4 if (p == 1 and tp == 'G') else DESP[tp]
        dmin = (m - 2 * k1) % 3 + (m - 2 * k2) % 3
        exige(w <= dmin, 'lema de desperdicio: w=%d > D=%d (par %s, tipo %s)' % (w, dmin, (k1, k2), tp))
        exige((dmin - w) % 3 == 0, 'lema de desperdicio: congruencia')
    W0 = sum(4 if (p == 1 and tipo(m, x) == 'G') else DESP[tipo(m, x)] for x in s)
    # M1
    while p >= 2:
        G = [i for i in range(p) if tipo(m, s[i]) == 'G']
        if len(G) < 2:
            break
        if modo == 'azar':
            i1, i2 = rng.sample(G, 2)
        else:
            i1, i2 = G[0], G[1]
        s[i1] -= 1
        s[i2] += 1
        exige(s[i1] >= 0 and s[i2] <= S, 'M1: rango')
        exige(tipo(m, s[i1]) == 'U' and tipo(m, s[i2]) == 'Z', 'M1: tipos nuevos')
        traza['M1'] += 1
    tipos = [tipo(m, x) for x in s]
    E = [m - 2 * x for x in s]
    exige(sum(1 for t in tipos if t == 'G') <= 1, 'M1: queda más de un par G')

    def orden_U(lst):
        lst = list(lst)
        if modo == 'azar':
            rng.shuffle(lst)
        return sorted(lst, key=lambda i: E[i])

    G = [i for i in range(p) if tipos[i] == 'G']
    U = [i for i in range(p) if tipos[i] == 'U']
    ZF = [i for i in range(p) if tipos[i] in 'ZF']
    if modo == 'azar':
        rng.shuffle(ZF)
    lay = {}
    if p == 1:
        orden = [0]
        lay[0] = 'F' if tipos[0] == 'G' else tipos[0]
        if tipos[0] == 'G':
            traza['p1_G_como_F'] += 1
    elif G:
        g = G[0]
        if ZF:
            orden = orden_U(U) + [g] + ZF
            traza['orden_vineta2'] += 1
        else:
            mayores = [u for u in U if E[u] > E[g]]
            if mayores:
                menores = [u for u in U if E[u] < E[g]]
                orden = orden_U(menores) + [g] + orden_U(mayores)
                traza['orden_vineta3'] += 1
                if not menores:
                    traza['orden_vineta3_G_primero'] += 1
            else:
                exige(len(U) >= 1, 'orden: par G sin U ni Z ni F con p >= 2')
                u = rng.choice(U) if modo == 'azar' else U[0]
                exige(s[u] > s[g], 'M2: s_u > s_g')
                s[g] += 1
                s[u] -= 1
                exige(s[g] <= S and s[u] >= 0, 'M2: rango')
                exige(tipo(m, s[g]) == 'Z' and tipo(m, s[u]) == 'Z', 'M2: tipos nuevos')
                traza['M2'] += 1
                tipos = [tipo(m, x) for x in s]
                E = [m - 2 * x for x in s]
                U = [i for i in range(p) if tipos[i] == 'U']
                ZF = [i for i in range(p) if tipos[i] in 'ZF']
                if modo == 'azar':
                    rng.shuffle(ZF)
                orden = orden_U(U) + ZF
    else:
        orden = orden_U(U) + ZF
    exige(sorted(orden) == list(range(p)), 'orden: no es una permutación')
    for i in range(p):
        lay.setdefault(i, tipos[i])
    # Disposición máxima, en el orden elegido
    so = [s[i] for i in orden]
    to = [lay[i] for i in orden]
    exige(to[-1] != 'G', 'orden: par G al final')
    c, v, z, g = [0] * n, [0] * n, [0] * n, [0] * p
    for k, (sk, tk) in enumerate(zip(so, to)):
        L, R = 2 * k, 2 * k + 1
        Ek = m - 2 * sk
        if tk == 'Z':
            c[L] = c[R] = Ek // 3
        elif tk == 'U':
            c[L] = c[R] = (Ek - 1) // 3
            z[L] = z[R] = 1
        elif tk == 'G':
            c[L] = c[R] = (Ek - 2) // 3
            v[L] = 1
            z[R] = 1
            g[k] = 1
        else:
            c[L] = c[R] = (Ek - 2) // 3
            z[L] = z[R] = 2
    W = sum(z)
    exige(W <= W0, 'Paso 3: las movidas subieron W')
    exige(W == sum(DESP[t] for t in to), 'Paso 2: desperdicio de la tabla')
    return dict(n=n, m=m, s=so, tipos=to, c=c, v=v, z=z, g=g, W=W, W0=W0, orden=orden)


# ---------------------------------------------------------------------------
# Pasos 6 y 7: cuenta y quita de ternas
# ---------------------------------------------------------------------------

def quita(disp, V3, traza=None):
    """Quita ternas de izquierda a derecha. Devuelve la solución de DS′."""
    if traza is None:
        traza = Counter()
    n, m = disp['n'], disp['m']
    p = n // 2
    s, to = disp['s'], disp['tipos']
    c, v, g = list(disp['c']), list(disp['v']), list(disp['g'])
    C = sum(s)
    Tmax = sum(c) + sum(g)
    Delta = n * m - 4 * C - 3 * V3
    W = disp['W']
    exige(W <= Delta, 'Paso 6: W > Delta')
    exige((Delta - W) % 3 == 0, 'Paso 6: W y Delta difieren mod 3')
    exige(Tmax - V3 == (Delta - W) // 3, 'Paso 6: cuenta de T_max')
    R = Tmax - V3
    exige(R >= 0, 'Paso 6: faltan ternas')
    if R == 0:
        traza['sin_quita'] += 1
    para = None
    for j in range(n):
        if R == 0:
            break
        while R > 0 and c[j] > 0:
            c[j] -= 1
            R -= 1
            para = (j, 'terna')
        if R > 0 and j % 2 == 1 and g[j // 2]:
            g[j // 2] = 0
            v[j - 1] -= 1
            R -= 1
            para = (j, 'colgante')
            traza['suelta_colgante'] += 1
    exige(R == 0, 'Paso 7: no alcanzan las ternas')
    if para is not None:
        j, que = para
        k = j // 2
        if to[k] == 'G' and j % 2 == 0:
            traza['quita_para_en_L_de_G'] += 1
            if v[j] == 1 and c[j] >= 1:
                traza['quita_sube_vertical'] += 1
        if to[k] == 'G' and j % 2 == 1 and que == 'terna':
            traza['quita_para_en_R_de_G_con_colgante'] += 1
    gam = [0] * n
    for k in range(p):
        gam[2 * k + 1] = g[k]
    z = [0] * n
    for k in range(p):
        for j, Ej in ((2 * k, m - 2 * s[k]), (2 * k + 1, m - 2 * s[k] + 2 * g[k])):
            z[j] = Ej - 3 * c[j] - 2 * v[j] - 3 * gam[j]
            exige(z[j] >= 0, 'Paso 7: altura negativa')
    return dict(n=n, m=m, s=list(s), h=[0] * p, t=[0] * p, g=g, c=c, v=v, z=z, gam=gam,
                es=0, ew=0, gl=0)


# ---------------------------------------------------------------------------
# Verificación de una solución
# ---------------------------------------------------------------------------

def firma(sol):
    return (sol['n'], sol['m'], tuple(sol['s']), tuple(sol['g']), tuple(sol['c']), tuple(sol['v']))


def verifica_sol(sol, C, V3):
    """Devuelve (lista de fallas, cuadrícula). Lista vacía: solución válida para todo w >= a."""
    n, m = sol['n'], sol['m']
    try:
        d = construye(sol)
    except (AssertionError, ValueError) as ex:
        return [('construye', repr(ex)[:160])], None
    f = []
    if not enfrentamiento_ok(d):
        f.append(('enfrentamiento',))
    if conteos(sol) != (0, C, 0, V3):
        f.append(('vector', conteos(sol)))
    if multiconjunto(d) != multiconjunto_M(0, C, 0, V3):
        f.append(('multiconjunto',))
    fallas, usa = verifica(n, m, d, unidades_q=())
    if fallas:
        f.append(('reglas', fallas[:4]))
    if usa:
        f.append(('usa_unidad', usa[:4]))
    return f, d


def rasgos_caso(disp, sol):
    """Rasgos de borde del caso: tipos, alturas y vecinos."""
    n, m = disp['n'], disp['m']
    p = n // 2
    r = Counter()
    s, to = disp['s'], disp['tipos']
    E = [m - 2 * x for x in s]
    if p == 1:
        r['p1'] += 1
    for k in range(p):
        if E[k] == 0:
            r['E0'] += 1
        if E[k] == 1:
            r['E1'] += 1
        if s[k] == 0:
            r['s0_' + to[k]] += 1
        if to[k] == 'G' and E[k] == 2:
            r['G_E2'] += 1
        if to[k] == 'G':
            r['G'] += 1
        if to[k] == 'F':
            r['F'] += 1
    r['ultimo_' + to[-1]] += 1
    for k in range(p - 1):
        a, b = to[k], to[k + 1]
        if a == 'G':
            r['G_seguido_' + b] += 1
            if E[k + 1] == E[k] + 1:
                r['G_seguido_de_E_mas_1'] += 1
            if b == 'U' and E[k + 1] <= E[k]:
                r['G_seguido_U_menor'] += 1
        if a == 'U' and b == 'U' and E[k + 1] == E[k]:
            r['U_U_igual_E'] += 1
        if a == 'U' and b == 'U' and E[k + 1] < E[k]:
            r['U_U_baja'] += 1
        if b == 'G':
            r['G_tras_' + a] += 1
    if any(sol['gam']) and any(sol['z'][j] >= 1 for j in range(n) if sol['gam'][j]):
        r['colgante_con_cero'] += 1
    return r


def construye_caso(n, m, ks, V3, modo='orden', rng=None, prs=None):
    """Caso completo. Devuelve (sol, disp, traza). Lanza Falla si el borrador falla."""
    traza = Counter()
    if prs is None:
        prs = parejas(ks, modo, rng)
    disp = disposicion_maxima(n, m, prs, modo, rng, traza)
    sol = quita(disp, V3, traza)
    return sol, disp, traza


if __name__ == '__main__':
    # Ejemplos de muestra
    rng = random.Random(1)
    ejemplos = [(4, 10, [2, 2, 1, 1], 6), (6, 11, [3, 1, 4, 0, 2, 2], 9), (2, 7, [1, 1], 1),
                (4, 8, [3, 1, 0, 0], 4), (6, 14, [5, 3, 2, 0, 1, 1], 12), (4, 8, [2, 2, 2, 0], 1)]
    for (n, m, ks, V3) in ejemplos:
        sol, disp, traza = construye_caso(n, m, ks, V3)
        f, d = verifica_sol(sol, sum(ks) // 2, V3)
        print((n, m, ks, V3), 'tipos', disp['tipos'], 's', disp['s'], 'W', disp['W'],
              'traza', dict(traza), 'fallas', f)
        print(dibuja(d) if d else '-')
