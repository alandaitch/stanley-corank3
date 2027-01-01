"""Control independiente de las tablas virtuales con nueve exteriores.

Codex, 13 de diciembre de 2026. Ningún humano revisó este texto.
Uso desde segmentos: python3 revision_columnas_nueve.py
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
from math import comb
from pathlib import Path
import re


def familias():
    # Cada par (t, p) cuenta las ternas y las parejas de un centro.
    posibles = {(t, p) for t in range(4) for p in range(5) if 3*t+2*p <= 9}
    triples = []
    for grupo in combinations(sorted(posibles), 3):
        if all(t < u and t+p > u+q for (t, p), (u, q) in combinations(grupo, 2)):
            triples.append(grupo)
    assert triples == [((0, 4), (1, 2), (2, 0))]
    base = triples[0]
    # Los centros con un solo grupo no trivial pasan al fondo sin base.
    centros = sorted((t, p) for t, p in posibles if t+p >= 2)
    disponible = comb(9, 2) - sum(3*t+p for t, p in base)
    for cantidad in range(disponible//2+1):
        for extra in combinations_with_replacement(centros, cantidad):
            sobra = disponible - sum(3*t+p for t, p in extra)
            if sobra < 0:
                continue
            # El emparejamiento de cuatro deja un punto suelto.
            # Una recta exterior tiene a lo sumo cinco puntos.
            for c5 in range(sobra//10+1):
                for c4 in range((sobra-10*c5)//6+1):
                    libre = sobra-10*c5-6*c4
                    for c3 in range(libre//3+1):
                        c2 = libre-3*c3
                        yield tuple(sorted(base+extra)), (c2, c3, c4, c5)


def controla(linea):
    palabras = linea.split()
    centros = []
    libres = Counter()
    acumulado = [0]*9
    primero = None
    for palabra in palabras:
        assert re.fullmatch(r'\+?[0-4]{8}', palabra), palabra
        k = [0] + list(map(int, palabra.lstrip('+')))
        assert any(k)
        if primero is None:
            primero = k
        if palabra.startswith('+'):
            t, p = k.count(2), k.count(1)-k.count(2)
            assert max(k) <= 2 and p >= 0 and t+p >= 2 and 3*t+2*p <= 9
            centros.append((t, p))
        else:
            libres.update(k)
        acumulado = [a+b for a, b in zip(acumulado, k)]
        # En cada prefijo el corte de dos losas sucesivas difiere en 0 o w.
        assert all(a <= b <= a+1 for a, b in zip(acumulado, acumulado[1:]))
    assert acumulado == list(range(9))
    # El extremo inicial en x=0 de cada losa del núcleo es suficiente para
    # las tres contracciones posibles. Se descarta la base de la primera parte.
    assert primero[8] >= 2 and primero[7] >= 1
    for tam in (3, 2, 1):
        for j in range(9):
            r = 8-j
            corte = max(tam, j+1)
            assert r-primero[r] <= 9-corte
    # En los enteros sin base, cada grupo de tamaño s da 1,...,s-1.
    rectas = tuple(libres[i]-libres[i+1] for i in range(1, 5))
    assert min(rectas) >= 0
    return (tuple(sorted(centros)), rectas), len(palabras), primero[8]


def main():
    archivo = Path(__file__).with_name('columnas_nueve.txt')
    contenido = archivo.read_bytes()
    esperadas = list(familias())
    pendientes = set(esperadas)
    assert len(pendientes) == len(esperadas)
    cuenta, largos, inicios = Counter(), Counter(), Counter()
    for i, linea in enumerate(contenido.decode('ascii').splitlines(), 1):
        clave, largo, inicio = controla(linea)
        assert clave in pendientes, (i, clave)
        pendientes.remove(clave)
        cuenta[len(clave[0])] += 1
        largos[largo] += 1
        inicios[inicio] += 1
    assert not pendientes and len(esperadas) == 2676
    print('SHA-256 del archivo', sha256(contenido).hexdigest())
    print('Familias generadas y verificadas', len(esperadas))
    print('Por cantidad de centros conservados', sorted(cuenta.items()))
    print('Por longitud de la tabla', sorted(largos.items()))
    print('Por valor k_8 de la primera columna', sorted(inicios.items()))
    print('Transiciones de filas por prefijo', 8*sum(n*c for n, c in largos.items()))
    print('Inclusiones de losas en las tres contracciones', 27*len(esperadas))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Se requiere Python sin -O.')
    main()
