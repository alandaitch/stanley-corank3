# Muestra un árbol de la fase 2 en forma legible.
# Cada corte se escribe como desigualdad entre pesos de puntos: h·d = sum_p coef_p a_p.
# Cada hoja se escribe como lista de etapas "centro: clase | clase | ...".
# Uso: python3 mostrar_certificado.py certificados.jsonl[.gz] espacio [orden...]
import gzip, json, sys

fn = sys.argv[1]
idx = int(sys.argv[2])
orden_pedido = [int(x) for x in sys.argv[3:]] or None
fh = gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)


def en_pesos(h, orden):
    # d_k = a(s_k) - a(s_{k+1}), d_9 = a(s_9): coeficiente de a(s_i) = h_i - h_{i-1}
    coef = {}
    for i, p in enumerate(orden):
        c = h[i] - (h[i - 1] if i > 0 else 0)
        if c:
            coef[p] = c
    partes = []
    for p in sorted(coef, key=lambda q: orden.index(q)):
        c = coef[p]
        s = ('+' if c > 0 else '-') + (' %d·' % abs(c) if abs(c) != 1 else ' ') + 'a%d' % p
        partes.append(s)
    return ' '.join(partes).lstrip('+ ') + ' ≥ 0'


def clase(m):
    return ''.join(str(p) for p in range(10) if m >> p & 1)


def mostrar(n, orden, sangria):
    if 'tipo' in n:
        print(sangria + 'hoja: ' + '; '.join('%d: %s' % (j, ' | '.join(clase(c) for c in cl)) for j, cl in n['tipo']))
        return
    print(sangria + 'si ' + en_pesos(n['h'], orden) + ':')
    mostrar(n['mayor'], orden, sangria + '    ')
    print(sangria + 'si no:')
    mostrar(n['menor'], orden, sangria + '    ')


for linea in fh:
    c = json.loads(linea)
    if c['espacio'] != idx or (orden_pedido and c['orden'] != orden_pedido):
        continue
    print('espacio %d, orden (más pesado primero): %s' % (idx, ' '.join(map(str, c['orden']))))
    mostrar(c['arbol'], c['orden'], '  ')
    break
