# Control del modo --lista de verificar_ec.py en su variante canónica (sin conjunto grande).
# Fuerza el umbral a 0 en una copia en memoria. No modifica verificar_ec.py.
# Uso: python3 control_lista.py lista_sin.txt certificados.jsonl dir_temporal
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verificar_ec as V

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verificar_ec.py')).read()
assert 'len(vistos) * len(auts) > 30_000_000' in src
codigo = src.replace('len(vistos) * len(auts) > 30_000_000', 'len(vistos) * len(auts) > 0')
codigo = codigo.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(compile(codigo, 'verificar_ec_umbral0', 'exec'), ns)
lista, certs, tmp = sys.argv[1], sys.argv[2], sys.argv[3]
print('== variante canónica (umbral 0):')
ns['modo_lista'](12, lista, [certs])
print('== variante original (conjunto):')
V.modo_lista(12, lista, [certs])
print('== representante no canónico (dos primeros puntos intercambiados):')
c = json.loads(open(certs).readline())
o = c['orden']
c['orden'] = [o[1], o[0]] + o[2:]
open(os.path.join(tmp, 'neg_lista.jsonl'), 'w').write(json.dumps(c) + '\n')
open(os.path.join(tmp, 'neg_lista_sin.txt'), 'w').write('SIN orden ' + ' '.join(map(str, c['orden'])) + ' x\n')
try:
    ns['modo_lista'](12, os.path.join(tmp, 'neg_lista_sin.txt'), [os.path.join(tmp, 'neg_lista.jsonl')])
    print('NO DETECTÓ el representante no canónico')
except V.Falla as e:
    print('rechaza:', e)
except Exception as e:
    print('rechaza:', type(e).__name__, e)
