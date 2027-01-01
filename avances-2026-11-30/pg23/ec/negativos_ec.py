# Controles negativos de verificar_ec.py.
# Arruina árboles a propósito y cuenta cuántos rechaza el verificador.
# Adapta pg23/negativos_fase2b.py a los certificados del Lema EC.
# Uso: python3 negativos_ec.py N certificados.jsonl cantidad_por_clase
import copy
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verificar_ec as V

random.seed(20261201)
N = int(sys.argv[1])
certs = []
for linea in open(sys.argv[2]):
    certs.append(json.loads(linea))
por_clase = int(sys.argv[3])
rectas = V.geometria(N)


def hojas(nodo):
    if 'tipo' in nodo:
        yield nodo
    else:
        yield from hojas(nodo['mayor'])
        yield from hojas(nodo['menor'])


def cortes_ec(h):
    # Posiciones (t, i) de los cortes con certificado EC en la hoja h.
    return [(t, i) for t, fila in enumerate(h['testigos']) for i, w in enumerate(fila) if w == -1]


def acepta(c):
    pos = {x: k for k, x in enumerate(c['orden'])}
    try:
        V.recorrer(c['arbol'], rectas, pos, [], {'hojas': 0, 'formas': 0, 'prof': 0}, N)
        return True
    except V.Falla:
        return False
    except (IndexError, KeyError, TypeError, ValueError, ZeroDivisionError):
        return False


def hoja_ec_al_azar(c):
    hs = [h for h in hojas(c['arbol']) if cortes_ec(h)]
    return random.choice(hs) if hs else None


def formas_phi(c, h, t, i, sg):
    # Formas φ_w de la selección sg para el corte nuevo i de la transición t (etapa t + 1).
    pos = {x: k for k, x in enumerate(c['orden'])}
    mascara = lambda m: frozenset(q for q in range(N) if m >> q & 1)
    previos = V.cortes([mascara(m) for m in h['tipo'][t][1]])
    L2, U2 = V.cortes([mascara(m) for m in h['tipo'][t + 1][1]])[i]
    out = []
    for w, (L1, U1) in enumerate(previos):
        A, B = (U1, U2) if sg >> w & 1 else (L1, L2)
        a, b = V.vector_c(A, pos, N), V.vector_c(B, pos, N)
        out.append([a[k] - b[k] for k in range(N)])
    return out


def arruinar(c, clase):
    c = copy.deepcopy(c)
    if clase == 'lambda_grande':
        # Agrandá λ_w de una forma φ_w con algún coeficiente negativo: λ_w <- 7 λ_w + 5.
        h = hoja_ec_al_azar(c)
        if h is None:
            return None
        t, i = random.choice(cortes_ec(h))
        sels = h['mult'][t][i]['ec']
        s = random.randrange(len(sels))
        phi = formas_phi(c, h, t, i, s)
        cand = [w for w in range(len(phi)) if min(phi[w]) < 0]
        if not cand:
            return None
        w = random.choice(cand)
        sels[s][0][w] = 7 * int(sels[s][0][w]) + 5
        return c
    if clase in ('lambda', 'mu_borrado', 'seleccion_faltante'):
        h = hoja_ec_al_azar(c)
        if h is None:
            return None
        t, i = random.choice(cortes_ec(h))
        sels = h['mult'][t][i]['ec']
        if clase == 'lambda':
            # Cambiá una entrada de λ: la anulás o le sumás 1 a 3. λ queda >= 0 y no nulo.
            s = random.randrange(len(sels))
            lam = sels[s][0]
            w = random.randrange(len(lam))
            if int(lam[w]) > 0 and sum(1 for x in lam if int(x) > 0) > 1 and random.random() < 0.5:
                lam[w] = 0
            else:
                lam[w] = int(lam[w]) + random.randint(1, 3)
        elif clase == 'mu_borrado':
            cand = [s for s in range(len(sels)) if sels[s][1]]
            if not cand:
                return None
            s = random.choice(cand)
            mus = sels[s][1]
            del mus[random.randrange(len(mus))]
        else:
            del sels[random.randrange(len(sels))]
        return c
    h = random.choice(list(hojas(c['arbol'])))
    if clase == 'clase_falsa':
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
    return c


print('certificados originales aceptados:', sum(acepta(c) for c in certs[:200]), 'de', min(200, len(certs)))
print('hojas con algún corte EC:', sum(1 for c in certs for h in hojas(c['arbol']) if cortes_ec(h)),
      'de', sum(1 for c in certs for h in hojas(c['arbol'])))
for clase in ['lambda', 'lambda_grande', 'mu_borrado', 'clase_falsa', 'centro', 'rama', 'seleccion_faltante']:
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
print('Un λ cambiado o un μ borrado pueden dar un certificado que sigue siendo válido.')
