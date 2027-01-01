# Muestra un árbol de la fase 2b en pesos legibles.
# Una forma h en d vale sum_i (h_i - h_{i-1}) a(s_i) en pesos (h_{-1} = 0).
# Uso: python3 mostrar_ejemplo.py certificados.jsonl hojas_buscadas
import json
import sys


def en_pesos(h, orden):
    mas, menos = [], []
    prev = 0
    for i, x in enumerate(h):
        c = x - prev
        prev = x
        p = 'a%d' % orden[i]
        if c > 0:
            mas += [p] * c
        elif c < 0:
            menos += [p] * (-c)
    return ' + '.join(mas) + ' ≥ ' + (' + '.join(menos) if menos else '0')


def clase(m, N):
    return ''.join(str(x) if x < 10 else chr(ord('a') + x - 10) for x in range(N) if m >> x & 1)


def mostrar(nodo, orden, N, sangria):
    if 'tipo' in nodo:
        et = '; '.join('%s: %s' % (clase(1 << c, N), ' | '.join(clase(m, N) for m in ms)) for c, ms in nodo['tipo'])
        print(sangria + 'hoja: ' + et)
        return
    print(sangria + 'si ' + en_pesos(nodo['h'], orden) + ':')
    mostrar(nodo['mayor'], orden, N, sangria + '    ')
    print(sangria + 'si no:')
    mostrar(nodo['menor'], orden, N, sangria + '    ')


def hojas(n):
    return 1 if 'tipo' in n else hojas(n['mayor']) + hojas(n['menor'])


def main():
    buscadas = int(sys.argv[2])
    for linea in open(sys.argv[1]):
        c = json.loads(linea)
        if hojas(c['arbol']) == buscadas:
            N = c['N']
            print('N %d, orden %s (puntos 10, 11, 12 se escriben a, b, c)' % (N, ' '.join(map(str, c['orden']))))
            mostrar(c['arbol'], c['orden'], N, '')
            return


if __name__ == '__main__':
    main()
