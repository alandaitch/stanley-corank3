"""Tercera ronda, tarea 3: ¿las bandas y U de DS″ dependen solo del vector?

Uso: python3 ronda3_bandas.py LOG_DS ...
Lee de los registros de ronda3_ds.py cada vector y las bandas y U de su corrida en secuencia.
Para cada vector:
- corre reduccion_r.resolver_ds en dos procesos nuevos, una vez en cada uno;
- corre resolver_ds tres veces seguidas en un mismo proceso nuevo;
- control de los verificadores sobre la solución de bandas.resolver3:
  * bandas.verificar3 (caja negra);
  * mi verificador (nucleo.verificar_reglas, sin la unidad de DS′) con las unidades de DS″: admito la
    pureza de la celda (j, m - 1) si j está en U, la celda vale w y su vecina derecha vale w;
  después permuto dos celdas distintas de una misma columna de la cuadrícula, de todas las formas posibles,
  y comparo los dos verificadores en cada cuadrícula permutada.
U y las bandas: compruebo que U = {j <= n - 3 : bandas[j // 2] = 1}.
"""
import copy
import os
import re
import subprocess
import sys
import time
import nucleo as N
from bandas import resolver3, construir3, verificar3

AQUI = os.path.dirname(os.path.abspath(__file__))
HIJO = '''
import sys, io, contextlib
import nucleo
import reduccion_r as R
v = tuple(int(x) for x in sys.argv[1:7])
for i in range(int(sys.argv[7])):
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        r = R.resolver_ds(*v)
    print(r, '|', s.getvalue().strip().replace(chr(10), ' / '), flush=True)
'''
RE_B = re.compile(r"bandas (\[[^\]]*\]|None)")
RE_U = re.compile(r"U (\[[^\]]*\]|None)")


def leer(logs):
    res, v = [], None
    for f in logs:
        for linea in open(f):
            a = re.match(r'vector \((\d+), (\d+), (\d+), (\d+), (\d+), (\d+)\)', linea)
            if a:
                v = tuple(int(x) for x in a.groups())
            b = re.search(r'resolver_ds: ([^;]*);.*bandas (\[[^\]]*\]|None|\?); U (\[[^\]]*\]|None|\?)', linea)
            if b and v is not None:
                res.append((v, b.group(1), b.group(2), b.group(3), f))
                v = None
    return res


def hijo(v, veces):
    out = subprocess.run([sys.executable, '-c', HIJO] + [str(x) for x in v] + [str(veces)],
                         cwd=AQUI, capture_output=True, text=True).stdout
    res = []
    for linea in out.splitlines():
        resp, _, texto = linea.partition(' | ')
        b, u = RE_B.search(texto), RE_U.search(texto)
        res.append((resp, b.group(1) if b else '?', u.group(1) if u else '?'))
    return res


def mio(P, n, m, H, C, V, V3, U):
    """Mi verificador con las unidades de DS″ en las columnas de U. Devuelve (errores, unidades usadas)."""
    err, _, _ = N.verificar_reglas(P, n, m, H, C, V, V3, unidad=False)
    resto, usadas = [], 0
    for e in err:
        r = re.match(r'pureza en \((\d+), (\d+)\)$', e)
        if r:
            j, i = int(r.group(1)), int(r.group(2))
            if i == m - 1 and j in U and j + 1 < n and P[j][i] == 3 and P[j + 1][i] == 3:
                usadas += 1
                continue
        resto.append(e)
    return resto, usadas


def v3(Q, s2, H, C, V, V3):
    try:
        return verificar3(Q, s2, H, C, V, V3) is True
    except AssertionError:
        return False


def control_verificadores(v):
    n, m, H, C, V, V3 = v
    s2 = resolver3(*v, tope=900)
    if not isinstance(s2, dict):
        return 'resolver3 sin solución: %r' % (s2,), {}
    P, U, b = construir3(s2), list(s2['U']), list(s2['b'])
    u_bandas = [j for j in range(n - 2) if b[j // 2] == 1]
    e, usadas = mio(P, n, m, H, C, V, V3, U)
    txt = ['bandas %s U %s%s' % (b, U, '' if U == u_bandas else ' (U NO SALE DE LAS BANDAS)'),
           'solución: verificar3 %s, mi verificador %s (usa %d unidades)' % (
               'acepta' if v3(P, s2, H, C, V, V3) else 'RECHAZA', 'acepta' if not e else 'RECHAZA %s' % e, usadas)]
    c = {'ambos rechazan': 0, 'ambos aceptan': 0, 'solo verificar3 acepta': 0, 'solo el mío acepta': 0}
    for j in range(n):
        for x in range(m):
            for y in range(x + 1, m):
                if P[j][x] == P[j][y]:
                    continue
                Q = copy.deepcopy(P)
                Q[j][x], Q[j][y] = Q[j][y], Q[j][x]
                a3, am = v3(Q, s2, H, C, V, V3), not mio(Q, n, m, H, C, V, V3, U)[0]
                clave = ('ambos aceptan' if am else 'solo verificar3 acepta') if a3 else \
                        ('solo el mío acepta' if am else 'ambos rechazan')
                c[clave] += 1
                if a3 != am:
                    print('   DISCREPANCIA de verificadores: columna %d, filas %d y %d; mío: %s'
                          % (j, x, y, mio(Q, n, m, H, C, V, V3, U)[0][:3]), flush=True)
    txt.append('permutaciones de dos celdas: %s' % ', '.join('%s %d' % kv for kv in c.items()))
    c['U no sale de las bandas'] = int(U != u_bandas)
    c['solución rechazada'] = int(bool(e) or not v3(P, s2, H, C, V, V3))
    return '; '.join(txt), c


def main(logs):
    t0 = time.time()
    cuenta = {'vectores': 0, 'secuencia distinta de proceso nuevo': 0, 'proceso nuevo no reproducible': 0,
              'mismo proceso varía': 0}
    for v, resp, b, u, f in leer(logs):
        cuenta['vectores'] += 1
        print('vector', v, flush=True)
        print('   en secuencia (%s): %s; bandas %s U %s' % (f, resp, b, u), flush=True)
        nuevos = hijo(v, 1) + hijo(v, 1)
        for k, (r, bb, uu) in enumerate(nuevos):
            print('   proceso nuevo %d: %s; bandas %s U %s' % (k + 1, r, bb, uu), flush=True)
        mismo = hijo(v, 3)
        for k, (r, bb, uu) in enumerate(mismo):
            print('   mismo proceso, llamada %d: %s; bandas %s U %s' % (k + 1, r, bb, uu), flush=True)
        if {(x[1], x[2]) for x in nuevos} != {(b, u)}:
            cuenta['secuencia distinta de proceso nuevo'] += 1
        if len({(x[1], x[2]) for x in nuevos}) > 1:
            cuenta['proceso nuevo no reproducible'] += 1
        if len({(x[1], x[2]) for x in mismo}) > 1:
            cuenta['mismo proceso varía'] += 1
        for _, bb, uu in [(resp, b, u)] + nuevos + mismo:
            cuenta['pares (bandas, U) leídos'] = cuenta.get('pares (bandas, U) leídos', 0) + 1
            lb, lu = eval(bb), eval(uu)   # listas impresas por resolver_ds
            if lu != [j for j in range(v[0] - 2) if lb[j // 2] == 1]:
                cuenta['U no sale de las bandas'] = cuenta.get('U no sale de las bandas', 0) + 1
                print('   U NO SALE DE LAS BANDAS:', bb, uu, flush=True)
        txt, c = control_verificadores(v)
        for k, x in c.items():
            cuenta[k] = cuenta.get(k, 0) + x
        print('   verificadores:', txt, flush=True)
    print('RESUMEN', cuenta, flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
