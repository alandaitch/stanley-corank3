# Cruce de veredictos entre verificar_ec.py y verificar_ec_b.py sobre certificados arruinados.
# Usa las clases de error de negativos_ec.py (copiadas aquí para no ejecutar su programa principal).
# Uso: python3 cruce_verificadores.py N certificados.jsonl cantidad_por_clase
import copy, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verificar_ec as A
import verificar_ec_b as B

random.seed(777)
N = int(sys.argv[1])
certs = [json.loads(l) for l in open(sys.argv[2])]
por_clase = int(sys.argv[3])
rectasA = A.geometria(N)
rectasB, por_puntoB = B.geometria(N)


def hojas(n):
    if 'tipo' in n:
        yield n
    else:
        yield from hojas(n['mayor']); yield from hojas(n['menor'])


def acepta_A(c):
    pos = {x: k for k, x in enumerate(c['orden'])}
    try:
        A.recorrer(c['arbol'], rectasA, pos, [], {'hojas': 0, 'formas': 0, 'prof': 0}, N)
        return True
    except (A.Falla, IndexError, KeyError, TypeError, ValueError, AttributeError):
        return False


def acepta_B(c):
    try:
        B.controlar_certificado(N, c, rectasB, por_puntoB, {'hojas': 0, 'desigualdades': 0, 'selecciones': 0})
        return True
    except (B.Rechazo, IndexError, KeyError, TypeError, ValueError, AttributeError):
        return False


def arruinar(c, clase):
    c = copy.deepcopy(c)
    hs = list(hojas(c['arbol']))
    hec = [h for h in hs if any(w == -1 for fila in h['testigos'] for w in fila)]
    if clase in ('lambda', 'mu', 'seleccion', 'lambda_cero'):
        if not hec:
            return None
        h = random.choice(hec)
        pos = [(t, i) for t, fila in enumerate(h['testigos']) for i, w in enumerate(fila) if w == -1]
        t, i = random.choice(pos)
        sels = h['mult'][t][i]['ec']
        s = random.randrange(len(sels))
        if clase == 'lambda':
            w = random.randrange(len(sels[s][0]))
            sels[s][0][w] = int(sels[s][0][w]) + random.randint(1, 5)
        elif clase == 'lambda_cero':
            sels[s][0] = [0] * len(sels[s][0])
        elif clase == 'mu':
            if not sels[s][1]:
                return None
            sels[s][1].pop(random.randrange(len(sels[s][1])))
        else:
            sels.pop(s)
        return c
    h = random.choice(hs)
    if clase == 'testigo':
        pos = [(t, i) for t, fila in enumerate(h['testigos']) for i, w in enumerate(fila) if w >= 0]
        if not pos:
            return None
        t, i = random.choice(pos)
        n_prev = len(h['tipo'][t][1]) - 1
        otros = [w for w in range(n_prev) if w != h['testigos'][t][i]]
        if not otros:
            return None
        h['testigos'][t][i] = random.choice(otros)
    elif clase == 'orden_clases':
        cand = [s for s, (_, ms) in enumerate(h['tipo']) if len(ms) >= 3]
        if not cand:
            return None
        s = random.choice(cand)
        ms = h['tipo'][s][1]
        a, b = random.sample(range(len(ms)), 2)
        ms[a], ms[b] = ms[b], ms[a]
    elif clase == 'forma':
        nodo = c['arbol']
        if 'tipo' in nodo:
            return None
        nodo['h'][random.randrange(N)] += random.choice([-1, 1])
    elif clase == 'centro':
        s = random.randrange(len(h['tipo']))
        h['tipo'][s][0] = (h['tipo'][s][0] + random.randrange(1, N)) % N
    return c


print('originales: A acepta', sum(acepta_A(c) for c in certs[:100]), 'B acepta', sum(acepta_B(c) for c in certs[:100]), 'de', min(100, len(certs)))
for clase in ['lambda', 'lambda_cero', 'mu', 'seleccion', 'testigo', 'orden_clases', 'forma', 'centro']:
    tot = acuerdo = rechA = rechB = 0
    intentos = 0
    while tot < por_clase and intentos < 50 * por_clase:
        intentos += 1
        c2 = arruinar(random.choice(certs), clase)
        if c2 is None:
            continue
        tot += 1
        a, b = acepta_A(c2), acepta_B(c2)
        acuerdo += a == b; rechA += not a; rechB += not b
    print(f'{clase}: casos {tot}, acuerdo {acuerdo}, rechazos A {rechA}, rechazos B {rechB}')
