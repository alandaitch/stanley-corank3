# Parte del mapa del Teorema 7, con código propio.
# Uso:
#   python3 mapa.py conteo NMIN NMAX MMIN MMAX      vectores y filtro, contra los registros
#   python3 mapa.py clases NMIN NMAX MMIN MMAX MS   cuadrícula única estándar o relajada
#   python3 mapa.py relajadas MS                    los 26 vectores de la clase relajada
#   python3 mapa.py estandar_libre MS               los siete realizables: ¿hay cuadrícula estándar?
import sys
import re
import glob
import os
import time
from collections import Counter, defaultdict
from rejillas import vectores, modelo_por_punto_z3, unica, eje, eje_sin_q2
from nucleo import texto, revisar

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos')


def leer_registros():
    clase = {}
    resumen = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, 'mezcla_mapa_*.log'))):
        for linea in open(f, encoding='utf-8'):
            mt = re.match(r'VECTOR (\([^)]*\)) (.*)$', linea.strip())
            if mt:
                v = tuple(int(x) for x in mt.group(1)[1:-1].split(','))
                resto = mt.group(2)
                if resto.startswith('relajada'):
                    c = 'relajada'
                else:
                    c = resto
                clase[v] = (c, resto)
            mr = re.match(r'RESUMEN \((\d+), (\d+)\) (\{[^}]*\})', linea.strip())
            if mr:
                nm = (int(mr.group(1)), int(mr.group(2)))
                d = eval(mr.group(3))
                acum = resumen.setdefault(nm, Counter())
                for k, x in d.items():
                    acum[k] += x
    return clase, resumen


def conteo(nmin, nmax, mmin, mmax):
    clase, resumen = leer_registros()
    tot = Counter()
    difs = 0
    for n in range(nmin, nmax + 1):
        for m in range(mmin, mmax + 1):
            vs = vectores(n, m)
            fuera = [v for v in vs if modelo_por_punto_z3(*v) != 'sat']
            r = resumen.get((n, m), Counter())
            n_reg = sum(r.values())
            f_reg = r.get('fuera', 0)
            # vectores dentro del filtro según los registros
            dentro_reg = {v for v, c in clase.items() if v[0] == n and v[1] == m}
            dentro_mio = set(vs) - set(fuera)
            igual = (len(vs) == n_reg and len(fuera) == f_reg and dentro_reg == dentro_mio)
            if not igual:
                difs += 1
            print('(n, m) = (%d, %d): vectores %4d (registro %4d), fuera del filtro %3d (registro %3d), '
                  'mismo conjunto dentro del filtro: %s'
                  % (n, m, len(vs), n_reg, len(fuera), f_reg, dentro_reg == dentro_mio))
            tot['vectores'] += len(vs)
            tot['fuera'] += len(fuera)
    print('total: %d vectores, %d fuera del filtro; rangos con diferencias: %d' % (tot['vectores'], tot['fuera'], difs))


def clases(nmin, nmax, mmin, mmax, ms):
    clase, resumen = leer_registros()
    tabla = Counter()
    cruce = Counter()
    sin_grilla = []
    t0 = time.time()
    for n in range(nmin, nmax + 1):
        for m in range(mmin, mmax + 1):
            for v in vectores(n, m):
                if modelo_por_punto_z3(*v) != 'sat':
                    continue
                e1, d = unica(v, 'una', ms)
                if e1 == 'sat':
                    mia = 'una'
                else:
                    e2, d = unica(v, 'relajada', ms)
                    mia = 'relajada' if e2 == 'sat' else 'ninguna (%s, %s)' % (e1, e2)
                    if e2 != 'sat':
                        sin_grilla.append(v)
                    # control del método: también buscamos una cuadrícula única estándar con 2w libre
                    e3, _ = unica(v, 'libre', ms)
                    tabla['no una; estándar con 2w libre: ' + e3] += 1
                reg = clase.get(v, ('sin registro', ''))[0]
                tabla[mia] += 1
                cruce[(reg, mia if mia in ('una', 'relajada') else 'ninguna')] += 1
    print('rango n %d..%d, m %d..%d; tope z3 %d ms; %.0f s' % (nmin, nmax, mmin, mmax, ms, time.time() - t0))
    for k, x in sorted(tabla.items()):
        print('  mi clase %-45s %5d' % (k, x))
    print('cruce con los registros (clase del registro, mi resultado):')
    for k, x in sorted(cruce.items()):
        print('  %-40s %5d' % (k, x))
    print('vectores sin cuadrícula única estándar ni relajada:', sin_grilla)


def relajadas(ms):
    clase, _ = leer_registros()
    rel = sorted(v for v, c in clase.items() if c[0] == 'relajada')
    print('vectores de la clase relajada en los registros:', len(rel))
    for v in rel:
        e, d = unica(v, 'relajada', ms)
        info = ''
        if e == 'sat':
            err, S, K, P = revisar(d, r3p=True)
            info = 'S %s K %s' % (sorted(S), sorted(K))
        e1, _ = unica(v, 'una', ms)
        print(v, 'relajada:', e, info, '| única estándar con 2w en 3t:', e1, '|', clase[v][1][:60])


SIETE = [(8, 2, 1, 1, 4, 0), (8, 2, 2, 1, 3, 0), (8, 3, 4, 2, 2, 0), (8, 4, 1, 5, 4, 0),
         (8, 4, 5, 3, 2, 0), (8, 4, 6, 3, 1, 0), (7, 5, 3, 6, 0, 1)]


def estandar_libre(ms):
    """¿Tienen los siete vectores alguna cuadrícula estándar, con los 2w en cualquier columna?"""
    for v in SIETE:
        n, m = v[0], v[1]
        e, d = unica(v, 'libre', ms)
        linea = '%s única estándar, 2w libre: %s' % (v, e)
        if e == 'sat':
            err, S, K, P = revisar(d)
            linea += ' (2w abajo en %s)' % sorted(S)
        ejes = []
        for m1 in range(1, m):
            ee, dd = eje(v, m1, 0, ms, libre=True)
            ejes.append('Gamma(%d,%d): %s' % (m1, m - m1, ee))
        e_l3 = []
        for m1 in range(1, m):
            for sg in (0, 2):
                ee, dd = eje(v, m1, sg, ms)
                e_l3.append('(%d,%d) sigma %d: %s' % (m1, m - m1, sg, ee))
        print(linea)
        print('   eje partido estándar, 2w libre:', '; '.join(ejes))
        print('   eje partido con el Lema 3:', '; '.join(e_l3))
        if e == 'sat':
            print('   ' + texto(d).replace('\n', '\n   '))


def ejes(nmin, nmax, mmin, mmax, ms):
    """Clases de eje partido con las hipótesis del Lema 3, para los vectores sin 'una'."""
    clase, _ = leer_registros()
    cruce = Counter()
    ejemplos = []
    for n in range(nmin, nmax + 1):
        for m in range(mmin, mmax + 1):
            for v in vectores(n, m):
                if modelo_por_punto_z3(*v) != 'sat':
                    continue
                if unica(v, 'una', ms)[0] == 'sat':
                    continue
                e0 = any(eje(v, m1, 0, ms)[0] == 'sat' for m1 in range(1, m))
                e2 = any(eje(v, m1, 2, ms)[0] == 'sat' for m1 in range(1, m))
                eq = any(eje_sin_q2(v, m1, ms) == 'sat' for m1 in range(1, m))
                if e0 and (e2 or eq):
                    mia = 'eje robusto'
                elif e0:
                    mia = 'eje sigma 0'
                else:
                    mia = 'ninguna'
                reg = clase.get(v, ('sin registro', ''))[0]
                cruce[(reg, mia)] += 1
                if reg != mia and not (reg == 'relajada' and mia == 'ninguna') and len(ejemplos) < 10:
                    ejemplos.append((v, reg, mia, e0, e2, eq))
    print('eje partido con las hipótesis del Lema 3; n %d..%d, m %d..%d' % (nmin, nmax, mmin, mmax))
    for k, x in sorted(cruce.items()):
        print('  (registro, mío) %-45s %5d' % (k, x))
    for e in ejemplos:
        print('  diferencia:', e)


def robustos(ms):
    """Cuadrícula única relajada para cada vector de la clase eje robusto de los registros."""
    clase, _ = leer_registros()
    vs = sorted(v for v, (c, _) in clase.items() if c == 'eje robusto')
    c = Counter()
    for v in vs:
        e, d = unica(v, 'relajada', ms)
        c[e] += 1
        if e != 'sat':
            print('  sin cuadrícula relajada:', v, e)
    print('vectores eje robusto en los registros: %d; cuadrícula única relajada: %s' % (len(vs), dict(c)))


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'conteo':
        conteo(*map(int, sys.argv[2:6]))
    elif modo == 'clases':
        clases(*map(int, sys.argv[2:7]))
    elif modo == 'relajadas':
        relajadas(int(sys.argv[2]))
    elif modo == 'robustos':
        robustos(int(sys.argv[2]))
    elif modo == 'ejes':
        ejes(*map(int, sys.argv[2:7]))
    elif modo == 'estandar_libre':
        estandar_libre(int(sys.argv[2]))
