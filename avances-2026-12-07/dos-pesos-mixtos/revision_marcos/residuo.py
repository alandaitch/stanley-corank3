"""Tarea 4 (d): G, G*, bloques genéricos, marcos y residuo, con m chico.

Uso: python3 -B residuo.py M
Programación dinámica propia por columnas. No usa la DP de induccion.py ni de bloques.py.
Reglas: HOR y VER de mezcla.py, dominio y pureza escritos aquí desde MEZCLA.md, §1.
Un conjunto de conteos (#2w, #(w+a), #a, #w) es un entero: el bit c0 + B (c1 + B (c2 + B c3)).
Sumar un conteo es un corrimiento de bits. Cada conteo es <= nm < B: no hay acarreo.

Marco hacia (n, m): filas arriba (nulas o pares a / 0) y un bloque genérico a la izquierda.
Un bloque genérico es un tramo de columnas genéricas con última columna de corte.
Una composición de bloques y filas es un bloque genérico de alto m más filas sobre v'.
"""
import sys
from itertools import product

import numpy as np

from comun import carga, en_X, ind, mz

TIP, HOR, VER = mz.TIP, mz.HOR, mz.VER


def resta(t, A, B):
    x = (TIP[t][0] - A, TIP[t][1] - B)
    return TIP.index(x) if x in TIP else None


def dominio(n, m, j, i):
    hA, hB = n - 1 - j, m - 1 - i
    D = [t for t in range(5) if hA - TIP[t][0] >= 0 and hA - TIP[t][0] + hB - TIP[t][1] >= 0]
    if j == n - 1:
        D = [t for t in D if t in (0, 1)]          # (R4)
    if i == m - 1:
        D = [t for t in D if t in (0, 2, 4)]       # (R5)
    return D


def pura(n, m, j, i, t, der, abajo):
    """(R3) y (R3'). der y abajo valen None si no hay vecina."""
    if t == 0:
        return True
    if (n - 1 - j - TIP[t][0], m - 1 - i - TIP[t][1]) == (0, 0):
        return True
    r = resta(t, 1, 0)
    if r is not None and der is not None and der == r:
        return True
    r = resta(t, 0, 1)
    if r is not None and abajo is not None and abajo == r:
        return True
    return i == m - 1 and t == 2 and j <= n - 3


def columnas(n, m, j):
    return [c for c in product(*[dominio(n, m, j, i) for i in range(m)])
            if all((c[i], c[i + 1]) in VER for i in range(m - 1))]


def col_pura(n, m, j, c, der):
    return all(pura(n, m, j, i, c[i], None if der is None else der[i],
                    c[i + 1] if i + 1 < m else None) for i in range(m))


def sigue(n, m, j, prev, c):
    """¿Puede ir c en la columna j a la derecha de prev?"""
    return all((prev[i], c[i]) in HOR for i in range(m)) and col_pura(n, m, j - 1, prev, c)


class Cod:
    def __init__(self, B):
        self.B = B

    def idx(self, c):
        B = self.B
        return c[0] + B * (c[1] + B * (c[2] + B * c[3]))

    def col(self, c):
        return self.idx((c.count(4), c.count(3), c.count(1), c.count(2)))

    def lista(self, bits):
        """Conteos de un conjunto."""
        if bits == 0:
            return []
        a = np.frombuffer(bits.to_bytes((bits.bit_length() + 7) // 8, 'little'), dtype=np.uint8)
        pos = np.nonzero(np.unpackbits(a, bitorder='little'))[0]
        B = self.B
        return [(int(p % B), int(p // B % B), int(p // B ** 2 % B), int(p // B ** 3)) for p in pos]

    def bits(self, conteos):
        x = 0
        for c in conteos:
            x |= 1 << self.idx(c)
        return x


def suma(bits, desplaz):
    """Suma de Minkowski: bits más cada corrimiento."""
    x = 0
    for d in desplaz:
        x |= bits << d
    return x


def calcula(m, nmax, cod):
    """Devuelve (Gs, Bl): Gs[n] = G*_m(n) con 3 <= n <= nmax; Bl[k] = conteos de los
    bloques genéricos de ancho k y alto m, con 1 <= k <= nmax - 3."""
    GEN = 1000
    gen = columnas(GEN, m, 0)
    sig = {p: [c for c in gen if sigue(GEN, m, 1, p, c)] for p in gen}
    corte = [c for c in gen if all(t in (0, 1, 2) for t in c) and col_pura(GEN, m, 0, c, None)]
    Gs, Bl = {}, {}
    est = None          # est[c]: conteos de los tramos de j columnas genéricas que acaban en c
    for j in range(0, nmax - 2):
        n = j + 3       # cierra la cuadrícula de n columnas: j genéricas y 3 finales
        if n <= nmax:
            capa = est
            for jj in (n - 3, n - 2, n - 1):
                cols = columnas(n, m, jj)
                nuevo = {}
                if capa is None:
                    for c in cols:
                        nuevo[c] = 1 << cod.col(c)
                else:
                    for p, b in capa.items():
                        for c in cols:
                            if sigue(n, m, jj, p, c):
                                nuevo[c] = nuevo.get(c, 0) | (b << cod.col(c))
                capa = nuevo
            tot = 0
            for c, b in capa.items():
                if col_pura(n, m, n - 1, c, None):
                    tot |= b
            Gs[n] = tot
        # una columna genérica más
        if est is None:
            est = {c: 1 << cod.col(c) for c in gen}
        else:
            nuevo = {}
            for p, b in est.items():
                for c in sig[p]:
                    nuevo[c] = nuevo.get(c, 0) | (b << cod.col(c))
            est = nuevo
        k = j + 1
        tot = 0
        for c in corte:
            tot |= est.get(c, 0)
        Bl[k] = cod.lista(tot)
    return Gs, Bl


def a_vector(n, m, c):
    """Conteo -> (n, m, H3, C, H, V)."""
    return (n, m, c[0], c[1], c[3] - c[0] - c[1], c[2] - c[1])


def a_conteo(v):
    n, m, H3, C, H, V = v
    return (H3, C, C + V, H3 + C + H)


def cotas(v):
    """Cotas de R que v viola, sin (a)."""
    n, m, H3, C, H, V = v
    out = set()
    if C + V > m * (m - 1) // 2:
        out.add('b')
    if 2 * C + V > n * (m // 2):
        out.add('c')
    if 3 * H3 + C + H > n * (n - 1) // 2:
        out.add('d')
    if carga(v) > n * m:
        out.add('e')
    hm = ind.h3max(n, m, C, V) if (V <= 2 * m * m and C <= 2 * m * m) else None
    if hm is None or H3 > hm:
        out.add('f')
    return out


def main(M):
    nmax = 2 * M + 3
    cod = Cod(nmax * M + 1)
    Gs, Bl, G, RX = {}, {}, {}, {}
    for m in range(1, M + 1):
        Gs[m], Bl[m] = calcula(m, nmax, cod)
        print(f'm = {m}: G* y bloques listos; |bloques| por ancho: '
              + ', '.join(str(len(Bl[m][k])) for k in sorted(Bl[m])), flush=True)
    # control del bloque [w 0]
    for m in range(2, M + 1):
        assert (0, 0, 0, m + 1) in Bl[m][2], m
    print('el conteo (0, 0, 0, m + 1) está entre los bloques de ancho 2')

    # G, R y tabla de cotas
    for m in range(2, M + 1):
        for n in range(4, nmax + 1):
            vs = [a_vector(n, m, c) for c in cod.lista(Gs[m][n])]
            G[n, m] = {v for v in vs if v[2] >= 1 and v[3] >= 1 and v[4] >= 0 and v[5] >= 0}
    for n in range(2 * M + 1, nmax + 1):
        m = M
        g = G[n, m]
        viol = {v: cotas(v) for v in g}
        R = {v for v in g if not viol[v]}
        Rreg = set(ind.region(n, m))
        X = {v for v in Rreg if en_X(v)}
        cuenta = {x: sum(1 for v in g if x in viol[v]) for x in 'bcdef'}
        exc = max(carga(v) - n * m for v in g)
        print(f'm = {m}, n = {n}: |G| = {len(g)}, |R| = {len(Rreg)}, |X| = {len(X)}, '
              f'R \\ X dentro de G: {Rreg - X <= g}; violan ' +
              ', '.join(f'({x}) {cuenta[x]}' for x in 'bcdef') + f'; máx. carga - nm = {exc}')
        # K(beta): cotas (a), (b), (c), (d), (f), con carga <= nm + beta, sin X
        K = m * (m - 1) // 2
        Rp = []
        for C in range(1, K + 1):
            for V in range(0, K - C + 1):
                if 2 * C + V > n * (m // 2):
                    continue
                hm = ind.h3max(n, m, C, V)
                if hm is None:
                    continue
                for H3 in range(1, hm + 1):
                    for H in range(0, n * (n - 1) // 2 - 3 * H3 - C + 1):
                        v = (n, m, H3, C, H, V)
                        if carga(v) <= n * m + n and not en_X(v):
                            Rp.append(v)
        for beta in range(0, n + 1):
            falta = [v for v in Rp if carga(v) <= n * m + beta and v not in g]
            if falta:
                print(f'   K({beta - 1}) dentro de G; K({beta}) no: {len(falta)} sin cuadrícula, '
                      f'por ejemplo {min(falta)}')
                break
        RX[n, m] = Rreg - X
    for m in range(2, M + 1):
        for n in range(4, nmax + 1):
            if (n, m) not in RX:
                RX[n, m] = {v for v in ind.region(n, m) if not en_X(v)}

    # residuo
    B = cod.B
    m = M
    blq = {k: [cod.idx(c) for c in Bl[m][k]] for k in Bl[m]}
    blq[0] = [0]
    for n in range(2 * m + 1, nmax + 1):
        inicio = RX[n, m]
        for nombre, mmin, blanco in (('G*, m\' >= 1', 1, 'G'), ('G*, m\' >= 2', 2, 'G'),
                                     ('R \\ X', 2, 'R')):
            def T(n1, m1):
                if blanco == 'G':
                    return Gs[m1][n1]
                return cod.bits(a_conteo(v) for v in RX[n1, m1])
            alc = 0     # alcanzados por un marco
            for h in range(1, m - mmin + 1):
                m1 = m - h
                for k in range(0, n - 2):
                    n1 = n - k
                    if n1 < 2 * m1 + 1 or (k > 0 and n1 < 4) or k not in blq:
                        continue
                    if blanco == 'R' and n1 < 4:
                        continue
                    t = suma(T(n1, m1), [x * B * B for x in range(n1 * (h // 2) + 1)])
                    alc |= suma(t, blq[k])
            for k in range(1, n - 2 * m):       # mismo m, 2m + 1 <= n1 < n
                alc |= suma(T(n - k, m), blq[k])
            cono = alc
            for k in range(n - 2 * m, n - 3):   # movimiento 6: 4 <= n1 <= 2m
                cono |= suma(T(n - k, m), blq[k])
            res = sorted(v for v in inicio if not (alc >> cod.idx(a_conteo(v))) & 1)
            res6 = sorted(v for v in inicio if not (cono >> cod.idx(a_conteo(v))) & 1)
            print(f'm = {m}, n = {n}, blanco {nombre}: inicio {len(inicio)}, '
                  f'residuo con marcos {len(res)}, con el movimiento 6 {len(res6)}')
            if blanco == 'G' and res:
                print('   residuo: ' + ' '.join(str(v[2:]) for v in res[:80]))
                print(f'   holgura máxima {max(n * m - carga(v) for v in res)}')


if __name__ == '__main__':
    main(int(sys.argv[1]))
