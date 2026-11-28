"""Control 3: reverifica con código propio certificados guardados por el material.

(a) Los 96 ideales directos de tres dobles (J=4,5,6): h recalculado desde f por conteo
    de subconjuntos no generadores (sólo rectas de masa >= 3 importan hasta grado n-3).
(b) Los perfiles de dos dobles guardados en respaldo_dobles36/79.dat: D' propio
    debe cobrarlos y la pila debe dar un ideal válido.
"""
import os, sys, random
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import dprima, chequear_cadenas, ideal_desde_cadenas, verificar_ideal

AQUI = os.path.dirname(os.path.abspath(__file__))
CP = os.path.join(AQUI, '..', '..', '..', 'continuacion-ponderada')


def h_histograma(n, masas):
    """masas: lista de masas de TODAS las rectas con masa >= 3 (incluida la principal)."""
    d = n - 3
    f = [comb(n, n - i) - sum(comb(m, n - i) for m in masas) for i in range(d + 1)]
    h = [0] * (d + 1)
    for i, fi in enumerate(f):
        for j in range(d - i + 1):
            h[i + j] += fi * comb(d - i, j) * (-1) ** j
    return h


def ideales_directos():
    tot = 0
    for J in (4, 5, 6):
        for ln in open(os.path.join(CP, 'raiz', 'ideales_directos_bruto_%d.dat' % J)):
            rec, word = ln.split('|')
            tag, *data = rec.split()
            j, k, K, e, col, *ns = map(int, data)
            n = k + K
            masas = [K] + [m for m, v in enumerate(ns, 3) for _ in range(v)]
            ap = [tuple(map(int, t.split(','))) for t in word.split()]
            S = set()
            for x, y, z in ap:
                for a in range(x + 1):
                    for b in range(y + 1):
                        for c in range(z + 1):
                            S.add((a, b, c))
            r = verificar_ideal(S, h_histograma(n, masas))
            assert r == 'ok', (J, data, r)
            # la segunda masa debe ser J+2
            assert max(m for m, v in enumerate(ns, 3) if v) == J + 2
            tot += 1
    print('ideales directos de tres dobles verificados:', tot)


def respaldo_dos_dobles(muestra_ideales=400):
    rng = random.Random(5)
    tot = ok = 0
    ideales = 0
    for nom in ('respaldo_dobles36.dat', 'respaldo_dobles79.dat'):
        for ln in open(os.path.join(CP, 'local', nom)):
            v = list(map(int, ln.split()))
            if not v:
                continue
            J, k, K, e, *t = v
            # t_2..t_{J+2}: histograma de secundarias por masa, tras retirar la principal
            R = [sum(max(0, m - i - 1) * c for m, c in enumerate(t, 2)) for i in range(1, J + 1)]
            tot += 1
            s, cad, mot = dprima(K, k, R)
            if not s:
                print('NO COBRA', v, mot)
                continue
            assert chequear_cadenas(K, k, R, cad) == 'ok'
            ok += 1
            if rng.random() < muestra_ideales / 25826:
                n = K + k
                masas = [K] + [m for m, c in enumerate(t, 2) for _ in range(c) if m >= 3]
                I = ideal_desde_cadenas(n, k, cad)
                r = verificar_ideal(I, h_histograma(n, masas))
                assert r == 'ok', (v, r)
                ideales += 1
    print('perfiles de dos dobles:', tot, 'cobrados por D\' propio:', ok, 'ideales verificados:', ideales)


if __name__ == '__main__':
    ideales_directos()
    respaldo_dos_dobles()
