# Análisis de la clase cara de P12. Escrito por la sesión coordinadora.
# Clase cara: los tres puntos más pesados están en una recta de 3 puntos (órdenes que empiezan con 0 10 11).
# Lee los árboles de esa clase y describe los tipos de sus hojas. Compara con el resto de las órbitas.
# Uso: python3 analisis_coordinador_clase_cara.py archivo.jsonl ...
import json
import os
import sys
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import control_coordinador_ec as cc  # noqa: E402

N = 12
rectas = cc.geometria(N)


def hojas(nodo):
    pila = [nodo]
    while pila:
        n = pila.pop()
        if 'h' in n:
            pila += [n['mayor'], n['menor']]
        else:
            yield n


def describir(obj, est):
    orden = obj['orden']
    pos = {x: k for k, x in enumerate(orden)}
    L = next(R for R in rectas if {orden[0], orden[1]} <= R)  # en la clase cara contiene a orden[2]
    est['árboles'] += 1
    for h in hojas(obj['arbol']):
        est['hojas'] += 1
        centros = [c for c, _ in h['tipo']]
        resto = frozenset(range(N)) - set(centros)
        est['hojas con corte EC'] += any(w == -1 for fila in h['testigos'] for w in fila)
        est['primer centro en la recta de los 2 más pesados'] += centros[0] in L
        est['resto final incluido en esa recta'] += resto <= L
        est['resto final con los 3 más pesados'] += {orden[0], orden[1], orden[2]} <= resto
        est['rango del primer centro: ' + str(pos[centros[0]])] += 1
        borrado = [centros.index(orden[k]) + 1 if orden[k] in centros else 0 for k in range(3)]
        est['etapas de borrado de los 3 más pesados (0 = queda en el resto): ' + str(borrado)] += 1


def main():
    cara, resto = Counter(), Counter()
    for ruta in sys.argv[1:]:
        with open(ruta) as fh:
            for linea in fh:
                if not linea.endswith('\n'):
                    break
                obj = json.loads(linea)
                describir(obj, cara if obj['orden'][:3] == [0, 10, 11] else resto)
    for nombre, est in (('clase cara', cara), ('resto', resto)):
        print('==', nombre, '| árboles', est['árboles'], '| hojas', est['hojas'])
        claves = sorted(k for k in est if k not in ('árboles', 'hojas'))
        frecuentes = [k for k in claves if not k.startswith('etapas')] + \
            [k for k, _ in Counter({k: est[k] for k in claves if k.startswith('etapas')}).most_common(8)]
        for k in frecuentes:
            print(f'  {k}: {est[k]} ({100 * est[k] / max(est["hojas"], 1):.1f} %)')


if __name__ == '__main__':
    main()
