# Resumen de las corridas de cobertura (punto 5 de la revisión).
# Lee los archivos cob_*.jsonl de esta carpeta y cuenta, por n:
#   vectores, DS′ con solución, DS′ sin solución, DS″ con solución, fallas y errores.
# Lista los vectores que piden DS″ con su U y sus bandas.
# Compara DS′ con la corrida de n = 5 de revision_segmentos (m <= 11).
# Uso: python3 resumen_cobertura.py
import json, glob, os
from collections import Counter, defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
por_n = defaultdict(Counter)
ds2 = []
vistos = {}
for ruta in sorted(glob.glob(os.path.join(AQUI, 'cob_*.jsonl'))):
    nombre = os.path.basename(ruta)
    for linea in open(ruta):
        r = json.loads(linea)
        v = tuple(r['v'])
        n = v[0]
        clave = 'muestra' if 'muestra' in nombre else 'completo'
        c = por_n[(n, clave)]
        c['vectores'] += 1
        if 'error' in r:
            c['errores'] += 1
            continue
        if r.get('ds1') == 'sat':
            c['DS′ sat'] += 1
        else:
            c['DS′ ' + str(r.get('ds1'))] += 1
            e2 = r.get('ds2')
            c['DS″ ' + str(e2)] += 1
            if e2 == 'sat':
                if r.get('fallas'):
                    c['DS″ con fallas'] += 1
                ds2.append((v, r.get('U'), r.get('bandas')))
            else:
                c['buscador general con la cara: ' + str(r.get('general_cara'))] += 1
        vistos[v] = r

for (n, clave) in sorted(por_n):
    print('n = %d (%s): %s' % (n, clave, dict(por_n[(n, clave)])))
print('Vectores que piden DS″ (U, bandas par: modo):')
for v, U, b in sorted(ds2):
    print('  %s  U = %s  bandas %s' % (v, U, b))

ref = os.path.join(AQUI, '..', 'revision_segmentos', 'cob_n5_m11_h1.jsonl')
if os.path.exists(ref):
    comun = dif = 0
    for linea in open(ref):
        r = json.loads(linea)
        v = tuple(r['v'])
        if v in vistos:
            comun += 1
            a = r['estado'] == 'ok'
            b = vistos[v].get('ds1') == 'sat'
            if a != b:
                dif += 1
                print('  discrepancia con revision_segmentos:', v, r['estado'], vistos[v].get('ds1'))
    print('Comparación de DS′ con revision_segmentos (n = 5, m <= 11): %d vectores comunes, %d discrepancias'
          % (comun, dif))
