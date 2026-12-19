# Controles negativos de verificar_fase2b.py.
# Arruina árboles a propósito y cuenta cuántos rechaza el verificador.
# Adapta diez-clases/control_coordinador_negativos.py a N puntos de PG(2,3).
# Uso: python3 negativos_fase2b.py N certificados.jsonl cantidad_por_clase
import copy
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verificar_fase2b as V

random.seed(20261130)
N = int(sys.argv[1])
certs = []
for linea in open(sys.argv[2]):
    certs.append(json.loads(linea))
    if len(certs) >= 2000:
        break
por_clase = int(sys.argv[3])
rectas = V.geometria(N)


def hojas(nodo):
    if 'tipo' in nodo:
        yield nodo
    else:
        yield from hojas(nodo['mayor'])
        yield from hojas(nodo['menor'])


def acepta(c):
    pos = {x: k for k, x in enumerate(c['orden'])}
    try:
        V.recorrer(c['arbol'], rectas, pos, [], {'hojas': 0, 'formas': 0, 'prof': 0}, N)
        return True
    except V.Falla:
        return False
    except (IndexError, KeyError, TypeError, ValueError):
        return False


def arruinar(c, clase):
    c = copy.deepcopy(c)
    h = random.choice(list(hojas(c['arbol'])))
    if clase == 'multiplicador':
        nz = [(t, i, k) for t, fila in enumerate(h['mult']) for i, par in enumerate(fila) for k, m in enumerate(par) if m]
        if not nz:
            return None
        t, i, k = random.choice(nz)
        h['mult'][t][i][k] = []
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
        h['tipo'][s][0] = (h['tipo'][s][0] + random.randrange(1, N)) % N
    elif clase == 'rama':
        nodo = c['arbol']
        if 'tipo' in nodo:
            return None
        del nodo[random.choice(['mayor', 'menor'])]
    elif clase == 'testigo':
        cand = [(t, i) for t, fila in enumerate(h['testigos']) for i in range(len(fila))]
        t, i = random.choice(cand)
        n_prev = len(h['tipo'][t][1]) - 1
        otros = [w for w in range(n_prev) if w != h['testigos'][t][i]]
        if not otros:
            return None
        h['testigos'][t][i] = random.choice(otros)
    elif clase == 'orden_de_clases':
        cand = [s for s, (_, ms) in enumerate(h['tipo']) if len(ms) >= 3]
        if not cand:
            return None
        s = random.choice(cand)
        ms = h['tipo'][s][1]
        a, b = random.sample(range(len(ms)), 2)
        ms[a], ms[b] = ms[b], ms[a]
    elif clase == 'forma_del_corte':
        nodo = c['arbol']
        if 'tipo' in nodo:
            return None
        k = random.randrange(N)
        nodo['h'][k] += random.choice([-1, 1])
    return c


print('certificados originales aceptados:', sum(acepta(c) for c in certs[:200]), 'de', min(200, len(certs)))
for clase in ['multiplicador', 'clase_falsa', 'centro', 'rama', 'testigo', 'orden_de_clases', 'forma_del_corte']:
    rech = tot = 0
    intentos = 0
    while tot < por_clase and intentos < 50 * por_clase:
        intentos += 1
        c2 = arruinar(random.choice(certs), clase)
        if c2 is None:
            continue
        tot += 1
        if not acepta(c2):
            rech += 1
    print(f'{clase}: rechazados {rech} de {tot}')
print('Las clases testigo, orden_de_clases y forma_del_corte pueden dar certificados que siguen siendo válidos.')
