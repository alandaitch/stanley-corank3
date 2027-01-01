"""Control propio del resguardo de testigos (REVISION_INDUCCION.md, §16).

No usa código de segmentos/, salvo el modo igual, que compara con controla_z3.py.

Uso:
  python3 resguardo_control.py huellas carpeta testigos_huellas.txt [m ...]
      Para cada m de la tabla, o para los m dados: bytes del archivo .gz, líneas y SHA-256
      del contenido sin comprimir. Compara cada dato con la tabla.
  python3 resguardo_control.py z3 cuadriculas_z3.txt registro ... [--testigos carpeta]
      Lee en los registros de bloques.py las líneas "z3 (...): cuadrícula controlada" y
      "eje partido controlado". Exige en cuadriculas_z3.txt una línea por cada una, sin otras.
      Controla cada cuadrícula con nucleo.verifica y cada eje con nucleo.verifica_partido,
      con su conteo. Con --testigos, compara cada línea con la del mismo vector en
      carpeta/testigos_mM.gz.
  python3 resguardo_control.py igual cuadriculas_z3.txt k [semilla]
      Cambia al azar una, dos o tres celdas de cada línea, o un dato del encabezado o del eje.
      Hace k cambios por línea. Con k = 0 hace todos los cambios de una celda, los de
      ±1 y ±2 en el encabezado y, en cada eje, todo (m1, q1, q2) con q1, q2 <= n // 3 + 1.
      Exige el mismo veredicto en mi verificador y en controla_z3.py.
      Exige también que controla_z3.py apruebe las líneas sanas.
  python3 resguardo_control.py regenerado m testigos.gz testigos_huellas.txt registro_nuevo registro_repo
      Para un archivo regenerado: líneas y SHA-256 del contenido, contra la fila m de la tabla.
      No mira los bytes: el encabezado de gzip lleva el nombre y la hora. Compara los dos
      registros de bloques.py, sin los tiempos.
"""
import gzip
import hashlib
import os
import random
import re
import sys
import time

import nucleo as nu


def tabla_de(tabla):
    """Filas (m, archivo, bytes, líneas, sha256) de testigos_huellas.txt."""
    filas = []
    with open(tabla, encoding='utf-8') as f:
        for linea in f:
            if linea.startswith('#') or not linea.strip():
                continue
            m, archivo, nbytes, nlineas, sha = linea.split()
            filas.append((int(m), archivo, int(nbytes), int(nlineas), sha))
    return filas


def huella(ruta):
    """(bytes del .gz, líneas, SHA-256 del contenido, termina en salto de línea)."""
    h, n, ultimo = hashlib.sha256(), 0, b''
    with gzip.open(ruta, 'rb') as g:
        for b in iter(lambda: g.read(1 << 20), b''):
            h.update(b)
            n += b.count(b'\n')
            ultimo = b[-1:]
    return os.path.getsize(ruta), n, h.hexdigest(), ultimo == b'\n'


def huellas(carpeta, tabla, solo=None):
    """Bytes, líneas y SHA-256 del contenido sin comprimir, contra la tabla."""
    ok = True
    for m, archivo, nbytes, nlineas, sha in tabla_de(tabla):
        if solo and m not in solo:
            continue
        t0 = time.time()
        tam, n, mio, fin = huella(os.path.join(carpeta, archivo))
        bien = tam == nbytes and n == nlineas and mio == sha and fin
        ok &= bien
        nota = '' if fin else '; no termina en salto de línea'
        print(f'm={m} {archivo}: {tam} bytes, {n} líneas, SHA-256 {mio[:16]}; '
              f'{"igual a la tabla" if bien else "DISTINTO de la tabla"}{nota} ({time.time() - t0:.0f} s)',
              flush=True)
    print('huellas: todas iguales a la tabla' if ok else 'huellas: HAY DIFERENCIAS', flush=True)
    return ok


def regenerado(m, archivo, tabla, nuevo, repo):
    """Un archivo regenerado contra la tabla, y su registro contra el del repositorio."""
    fila = [f for f in tabla_de(tabla) if f[0] == m]
    assert len(fila) == 1, ('m sin fila en la tabla', m)
    _, _, _, nlineas, sha = fila[0]
    tam, n, mio, fin = huella(archivo)
    igual_h = n == nlineas and mio == sha and fin
    print(f'm={m} regenerado: {n} líneas, SHA-256 {mio[:16]}; '
          f'{"igual a la tabla" if igual_h else "DISTINTO de la tabla"}', flush=True)
    sin_t = lambda r: [re.sub(r' ?\(\d+ s\)', '', l.rstrip('\n')) for l in open(r, encoding='utf-8')]
    a, b = sin_t(nuevo), sin_t(repo)
    igual_r = a == b
    print(f'm={m} registro: {len(a)} líneas contra {len(b)}; '
          f'{"iguales salvo los tiempos" if igual_r else "DISTINTOS"}', flush=True)
    if not igual_r:
        for x, y in zip(a, b):
            if x != y:
                print('  nuevo:', x[:120], '\n  repo: ', y[:120], flush=True)
                break
    return igual_h and igual_r


PAT_Z3 = re.compile(r'^z3 \((\d+), (\d+), (\d+), (\d+), (\d+), (\d+)\): (.*?)(?: \(\d+ s\))?$')
PAT_EJE = re.compile(r'eje partido controlado, m1 = (\d+), q1 = (\d+), q2 = (\d+)')


def esperados(registros):
    """{v: None para una cuadrícula relajada, (m1, q1, q2) para un eje partido}."""
    esp = {}
    for r in registros:
        with open(r, encoding='utf-8') as f:
            for linea in f:
                x = PAT_Z3.match(linea.rstrip('\n'))
                if not x:
                    continue
                v = tuple(int(g) for g in x.groups()[:6])
                resto = x.group(7)
                if resto.startswith('cuadrícula controlada'):
                    dato = None
                else:
                    e = PAT_EJE.search(resto)
                    if not e:
                        continue            # unsat sin eje: vector fuera de la base
                    dato = tuple(int(g) for g in e.groups())
                assert v not in esp, ('vector repetido en los registros', v)
                esp[v] = dato
    return esp


def lee(linea):
    """Devuelve (v, eje o None, grilla) de una línea de testigo."""
    cab, *filas = linea.strip().split(';')
    v = tuple(int(x) for x in cab.split(','))
    assert len(v) == 6, ('formato', cab)
    eje = None
    if filas and filas[0].startswith('eje:'):
        eje = tuple(int(x) for x in filas[0][4:].split(','))
        assert len(eje) == 3, ('formato del eje', v)
        filas = filas[1:]
    assert len(filas) == v[1], ('número de filas', v)
    grilla = [[nu.DE_ENTERO[int(c)] for c in fila] for fila in filas]
    return v, eje, grilla


def controla(v, eje, grilla):
    """Mi veredicto: nucleo.verifica o nucleo.verifica_partido, con conteo."""
    n, m = v[0], v[1]
    if eje is None:
        nu.verifica(n, m, grilla, v)
    else:
        m1, q1, q2 = eje
        nu.verifica_partido(n, m, m1, q1, q2, grilla[:m1], grilla[m1:], v)


def lineas_de(archivo):
    with open(archivo, encoding='utf-8') as f:
        return [l for l in f if l.strip() and not l.startswith('#')]


def z3(archivo, registros, carpeta=None):
    t0 = time.time()
    esp = esperados(registros)
    lineas = lineas_de(archivo)
    vistos, por_m, ok = {}, {}, True
    for linea in lineas:
        v, eje, grilla = lee(linea)
        assert v not in vistos, ('vector repetido en el archivo', v)
        vistos[v] = linea
        if v not in esp:
            print(f'  {v}: no figura en los registros', flush=True)
            ok = False
            continue
        if esp[v] != eje:
            print(f'  {v}: el registro dice {esp[v]} y el archivo {eje}', flush=True)
            ok = False
            continue
        controla(v, eje, grilla)
        r, e = por_m.get(v[1], (0, 0))
        por_m[v[1]] = (r + (eje is None), e + (eje is not None))
    faltan = sorted(set(esp) - set(vistos))
    for v in faltan:
        print(f'  {v}: está en un registro y falta en el archivo', flush=True)
    ok &= not faltan
    for m in sorted(por_m):
        print(f'm={m}: {por_m[m][0]} cuadrículas relajadas y {por_m[m][1]} ejes partidos, '
              f'aprobados por mi verificador, con su conteo', flush=True)
    rel = sum(a for a, _ in por_m.values())
    ejes = sum(b for _, b in por_m.values())
    print(f'{archivo.split("/")[-1]}: {len(lineas)} líneas de datos; {len(esp)} en los registros; '
          f'{rel} cuadrículas relajadas y {ejes} ejes partidos aprobados; {len(faltan)} faltan '
          f'({time.time() - t0:.0f} s)', flush=True)
    if carpeta:
        for m in sorted(por_m):
            t1 = time.time()
            buscados = {','.join(map(str, v)): l.strip() for v, l in vistos.items() if v[1] == m}
            iguales, distintos = 0, []
            with gzip.open(os.path.join(carpeta, f'testigos_m{m}.gz'), 'rt') as g:
                for linea in g:
                    cab = linea.split(';', 1)[0]
                    if cab in buscados:
                        if linea.strip() == buscados.pop(cab):
                            iguales += 1
                        else:
                            distintos.append(cab)
            print(f'm={m}: {iguales} líneas iguales a las de testigos_m{m}.gz, {len(distintos)} distintas, '
                  f'{len(buscados)} sin línea en el archivo de testigos ({time.time() - t1:.0f} s)', flush=True)
            ok &= not distintos and not buscados
    print('z3: todo de acuerdo' if ok else 'z3: HAY DIFERENCIAS', flush=True)
    return ok


def veredicto(f, *args):
    try:
        f(*args)
        return True
    except (AssertionError, KeyError, ValueError, IndexError):
        return False


def cambios(linea, rng):
    """Una línea cambiada al azar: celdas, encabezado o eje."""
    cab, *filas = linea.strip().split(';')
    v = cab.split(',')
    eje = filas[0] if filas and filas[0].startswith('eje:') else None
    if eje:
        filas = filas[1:]
    tipo = rng.choice(['celdas', 'celdas', 'celdas', 'encabezado'] + (['eje'] if eje else []))
    if tipo == 'celdas':
        filas = [list(f) for f in filas]
        for _ in range(rng.choice([1, 2, 3])):
            i, j = rng.randrange(len(filas)), rng.randrange(len(filas[0]))
            filas[i][j] = str(rng.choice([d for d in '01234' if d != filas[i][j]]))
        filas = [''.join(f) for f in filas]
    elif tipo == 'encabezado':
        k = rng.choice([2, 3, 4, 5])             # H3, C, H o V
        v[k] = str(max(0, int(v[k]) + rng.choice([-1, 1])))
    else:
        e = eje[4:].split(',')
        k = rng.randrange(3)
        e[k] = str(max(0, int(e[k]) + rng.choice([-1, 1])))
        eje = 'eje:' + ','.join(e)
    return ';'.join([','.join(v)] + ([eje] if eje else []) + filas), tipo


def igual(archivo, k, semilla=7):
    """Mi verificador contra controla_z3.py, en líneas sanas y cambiadas.
    Cada línea va sola a un archivo temporal. controla_z3.main la lee como lee el suyo."""
    import contextlib
    import io
    import tempfile
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
    import controla_z3 as cz
    t0 = time.time()
    fd, tmp = tempfile.mkstemp(suffix='.txt')
    os.close(fd)

    def suyo_de(linea):
        with open(tmp, 'w', encoding='utf-8') as f:
            f.write(linea.strip() + '\n')
        with contextlib.redirect_stdout(io.StringIO()):
            cz.main(tmp)

    try:
        return _igual(archivo, k, semilla, suyo_de, t0)
    finally:
        os.unlink(tmp)


def todos_los_cambios(linea):
    """Cada celda con cada otro valor, cada dato del encabezado con ±1 y ±2,
    y en un eje cada (m1, q1, q2) de una caja."""
    cab, *filas = linea.strip().split(';')
    v = cab.split(',')
    eje = filas[0] if filas and filas[0].startswith('eje:') else None
    if eje:
        filas = filas[1:]
    pre = [eje] if eje else []
    for i, fila in enumerate(filas):
        for j, c in enumerate(fila):
            for d in '01234':
                if d != c:
                    nf = filas[:i] + [fila[:j] + d + fila[j + 1:]] + filas[i + 1:]
                    yield ';'.join([cab] + pre + nf), 'celdas'
    for k in (2, 3, 4, 5):
        for s in (-2, -1, 1, 2):
            if int(v[k]) + s >= 0:
                nv = v[:k] + [str(int(v[k]) + s)] + v[k + 1:]
                yield ';'.join([','.join(nv)] + pre + filas), 'encabezado'
    if eje:
        n, m = int(v[0]), int(v[1])
        for m1 in range(1, m):
            for q1 in range(0, n // 3 + 2):
                for q2 in range(0, n // 3 + 2):
                    nuevo = f'eje:{m1},{q1},{q2}'
                    if nuevo != eje:
                        yield ';'.join([cab, nuevo] + filas), 'eje'


def _igual(archivo, k, semilla, suyo_de, t0):
    print('igual: ' + ('todos los cambios de una celda, del encabezado y del eje' if k == 0
                       else f'{k} cambios al azar por línea, semilla {semilla}'), flush=True)
    rng = random.Random(semilla)
    lineas = lineas_de(archivo)
    sanas = sum(veredicto(suyo_de, l) for l in lineas)
    assert sanas == len(lineas), ('controla_z3 rechaza líneas sanas', len(lineas) - sanas)
    cuenta, distintos = {}, []
    for linea in lineas:
        lista = todos_los_cambios(linea) if k == 0 else (cambios(linea, rng) for _ in range(k))
        for nueva, tipo in lista:
            if nueva == linea.strip():
                continue
            mio = veredicto(lambda l: controla(*lee(l)), nueva)
            suyo = veredicto(suyo_de, nueva)
            c = cuenta.setdefault(tipo, [0, 0, 0])
            c[0] += 1
            c[1] += mio
            c[2] += suyo
            if mio != suyo:
                distintos.append((nueva[:60], mio, suyo))
    print(f'igual: {len(lineas)} líneas sanas aprobadas por controla_z3.py', flush=True)
    for tipo, (tot, a_mio, a_suyo) in sorted(cuenta.items()):
        print(f'igual: {tot} cambios de {tipo}; mi verificador aprueba {a_mio} y controla_z3.py {a_suyo}',
              flush=True)
    for x in distintos[:10]:
        print('  veredicto distinto:', x, flush=True)
    print(f'igual: {sum(c[0] for c in cuenta.values())} líneas cambiadas; {len(distintos)} con veredicto distinto '
          f'({time.time() - t0:.0f} s)', flush=True)
    return not distintos


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'huellas':
        ok = huellas(sys.argv[2], sys.argv[3], {int(x) for x in sys.argv[4:]})
    elif modo == 'z3':
        args = sys.argv[2:]
        carpeta = None
        if '--testigos' in args:
            i = args.index('--testigos')
            carpeta = args[i + 1]
            args = args[:i] + args[i + 2:]
        ok = z3(args[0], args[1:], carpeta)
    elif modo == 'regenerado':
        ok = regenerado(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
    elif modo == 'igual':
        ok = igual(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 7)
    else:
        raise SystemExit(__doc__)
    sys.exit(0 if ok else 1)
