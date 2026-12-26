# Controles negativos del control de la sesión coordinadora.
# Arruina certificados a propósito y cuenta cuántos rechaza control_coordinador_fase2.py.
# Uso: python3 control_coordinador_negativos.py catalogo_10.txt fase2_certificados.jsonl.gz
import copy, gzip, json, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import control_coordinador_fase2 as C

random.seed(20261130)
espacios = C.leer_catalogo(sys.argv[1])
certs = [json.loads(l) for l in gzip.open(sys.argv[2], 'rt')]

def hojas(nodo, camino=()):
    if 'tipo' in nodo:
        yield nodo
    else:
        yield from hojas(nodo['mayor'])
        yield from hojas(nodo['menor'])

def acepta(c):
    rectas = C.todas_las_rectas(espacios[c['espacio']][1])
    pos = {x: k for k, x in enumerate(c['orden'])}
    try:
        C.recorrer(c['arbol'], rectas, pos, [], {'hojas': 0, 'formas': 0})
        return True
    except C.Falla:
        return False
    except (IndexError, KeyError, TypeError, ValueError):
        return False

def arruinar(c, clase):
    c = copy.deepcopy(c)
    hs = list(hojas(c['arbol']))
    h = random.choice(hs)
    if clase == 'multiplicador':
        nz = [(t, i, k) for t, fila in enumerate(h['mult']) for i, par in enumerate(fila) for k, m in enumerate(par) if m]
        if not nz:
            return None
        t, i, k = random.choice(nz)
        h['mult'][t][i][k] = []
    elif clase == 'orden_de_clases':
        cand = [s for s, (_, ms) in enumerate(h['tipo']) if len(ms) >= 3]
        if not cand:
            return None
        s = random.choice(cand)
        ms = h['tipo'][s][1]
        a, b = random.sample(range(len(ms)), 2)
        ms[a], ms[b] = ms[b], ms[a]
    elif clase == 'testigo':
        cand = [(t, i) for t, fila in enumerate(h['testigos']) for i in range(len(fila))]
        t, i = random.choice(cand)
        n_prev = len(h['tipo'][t][1]) - 1
        otros = [w for w in range(n_prev) if w != h['testigos'][t][i]]
        if not otros:
            return None
        h['testigos'][t][i] = random.choice(otros)
    elif clase == 'clase_falsa':
        s = random.randrange(len(h['tipo']))
        ms = h['tipo'][s][1]
        a, b = random.sample(range(len(ms)), 2)
        low = ms[a] & -ms[a]
        ms[a] ^= low
        ms[b] |= low
        if ms[a] == 0:
            return None
    elif clase == 'centro':
        s = random.randrange(len(h['tipo']))
        h['tipo'][s][0] = (h['tipo'][s][0] + random.randrange(1, 10)) % 10
    elif clase == 'rama':
        nodo = c['arbol']
        if 'tipo' in nodo:
            return None
        del nodo[random.choice(['mayor', 'menor'])]
    elif clase == 'forma_del_corte':
        nodo = c['arbol']
        if 'tipo' in nodo:
            return None
        k = random.randrange(10)
        nodo['h'][k] += random.choice([-1, 1])
    return c

base_ok = sum(acepta(c) for c in certs[:200])
print('certificados originales aceptados (muestra de 200):', base_ok)
for clase in ['multiplicador', 'orden_de_clases', 'testigo', 'clase_falsa', 'centro', 'rama', 'forma_del_corte']:
    rech = tot = 0
    for _ in range(300):
        c = arruinar(random.choice(certs), clase)
        if c is None:
            continue
        tot += 1
        rech += not acepta(c)
    print(f'{clase}: rechazados {rech} de {tot}')
