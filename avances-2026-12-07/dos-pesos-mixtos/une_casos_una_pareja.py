# Une los casos mínimos de los esquemas de la nota UNA_PAREJA.md y agrega sus inversas.
# Ningún humano revisó este programa.
#
# Uso: python3 une_casos_una_pareja.py SALIDA ARCHIVO...
#   ARCHIVO: salida de «casos_por_estructura lista», con renglones «minima k=...».
#   SALIDA: lista sin repetir, con las inversas. La pareja va con sus letras en orden de rango.
# Compara además con los casos mínimos con una pareja de paso_por_clases.log (décima nota).
import collections
import os
import sys

import control_forma_normal as cfn

NOMBRE = '0a1b2e3f4'


def normal(bloques):
    return tuple(tuple(sorted(b)) for b in bloques)


def inversa(bloques):
    return tuple(tuple(sorted(b)) for b in reversed(bloques))


def letras_de_mas(bloques):
    return sum(1 for b in bloques for x in b if x % 2 == 0)


def a_antes_que_b(bloques):
    w = [x for b in bloques for x in b]
    return w.index(1) < w.index(3)


def en_regimen(bloques):
    lugar = {}
    for i, b in enumerate(bloques):
        for x in b:
            lugar[x] = i
    lo, hi = min(lugar[1], lugar[3]), max(lugar[1], lugar[3])
    return lo < lugar[5] < hi and lo < lugar[7] < hi


def main():
    salida, archivos = sys.argv[1], sys.argv[2:]
    todos = set()
    for a in archivos:
        casos = set(normal(b) for b in cfn.lee_minimos(a))
        nuevos = casos - todos
        print('%s: %d casos minimos; %d nuevos' % (os.path.basename(a), len(casos), len(nuevos)))
        todos |= casos
    print('sin repetir, antes de invertir:', len(todos))
    todos |= set(inversa(b) for b in todos)
    print('con las inversas:', len(todos))
    print('por letras de mas:', dict(sorted(collections.Counter(letras_de_mas(b) for b in todos).items())))
    print('en el regimen:', sum(1 for b in todos if en_regimen(b)))
    print('con a anterior a b:', sum(1 for b in todos if a_antes_que_b(b)))
    with open(salida, 'w') as f:
        for b in sorted(todos, key=lambda b: (letras_de_mas(b), b)):
            texto = ' '.join(NOMBRE[x[0]] if len(x) == 1 else '[%s %s]' % (NOMBRE[x[0]], NOMBRE[x[1]]) for x in b)
            f.write('minima k=%d: %s\n' % (letras_de_mas(b), texto))
    viejo = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paso_por_clases.log')
    if os.path.exists(viejo):
        decima = set(normal(b) for b in cfn.lee_minimos(viejo) if any(len(x) == 2 for x in b))
        mios = set(b for b in todos if a_antes_que_b(b))
        print('decima nota, casos minimos con una pareja:', len(decima), '; iguales a los de aqui con a anterior a b:', decima == mios)


if __name__ == '__main__':
    main()
