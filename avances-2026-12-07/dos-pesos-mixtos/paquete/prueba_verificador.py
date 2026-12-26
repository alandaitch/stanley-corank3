"""Controles del verificador mínimo. No son parte del verificador: usan módulos del repositorio.

1. Reglas. Compara verifica.testigo_valido con el control del repositorio.
   Una cuadrícula relajada va contra induccion.controla.
   Un eje partido va contra controla_z3.controla_partido.
   Los dos controles del repositorio usan mezcla.verifica_grilla.
   Los casos son testigos con cero, una o dos celdas cambiadas al azar.
   Los ejes partidos de prueba apilan dos testigos estándar con el mismo n.
   Esos testigos vienen de m = 2 a 5.
   Los dos controles deben coincidir en cada caso.
2. Cota (g). Compara verifica.cumple_g con no_realizables.cumple_g.
   Los vectores fijos son v_5, los cinco del Lema 7 y los dos del Lema 6.
   INDUCCION.md, §4, dice que solo v_5 cumple la cota.
   Usa también una muestra de la región.
   La muestra tiene vectores que cumplen la cota y vectores que la violan.
3. Listas. Corre verifica.controla_listas con m = 9 a 12, sin leer testigos.
   Compara cada lema de EXCLUIDOS con no_realizables.motivo.
   Controla con verifica.controla_linea los dos ejes partidos de P.
   Agrega vectores falsos a las listas. Cada control nuevo debe atrapar el suyo.
4. Daños. Arma copias dañadas de testigos_m4.gz y testigos_m5.gz.
   La corrida 1 usa verifica.py tal cual. Debe fallar por la huella.
   La corrida 2 usa la huella del archivo dañado. Muestra qué control atrapa cada daño.
   Una línea repetida no rompe la cobertura: su corrida 2 pasa.
   Agrega además a P un vector sin eje partido. verifica_m debe fallar.
   Daña también una copia de cuadriculas_z3.txt. lee_z3 debe dar fallas ordenadas.

Uso: python3 prueba_verificador.py CARPETA_DE_TESTIGOS
"""
import contextlib
import gzip
import hashlib
import io
import os
import random
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
SEG = os.path.join(AQUI, '..', 'segmentos')
sys.path.insert(0, SEG)
import controla_z3 as cz         # noqa: E402
import induccion as ind          # noqa: E402
import mezcla as mz              # noqa: E402
import no_realizables as nr      # noqa: E402
import verifica as vf            # noqa: E402

COB = 'testigos y excluidos no dan la región'    # motivo de una falla de cobertura


# ---------------------------------------------------------------- 1. reglas

def referencia(v, filas, eje=None):
    """Control del repositorio. True si la cuadrícula vale."""
    f = [[int(c) for c in r] for r in filas]
    try:
        if eje is None:
            ind.controla(v, f)
        else:
            m1, q1, q2 = eje
            cz.controla_partido(v, (m1, q1, q2, f[:m1], f[m1:]))
        return True
    except AssertionError:
        return False


def cambia(filas, cambios, rnd):
    """Cambia celdas al azar. Devuelve las filas nuevas."""
    g = [list(r) for r in filas]
    for _ in range(cambios):
        i, j = rnd.randrange(len(g)), rnd.randrange(len(g[0]))
        g[i][j] = rnd.choice('01234')
    return [''.join(r) for r in g]


def compara(v, filas, eje, cuenta):
    """Compara verifica.py con la referencia en un caso. Suma el resultado en cuenta."""
    resto = ([f'eje:{eje[0]},{eje[1]},{eje[2]}'] if eje else []) + filas
    a = vf.testigo_valido(v, resto)
    b = referencia(v, filas, eje)
    c = cuenta['eje partido' if eje else 'relajada']
    c[0] += 1
    c[1] += a == b
    c[2] += a
    if a != b:
        print('  DESACUERDO', v, eje, filas, 'verifica:', a, 'referencia:', b)


def q_estandar(n, k, filas):
    """q mínimo para una cuadrícula estándar de k filas, o None si no hay.

    Los 2w de abajo deben caer en las columnas 3t, con t < q.
    La cuadrícula debe cumplir mezcla.verifica_grilla sin (R3′)."""
    cols = [j for j, c in enumerate(filas[-1]) if c == '4']
    if any(j % 3 for j in cols):
        return None
    q = max(cols) // 3 + 1 if cols else 0
    try:
        mz.verifica_grilla(n, k, [[int(c) for c in r] for r in filas], {3 * t for t in range(q)})
    except AssertionError:
        return None
    return q


def vector_de(filas, n, m):
    """El vector que dan los conteos de las filas."""
    s = ''.join(filas)
    k4, k3, k2, k1 = (s.count(c) for c in '4321')
    return (n, m, k4, k3, k2 - k4 - k3, k1 - k3)


def compara_reglas(carpeta):
    rnd = random.Random(12)
    cuenta = {'relajada': [0, 0, 0], 'eje partido': [0, 0, 0]}
    lineas = []
    for m in (3, 4, 5, 6):
        with gzip.open(os.path.join(carpeta, f'testigos_m{m}.gz'), 'rt') as f:
            todas = f.readlines()
        lineas += rnd.sample(todas, min(3000, len(todas)))
    lineas += [l for l in open(os.path.join(SEG, 'cuadriculas_z3.txt'), encoding='utf-8')
               if l.strip() and not l.startswith('#')]
    for lin in lineas:
        partes = lin.strip().split(';')
        v = tuple(int(x) for x in partes[0].split(','))
        eje = None
        if partes[1].startswith('eje:'):
            eje = tuple(int(x) for x in partes[1][4:].split(','))
            filas = partes[2:]
        else:
            filas = partes[1:]
        for cambios in (0, 1, 1, 2):
            compara(v, cambia(filas, cambios, rnd), eje, cuenta)

    # Ejes partidos de prueba. Junta los testigos de m = 2 a 5 que son cuadrículas estándar.
    # Apila dos con el mismo n: m1 filas arriba y m2 abajo.
    rnd = random.Random(13)
    estandar = {}
    for k in (2, 3, 4, 5):
        with gzip.open(os.path.join(carpeta, f'testigos_m{k}.gz'), 'rt') as f:
            for lin in f:
                partes = lin.strip().split(';')
                n = int(partes[0].split(',')[0])
                q = q_estandar(n, k, partes[1:])
                if q is not None:
                    estandar.setdefault((n, k), []).append((partes[1:], q))
    for m1 in (2, 3, 4, 5):
        for m2 in (2, 3, 4, 5):
            for n in range(4, 2 * min(m1, m2) + 4):
                if (n, m1) not in estandar or (n, m2) not in estandar:
                    continue
                for _ in range(5):
                    (f1, q1), (f2, q2) = rnd.choice(estandar[n, m1]), rnd.choice(estandar[n, m2])
                    if rnd.random() < 0.25:                    # q corrido en uno, para probar el borde
                        q1 = max(0, q1 + rnd.choice((-1, 1)))
                    if rnd.random() < 0.25:
                        q2 = max(0, q2 + rnd.choice((-1, 1)))
                    filas = f1 + f2
                    v = vector_de(filas, n, m1 + m2)
                    for cambios in (0, 1, 1, 2):
                        compara(v, cambia(filas, cambios, rnd), (m1, q1, q2), cuenta)
                    otro = m1 + rnd.choice((-1, 1))          # el corte en otra fila
                    if 1 <= otro <= m1 + m2 - 1:
                        compara(v, filas, (otro, q1, q2), cuenta)
    for clase, (casos, acuerdos, validos) in cuenta.items():
        print(f'reglas, {clase}: {casos} casos, {acuerdos} acuerdos, {validos} válidos según verifica.py')
    return all(c[0] == c[1] for c in cuenta.values())


# ---------------------------------------------------------------- 2. cota (g)

def region(n, m):
    """Vectores de R_m(n). Recorre los rangos de verifica.cuenta_region."""
    t = vf.tabla_h3max(n, m)
    bm, bn = m * (m - 1) // 2, n * (n - 1) // 2
    out = []
    for C in range(1, bm + 1):
        for V in range(0, bm - C + 1):
            if 2 * C + V > n * (m // 2):
                break
            for H3 in range(1, t[2 * C][2 * V] + 1):
                hd, he = bn - 3 * H3 - C, n * m - 3 * H3 - 4 * C - 2 * V
                if hd < 0 or he < 0:
                    break
                out += [(n, m, H3, C, H, V) for H in range(min(hd, he // 2) + 1)]
    return out


def compara_g():
    t0 = time.time()
    rnd = random.Random(14)
    lema7 = [v for v, lema in vf.EXCLUIDOS[11] if lema == 'Lema 7']
    lema6 = [v for v, lema in vf.EXCLUIDOS[10] if lema == 'Lema 6']
    # Lo esperado en los vectores fijos. INDUCCION.md, §4, da v_5 y los del Lema 6.
    fijos = [(v, False) for v in lema7 + lema6] + [(vf.V5, True)]
    r11 = region(10, 11)
    muestra = ([v for v in r11 if v[4] == v[5] == 0]                           # todos los de H = V = 0
               + rnd.sample([v for v in r11 if 0 < max(v[4], v[5]) <= 2], 100)
               + rnd.sample(r11, 10)
               + rnd.sample(region(8, 5), 60)
               + rnd.sample(region(12, 6), 10))
    bien = all(ind.en_region(v) for v in muestra)
    if not bien:
        print('  la muestra tiene vectores fuera de induccion.en_region')
    fijos_bien = 0
    for v, esperado in fijos:
        a, b = vf.cumple_g(v), nr.cumple_g(v)
        fijos_bien += a == b == esperado
        if not (a == b == esperado):
            print('  FIJO', v, 'verifica:', a, 'no_realizables:', b, 'esperado:', esperado)
    cuenta = {(True, True): 0, (False, False): 0, (True, False): 0, (False, True): 0}
    for v in muestra:
        a, b = vf.cumple_g(v), nr.cumple_g(v)
        cuenta[a, b] += 1
        if a != b:
            print('  DESACUERDO', v, 'verifica:', a, 'no_realizables:', b)
    desacuerdos = cuenta[True, False] + cuenta[False, True]
    print(f'cota (g), vectores fijos: {len(fijos)}; {fijos_bien} dan lo esperado en los dos programas '
          f'(los cinco del Lema 7 y los dos del Lema 6 la violan; v_5 la cumple)')
    print(f'cota (g), muestra: {len(muestra)} vectores; cumplen según los dos {cuenta[True, True]}; '
          f'violan según los dos {cuenta[False, False]}; desacuerdos {desacuerdos} ({time.time() - t0:.0f} s)')
    return (bien and fijos_bien == len(fijos) and desacuerdos == 0
            and cuenta[True, True] > 0 and cuenta[False, False] > 0)


# ---------------------------------------------------------------- 3. listas

@contextlib.contextmanager
def listas_cambiadas(E, P):
    """Reemplaza por un rato las listas EXCLUIDOS y P de verifica."""
    viejas = vf.EXCLUIDOS, vf.P
    vf.EXCLUIDOS, vf.P = E, P
    try:
        yield
    finally:
        vf.EXCLUIDOS, vf.P = viejas


def prueba_listas():
    t0 = time.time()
    bien = True
    tablas = {}
    for m in (9, 10, 11, 12):
        E, P = vf.EXCLUIDOS.get(m, []), vf.P.get(m, [])
        ns = sorted({v[0] for v, _ in E} | {v[0] for v in P} | {2 * m + 1})
        tablas[m] = {n: vf.tabla_h3max(n, m) for n in ns}
        fallas = vf.controla_listas(m, tablas[m])
        distintos = [(v, lema, nr.motivo(v)) for v, lema in E if nr.motivo(v) != lema]
        en_x = sum(vf.en_X(v) for v in [v for v, _ in E] + P)
        grandes = sum(v[0] > 2 * m for v in [v for v, _ in E] + P)
        print(f'listas m={m}: vectores en E {len(E)}, en P {len(P)}, en X {en_x}, con n > 2m {grandes}; '
              f'fallas {len(fallas)}; lemas distintos de no_realizables.motivo {len(distintos)}')
        for x in fallas + distintos:
            print('  FALLA', x)
        bien = bien and not fallas and not distintos

    # Los dos ejes partidos de P, con verifica.controla_linea.
    z3 = vf.lee_z3(os.path.join(SEG, 'cuadriculas_z3.txt'))[0]
    ejes = [l for l in z3[11] if ';eje:' in l]
    r = [vf.controla_linea(l, 11, tablas[11]) for l in ejes]
    ok = len(r) == 2 and sorted(v for v, _, _ in r) == sorted(vf.P[11]) and all(x is None and e for _, x, e in r)
    print(f'ejes partidos de P: {len(r)} líneas; {"valen" if ok else "NO VALEN"}')
    bien = bien and ok

    # Vectores falsos. Cada uno debe dar su motivo de falla.
    vA, vB = vf.P[11]
    linea_vA = [l for l in ejes if l.startswith(','.join(map(str, vA)) + ';')][0]
    falsos = [
        ('Lema 7 en un vector que cumple (g)', 11, ('E', (10, 11, 7, 19, 0, 0), 'Lema 7'),
         'cumple la cota (g) del Lema 7'),
        ('Lema 6 en un vector fuera de X', 10, ('E', (19, 10, 53, 5, 4, 0), 'Lema 6'),
         'no cumple la hipótesis del Lema 6'),
        ('Lema 5 en otro vector', 9, ('E', (10, 9, 7, 16, 0, 0), 'Lema 5'), 'el Lema 5 trata solo v_5'),
        ('lema desconocido', 11, ('E', (10, 11, 7, 19, 0, 0), 'Lema 9'), 'lema desconocido'),
        ('vector repetido', 11, ('E', (10, 11, 7, 21, 2, 0), 'Lema 7'), 'vector repetido en E ∪ P'),
        ('vector de P con n > 2m fuera de X', 12, ('P', (25, 12, 80, 1, 16, 0), None), 'n > 2m y fuera de X'),
        ('vector de E con n > 2m fuera de X', 11, ('E', (23, 11, 1, 1, 0, 0), 'Lema 6'), 'n > 2m y fuera de X'),
    ]
    for nombre, m, (lista, v, lema), esperado in falsos:
        E = {k: list(x) for k, x in vf.EXCLUIDOS.items()}
        P = {k: list(x) for k, x in vf.P.items()}
        if lista == 'E':
            E.setdefault(m, []).append((v, lema))
        else:
            P.setdefault(m, []).append(v)
        with listas_cambiadas(E, P):
            motivos = {x[1] for x in vf.controla_listas(m, tablas[m])}
        ok = esperado in motivos
        bien = bien and ok
        print(f'falso, {nombre}: {"atrapado" if ok else "NO ATRAPADO"}; motivos {sorted(motivos)}')
    with listas_cambiadas(vf.EXCLUIDOS, {11: [vB]}):
        _, motivo, _ = vf.controla_linea(linea_vA, 11, tablas[11])
    ok = motivo == 'eje partido fuera de P'
    bien = bien and ok
    print(f'falso, eje partido de v_A con P = {{v_B}}: {"atrapado" if ok else "NO ATRAPADO"}; motivo {motivo}')
    print(f'listas: {time.time() - t0:.0f} s')
    return bien


# ---------------------------------------------------------------- 4. daños

def corre_con_huella(carpeta, m, huella, z3):
    """Corre verifica_m con otra huella para m. Devuelve (fallas, salida)."""
    vieja = vf.HUELLAS[m]
    vf.HUELLAS[m] = huella
    salida = io.StringIO()
    try:
        with contextlib.redirect_stdout(salida):
            fallas = vf.verifica_m(carpeta, m, z3)
    finally:
        vf.HUELLAS[m] = vieja
    return fallas, salida.getvalue()


def danadas(carpeta):
    bien = True
    z3 = vf.lee_z3(os.path.join(SEG, 'cuadriculas_z3.txt'))[0]
    for m in (4, 5):
        with gzip.open(os.path.join(carpeta, f'testigos_m{m}.gz'), 'rt') as f:
            todas = f.readlines()
        k = len(todas) // 2
        partes = todas[k].rstrip('\n').split(';')
        fila = partes[1]
        j = fila.index('0') if '0' in fila else 0
        partes[1] = fila[:j] + ('2' if fila[j] != '2' else '0') + fila[j + 1:]
        vector = todas[k].split(';')[0]
        # Cada daño lleva los motivos esperados en la corrida 2. Un daño puede admitir dos juegos.
        variantes = {
            'celda cambiada': (todas[:k] + [';'.join(partes) + '\n'] + todas[k + 1:],
                               [{'reglas', COB}, {'conteo', COB}]),
            'línea de menos': (todas[:k] + todas[k + 1:], [{COB}]),
            'línea repetida': (todas + [todas[k]], [set()]),
            'eje ajeno': (todas[:k] + [todas[k].replace(';', ';eje:1,0,0;', 1)] + todas[k + 1:],
                          [{'eje partido fuera de P', COB}]),
            'línea sin filas': (todas[:k] + [vector + '\n'] + todas[k + 1:], [{'línea sin filas', COB}]),
            'línea ilegible': (todas[:k] + ['x;y\n'] + todas[k + 1:], [{'línea ilegible (ValueError)', COB}]),
        }
        for nombre, (contenido, esperados) in variantes.items():
            with tempfile.TemporaryDirectory() as d:
                with gzip.open(os.path.join(d, f'testigos_m{m}.gz'), 'wt') as g:
                    g.writelines(contenido)
                r = subprocess.run([sys.executable, '-B', os.path.join(AQUI, 'verifica.py'), d, str(m)],
                                   capture_output=True, text=True)
                uno = r.returncode == 1 and 'huella distinta' in r.stdout
                huella = hashlib.sha256(''.join(contenido).encode('ascii')).hexdigest()
                fallas, salida = corre_con_huella(d, m, huella, z3)
            motivos = {x[1] for x in fallas}
            dos = motivos in esperados
            bien = bien and uno and dos
            if motivos:
                texto = 'falla por: ' + '; '.join(sorted(motivos))
            elif nombre == 'línea repetida':
                texto = 'pasa: la línea repetida no rompe la cobertura. Solo la huella la atrapa'
            else:
                texto = 'pasa'
            print(f'm={m}, {nombre}: corrida 1 {"falla por la huella" if uno else "NO FALLA POR LA HUELLA"}; '
                  f'corrida 2 {texto}; {"como debe" if dos else "NO ES LO ESPERADO"}')
            for x in salida.splitlines():
                print('   ', x)

    # Un vector de P sin eje partido. Usa los testigos sanos de m = 4.
    with gzip.open(os.path.join(carpeta, 'testigos_m4.gz'), 'rt') as f:
        v = next(t for t in (tuple(int(x) for x in lin.split(';')[0].split(',')) for lin in f) if t[0] <= 8)
    salida = io.StringIO()
    with listas_cambiadas(vf.EXCLUIDOS, {4: [v]}), contextlib.redirect_stdout(salida):
        fallas = vf.verifica_m(carpeta, 4, z3)
    motivos = {x[1] for x in fallas}
    ok = motivos == {'sin eje partido'}
    bien = bien and ok
    print(f'm=4, P = {{{v}}} sin eje partido: falla por: {"; ".join(sorted(motivos))}; '
          f'{"como debe" if ok else "NO ES LO ESPERADO"}')

    # Una copia dañada de cuadriculas_z3.txt: una línea ilegible y una celda cambiada.
    with open(os.path.join(SEG, 'cuadriculas_z3.txt'), encoding='utf-8') as f:
        texto = f.read()
    with tempfile.TemporaryDirectory() as d:
        ruta = os.path.join(d, 'cuadriculas_z3.txt')
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(texto.replace(';3110313131;', ';3110313130;', 1) + 'x;y\n')
        z3_danado, huella, fallas = vf.lee_z3(ruta)
    motivos = {x[1] for x in fallas}
    ok = motivos == {'línea ilegible'} and huella != vf.HUELLA_Z3
    bien = bien and ok
    print(f'cuadriculas_z3.txt dañado: lee_z3 falla por: {"; ".join(sorted(motivos))}; '
          f'huella {"igual" if huella == vf.HUELLA_Z3 else "distinta"}; {"como debe" if ok else "NO ES LO ESPERADO"}')
    return bien


if __name__ == '__main__':
    c = sys.argv[1]
    resultados = [compara_reglas(c), compara_g(), prueba_listas(), danadas(c)]
    print('CONTROLES PASAN' if all(resultados) else 'CONTROLES FALLAN')
    sys.exit(0 if all(resultados) else 1)
