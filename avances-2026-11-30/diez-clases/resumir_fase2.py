# Resume los árboles de la fase 2 por geometría: órbitas, hojas, máximo de hojas y profundidad.
# Lee el certificado (jsonl o jsonl.gz).
# Uso: python3 resumir_fase2.py certificados.jsonl[.gz]
import collections, gzip, json, sys

fn = sys.argv[1]
fh = gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)
por = collections.defaultdict(lambda: [0, 0, 0, 0, collections.Counter()])


def recorrer(n, prof, est):
    if 'tipo' in n:
        est['hojas'] += 1
        est['prof'] = max(est['prof'], prof)
        return
    recorrer(n['mayor'], prof + 1, est)
    recorrer(n['menor'], prof + 1, est)


tot = [0, 0]
for linea in fh:
    if not linea.strip():
        continue
    c = json.loads(linea)
    est = {'hojas': 0, 'prof': 0}
    recorrer(c['arbol'], 0, est)
    g = por[c['espacio']]
    g[0] += 1
    g[1] += est['hojas']
    g[2] = max(g[2], est['hojas'])
    g[3] = max(g[3], est['prof'])
    g[4][est['hojas']] += 1
    tot[0] += 1
    tot[1] += est['hojas']
print('| Geometría | Órbitas | Hojas | Máximo de hojas por órbita | Profundidad máxima |')
print('|---:|---:|---:|---:|---:|')
for i in sorted(por):
    g = por[i]
    print('| %d | %d | %d | %d | %d |' % (i, g[0], g[1], g[2], g[3]))
print('| Total | %d | %d | %d | %d |' % (tot[0], tot[1], max(g[2] for g in por.values()), max(g[3] for g in por.values())))
print()
for i in sorted(por):
    print('geometria %d: distribucion de hojas por orbita %s' % (i, dict(sorted(por[i][4].items()))))
