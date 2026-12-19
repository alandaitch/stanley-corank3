"""Verificador mínimo de la base del Teorema 4 (INDUCCION.md, §4).

La base es el cono 4 <= n <= 2m + 3, con 2 <= m <= 12.
Este archivo usa solo la biblioteca estándar de Python.
No usa z3 ni módulos del repositorio.
Lee los testigos de bloques.py en CARPETA/testigos_mM.gz.
Lee las cuadrículas de z3 en segmentos/cuadriculas_z3.txt.

Notación de INDUCCION.md, §4:
  E es la lista EXCLUIDOS: vectores de la región sin testigo.
  P es la lista P: vectores con eje partido.
  X reúne los vectores con carga nm, V = 0 y H3 > m·o(n).

Controla una vez la huella de cuadriculas_z3.txt: el SHA-256 del archivo.
Para cada m controla siete cosas:
  1. La huella de testigos_mM.gz coincide con HUELLAS.
     La huella es el SHA-256 del contenido sin comprimir.
  2. Cada cuadrícula cumple las reglas de la clase relajada y el conteo de su vector.
  3. Un eje partido cumple las reglas estándar en sus dos cuadrículas.
     Cumple también los datos del Lema de Dos Caras y el conteo.
     Su vector está en P. Cada vector de P tiene un eje partido.
  4. El vector de cada testigo está en la región R_m(n).
  5. Los vectores de R_m(n) sin testigo son exactamente los de E.
  6. Cada vector de E cumple la hipótesis de su lema.
     Lema 5: es v_5. Lema 6: está en X. Lema 7: viola la cota (g).
  7. Cada vector de E ∪ P cumple n <= 2m o está en X.
     El paso inductivo usa este hecho.
Una línea ilegible da una falla. El programa sigue con la línea siguiente.

Formato de una línea: n,m,H3,C,H,V;fila;...;fila.
Un eje partido agrega sus datos: n,m,H3,C,H,V;eje:m1,q1,q2;fila;...;fila.
Cada fila es una cadena de n dígitos. La fila 0 va arriba.
Los dígitos son las rebajas: 0 = 0, 1 = a, 2 = w, 3 = w + a, 4 = 2w.
Las reglas son las de MEZCLA.md, §1.
La clase relajada es la de INDUCCION.md, §2.

Uso: python3 verifica.py CARPETA_DE_TESTIGOS M [M ...]
La última línea dice TODO PASA o HAY FALLAS.
El código de salida es 0 si todo pasa y 1 si algo falla.
"""
import functools
import gzip
import hashlib
import os
import sys
import time
import zlib

# Tipo de celda: (coeficiente de w, coeficiente de a) de la rebaja.
TIPO = {'0': (0, 0), '1': (0, 1), '2': (1, 0), '3': (1, 1), '4': (2, 0)}

# SHA-256 del contenido sin comprimir (segmentos/testigos_huellas.txt).
HUELLAS = {
    2: 'c8da10a7c47a2e29d5d9eb1f99d34cb81d6a4707d1e84811cc0b9db27013ce0e',
    3: '09fd4dbbf8abe495c143756ae89bc91dfdb2d6da73389585ed095ba59f958fb6',
    4: 'b0c64d36b8583274576beebcc5ee5fb43b481aaf1ed42ba222e67dbca281a361',
    5: '313bfc700de928c1f5acc6f5d7a48d30db036a062bdc1d4ec1c2b892ce37947d',
    6: '97b990c1464cfcf5a0cedf2b9b6ba6f09804dc2ba58e9138b664d127bf52c6d4',
    7: '4bbca67146897e36342c01f6699fbbb29d2319c612002667f7bd3f268701b62f',
    8: '0025fafc56a3a73e8a7d75f39798ecd90c793d898a071846b77245845696d26b',
    9: '4ecec27cfdd6fc405128fb4eab841598e741cc475d75ef2fbb4f12fd43789c2c',
    10: 'caa2342f8b95f389aa74441f140176dacab9a778842039490a07f616ae41ea84',
    11: '1a352facbf3851ace49253f9a590164252f4a804e496b118cca08d0e1e255fa5',
    12: '1d578afd39f086abd83ab2c4aba1866d54e9817e84b9e7343a08351e419115c1',
}

# SHA-256 del archivo segmentos/cuadriculas_z3.txt.
HUELLA_Z3 = 'f981aee282cf65e920511d8e1e669dd7cf7a93665853b193bbf7a528de8dcca7'

# El vector del Lema 5.
V5 = (10, 9, 7, 17, 0, 0)

# E: vectores de la región sin testigo. Cada uno lleva el lema que lo descarta.
EXCLUIDOS = {
    9: [(V5, 'Lema 5')],
    10: [((19, 10, 54, 5, 4, 0), 'Lema 6'), ((19, 10, 54, 6, 2, 0), 'Lema 6')],
    11: [((10, 11, 7, 21, 2, 0), 'Lema 7'), ((10, 11, 8, 21, 0, 0), 'Lema 7'),
         ((10, 11, 8, 21, 0, 1), 'Lema 7'), ((10, 11, 7, 21, 0, 2), 'Lema 7'),
         ((10, 11, 7, 22, 0, 0), 'Lema 7')]
        + [((22, 11, 70, C, 16 - 2 * C, 0), 'Lema 6') for C in range(1, 8)],
    12: [((25, 12, 88, C, 18 - 2 * C, 0), 'Lema 6') for C in range(1, 9)],
}

# P: vectores con eje partido, v_A y v_B. Solo ellos admiten una línea con eje.
P = {11: [(12, 11, 12, 24, 0, 0), (12, 11, 10, 25, 0, 1)]}


def le0(A, B):
    """A w + B a <= 0 para todo w >= a >= 0."""
    return A <= 0 and A + B <= 0


@functools.lru_cache(maxsize=1 << 19)
def fila_valida(n, m, i, fila, debajo, cols2w, r3p):
    """Reglas que miran la fila i: altura, (R1) a (R5) y (R3′).

    debajo es la fila i + 1, o '' si i es la fila de abajo.
    cols2w: columnas donde puede ir un 2w abajo; None si puede ir en cualquiera.
    r3p: True si vale (R3′), es decir, en la clase relajada."""
    abajo = i == m - 1
    if len(fila) != n or (not abajo and len(debajo) != n):
        return False
    for j in range(n):
        al, be = TIPO[fila[j]]
        A, B = n - 1 - j - al, m - 1 - i - be
        if A < 0 or A + B < 0:                                   # altura no negativa
            return False
        if j == n - 1 and al != 0:                               # (R4): 0 o a
            return False
        if abajo and be != 0:                                    # (R5): 0, w o 2w
            return False
        if abajo and al == 2 and cols2w is not None and j not in cols2w:   # 2w abajo solo en cols2w
            return False
        der = TIPO[fila[j + 1]] if j + 1 < n else None
        aba = TIPO[debajo[j]] if not abajo else None
        if der is not None and not le0(al - der[0] - 1, be - der[1]):     # (R1)
            return False
        if aba is not None and not le0(al - aba[0], be - aba[1] - 1):     # (R2)
            return False
        if (al, be) != (0, 0) and (A, B) != (0, 0):               # (R3): pureza
            puro = (der == (al - 1, be) or aba == (al, be - 1)
                    or (r3p and abajo and (al, be) == (1, 0) and j <= n - 3))   # (R3′)
            if not puro:
                return False
    return True


def cuadricula_valida(n, m, filas, cols2w=None, r3p=True):
    if len(filas) != m:
        return False
    return all(fila_valida(n, m, i, filas[i], filas[i + 1] if i + 1 < m else '', cols2w, r3p)
               for i in range(m))


def conteo_valido(filas, v):
    """#2w = H3, #(w + a) = C, #w = H3 + C + H y #a = C + V."""
    n, m, H3, C, H, V = v
    s = ''.join(filas)
    return (s.count('4'), s.count('3'), s.count('2'), s.count('1')) == (H3, C, H3 + C + H, C + V)


def falla_testigo(v, partes):
    """Motivo de falla del testigo de v, o None si vale. No mira la lista P.

    partes: lo que sigue al vector en la línea."""
    n, m = v[0], v[1]
    if not partes:
        return 'línea sin filas'
    eje = partes[0].startswith('eje:')
    filas = partes[1:] if eje else partes
    if any(c not in TIPO for r in filas for c in r):
        return 'celda desconocida'
    if not eje:
        if not cuadricula_valida(n, m, filas):
            return 'reglas'
    else:
        # Eje partido: dos cuadrículas estándar, con m1 y m - m1 filas.
        # Ver MEZCLA.md, §1, y el Lema 3 de TRES_MAS_UNO.md (Dos Caras).
        try:
            m1, q1, q2 = (int(x) for x in partes[0][4:].split(','))
        except ValueError:
            return 'datos del eje ilegibles'
        if not (1 <= m1 <= m - 1 and 0 <= q1 <= n // 3 and q2 >= 0
                and (q2 == 0 or q2 <= n // 3 - 1) and q1 + q2 <= v[2]):
            return 'datos de Dos Caras'
        if not (len(filas) == m
                and cuadricula_valida(n, m1, filas[:m1], frozenset(3 * t for t in range(q1)), False)
                and cuadricula_valida(n, m - m1, filas[m1:], frozenset(3 * u for u in range(q2)), False)):
            return 'reglas'
    if not conteo_valido(filas, v):
        return 'conteo'
    return None


def testigo_valido(v, partes):
    """True si el testigo de v cumple las reglas y el conteo."""
    return falla_testigo(v, partes) is None


def tabla_h3max(n, m):
    """t[c][d]: máximo de la suma de floor((n - 2c_t - v_t)/3) sobre m términos.

    Es la cota (f) de INDUCCION.md, §1.
    Los términos usan enteros c_t, v_t >= 0.
    Cumplen c_t + v_t <= m - 1 y 2c_t + v_t <= n.
    Las sumas de c_t y de v_t dan c y d.
    Vale -1 si no hay tales enteros."""
    T = m * (m - 1)
    opciones = [(c, d, (n - 2 * c - d) // 3) for c in range(m) for d in range(m - c) if 2 * c + d <= n]
    t = [[-1] * (T + 1) for _ in range(T + 1)]
    t[0][0] = 0
    for _ in range(m):
        u = [[-1] * (T + 1) for _ in range(T + 1)]
        for c0 in range(T + 1):
            for d0 in range(T + 1):
                b = t[c0][d0]
                if b < 0:
                    continue
                for c, d, g in opciones:
                    if c0 + c <= T and d0 + d <= T and u[c0 + c][d0 + d] < b + g:
                        u[c0 + c][d0 + d] = b + g
        t = u
    return t


def en_region(v, t):
    """Cotas (a) a (f) de INDUCCION.md, §1. t es tabla_h3max(n, m)."""
    n, m, H3, C, H, V = v
    bm, bn = m * (m - 1) // 2, n * (n - 1) // 2
    return (n >= 4 and H3 >= 1 and C >= 1 and H >= 0 and V >= 0      # (a)
            and C + V <= bm                                           # (b)
            and 2 * C + V <= n * (m // 2)                             # (c)
            and 3 * H3 + C + H <= bn                                  # (d)
            and 3 * H3 + 4 * C + 2 * H + 2 * V <= n * m               # (e)
            and t[2 * C][2 * V] >= H3)                                # (f)


def cuenta_region(n, m, t):
    """Cantidad de vectores de R_m(n)."""
    bm, bn = m * (m - 1) // 2, n * (n - 1) // 2
    total = 0
    for C in range(1, bm + 1):
        for V in range(0, bm - C + 1):
            if 2 * C + V > n * (m // 2):
                break
            for H3 in range(1, t[2 * C][2 * V] + 1):
                hd = bn - 3 * H3 - C
                he = n * m - 3 * H3 - 4 * C - 2 * V
                if hd < 0 or he < 0:
                    break
                total += min(hd, he // 2) + 1
    return total


def o_de(n):
    """Mayor entero <= n/3 con la paridad de n (INDUCCION.md, Lema 6)."""
    o = n // 3
    return o if o % 2 == n % 2 else o - 1


def en_X(v):
    """True si v está en X: carga nm, V = 0 y H3 > m·o(n).

    El Lema 6 descarta los vectores de X. El Lema 8 lo lleva por el paso."""
    n, m, H3, C, H, V = v
    return 3 * H3 + 4 * C + 2 * H + 2 * V == n * m and V == 0 and H3 > m * o_de(n)


def cumple_g(v):
    """True si v cumple la cota (g) del Lema 7 (INDUCCION.md, §4).

    Cada punto q de Q lleva un tipo (d, e, h, x) de enteros >= 0.
    d, e, h y x cuentan las rectas (2,2), (3,1), (2,1) y (1,2) por q.
    El tipo cumple 2d + e + h + 2x <= m y d + 2e + h <= n - 1.
    La cota pide n tipos con suma igual a la meta M = (2C, 3H3, 2H, V).
    Bajar una coordenada de un tipo da otro tipo: las cotas tienen coeficientes >= 0.
    Así basta una suma >= M. Luego se baja cada coordenada hasta M.
    Por eso cada tipo lleva el mayor x posible.
    Por eso también la cuenta trunca en M cada tipo y cada suma parcial.
    Vale min(min(s, M) + min(t, M), M) = min(s + t, M) para s, t >= 0.
    Así la suma truncada es M si y solo si la suma es >= M.
    Un tipo menor o igual que otro sobra. El otro da una suma mayor o igual."""
    n, m, H3, C, H, V = v
    M = (2 * C, 3 * H3, 2 * H, V)
    tipos = {(min(d, M[0]), min(e, M[1]), min(h, M[2]), min((m - 2 * d - e - h) // 2, M[3]))
             for d in range(m + 1) for e in range(m + 1) for h in range(m + 1)
             if 2 * d + e + h <= m and d + 2 * e + h <= n - 1}
    tipos = [t for t in tipos if not any(u != t and all(a <= b for a, b in zip(t, u)) for u in tipos)]
    sumas = {(0, 0, 0, 0)}
    for _ in range(n):
        sumas = {(min(a + d, M[0]), min(b + e, M[1]), min(c + h, M[2]), min(y + x, M[3]))
                 for a, b, c, y in sumas for d, e, h, x in tipos}
    return M in sumas


def controla_listas(m, tablas):
    """Controla las listas E y P de m. Devuelve las fallas.

    tablas: tabla_h3max(n, m) para cada n del cono.
    Cada vector está en la región y cumple la hipótesis de su lema.
    Cada vector cumple n <= 2m o está en X."""
    fallas = []
    lista = EXCLUIDOS.get(m, []) + [(v, 'P') for v in P.get(m, [])]
    vectores = [v for v, _ in lista]
    if len(set(vectores)) != len(vectores):
        fallas.append(('listas', 'vector repetido en E ∪ P', m))
    for v, lema in lista:
        if len(v) != 6 or v[1] != m or v[0] not in tablas:
            fallas.append(('listas', 'fuera del cono', v))
            continue
        if not en_region(v, tablas[v[0]]):
            fallas.append(('listas', 'fuera de la región', v))
        if not (v[0] <= 2 * m or en_X(v)):
            fallas.append(('listas', 'n > 2m y fuera de X', v))
        if lema == 'Lema 5' and v != V5:
            fallas.append(('listas', 'el Lema 5 trata solo v_5', v))
        elif lema == 'Lema 6' and not en_X(v):
            fallas.append(('listas', 'no cumple la hipótesis del Lema 6', v))
        elif lema == 'Lema 7' and cumple_g(v):
            fallas.append(('listas', 'cumple la cota (g) del Lema 7', v))
        elif lema not in ('Lema 5', 'Lema 6', 'Lema 7', 'P'):
            fallas.append(('listas', 'lema desconocido', (v, lema)))
    return fallas


def controla_linea(linea, m, tablas):
    """Controla una línea de testigo. Devuelve (v, motivo, eje).

    motivo es None si la línea vale. eje es True si la línea trae un eje partido.
    Una excepción de lectura da el motivo 'línea ilegible'."""
    try:
        if isinstance(linea, bytes):
            linea = linea.decode('ascii')
        partes = linea.rstrip('\n').split(';')
        v = tuple(int(x) for x in partes[0].split(','))
        eje = len(partes) > 1 and partes[1].startswith('eje:')
        if len(v) != 6 or v[1] != m or v[0] not in tablas:
            return v, 'fuera del cono', eje
        if not en_region(v, tablas[v[0]]):
            return v, 'fuera de la región', eje
        if eje and v not in P.get(m, []):
            return v, 'eje partido fuera de P', eje
        return v, falla_testigo(v, partes[1:]), eje
    except (ValueError, IndexError, KeyError, TypeError) as e:
        return None, f'línea ilegible ({type(e).__name__})', False


class Marcas:
    """Un bit por vector de la región, para no contar dos veces un testigo."""

    def __init__(self, n, m):
        self.bm, self.bn = m * (m - 1) // 2, n * (n - 1) // 2
        self.h3 = self.bn // 3
        self.b = bytearray(((self.bm + 1) ** 2 * (self.h3 + 1) * (self.bn + 1)) // 8 + 1)

    def marca(self, v):
        """Marca v. Devuelve False si ya estaba marcado."""
        n, m, H3, C, H, V = v
        k = ((C * (self.bm + 1) + V) * (self.h3 + 1) + H3) * (self.bn + 1) + H
        bit = 1 << (k & 7)
        if self.b[k >> 3] & bit:
            return False
        self.b[k >> 3] |= bit
        return True


def muestra(linea):
    """Comienzo de una línea, para un mensaje de falla."""
    if isinstance(linea, bytes):
        linea = linea[:80].decode('ascii', 'replace')
    return linea[:80].rstrip('\n')


def verifica_m(carpeta, m, z3):
    """Controla la base de m. Imprime un resumen y devuelve la lista de fallas."""
    t0 = time.time()
    fallas = []
    tablas = {n: tabla_h3max(n, m) for n in range(4, 2 * m + 4)}
    marcas = {n: Marcas(n, m) for n in tablas}
    con_testigo = {n: 0 for n in tablas}
    excluidos = {n: 0 for n in tablas}
    repetidas = {'testigos': 0, 'z3': 0}
    ejes = set()
    leidas = 0

    def procesa(linea, origen):
        v, motivo, eje = controla_linea(linea, m, tablas)
        if motivo is not None:
            fallas.append((origen, motivo, muestra(linea) if v is None else v))
            return
        if marcas[v[0]].marca(v):
            con_testigo[v[0]] += 1
        else:
            repetidas[origen] += 1
        if eje:
            ejes.add(v)

    ruta = os.path.join(carpeta, f'testigos_m{m}.gz')
    h = hashlib.sha256()
    try:
        with gzip.open(ruta, 'rb') as f:
            for crudo in f:
                h.update(crudo)
                leidas += 1
                procesa(crudo, 'testigos')
                if leidas % 2_000_000 == 0:
                    fila_valida.cache_clear()
    except (OSError, EOFError, zlib.error) as e:
        fallas.append(('testigos', 'archivo ilegible', f'{type(e).__name__}: {e}'))
    huella = h.hexdigest()
    if huella != HUELLAS.get(m):
        fallas.append(('testigos', 'huella distinta', huella))
    for linea in z3.get(m, []):
        procesa(linea, 'z3')

    fallas += controla_listas(m, tablas)
    for v, _ in EXCLUIDOS.get(m, []):
        if len(v) == 6 and v[1] == m and v[0] in tablas and en_region(v, tablas[v[0]]):
            if marcas[v[0]].marca(v):
                excluidos[v[0]] += 1
            else:
                fallas.append(('excluidos', 'tiene testigo', v))
    for v in P.get(m, []):
        if v not in ejes:
            fallas.append(('P', 'sin eje partido', v))
    total_region = 0
    for n in sorted(tablas):
        r = cuenta_region(n, m, tablas[n])
        total_region += r
        if con_testigo[n] + excluidos[n] != r:
            fallas.append(('cobertura', 'testigos y excluidos no dan la región',
                           f'n={n}: región {r}, con testigo {con_testigo[n]}, excluidos {excluidos[n]}'))
    print(f'm={m}: {leidas} líneas de testigos y {len(z3.get(m, []))} de z3; '
          f'{sum(con_testigo.values())} vectores con testigo, {len(ejes)} con eje partido; '
          f'líneas que repiten un vector: {sum(repetidas.values())} ({repetidas["z3"]} de z3); '
          f'región {total_region}; excluidos {len(EXCLUIDOS.get(m, []))}; '
          f'huella {"igual" if huella == HUELLAS.get(m) else "DISTINTA"}; {len(fallas)} fallas '
          f'({time.time() - t0:.0f} s)', flush=True)
    for x in fallas[:20]:
        print('  FALLA', x, flush=True)
    if len(fallas) > 20:
        print(f'  ... y {len(fallas) - 20} fallas más', flush=True)
    return fallas


def lee_z3(ruta):
    """Lee las cuadrículas de z3. Devuelve (líneas por m, huella, fallas)."""
    try:
        with open(ruta, 'rb') as f:
            datos = f.read()
    except OSError as e:
        return {}, None, [('z3', 'archivo ilegible', f'{type(e).__name__}: {e}')]
    z3, fallas = {}, []
    for k, linea in enumerate(datos.decode('utf-8', 'replace').split('\n'), 1):
        if not linea.strip() or linea.startswith('#'):
            continue
        try:
            z3.setdefault(int(linea.split(';')[0].split(',')[1]), []).append(linea)
        except (ValueError, IndexError):
            fallas.append(('z3', 'línea ilegible', f'línea {k}: {linea[:60]}'))
    return z3, hashlib.sha256(datos).hexdigest(), fallas


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    carpeta = sys.argv[1]
    aqui = os.path.dirname(os.path.abspath(__file__))
    z3, huella, fallas = lee_z3(os.path.join(aqui, '..', 'segmentos', 'cuadriculas_z3.txt'))
    if huella is not None and huella != HUELLA_Z3:
        fallas.append(('z3', 'huella distinta', huella))
    print(f'cuadriculas_z3.txt: {sum(len(x) for x in z3.values())} líneas; '
          f'huella {"igual" if huella == HUELLA_Z3 else "DISTINTA"}; {len(fallas)} fallas', flush=True)
    for x in fallas:
        print('  FALLA', x, flush=True)
    bien = not fallas
    for arg in sys.argv[2:]:
        try:
            m = int(arg)
        except ValueError:
            m = None
        if m not in HUELLAS:
            print(f'm={arg}: sin huella', flush=True)
            print('  FALLA', ('argumentos', 'm fuera de 2 a 12', arg), flush=True)
            bien = False
            continue
        bien = not verifica_m(carpeta, m, z3) and bien
    print('TODO PASA' if bien else 'HAY FALLAS', flush=True)
    sys.exit(0 if bien else 1)


if __name__ == '__main__':
    main()
