"""Base de la inducción por bloques angostos (INDUCCION.md, §4).

Un bloque genérico tiene ancho 1 a 4 y alto m. Cumple las reglas por dentro.
Su última columna lleva solo 0, a y una w abajo. Cada a está sobre un 0.
Así un bloque se pega a la izquierda de cualquier columna: (R1) vale con cualquier vecina,
y la pureza de su última columna no mira a la derecha.

La cuadrícula es una fila de bloques genéricos y un bloque final de ancho 2 a 5.
El bloque final usa el dominio exacto de las últimas columnas: (R4) y las alturas.

El programa arma, para cada vector de R_m(n) con n <= 2m + 3, una cuadrícula así.
Busca la suma con una mochila sobre los conteos (#2w, #(w+a), #a, #w).
Controla cada cuadrícula con induccion.controla, que usa mezcla.verifica_grilla.
Si un vector no se descompone, busca una cuadrícula relajada con z3 (mezcla.relajado_q).
induccion.controla la controla, así la prueba no depende de z3.
Los vectores de NO_REALIZABLES quedan fuera de la base. Los Lemas 5 y 6 de INDUCCION.md
prueban que no vienen de ninguna configuración.

Modo:
  python3 bloques.py base m [testigos.gz]      (n de 4 a 2m + 3)

Con el tercer argumento, el programa escribe los testigos en un archivo gzip.
Cada línea es 'n,m,H3,C,H,V;fila 0;...;fila m-1'. La fila 0 es la de arriba.
Cada celda es un tipo de TIP: 0, a, w, w + a, 2w.
"""
import gzip
import sys
import time
from functools import lru_cache

import numpy as np

import induccion as ind
import mezcla as mz

HOR, VER, TIP, resta = mz.HOR, mz.VER, mz.TIP, mz.resta
GEN = 1000  # n genérico: toda columna de un bloque genérico cumple j <= n - 3
KG = 4      # ancho máximo de un bloque genérico
KF = 5      # ancho máximo del bloque final


def pura_celda(n, m, j, i, t, der, abajo):
    """Pureza de la celda (j, i) de tipo t. der y abajo son None si no hay vecina."""
    if t == 0:
        return True
    hA, hB = n - 1 - j, m - 1 - i
    if (hA - TIP[t][0], hB - TIP[t][1]) == (0, 0):
        return True
    r = resta(t, 0, 1)
    if r is not None and abajo is not None and abajo == r:
        return True
    r = resta(t, 1, 0)
    if r is not None and der is not None and der == r:
        return True
    return i == m - 1 and t == 2 and j <= n - 3


@lru_cache(None)
def filas_validas(n, m, j0, k, i, final):
    """Palabras de ancho k para la fila i, en las columnas j0 a j0 + k - 1.
    En un bloque genérico, la última celda vale 0, a o w."""
    doms = [sorted(ind.dominio(n, m, j0 + j, i)) for j in range(k)]
    out = []

    def rec(p):
        if len(p) == k:
            if final or p[-1] in (0, 1, 2):
                out.append(tuple(p))
            return
        for t in doms[len(p)]:
            if p and (p[-1], t) not in HOR:
                continue
            rec(p + [t])
    rec([])
    return tuple(out)


def fila_pura(n, m, j0, i, r, abajo):
    for j in range(len(r)):
        der = r[j + 1] if j + 1 < len(r) else None
        if not pura_celda(n, m, j0 + j, i, r[j], der, None if abajo is None else abajo[j]):
            return False
    return True


def cuenta_fila(r):
    return (r.count(4), r.count(3), r.count(1), r.count(2))


def suma(c, d):
    return tuple(x + y for x, y in zip(c, d))


def bloques_dp(n, m, j0, k, final):
    """DP por filas, de arriba abajo. Capa i: palabra de la fila i -> conteos alcanzables."""
    capas = []
    est = {}
    for r in filas_validas(n, m, j0, k, 0, final):
        est.setdefault(r, set()).add(cuenta_fila(r))
    capas.append(est)
    for i in range(1, m):
        nuevo = {}
        cand = filas_validas(n, m, j0, k, i, final)
        for r, conts in est.items():
            for s in cand:
                if all((r[j], s[j]) in VER for j in range(k)) and fila_pura(n, m, j0, i - 1, r, s):
                    cs = cuenta_fila(s)
                    dst = nuevo.setdefault(s, set())
                    for c in conts:
                        dst.add(suma(c, cs))
        est = nuevo
        capas.append(est)
    return capas


class Familia:
    """Bloques de ancho k en las columnas j0 a j0 + k - 1 de una cuadrícula de n columnas."""

    def __init__(self, n, m, j0, k, final):
        self.n, self.m, self.j0, self.k, self.final = n, m, j0, k, final
        self.capas = bloques_dp(n, m, j0, k, final)
        self.conteos = set()
        for r, conts in self.capas[-1].items():
            if fila_pura(n, m, j0, m - 1, r, None):
                self.conteos |= conts
        self.cache = {}

    def bloque(self, obj):
        """Un bloque (lista de m filas) con conteo obj."""
        if obj in self.cache:
            return self.cache[obj]
        n, m, j0, k = self.n, self.m, self.j0, self.k
        r = next(s for s, conts in self.capas[-1].items()
                 if obj in conts and fila_pura(n, m, j0, m - 1, s, None))
        filas, c = [r], obj
        for i in range(m - 1, 0, -1):
            c = tuple(x - y for x, y in zip(c, cuenta_fila(r)))
            r = next(s for s, conts in self.capas[i - 1].items()
                     if c in conts and all((s[j], r[j]) in VER for j in range(k))
                     and fila_pura(n, m, j0, i - 1, s, r))
            filas.append(r)
        filas.reverse()
        self.cache[obj] = filas
        return filas


# INDUCCION.md: ninguna configuración da estos vectores. El valor dice qué lema lo prueba.
NO_REALIZABLES = {
    (10, 9, 7, 17, 0, 0): 'Lema 5',
    (19, 10, 54, 5, 4, 0): 'Lema 6',
    (19, 10, 54, 6, 2, 0): 'Lema 6',
}
TOPE_Z3 = 3600000   # milisegundos por vector


def modo_base(m, salida=None):
    t0 = time.time()
    out = gzip.open(salida, 'wt') if salida else None

    def anota(v, filas):
        if out:
            out.write(','.join(map(str, v)) + ';' + ';'.join(''.join(map(str, r)) for r in filas) + '\n')
    K = m * (m - 1) // 2
    ns = list(range(4, 2 * m + 4))
    nmax = max(ns)
    dims = (m * (nmax // 3) + 2, K + 1, K + 1, nmax * m // 2 + 2)   # #2w, #(w+a), #a, #w
    dentro = lambda c: all(c[x] < dims[x] for x in range(4))
    gen = {k: Familia(GEN, m, 0, k, False) for k in range(1, KG + 1)}
    # un bloque de ancho k que suma dos bloques más angostos no agrega nada a la mochila
    lista = []
    for k in range(1, KG + 1):
        utiles = set(gen[k].conteos)
        for k1 in range(1, k // 2 + 1):
            utiles -= {suma(p, q) for p in gen[k1].conteos for q in gen[k - k1].conteos}
        lista += [(k, c) for c in sorted(utiles) if dentro(c)]
    print(f'm={m}: {len(lista)} bloques genéricos útiles ({time.time() - t0:.0f} s)', flush=True)

    # mochila: alc[w] = conteos que suman bloques de ancho total w; pad = último bloque
    alc = [np.zeros(dims, dtype=bool) for _ in range(nmax)]
    pad = [np.full(dims, -1, dtype=np.int32) for _ in range(nmax)]
    alc[0][0, 0, 0, 0] = True
    for w in range(1, nmax):
        for b, (k, c) in enumerate(lista):
            if k > w:
                continue
            a0, a1, a2, a3 = c
            src = alc[w - k][:dims[0] - a0, :dims[1] - a1, :dims[2] - a2, :dims[3] - a3]
            dst = alc[w][a0:, a1:, a2:, a3:]
            nuevo = src & ~dst
            if nuevo.any():
                pad[w][a0:, a1:, a2:, a3:][nuevo] = b
                dst |= nuevo
    print(f'm={m}: mochila lista ({time.time() - t0:.0f} s)', flush=True)

    total, excep = 0, []
    for n in ns:
        fin = {}

        def final(kt):
            if kt not in fin:
                F = Familia(n, m, n - kt, kt, True)
                fin[kt] = (F, [c for c in sorted(F.conteos) if dentro(c)])
            return fin[kt]
        # finales de ancho 2 y 3: una tabla da, para cada conteo, un final que lo completa
        finales = [(kt, c) for kt in (2, 3) if kt <= n for c in final(kt)[1]]
        quien = np.full(dims, -1, dtype=np.int32)
        for idx, (kt, c) in enumerate(finales):
            a0, a1, a2, a3 = c
            src = alc[n - kt][:dims[0] - a0, :dims[1] - a1, :dims[2] - a2, :dims[3] - a3]
            dst = quien[a0:, a1:, a2:, a3:]
            dst[src & (dst < 0)] = idx
        R = ind.region(n, m)
        hechos, anchos = 0, {}
        for v in R:
            _, _, H3, C, H, V = v
            obj = (H3, C, C + V, H3 + C + H)
            par = None
            if dentro(obj):
                if quien[obj] >= 0:
                    par = finales[quien[obj]]
                else:
                    # finales más anchos, vector por vector
                    for kt in range(4, min(KF, n) + 1):
                        for c in final(kt)[1]:
                            r = tuple(o - x for o, x in zip(obj, c))
                            if min(r) >= 0 and dentro(r) and alc[n - kt][r]:
                                par = (kt, c)
                                break
                        if par:
                            break
            if par is None:
                excep.append(v)
                continue
            kt, c = par
            r = tuple(o - x for o, x in zip(obj, c))
            piezas, w = [], n - kt
            while w > 0:
                k, cb = lista[pad[w][r]]
                piezas.append((k, cb))
                r = tuple(x - y for x, y in zip(r, cb))
                w -= k
            assert r == (0, 0, 0, 0)
            piezas.reverse()
            filas = [[] for _ in range(m)]
            for k, cb in piezas:
                bl = gen[k].bloque(cb)
                for i in range(m):
                    filas[i].extend(bl[i])
            bl = final(kt)[0].bloque(c)
            for i in range(m):
                filas[i].extend(bl[i])
            ind.controla(v, filas)
            anota(v, filas)
            hechos += 1
            anchos[kt] = anchos.get(kt, 0) + 1
        total += hechos
        print(f'bloques m={m} n={n}: {len(R)} vectores, {hechos} con cuadrícula por bloques controlada, '
              f'{len(R) - hechos} sin descomponer; anchos del final {dict(sorted(anchos.items()))} '
              f'({time.time() - t0:.0f} s)', flush=True)
    fuera, con_z3 = [], 0
    for v in excep:
        if v in NO_REALIZABLES:
            fuera.append(v)
            print(f'{v}: no realizable (INDUCCION.md, {NO_REALIZABLES[v]}), fuera de la base', flush=True)
            continue
        r, dat = mz.relajado_q(*v, tope=TOPE_Z3)
        assert r == 'sat', ('sin cuadrícula', v, r)
        f = dat[2]
        ind.controla(v, f)
        anota(v, f)
        con_z3 += 1
        print(f'z3 {v}: cuadrícula controlada ({time.time() - t0:.0f} s)', flush=True)
    print(f'base por bloques m={m}: {total + len(excep)} vectores; {total + con_z3} con cuadrícula '
          f'({total} por bloques, {con_z3} por z3); {len(fuera)} no realizables', flush=True)
    if out:
        out.close()


if __name__ == '__main__':
    if sys.argv[1] == 'base':
        modo_base(int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        print(__doc__)
