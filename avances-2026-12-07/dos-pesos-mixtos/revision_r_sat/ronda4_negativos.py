"""Cuarta ronda, tareas 1 y 3: el caso m = 5 y los controles negativos.

Uso: python3 ronda4_negativos.py
Partes:
1. m en {5, 7}, n en {5, 7, 9, 11}: todo vector con V3 >= 1 y holgura >= 0, sin el modelo por punto.
   a) Para cada k = 1..p-1 y cada tupla de R-sat del vector corrido, arma la cuadrícula con bandas.
      Cuenta las que pasan y las que tienen un D6 en un par con banda.
   b) Control negativo: agrega una banda en modo 1 sobre un D6 sin banda (k = 0..p-1).
2. Modo 1 sin S al pie de L_{j+1}: tableros n = 5, m = 7 armados a mano desde variables de DS′.
3. Sobre la cuadrícula de cada uno de los 36 vectores (primera tupla del menor k), quita una condición por vez:
   cada unidad de U; U = {n - 3}; U = {n - 5, n - 3}; una banda de menos; una banda de más;
   bandas sin las dos verticales; bandas en las filas m - 4 y m - 3.
"""
import copy
import re
from collections import Counter
import nucleo as N
import ronda4_bandas as B


def tipo(e):
    """Tipo de un error del verificador, sin coordenadas ni cuentas."""
    return re.split(r' en \(| \[| columna| fila|:', e)[0].strip()


def lista(err):
    return sorted(Counter(tipo(e) for e in err).items())


# ---------------------------------------------------------------- 1. m = 5

def vectores(n, m):
    for C in range(1, n * m // 4 + 1):
        base = n * m - 4 * C
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                    yield H, C, V, V3


def banda_forzada(v, k, tupla, r):
    """Agrega una banda en modo 1 sobre el primer D6 sin banda de la cuadrícula r.

    El vector pasa a (H, C + 1, V - 2, V3). U suma las columnas 2j y 2j + 1.
    Devuelve (j, errores de DS″, errores del verificador) o None si no hay D6 libre.
    """
    n, m, H, C, V, V3 = v
    p = n // 2
    libres = [j for j, b in enumerate(r['sec']) if b == 'D6' and j not in r['pares'] and j < p - 1]
    if not libres or V < 2:
        return None
    j = libres[0]
    P = copy.deepcopy(r['P'])
    B.poner_banda(P, m, j)
    b = list(r['b'])
    b[j] = 1
    e_ds, _, _ = B.control_ds2(r['sol'], b, H, C + 1, V - 2, V3)
    U = set(r['U']) | {2 * j, 2 * j + 1}
    err, _ = B.mio(P, n, m, H, C + 1, V - 2, V3, U)
    return j, e_ds, err


def parte_m5():
    print('1. m = 5 y m = 7: bandas y bloques D6', flush=True)
    print('   a) cuadrículas del teorema (k = 1..p-1 bandas), sin el modelo por punto', flush=True)
    print('   b) banda forzada en modo 1 sobre un D6 sin banda (k = 0..p-1), control negativo', flush=True)
    for m in (5, 7):
        for n in (5, 7, 9, 11):
            p = n // 2
            est = Counter()
            ejemplo = None
            for H, C, V, V3 in vectores(n, m):
                v = (n, m, H, C, V, V3)
                for k in range(0, p):
                    for tupla in B.tuplas_k(*v, k):
                        try:
                            r = B.construir(*v, k, tupla, caja=False)
                        except N.Falla as e:
                            est['armado falla: %s' % e] += 1
                            continue
                        if k >= 1:
                            est['a) cuadrículas'] += 1
                            est['a) pasan' if r['ok'] else 'a) FALLAN'] += 1
                            if 'D6' in r['sec']:
                                est['a) con algún D6'] += 1
                            if any(r['sec'][j] == 'D6' for j in r['pares']):
                                est['a) con un D6 bajo banda'] += 1
                        f = banda_forzada(v, k, tupla, r)
                        if f is None:
                            continue
                        j, e_ds, err = f
                        est['b) bandas forzadas'] += 1
                        est['b) el verificador detecta' if err else 'b) el verificador acepta'] += 1
                        for e in err:
                            fila = re.search(r', (\d+)\)$', e)
                            est['b) verificador: %s, fila %s' % (tipo(e), fila.group(1) if fila else '-')] += 1
                        for e in e_ds:
                            est['b) DS″: ' + re.sub(r'par \d+: ', '', e)] += 1
                        if ejemplo is None and m == 5:
                            ejemplo = (v, k, tupla, j, err)
            print('   m %d, n %d: %s' % (m, n, dict(sorted(est.items()))), flush=True)
            if ejemplo is not None:
                v, k, tupla, j, err = ejemplo
                print('      ejemplo: %s, k %d, tupla %s, banda forzada en el par %d: %s' % (
                    v, k, tupla, j, err), flush=True)


# ---------------------------------------------------------------- 2. modo 1 sin S al pie

def sol_mano(par1, L1, R1):
    """Variables de DS′ en n = 5, m = 7, modo plano.

    Par 0: segmento S^3 con zonas de un cero. par1 = (s, h, t). L1, R1 = (ct, v, z).
    Columna libre: una terna y dos verticales.
    """
    s1, h1, t1 = par1
    F = (1, 2, 0)
    cols = [(0, 0, 1), (0, 0, 1), L1, R1, F]
    return dict(n=5, m=7, s=[3, s1], h=[0, h1], t=[0, t1], g=[0, 0],
                ct=[c[0] for c in cols], v=[c[1] for c in cols], z=[c[2] for c in cols],
                ga=[0] * 5, es=0, ew=0, gl=0)


def vector_de(sol):
    C = sum(sol['s']) + sol['es']
    H = sum(sol['h']) + sol['ew']
    V3 = sum(sol['ct']) + sum(sol['ga'])
    V = sum(sol['v']) - sum(sol['g']) - sol['es'] - sol['gl']
    return H, C, V, V3


def parte_modo1():
    print('\n2. banda en el par 0 según el pie de L_1 (n = 5, m = 7)', flush=True)
    casos = [
        ('S al pie (modo 1)', (1, 0, 0), (1, 1, 0), (1, 1, 0), {0, 1}),
        ('zona con (a, 0) al pie (modo 2)', (0, 0, 0), (1, 2, 0), (1, 1, 2), {0}),
        ('zona con (0, 0) al pie', (0, 0, 0), (1, 1, 2), (1, 1, 2), {0, 1}),
        ('S y después H al pie: (w, w)', (1, 1, 0), (1, 0, 1), (1, 0, 1), {0, 1}),
        ('S y después dos H al pie: (w, w)', (1, 2, 0), (0, 1, 1), (0, 1, 1), {0, 1}),
        ('una sola H al pie, sobre una zona', (0, 1, 0), (1, 1, 1), (1, 1, 1), {0, 1}),
    ]
    for nombre, par1, L1, R1, U in casos:
        sol = sol_mano(par1, L1, R1)
        H, C, V, V3 = vector_de(sol)
        e0 = N.control_ds(sol, H, C, V, V3)
        P = N.armar_ds(sol)
        e1, _, _ = N.verificar_reglas(P, 5, 7, H, C, V, V3, unidad=False)
        B.poner_banda(P, 7, 0)
        b = [1, 0]
        e2, U2, modos = B.control_ds2(sol, b, H, C + 1, V - 2, V3)
        err, usadas = B.mio(P, 5, 7, H, C + 1, V - 2, V3, U)
        caja = B.caja_bandas(P, 5, 7, H, C + 1, V - 2, V3, 1, U)
        print('   %s: base DS′ %s, base verificada %s; con la banda: DS″ %s, verificador con U = %s: %s; '
              'caja negra: %s' % (nombre, 'sí' if not e0 else e0, 'sí' if not e1 else e1,
                                  'sí (modo %s)' % modos.get(0) if not e2 else e2, sorted(U),
                                  'pasa, unidades %s' % sorted(usadas) if not err else err, caja), flush=True)
        for linea in N.mostrar(P).splitlines():
            print('      ' + linea)


# ---------------------------------------------------------------- 3. controles sobre los 36

def parte_36():
    print('\n3. controles negativos sobre las cuadrículas de los 36 vectores', flush=True)
    est = Counter()
    det = {}
    for v in B.VECTORES:
        n, m, H, C, V, V3 = v
        p = n // 2
        k = min(k for k in range(1, p) if B.tuplas_k(*v, k))
        tupla = B.tuplas_k(*v, k)[0]
        r = B.construir(*v, k, tupla, caja=False)
        P, U = r['P'], r['U']
        assert r['ok']

        def anotar(nombre, err):
            est[nombre + (': detecta' if err else ': NO detecta')] += 1
            det.setdefault(nombre, Counter()).update(tipo(e) for e in err)

        # unidades: quito una por vez
        for u in U:
            err, _ = B.mio(P, n, m, H, C, V, V3, set(U) - {u})
            anotar('sin la unidad de una columna de U', err)
            if err != ['pureza en (%d, %d)' % (u, m - 1)]:
                est['sin la unidad: error distinto del esperado'] += 1
        for nombre, U2 in (('U = {n - 3}', {n - 3}), ('U = {n - 5, n - 3}', {n - 5, n - 3})):
            err, _ = B.mio(P, n, m, H, C, V, V3, U2)
            anotar(nombre, err)
        # una banda de menos: sin la banda del par p - 1 - k
        P1, _, _, _ = N.armar(n, m, H, C - k, V + 2 * k, V3, tupla)
        for j in r['pares'][1:]:
            B.poner_banda(P1, m, j)
        err, _ = B.mio(P1, n, m, H, C, V, V3, set(U))
        anotar('una banda de menos', err)
        # una banda de más en el par p - 2 - k
        j0 = p - 2 - k
        if j0 >= 0:
            P2 = copy.deepcopy(P)
            B.poner_banda(P2, m, j0)
            err, _ = B.mio(P2, n, m, H, C, V, V3, set(U))
            anotar('una banda de más, mismo vector y mismo U', err)
            U3 = set(U) | {2 * j0, 2 * j0 + 1}
            err, _ = B.mio(P2, n, m, H, C + 1, V - 2, V3, U3)
            est['una banda de más con (C + 1, V - 2) y U ampliado: ' + ('pasa' if not err else 'falla')] += 1
        # bandas sin las dos verticales: R-sat de (n, m, H, C - k, V, V3)
        tu = N.tuplas_rsat(n, m, H, C - k, V, V3, dmax=None)
        if tu:
            P3, _, _, _ = N.armar(n, m, H, C - k, V, V3, tu[0])
            for j in r['pares']:
                B.poner_banda(P3, m, j)
            err, _ = B.mio(P3, n, m, H, C, V, V3, set(U))
            anotar('bandas sin las dos verticales', err)
        else:
            est['bandas sin las dos verticales: sin R-sat en (C - k, V)'] += 1
        # bandas en las filas m - 4 y m - 3
        P4, _, _, _ = N.armar(n, m, H, C - k, V + 2 * k, V3, tupla)
        for j in r['pares']:
            B.poner_banda(P4, m, j, fila=m - 4)
        err, _ = B.mio(P4, n, m, H, C, V, V3, set(U))
        anotar('bandas en las filas m - 4 y m - 3', err)
    for clave in sorted(est):
        print('   %s: %d' % (clave, est[clave]), flush=True)
    print('   tipos de error por control:', flush=True)
    for nombre in sorted(det):
        print('      %s: %s' % (nombre, sorted(det[nombre].items())), flush=True)


if __name__ == '__main__':
    parte_m5()
    parte_modo1()
    parte_36()
