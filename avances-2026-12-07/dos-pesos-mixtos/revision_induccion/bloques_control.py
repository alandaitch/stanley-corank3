"""Controla con mi verificador los testigos de segmentos/bloques.py.

Lee el archivo gzip que escribe `bloques.py base m archivo`. Cada línea es
'n,m,H3,C,H,V;fila 0;...;fila m-1', con la fila 0 arriba y celdas en 0..4.
Controla cada testigo con nucleo.verifica_texto: alturas, (R1) a (R5), (R3') y conteo.
Hace los controles de nucleo.verifica columna por columna, con un caché. El modo igual
compara los dos verificadores en líneas sanas y con celdas cambiadas al azar.
Un eje partido tiene la forma 'n,m,H3,C,H,V;eje:m1,q1,q2;filas de la 1;filas de la 2',
con la fila 0 arriba en cada cuadrícula. Lo controla nucleo.verifica_partido, con
sigma = 0: reglas sin unidades en cada cuadrícula, columnas de los 2w de abajo,
hipótesis del Lema 3 de TRES_MAS_UNO y conteo conjunto. Informa cada eje partido.
Enumera R_m(n) con mi región, para 4 <= n <= 2m + 3. Guarda claves enteras en arreglos.
Exige un testigo aprobado para cada vector de mi región, salvo los excluidos.
Para cada excluido informa si está en mi región y si tiene testigo.
No usa código de segmentos/.

Uso:
  python3 bloques_control.py m testigos.gz [n=a-b] [n,m,H3,C,H,V ...]
      Los vectores dados quedan excluidos. Con n=a-b, controla solo a <= n <= b:
      salta los testigos de otros n y enumera la región solo en ese rango.
  python3 bloques_control.py junta m registro ...
      Junta los registros de varios rangos. Exige cada n de 4 a 2m + 3 una sola vez.
  python3 bloques_control.py negativo m testigos.gz [n=a-b]   (tres archivos dañados a propósito)
  python3 bloques_control.py negativo_eje m testigos.gz   (ejes partidos dañados a propósito)
  python3 bloques_control.py igual m testigos.gz k   (verifica_texto contra verifica en k líneas)
"""
import gzip
import random
import sys
import time
from array import array

import numpy as np

import nucleo as nu

h3 = nu.h3_por_tabla()      # una tabla por (n, m); da lo mismo que nu.h3max_dp


def controlar(m, lineas, voz=True, excluir=(), rango=None):
    """Devuelve (ok, resumen). lineas: iterable de líneas del archivo de testigos.
    excluir: vectores que no piden testigo. rango: (a, b) o None para 4 <= n <= 2m + 3.
    Guarda claves enteras en arreglos, no conjuntos de tuplas: usa poca memoria."""
    t0 = time.time()
    excluir = set(excluir)
    a, b = rango or (4, 2 * m + 3)
    ns = range(max(a, 4), min(b, 2 * m + 3) + 1)
    claves_n = {n: array('q') for n in ns}
    leidas, malos, otros, partidos = 0, [], 0, []
    cache = set()             # columnas aprobadas por nucleo.verifica_texto
    for linea in lineas:
        if rango is not None:
            try:
                n0 = int(linea.split(',', 1)[0])
            except ValueError:
                n0 = None
            if n0 is not None and n0 not in claves_n and 4 <= n0 <= 2 * m + 3:
                otros += 1
                continue
        leidas += 1
        try:
            cab, *filas = linea.strip().split(';')
            v = tuple(int(x) for x in cab.split(','))
            assert len(v) == 6 and v[1] == m and v[0] in claves_n, ('formato', v)
            eje = None
            if filas and filas[0].startswith('eje:'):
                eje = tuple(int(x) for x in filas[0][4:].split(','))
                assert len(eje) == 3, ('formato del eje', v)
                filas = filas[1:]
            assert len(filas) == m, ('formato', v)
            if eje is None:
                nu.verifica_texto(v[0], m, filas, v, cache)
            else:
                grilla = [[nu.DE_ENTERO[int(c)] for c in fila] for fila in filas]
                m1, q1, q2 = eje
                nu.verifica_partido(v[0], m, m1, q1, q2, grilla[:m1], grilla[m1:], v)
                partidos.append((v, eje))
        except (AssertionError, KeyError, ValueError) as e:
            malos.append((linea[:40], repr(e)[:120]))
            continue
        claves_n[v[0]].append(nu.clave(v))
    aprobados, repetidos = {}, 0
    for n in ns:
        A = np.frombuffer(claves_n[n], dtype=np.int64).copy() if len(claves_n[n]) else np.zeros(0, np.int64)
        claves_n[n] = None
        A.sort()
        if len(A) > 1:
            dif = A[1:] != A[:-1]
            rep = len(A) - 1 - int(dif.sum())
            if rep:
                A = A[np.concatenate(([True], dif))]
            repetidos += rep
        aprobados[n] = A
    if voz:
        en = f' n={ns[0]}-{ns[-1]}' if rango is not None else ''
        print(f'm={m}{en}: {leidas} testigos leídos, {leidas - len(malos)} aprobados por mi verificador, '
              f'{len(malos)} rechazados, {repetidos} repetidos' +
              (f'; {otros} saltados por estar fuera del rango' if rango is not None else '') +
              f' ({time.time() - t0:.0f} s)', flush=True)
        for x, e in malos[:10]:
            print('  rechazado', x, e, flush=True)
        for v, (m1, q1, q2) in partidos:
            print(f'eje partido {v}: m1 = {m1}, q1 = {q1}, q2 = {q2}, sigma = 0; '
                  f'aprobado por mi verificador', flush=True)
    ex = np.array(sorted(nu.clave(v) for v in excluir), dtype=np.int64)
    total, faltan_total, fuera_total, excl_en = 0, 0, 0, 0
    informe = {}
    for n in ns:
        R = np.fromiter((nu.clave(v) for v in nu.region_iter(n, m, h3)), dtype=np.int64)
        R.sort()
        assert len(R) < 2 or bool((R[1:] != R[:-1]).all()), ('vector repetido en mi región', n)
        Au = aprobados[n]
        en_A = dentro(R, Au)          # R y Au ordenados, sin repetidos
        con = int(en_A.sum())
        sin = R[~en_A]
        del en_A
        en_ex = dentro(sin, ex)
        excl_n = int(en_ex.sum())
        faltan = sin[~en_ex]
        fuera = Au[~dentro(Au, R)]
        for v in excluir:
            if v[0] == n:
                k = np.array([nu.clave(v)], dtype=np.int64)
                informe[v] = (bool(dentro(k, R)[0]), bool(dentro(k, Au)[0]))
        total += len(R)
        faltan_total += len(faltan)
        fuera_total += len(fuera)
        excl_en += excl_n
        if voz:
            print(f'm={m} n={n}: {len(R)} vectores en mi región, {con} con testigo aprobado, '
                  f'{len(faltan)} sin testigo' + (f', {excl_n} excluido sin testigo' if excl_n else '') +
                  f'; {len(fuera)} testigos fuera de mi región ({time.time() - t0:.0f} s)', flush=True)
            for k in faltan[:5]:
                print('  sin testigo', nu.de_clave(k), flush=True)
            for k in fuera[:5]:
                print('  fuera de mi región', nu.de_clave(k), flush=True)
    for v in sorted(excluir):
        if rango is not None and v[0] not in aprobados:
            continue
        en, con = informe.get(v, (False, False))
        if voz:
            print(f'excluido {v}: en mi región: {"sí" if en else "no"}; '
                  f'con testigo: {"sí" if con else "no"}', flush=True)
    ok = not malos and not faltan_total and not fuera_total
    resumen = (f'{total} vectores en mi región; {leidas - len(malos)} testigos aprobados; ' +
               (f'todos con testigo aprobado, con su conteo, salvo {excl_en} excluidos sin testigo' if ok else
                f'{faltan_total} sin testigo, {len(malos)} testigos rechazados, {fuera_total} fuera de la región'))
    if voz:
        print(f'm={m}: {resumen}', flush=True)
    return ok, resumen


def dentro(x, y):
    """Para x e y ordenados, sin repetidos: un arreglo booleano que dice si x[i] está en y."""
    if len(y) == 0 or len(x) == 0:
        return np.zeros(len(x), dtype=bool)
    p = np.searchsorted(y, x)
    np.minimum(p, len(y) - 1, out=p)
    return y[p] == x


def junta(m, registros):
    """Junta los registros de varios rangos de n. Exige cada n de 4 a 2m + 3 una sola vez."""
    import re
    por_n, cab, excl = {}, [], []
    pat_n = re.compile(rf'^m={m} n=(\d+): (\d+) vectores en mi región, (\d+) con testigo aprobado, '
                       rf'(\d+) sin testigo(?:, (\d+) excluido sin testigo)?; (\d+) testigos fuera de mi región')
    pat_c = re.compile(rf'^m={m} n=(\d+)-(\d+): (\d+) testigos leídos, (\d+) aprobados por mi verificador, '
                       rf'(\d+) rechazados, (\d+) repetidos')
    for r in registros:
        with open(r, encoding='utf-8') as f:
            for linea in f:
                x = pat_n.match(linea)
                if x:
                    n = int(x.group(1))
                    assert n not in por_n, ('n repetido', n)
                    por_n[n] = [int(g or 0) for g in x.groups()[1:]]
                    continue
                x = pat_c.match(linea)
                if x:
                    cab.append([int(g) for g in x.groups()])
                    continue
                if linea.startswith('excluido ') or linea.startswith('eje partido '):
                    excl.append(linea.strip())
    ns = list(range(4, 2 * m + 4))
    assert sorted(por_n) == ns, ('faltan valores de n', sorted(set(ns) - set(por_n)))
    rangos = sorted((a, b) for a, b, *_ in cab)
    cubiertos = [n for a, b in rangos for n in range(a, b + 1)]
    assert sorted(cubiertos) == ns, ('los rangos no cubren 4 <= n <= 2m + 3 una sola vez', rangos)
    leidas = sum(c[2] for c in cab)
    aprob = sum(c[3] for c in cab)
    rech = sum(c[4] for c in cab)
    rep = sum(c[5] for c in cab)
    region = sum(x[0] for x in por_n.values())
    con = sum(x[1] for x in por_n.values())
    faltan = sum(x[2] for x in por_n.values())
    excl_n = sum(x[3] for x in por_n.values())
    fuera = sum(x[4] for x in por_n.values())
    print(f'm={m}: {len(registros)} registros; rangos {rangos}', flush=True)
    print(f'm={m}: {leidas} testigos leídos, {aprob} aprobados por mi verificador, {rech} rechazados, '
          f'{rep} repetidos', flush=True)
    for e in excl:
        print(e, flush=True)
    ok = rech == 0 and faltan == 0 and fuera == 0 and aprob == con
    print(f'm={m}: {region} vectores en mi región; {aprob} testigos aprobados; ' +
          (f'todos con testigo aprobado, con su conteo, salvo {excl_n} excluidos sin testigo' if ok else
           f'{faltan} sin testigo, {rech} rechazados, {fuera} fuera de la región'), flush=True)
    return ok


def negativo_eje(m, archivo):
    """Daña los ejes partidos del archivo. Cada daño debe ser rechazado."""
    # Una cuadrícula con (R3'): la relajada la acepta y la estricta no.
    g = [[nu.W_, nu.W_, nu.CERO, nu.CERO]]
    nu.verifica(4, 1, g)
    try:
        nu.verifica_estricta(4, 1, g)
        raise SystemExit('negativo_eje: la estricta aceptó una unidad (R3\')')
    except AssertionError:
        print('negativo_eje: una w abajo sin 0 a la derecha usa (R3\'): la estricta la rechaza', flush=True)
    vistos = 0
    with gzip.open(archivo, 'rt') as f:
        for linea in f:
            if ';eje:' not in linea:
                continue
            cab, eje, *filas = linea.strip().split(';')
            v = tuple(int(x) for x in cab.split(','))
            n = v[0]
            m1, q1, q2 = (int(x) for x in eje[4:].split(','))
            grilla = [[nu.DE_ENTERO[int(c)] for c in fila] for fila in filas]
            nu.verifica_partido(n, m, m1, q1, q2, grilla[:m1], grilla[m1:], v)
            danos = {
                'q1 = floor(n/3) + 1': (m1, n // 3 + 1, q2, grilla),
                'q2 = floor(n/3)': (m1, q1, n // 3, grilla),
                'q1 - 1': (m1, q1 - 1, q2, grilla),
                'm1 + 1': (m1 + 1, q1, q2, grilla),
                'sigma = 2': None,
                'vector con H + 1': None,
            }
            for nombre, d in danos.items():
                try:
                    if nombre == 'sigma = 2':
                        S1, S2 = nu.verifica_partido(n, m, m1, q1, q2, grilla[:m1], grilla[m1:], v)
                        if not S2:
                            print(f'negativo_eje {v}: sigma = 2 no cambia nada, pues la cuadrícula 2 '
                                  f'no tiene 2w abajo', flush=True)
                            continue
                        nu.verifica_partido(n, m, m1, q1, q2, grilla[:m1], grilla[m1:], v, sigma=2)
                    elif nombre == 'vector con H + 1':
                        w = v[:4] + (v[4] + 1, v[5])
                        nu.verifica_partido(n, m, m1, q1, q2, grilla[:m1], grilla[m1:], w)
                    else:
                        a, b, c, gg = d
                        nu.verifica_partido(n, m, a, b, c, gg[:a], gg[a:], v)
                    raise SystemExit(f'negativo_eje {v}: no detectó {nombre}')
                except AssertionError as e:
                    print(f'negativo_eje {v}: {nombre}: rechazado ({repr(e)[:70]})', flush=True)
            # Con q2 = 0, el Lema 3 de TRES_MAS_UNO vale para todo Q simple de rango tres.
            try:
                nu.verifica_partido(n, m, m1, q1, 0, grilla[:m1], grilla[m1:], v)
                print(f'negativo_eje {v}: con q2 = 0 también pasa: sirve para todo Q', flush=True)
            except AssertionError as e:
                print(f'negativo_eje {v}: con q2 = 0 no pasa ({repr(e)[:70]})', flush=True)
            vistos += 1
    print(f'negativo_eje m={m}: {vistos} ejes partidos aprobados sanos y rechazados con cada daño', flush=True)


def igual(m, archivo, k, semilla=5):
    """verifica_texto contra verifica. Toma k líneas al azar, por reservorio. Cada línea sana
    debe pasar los dos, con conteo. Después cambia celdas al azar: una, dos o tres.
    Sin conteo, los dos verificadores deben dar el mismo veredicto. El caché es uno solo."""
    t0 = time.time()
    rng = random.Random(semilla)
    elegidas, vistas = [], 0
    with gzip.open(archivo, 'rt') as f:
        for linea in f:
            if ';eje:' in linea:
                continue
            vistas += 1
            if len(elegidas) < k:
                elegidas.append(linea)
            else:
                j = rng.randrange(vistas)
                if j < k:
                    elegidas[j] = linea
    cache = set()
    sanas, cambios, ambos_si, ambos_no, distintos = 0, 0, 0, 0, []

    def veredicto(func):
        try:
            func()
            return True
        except (AssertionError, KeyError, ValueError):
            return False

    for linea in elegidas:
        cab, *filas = linea.strip().split(';')
        v = tuple(int(x) for x in cab.split(','))
        n = v[0]
        grilla = [[nu.DE_ENTERO[int(c)] for c in fila] for fila in filas]
        nu.verifica(n, m, grilla, v)
        nu.verifica_texto(n, m, filas, v, cache)
        sanas += 1
        for _ in range(6):
            nuevas = [list(f) for f in filas]
            for _ in range(rng.choice((1, 1, 2, 3))):
                i, j = rng.randrange(m), rng.randrange(n)
                nuevas[i][j] = rng.choice([c for c in '01234' if c != nuevas[i][j]])
            nuevas = [''.join(f) for f in nuevas]
            g2 = [[nu.DE_ENTERO[int(c)] for c in fila] for fila in nuevas]
            a = veredicto(lambda: nu.verifica(n, m, g2))
            b = veredicto(lambda: nu.verifica_texto(n, m, nuevas, None, cache))
            cambios += 1
            if a != b:
                distintos.append((v, nuevas, a, b))
            elif a:
                ambos_si += 1
            else:
                ambos_no += 1
    print(f'igual m={m}: {sanas} líneas sanas de {vistas}: las dos versiones las aprueban con conteo; '
          f'{cambios} cuadrículas con celdas cambiadas: {ambos_si} aprobadas por las dos, '
          f'{ambos_no} rechazadas por las dos, {len(distintos)} con veredictos distintos; '
          f'{len(cache)} columnas en el caché ({time.time() - t0:.0f} s)', flush=True)
    for x in distintos[:5]:
        print('  distinto', x, flush=True)
    return not distintos


def leer(archivo, rango=None):
    """Las líneas del archivo; con rango (a, b), solo las de a <= n <= b."""
    with gzip.open(archivo, 'rt') as f:
        if rango is None:
            return f.readlines()
        return [x for x in f if rango[0] <= int(x.split(',', 1)[0]) <= rango[1]]


def negativo(m, archivo, rango=None):
    """Tres daños: una celda prohibida, una línea borrada y un conteo cambiado."""
    lineas = leer(archivo, rango)
    ok, _ = controlar(m, lineas, voz=False, rango=rango)
    assert ok, 'el archivo sano debe pasar'
    # 1. la celda de abajo a la izquierda pasa a w + a: (R5) la prohíbe
    cab, *filas = lineas[0].strip().split(';')
    filas[-1] = '3' + filas[-1][1:]
    d1 = [';'.join([cab] + filas) + '\n'] + lineas[1:]
    # 2. falta la última línea
    d2 = lineas[:-1]
    # 3. el vector de la primera línea suma una celda w que no está
    v = [int(x) for x in cab.split(',')]
    v[4] += 1
    d3 = [';'.join([','.join(map(str, v))] + lineas[0].strip().split(';')[1:]) + '\n'] + lineas[1:]
    for nombre, d in (('celda prohibida', d1), ('línea borrada', d2), ('conteo cambiado', d3)):
        ok, resumen = controlar(m, d, voz=False, rango=rango)
        assert not ok, nombre
        print(f'negativo m={m}, {nombre}: detectado ({resumen})', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'negativo':
        rg = tuple(int(x) for x in sys.argv[4][2:].split('-')) if len(sys.argv) > 4 else None
        negativo(int(sys.argv[2]), sys.argv[3], rg)
    elif sys.argv[1] == 'negativo_eje':
        negativo_eje(int(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == 'igual':
        sys.exit(0 if igual(int(sys.argv[2]), sys.argv[3], int(sys.argv[4])) else 1)
    elif sys.argv[1] == 'junta':
        sys.exit(0 if junta(int(sys.argv[2]), sys.argv[3:]) else 1)
    else:
        resto = sys.argv[3:]
        rango = None
        if resto and resto[0].startswith('n='):
            a, b = resto.pop(0)[2:].split('-')
            rango = (int(a), int(b))
        excl = [tuple(int(x) for x in a.split(',')) for a in resto]
        with gzip.open(sys.argv[2], 'rt') as f:
            ok, _ = controlar(int(sys.argv[1]), f, excluir=excl, rango=rango)
        sys.exit(0 if ok else 1)
