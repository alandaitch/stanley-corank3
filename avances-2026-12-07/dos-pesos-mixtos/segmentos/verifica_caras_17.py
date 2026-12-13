"""Certificados de la cara completa para v hasta 17, cuando falla (C).

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Uso desde segmentos: python3 verifica_caras_17.py
Para repetir la búsqueda: python3 verifica_caras_17.py generar > otras_caras.txt
Solo el modo generar necesita SciPy y la biblioteca de REVISION_BANDAS.
"""
import sys
from collections import Counter
from math import comb
from pathlib import Path

BASE = Path(__file__).resolve().parent


def perfiles(v):
    """Solo dos o más rectas largas. REVISION_BANDAS §3.3 y CARA_RESERVADA §1."""
    def rec(forma, pares, exteriores):
        if len(forma) >= 2:
            k, J = v - 1 - forma[0], forma[1] - 2
            L = len(forma) + pares  # Los pares sueltos son rectas.
            if L - v < k//2 + comb(J+1, 2):
                yield forma
        tope = min(forma[-1], v+1-forma[0]) if forma else v-2
        for s in range(3, tope+1):
            resto = pares - comb(s, 2)
            fuera = exteriores - comb(s-1, 2) if forma else comb(v-s, 2)
            if min(resto, fuera) < 0:
                break
            yield from rec(forma + (s,), resto, fuera)
    yield from rec((), comb(v, 2), 0)


def grado(d):
    return [(x, y, d-x-y) for x in range(d+1) for y in range(d-x+1)]


def verifica(v, forma, bits):
    # G' es el cierre por divisores de los maximales indicados por la máscara.
    capa = grado(v-4)
    assert 0 < bits < 1 << len(capa)
    puntos = {p for i, p in enumerate(capa) if (bits >> i) & 1}
    for d in range(v-4, -1, -1):
        # h'_d por BANDAS §3.
        objetivo = comb(d+2, 2) - sum(comb(max(0, d+s-v+3), 2) for s in forma)
        assert len(puntos) == objetivo, (v, forma, d, len(puntos), objetivo)
        puntos = {p[:i] + (a-1,) + p[i+1:] for p in puntos
                  for i, a in enumerate(p) if a > 0}


def generar():
    sys.path.insert(0, str(BASE.parent / 'revision_bandas'))
    from lib_bandas import busca_ideal, h_prima
    for v in range(4, 18):
        for forma in perfiles(v):
            G = busca_ideal(v-4, h_prima(v, forma), tiempo=10)
            assert isinstance(G, set), (v, forma)
            bits = sum(1 << i for i, p in enumerate(grado(v-4)) if p in G)
            verifica(v, forma, bits)
            print(v, *forma, hex(bits))


def control(archivo):
    # Cada clave debe aparecer una vez. No se usa el orden de los testigos.
    claves = {(v, *f) for v in range(4, 18) for f in perfiles(v)}
    cuenta = Counter()
    for linea in archivo.read_text(encoding='ascii').splitlines():
        *clave, mascara = linea.split()
        v, *forma = map(int, clave)
        claves.remove((v, *forma))
        verifica(v, forma, int(mascara, 16))
        cuenta[v] += 1
    assert not claves, sorted(claves)
    for v in range(4, 18):
        print(f'v = {v}: {cuenta[v]}')
    print(f'Total de ideales residuales verificados: {sum(cuenta.values())}')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Se requiere Python sin -O.')
    if sys.argv[1:] == ['generar']:
        generar()
    elif len(sys.argv) <= 2:
        control(Path(sys.argv[1]) if len(sys.argv) == 2 else BASE / 'caras_17.txt')
    else:
        sys.exit('Uso: python3 verifica_caras_17.py [generar | archivo]')
