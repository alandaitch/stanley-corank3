"""Control de las dos excepciones de m=11 en INDUCCION, §4.

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Uso: python3 control_dos_ejes.py segmentos/cuadriculas_z3.txt
"""
from collections import Counter
from pathlib import Path
import sys

# Coeficientes de a y de w-a. Ambas variables son no negativas.
TIPOS = {'0': (0, 0), '1': (1, 0), '2': (1, 1), '3': (2, 1), '4': (2, 2)}
OBJETIVOS = {(12, 11, 12, 24, 0, 0), (12, 11, 10, 25, 0, 1)}


def pieza(filas, n):
    alturas = {}
    for i, fila in enumerate(filas):
        assert len(fila) == n and fila[-1] in '01'
        for j, codigo in enumerate(fila):
            t, u = TIPOS[codigo]
            alturas[j, i] = n - 1 - j + len(filas) - 1 - i - t, n - 1 - j - u
            assert min(alturas[j, i]) >= 0
    for (j, i), actual in alturas.items():
        vecinas = [alturas[p] for p in ((j+1, i), (j, i+1)) if p in alturas]
        assert all(actual[0] >= a and actual[1] >= b for a, b in vecinas)
        assert filas[i][j] == '0' or actual == (0, 0) or actual in vecinas
    assert set(filas[-1]) <= set('042')
    return {j for j, codigo in enumerate(filas[-1]) if codigo == '4'}


def control(ruta):
    pendientes = OBJETIVOS.copy()
    for linea in ruta.read_text().splitlines():
        if not linea.strip() or linea.lstrip().startswith('#'):
            continue
        clave, *datos = linea.split(';')
        vector = tuple(map(int, clave.split(',')))
        if vector not in OBJETIVOS:
            continue
        pendientes.remove(vector)
        n, m, h3, c, h, v = vector
        cabecera, *filas = datos
        assert cabecera == 'eje:3,4,3' and len(filas) == m
        frecuencia = Counter(''.join(filas))
        assert [frecuencia[k] for k in '4321'] == [h3, c, h3+c+h, c+v]
        assert pieza(filas[:3], n) == {0, 3, 6, 9}
        assert pieza(filas[3:], n) == set()
        print(vector, [frecuencia[k] for k in '43210'])
    assert not pendientes, pendientes


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Se requiere Python sin -O.')
    control(Path(sys.argv[1]))
