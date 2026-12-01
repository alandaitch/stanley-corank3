# Controles negativos de la fase 2: arruina certificados correctos de cinco maneras.
# Cada certificado arruinado debe fallar en verificar_conos.py (y el árbol podado, en control_conos_z3.py).
#  a) borra los multiplicadores de una hoja;
#  b) invierte el orden de clases de una etapa de una hoja;
#  c) cambia un testigo por otro corte;
#  d) quita un punto de una clase;
#  e) reemplaza el árbol por su primera hoja (poda).
# Uso: python3 negativos_conos.py certificados.jsonl salida_prefijo [cantidad]
import copy, json, random, sys

rng = random.Random(3)
certs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
pref = sys.argv[2]
k = int(sys.argv[3]) if len(sys.argv) > 3 else 50


def hojas(n):
    if 'tipo' in n:
        yield n
    else:
        yield from hojas(n['mayor'])
        yield from hojas(n['menor'])


salidas = {x: open('%s_%s.jsonl' % (pref, x), 'w') for x in 'abcde'}
usados = {x: 0 for x in 'abcde'}
for c in rng.sample(certs, min(k, len(certs))):
    hs = list(hojas(c['arbol']))
    # a) sin multiplicadores en una hoja con algún multiplicador no nulo
    c1 = copy.deepcopy(c)
    for h in hojas(c1['arbol']):
        if any(par[0] or par[1] for fila in h['mult'] for par in fila):
            h['mult'] = [[[[], []] for par in fila] for fila in h['mult']]
            salidas['a'].write(json.dumps(c1) + '\n'); usados['a'] += 1
            break
    # b) invertir clases de una etapa
    c2 = copy.deepcopy(c)
    h = rng.choice(list(hojas(c2['arbol'])))
    s = rng.randrange(1, len(h['tipo']))
    h['tipo'][s][1] = h['tipo'][s][1][::-1]
    salidas['b'].write(json.dumps(c2) + '\n'); usados['b'] += 1
    # c) cambiar un testigo (si hay otro corte disponible)
    c3 = copy.deepcopy(c)
    h = rng.choice(list(hojas(c3['arbol'])))
    hecho = False
    for t in range(1, len(h['tipo'])):
        nprev = len(h['tipo'][t - 1][1]) - 1
        for i in range(len(h['testigos'][t - 1])):
            if nprev >= 2:
                h['testigos'][t - 1][i] = (h['testigos'][t - 1][i] + 1) % nprev
                hecho = True
                break
        if hecho:
            break
    if hecho:
        salidas['c'].write(json.dumps(c3) + '\n'); usados['c'] += 1
    # d) quitar un punto de una clase con dos o más puntos
    c4 = copy.deepcopy(c)
    h = rng.choice(list(hojas(c4['arbol'])))
    for et in h['tipo']:
        cl = et[1]
        i = next((i for i, x in enumerate(cl) if bin(x).count('1') >= 2), None)
        if i is not None:
            cl[i] &= cl[i] - 1
            break
    salidas['d'].write(json.dumps(c4) + '\n'); usados['d'] += 1
    # e) poda a la primera hoja (solo si hay más de una hoja)
    if len(hs) > 1:
        c5 = copy.deepcopy(c)
        c5['arbol'] = hs[0]
        salidas['e'].write(json.dumps(c5) + '\n'); usados['e'] += 1
for f in salidas.values():
    f.close()
print('certificados arruinados por clase:', usados)
