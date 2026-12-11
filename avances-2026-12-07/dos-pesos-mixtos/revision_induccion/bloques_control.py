"""Controla con mi verificador los testigos de segmentos/bloques.py.

Lee el archivo gzip que escribe `bloques.py base m archivo`. Cada línea es
'n,m,H3,C,H,V;fila 0;...;fila m-1', con la fila 0 arriba y celdas en 0..4.
Controla cada testigo con nucleo.verifica: alturas, (R1) a (R5), (R3') y conteo.
Enumera R_m(n) con mi región, para 4 <= n <= 2m + 3.
Exige un testigo aprobado para cada vector de mi región, salvo los excluidos.
Para cada excluido informa si está en mi región y si tiene testigo.
No usa código de segmentos/.

Uso:
  python3 bloques_control.py m testigos.gz [n,m,H3,C,H,V ...]   (los vectores dados quedan excluidos)
  python3 bloques_control.py negativo m testigos.gz   (tres archivos dañados a propósito)
"""
import functools
import gzip
import sys
import time

import nucleo as nu

h3 = functools.lru_cache(None)(nu.h3max_dp)


@functools.lru_cache(None)
def mi_region(n, m):
    return frozenset(nu.region(n, m, h3))


def controlar(m, lineas, voz=True, excluir=()):
    """Devuelve (ok, resumen). lineas: iterable de líneas del archivo de testigos.
    excluir: vectores que no piden testigo."""
    t0 = time.time()
    excluir = set(excluir)
    ns = range(4, 2 * m + 4)
    aprobados = {n: set() for n in ns}
    leidas, repetidos, malos = 0, 0, []
    for linea in lineas:
        leidas += 1
        try:
            cab, *filas = linea.strip().split(';')
            v = tuple(int(x) for x in cab.split(','))
            assert len(v) == 6 and v[1] == m and v[0] in aprobados and len(filas) == m, ('formato', v)
            grilla = [[nu.DE_ENTERO[int(c)] for c in fila] for fila in filas]
            nu.verifica(v[0], m, grilla, v)
        except (AssertionError, KeyError, ValueError) as e:
            malos.append((linea[:40], repr(e)[:120]))
            continue
        if v in aprobados[v[0]]:
            repetidos += 1
        aprobados[v[0]].add(v)
    if voz:
        print(f'm={m}: {leidas} testigos leídos, {leidas - len(malos)} aprobados por mi verificador, '
              f'{len(malos)} rechazados, {repetidos} repetidos ({time.time() - t0:.0f} s)', flush=True)
        for x, e in malos[:10]:
            print('  rechazado', x, e, flush=True)
    total, faltan_total, fuera_total = 0, 0, 0
    for n in ns:
        R = mi_region(n, m)
        faltan = R - aprobados[n] - excluir
        fuera = aprobados[n] - R
        con = len(R & aprobados[n])
        excl_n = len((R & excluir) - aprobados[n])
        total += len(R)
        faltan_total += len(faltan)
        fuera_total += len(fuera)
        if voz:
            print(f'm={m} n={n}: {len(R)} vectores en mi región, {con} con testigo aprobado, '
                  f'{len(faltan)} sin testigo' + (f', {excl_n} excluido sin testigo' if excl_n else '') +
                  f'; {len(fuera)} testigos fuera de mi región ({time.time() - t0:.0f} s)', flush=True)
            for v in sorted(faltan)[:5]:
                print('  sin testigo', v, flush=True)
            for v in sorted(fuera)[:5]:
                print('  fuera de mi región', v, flush=True)
    excl_en = sum(1 for v in excluir if v[0] in aprobados and v in mi_region(v[0], m)
                  and v not in aprobados[v[0]])
    for v in sorted(excluir):
        en = v[0] in aprobados and v in mi_region(v[0], m)
        con = v[0] in aprobados and v in aprobados[v[0]]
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


def leer(archivo):
    with gzip.open(archivo, 'rt') as f:
        return f.readlines()


def negativo(m, archivo):
    """Tres daños: una celda prohibida, una línea borrada y un conteo cambiado."""
    lineas = leer(archivo)
    ok, _ = controlar(m, lineas, voz=False)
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
        ok, resumen = controlar(m, d, voz=False)
        assert not ok, nombre
        print(f'negativo m={m}, {nombre}: detectado ({resumen})', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'negativo':
        negativo(int(sys.argv[2]), sys.argv[3])
    else:
        excl = [tuple(int(x) for x in a.split(',')) for a in sys.argv[3:]]
        with gzip.open(sys.argv[2], 'rt') as f:
            ok, _ = controlar(int(sys.argv[1]), f, excluir=excl)
        sys.exit(0 if ok else 1)
