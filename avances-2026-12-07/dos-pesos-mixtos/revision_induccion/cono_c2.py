"""Ronda 7: el Lema C2 de CONO.md (el Lema 5 con dos caras), con código propio.

No usa el código de cono/ ni de segmentos/.

Notación de CONO.md, §4.3. d = n - 3. Unidad de la columna j: (j, d - j, 0) en la cara z = 0
y (j, 0, d - j) en la cara y = 0. A: monomios de grado d con y >= 1 y z >= 1.
L3 llega hasta el empaque máximo de ternas D(n).

Modos:
  python3 cono_c2.py conteo nmax
      La cuenta de la prueba con n >= 10: L3 <= |A \\ R|, con R la clase mínima de y - z mod 3.
  python3 cono_c2.py ejes nmax
      C2 con S y K sacados de filas de abajo válidas de las dos cuadrículas, con L3 = D(n).
      Para eje1: con cada fila 1 y cada contenido (k, l), ¿alguna disposición cumple (iii) y C2?
  python3 cono_c2.py control casos
      Compara la cobertura mínima de ejes con una búsqueda exhaustiva, en casos al azar.
  python3 cono_c2.py esquina nmax
      La regla de (iii) con una cuadrícula 2 de una fila (línea 491 de CONO.md), 4 <= n <= nmax.
  python3 cono_c2.py chico
      Con 4 <= n <= 9. Primero, el caso de CONO.md: K1 y K2 son los complementos y L3 = D(n).
      Cuenta los casos donde falla la construcción con A. Después decide C2 en sí:
      el máximo de monomios de A que se pueden borrar sin perder la pureza, por fuerza bruta.
"""
import sys
import time
from itertools import combinations

import numpy as np


def empaque(n):
    """Máximo de ternas de un empaque de pares (sistema triple parcial)."""
    x = (n * ((n - 1) // 2)) // 3
    if n % 6 == 5:
        x -= 1
    return x


def clases(n):
    d = n - 3
    A = [(x, y, d - x - y) for x in range(d + 1) for y in range(1, d - x) if d - x - y >= 1]
    t = [0, 0, 0]
    for (_, y, z) in A:
        t[(y - z) % 3] += 1
    return A, t


def modo_conteo(nmax):
    malos = []
    for n in range(10, nmax + 1):
        A, t = clases(n)
        fuera = len(A) - min(t)
        cota = (n * ((n - 1) // 2)) // 3
        assert len(A) == (n - 3) * (n - 4) // 2
        assert fuera >= -(-(n - 3) * (n - 4) // 3)
        if not (cota <= fuera and empaque(n) <= cota):
            malos.append(n)
    print(f'n de 10 a {nmax}: |A| = C(n - 3, 2); |A \\ R| >= ceil((n - 3)(n - 4)/3); '
          f'D(n) <= floor(n floor((n - 1)/2)/3) <= |A \\ R|. Fallas: {malos}', flush=True)
    for n in (10, 11, 12):
        A, t = clases(n)
        print(f'  n={n}: |A| = {len(A)}, clases {t}, |A \\ R| = {len(A) - min(t)}, D(n) = {empaque(n)}, '
              f'cota de la nota {(n * ((n - 1) // 2)) // 3}', flush=True)


def sin_vecinas(d):
    out = []
    for r in range(d + 2):
        for s in combinations(range(d + 1), r):
            if all(b - a >= 2 for a, b in zip(s, s[1:])):
                out.append(frozenset(s))
    return out


_UNOS = {}


def unos(k):
    """Cantidad de bits en 1 de cada entero menor que 2^k."""
    if k not in _UNOS:
        v = np.arange(1 << k, dtype=np.int64)
        c = np.zeros(1 << k, dtype=np.int64)
        for b in range(k):
            c += (v >> b) & 1
        _UNOS[k] = c
    return _UNOS[k]


def max_borrables(n, S1, S2):
    """Máximo de monomios de A borrables con la pureza en grado d - 1. Se borran las
    unidades de S1 y S2. Las demás unidades quedan (el peor K). Devuelve None si la
    esquina deja sin sucesor a (d - 1, 0, 0)."""
    d = n - 3
    A, _ = clases(n)
    idx = {mono: i for i, mono in enumerate(A)}
    borr = set()
    for j in S1:
        borr.add((j, d - j, 0))
    for j in S2:
        borr.add((j, 0, d - j))
    restr = []
    for x in range(d):
        for y in range(d - x):
            z = d - 1 - x - y
            mu = (x, y, z)
            suc = [(x + 1, y, z), (x, y + 1, z), (x, y, z + 1)]
            cara_viva = any(s not in idx and s not in borr for s in suc)
            if cara_viva:
                continue
            en_A = [idx[s] for s in suc if s in idx]
            if not en_A:
                return None
            restr.append(sum(1 << i for i in en_A))
    k = len(A)
    todos = np.arange(1 << k, dtype=np.int64)
    ok = np.ones(1 << k, dtype=bool)
    for r in restr:
        ok &= (todos & r) != 0
    if not ok.any():
        return None
    minimo = int(unos(k)[ok].min())
    return k - minimo, len(borr)


def modo_chico():
    print('Caso de CONO.md: K1 y K2 complementos, L3 = D(n), |U| >= 1, construcción con A.', flush=True)
    for n in range(4, 10):
        d = n - 3
        A, t = clases(n)
        fuera = len(A) - min(t)
        L3 = empaque(n)
        fs = sin_vecinas(d)
        casos = fallas = exactas = 0
        for S1 in fs:
            for S2 in fs:
                if len(S1) + len(S2) > L3:
                    continue
                if (d in S1) != (d in S2):       # (iii) con K complementos
                    continue
                U = len(S1) + len(S2) - (1 if d in S1 and d in S2 else 0)
                if U < 1:
                    continue
                casos += 1
                if L3 - U > fuera:
                    fallas += 1
                r = max_borrables(n, S1, S2)
                if r is None or r[0] < L3 - U:
                    exactas += 1
        print(f'  n={n}: D(n) = {L3}, |A \\ R| = {fuera}; {casos} casos; la construcción con A falla en {fallas}; '
              f'ningún borrado en A sirve en {exactas}', flush=True)
    print('C2 en sí, con el peor K: máximo de borrados en A por fuerza bruta.', flush=True)
    for n in range(4, 10):
        d = n - 3
        L3max = empaque(n)
        fs = sin_vecinas(d)
        malos = {}
        total = 0
        for S1 in fs:
            for S2 in fs:
                if len(S1) + len(S2) > L3max:
                    continue
                r = max_borrables(n, S1, S2)
                # control: la construcción con A borra A \ R entero y conserva la pureza
                A_, t_ = clases(n)
                assert r is not None and r[0] >= len(A_) - min(t_), (n, S1, S2, r)
                for L3 in range(max(1, len(S1) + len(S2)), L3max + 1):
                    total += 1
                    if r is None or r[0] < L3 - r[1]:
                        U = None if r is None else r[1]
                        clave = (L3, U)
                        malos.setdefault(clave, []).append((sorted(S1), sorted(S2)))
        txt = '; '.join(f'L3 = {L3}, |U| = {U}: {len(v)} casos, p. ej. S1 = {v[0][0]}, S2 = {v[0][1]}'
                        for (L3, U), v in sorted(malos.items(), key=lambda x: (x[0][0], -1 if x[0][1] is None else x[0][1])))
        con_u = sum(len(v) for (L3, U), v in malos.items() if U)
        print(f'  n={n}: {total} casos (S1, S2, L3); C2 falla en {sum(len(v) for v in malos.values())}, '
              f'{con_u} de ellos con |U| >= 1. {txt}', flush=True)


# ------------------------------------------------------------------ ejes

def filas_abajo(n):
    """Toda fila de abajo válida: 0, w (1) o 2w (2) en cada columna. La última es 0.
    Un 2w va en j <= n - 3 y pide una w en j + 1. Una w va en j <= n - 2."""
    res = []

    def rec(j, r):
        if j == n - 1:
            res.append(tuple(r + [0]))
            return
        rec(j + 1, r + [0])
        rec(j + 1, r + [1])
        if j <= n - 3:
            rec(j + 2, r + [2, 1])
    rec(0, [])
    return res


def s_k(n, r):
    """S: columnas con 2w. K: columnas j <= n - 3 con una w pura solo por (R3′),
    es decir, con vecina derecha distinta de 0. llena: ninguna celda 0 antes de n - 1."""
    d = n - 3
    S = frozenset(j for j in range(n) if r[j] == 2)
    K = frozenset(j for j in range(d + 1) if r[j] == 1 and r[j + 1] != 0)
    llena = all(r[j] != 0 for j in range(n - 1))
    return S, K, llena


def min_cobertura(mascaras):
    """Mínimo de bits que tocan cada máscara (ramificación sobre la máscara más chica)."""
    mejor = [64]

    def rec(elegido, cuenta, pend):
        if cuenta >= mejor[0]:
            return
        falta = [x for x in pend if not x & elegido]
        if not falta:
            mejor[0] = cuenta
            return
        x = min(falta, key=lambda y: bin(y).count('1'))
        while x:
            b = x & -x
            rec(elegido | b, cuenta + 1, falta)
            x ^= b
    rec(0, 0, mascaras)
    return mejor[0]


_CACHE = {}


def max_borrables_libres(n, U, Ku):
    """Máximo de monomios de grado d borrables fuera de U y de las unidades de K,
    con la pureza en grado d - 1. None si algún monomio queda sin sucesor posible."""
    clave = (n, U, Ku)
    if clave in _CACHE:
        return _CACHE[clave]
    d = n - 3
    mons = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
    F = [p for p in mons if p not in U and p not in Ku]
    idx = {p: i for i, p in enumerate(F)}
    masc = []
    res = None
    ok = True
    for x in range(d):
        for y in range(d - x):
            z = d - 1 - x - y
            suc = [(x + 1, y, z), (x, y + 1, z), (x, y, z + 1)]
            if any(t in Ku for t in suc):
                continue
            m = sum(1 << idx[t] for t in suc if t in idx)
            if not m:
                ok = False
                break
            masc.append(m)
        if not ok:
            break
    if ok:
        res = len(F) - min_cobertura(masc)
    _CACHE[clave] = res
    return res


def modo_ejes(nmax):
    """C2 en los ejes. S y K salen de filas de abajo válidas de las dos cuadrículas.
    Toma L3 = D(n), el peor caso. Omite los casos vacíos: |S1| + |S2| > D(n), o |U| = 0
    (un vector con H3 >= 1 tiene un 2w abajo, por U1).
    Primero cuenta las cuádruplas (S1, K1, S2, K2) distintas, sacadas de filas válidas,
    donde C2 falla.
    Después, para eje1: la cuadrícula 1 es la de v', con H3(v') >= 1. Por U1, S1 no es vacío.
    La fila de la cuadrícula 2 se elige. Para cada fila 1 y cada contenido (k, l),
    ¿hay una disposición con (iii) y C2?"""
    for n in range(4, nmax + 1):
        t0 = time.time()
        d = n - 3
        D = empaque(n)
        filas = filas_abajo(n)
        clases1 = sorted({s_k(n, r)[:2] for r in filas}, key=lambda x: (sorted(x[0]), sorted(x[1])))
        por_kl = {}
        for r in filas:
            S, K, llena = s_k(n, r)
            k = r.count(2)
            por_kl.setdefault((k, r.count(1) - k), set()).add((S, K, llena))

        def sirve(S1, K1, S2, K2):
            if (d in S1 and d in K2) or (d in S2 and d in K1):
                return False                                   # (iii)
            U = frozenset({(j, d - j, 0) for j in S1} | {(j, 0, d - j) for j in S2})
            Ku = frozenset({(j, d - j, 0) for j in K1} | {(j, 0, d - j) for j in K2})
            mb = max_borrables_libres(n, U, Ku)
            return mb is not None and D - len(U) <= mb

        pares = fallas = pares1 = fallas1 = 0
        ej_par = None
        for (S1, K1) in clases1:
            for (S2, K2) in clases1:
                if len(S1) + len(S2) > D or not (S1 or S2):
                    continue
                if (d in S1 and d in K2) or (d in S2 and d in K1):
                    continue
                pares += 1
                pares1 += bool(S1)
                if not sirve(S1, K1, S2, K2):
                    fallas += 1
                    fallas1 += bool(S1)
                    if S1 and ej_par is None:
                        ej_par = (sorted(S1), sorted(K1), sorted(S2), sorted(K2))
        res = {}
        ej = {}
        lista = []
        for (S1, K1) in clases1:
            for (k, l), disp in por_kl.items():
                if len(S1) + k > D or not S1:
                    continue                                   # v' pide H3 >= 1: S1 no vacío, por U1
                llena = 2 * k + l == n - 1
                res.setdefault(llena, [0, 0, 0])
                res[llena][0] += 1
                if not any(sirve(S1, K1, S2, K2) for (S2, K2, _) in disp):
                    con_iii = any(not ((d in S1 and d in K2) or (d in S2 and d in K1)) for (S2, K2, _) in disp)
                    res[llena][1 if con_iii else 2] += 1
                    if con_iii:
                        ej.setdefault(llena, (sorted(S1), sorted(K1), k, l))
                    if not llena:
                        lista.append((sorted(S1), sorted(K1), k, l))
        txt = '; '.join(f'fila 2 {"llena" if ll else "no llena"}: {res[ll][0]} casos; sin disposición '
                        f'por C2 en {res[ll][1]} y solo por (iii) en {res[ll][2]}'
                        f'{"; p. ej. por C2 (S1, K1, k, l) = " + str(ej[ll]) if ll in ej else ""}'
                        for ll in sorted(res))
        print(f'n={n}: D(n) = {D}; {len(filas)} filas de abajo, {len(clases1)} pares (S, K). '
              f'Cuádruplas (S1, K1, S2, K2) con (ii), (iii) y |U| >= 1: {pares}; C2 falla en {fallas}. '
              f'Con S1 no vacío: {pares1}; C2 falla en {fallas1}; p. ej. {ej_par}. '
              f'eje1, por fila 1 y contenido (k, l): {txt} ({time.time() - t0:.1f} s)', flush=True)
        if lista:
            print(f'n={n}: casos sin disposición con fila 2 no llena (S1, K1, k, l): {lista[:60]}', flush=True)


def modo_control(casos):
    """Compara max_borrables_libres con una búsqueda exhaustiva, en casos al azar con 5 <= n <= 8."""
    import random
    random.seed(7)

    def bruto(n, U, Ku):
        d = n - 3
        mons = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
        F = [p for p in mons if p not in U and p not in Ku]
        preds = [(x, y, d - 1 - x - y) for x in range(d) for y in range(d - x)]

        def puro(B):
            return all(any(t not in B for t in ((x + 1, y, z), (x, y + 1, z), (x, y, z + 1)))
                       for (x, y, z) in preds)
        if not puro(set(U)):
            return None
        for r in range(len(F), -1, -1):
            for borr in combinations(F, r):
                if puro(set(borr) | set(U)):
                    return r
        return None
    total = distintos = 0
    for n in (5, 6, 7, 8):
        d = n - 3
        for _ in range(casos):
            S1 = {j for j in range(d + 1) if random.random() < 0.3}
            S2 = {j for j in range(d + 1) if random.random() < 0.3}
            K1 = {j for j in range(d + 1) if j not in S1 and random.random() < 0.6}
            K2 = {j for j in range(d + 1) if j not in S2 and random.random() < 0.6}
            U = frozenset({(j, d - j, 0) for j in S1} | {(j, 0, d - j) for j in S2})
            Ku = frozenset({(j, d - j, 0) for j in K1} | {(j, 0, d - j) for j in K2}) - U
            total += 1
            distintos += max_borrables_libres(n, U, Ku) != bruto(n, U, Ku)
    print(f'control de la cobertura mínima: {total} casos al azar, {distintos} distintos de la búsqueda exhaustiva',
          flush=True)


def modo_esquina(nmax):
    """La regla de la línea 491 de CONO.md, solo para (iii), con una cuadrícula 2 de una fila.
    Regla: hay disposición con (iii) salvo con fila llena y (k = 0, d en S1) o (l = 0, d en K1)."""
    for n in range(4, nmax + 1):
        d = n - 3
        filas = filas_abajo(n)
        clases = {s_k(n, r)[:2] for r in filas}
        por_kl = {}
        for r in filas:
            S, K, llena = s_k(n, r)
            k = r.count(2)
            por_kl.setdefault((k, r.count(1) - k), set()).add((S, K))
        malos = 0
        for (S1, K1) in clases:
            for (k, l), disp in por_kl.items():
                hay = any(not ((d in S1 and d in K2) or (d in S2 and d in K1)) for (S2, K2) in disp)
                llena = 2 * k + l == n - 1
                regla = not (llena and ((k == 0 and d in S1) or (l == 0 and d in K1)))
                malos += hay != regla
        print(f'n={n}: {len(clases)} pares (S1, K1) y {len(por_kl)} contenidos (k, l); '
              f'discrepancias con la regla: {malos}', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'esquina':
        modo_esquina(int(sys.argv[2]))
        raise SystemExit
    if modo == 'control':
        modo_control(int(sys.argv[2]))
        raise SystemExit
    if modo == 'ejes':
        modo_ejes(int(sys.argv[2]))
        raise SystemExit
    if modo == 'conteo':
        modo_conteo(int(sys.argv[2]))
    elif modo == 'chico':
        modo_chico()
    else:
        raise SystemExit(__doc__)
