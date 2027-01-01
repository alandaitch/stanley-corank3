# Errores sembrados para control_coordinador_ec.py. Escrito por la sesión coordinadora.
# Cada clase cambia un árbol en un lugar al azar. Cuenta cuántos rechaza el control.
# Control numérico: baja por el árbol con pesos enteros y controla el Lema 4 directo.
# No usa λ ni μ. Corre sobre los originales, los cambios aceptados y los cambios rechazados.
#
# Uso: python3 negativos_coordinador_ec.py N archivo.jsonl casos semilla
import copy
import json
import os
import random
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import control_coordinador_ec as cc  # noqa: E402


def nodos(nodo, internos, hojas):
    if 'h' in nodo:
        internos.append(nodo)
        nodos(nodo['mayor'], internos, hojas)
        nodos(nodo['menor'], internos, hojas)
    else:
        hojas.append(nodo)


def certificados(hojas):
    # Lista (hoja, t, i, testigo) de cada corte nuevo.
    return [(h, t, i, w) for h in hojas for t, fila in enumerate(h['testigos']) for i, w in enumerate(fila)]


def m_signo_h(obj, rng):
    internos, _ = [], []
    nodos(obj['arbol'], internos, _)
    if not internos:
        return False
    n = rng.choice(internos)
    n['h'] = [-x for x in n['h']]
    return True


def m_orden(obj, rng):
    k = rng.randrange(len(obj['orden']) - 1)
    o = obj['orden']
    o[k], o[k + 1] = o[k + 1], o[k]
    return True


def m_clases(obj, rng):
    _, hojas = [], []
    nodos(obj['arbol'], _, hojas)
    h = rng.choice(hojas)
    s = rng.randrange(len(h['tipo']))
    cl = h['tipo'][s][1]
    k = rng.randrange(len(cl) - 1)
    cl[k], cl[k + 1] = cl[k + 1], cl[k]
    return True


def m_mu_borrado(obj, rng):
    _, hojas = [], []
    nodos(obj['arbol'], _, hojas)
    listas = []
    for h, t, i, w in certificados(hojas):
        m = h['mult'][t][i]
        if w >= 0:
            listas += [m[0], m[1]]
        else:
            listas += [par[1] for par in m['ec']]
    listas = [x for x in listas if x]
    if not listas:
        return False
    rng.choice(listas).clear()
    return True


def m_testigo(obj, rng):
    _, hojas = [], []
    nodos(obj['arbol'], _, hojas)
    cand = [(h, t, i, w) for h, t, i, w in certificados(hojas) if w >= 0 and len(h['tipo'][t][1]) >= 3]
    if not cand:
        return False
    h, t, i, w = rng.choice(cand)
    r = len(h['tipo'][t][1]) - 1
    h['testigos'][t][i] = rng.choice([v for v in range(r) if v != w])
    return True


def ec(obj):
    _, hojas = [], []
    nodos(obj['arbol'], _, hojas)
    return [h['mult'][t][i]['ec'] for h, t, i, w in certificados(hojas) if w == -1]


def m_lambda_nulo(obj, rng):
    cand = ec(obj)
    if not cand:
        return False
    par = rng.choice(rng.choice(cand))
    par[0] = [0] * len(par[0])
    return True


def m_lambda_unidad(obj, rng):
    cand = ec(obj)
    if not cand:
        return False
    par = rng.choice(rng.choice(cand))
    r = len(par[0])
    w = rng.randrange(r)
    par[0] = [1 if v == w else 0 for v in range(r)]
    return True


def m_seleccion(obj, rng):
    cand = ec(obj)
    if not cand:
        return False
    lista = rng.choice(cand)
    del lista[rng.randrange(len(lista))]
    return True


CLASES = [('signo de h', m_signo_h), ('orden', m_orden), ('clases', m_clases), ('μ borrado', m_mu_borrado),
          ('testigo fijo', m_testigo), ('λ nulo', m_lambda_nulo), ('λ unidad', m_lambda_unidad),
          ('selección borrada', m_seleccion)]


def lema4_directo(hoja, a, N, rectas, cache):
    try:
        cps = cc.estructura(hoja['tipo'], N, rectas, cache)
    except cc.Falla:
        return True  # sin estructura de pila no hay nada que medir
    peso = lambda X: sum(a[x] for x in X)  # noqa: E731
    for t in range(len(cps) - 1):
        for L2, U2 in cps[t + 1]:
            if not any(peso(L1) >= peso(L2) and peso(U1) >= peso(U2) for L1, U1 in cps[t]):
                return False
    return True


def numerico(obj, N, rectas, cache, rng, muestras):
    orden, fallas = obj['orden'], 0
    for _ in range(muestras):
        d = [rng.choice((0, 0, 0, 1, 1, 2, 3, 5, 8)) for _ in range(N)]
        d[-1] = max(d[-1], 1)
        a, acc = [0] * N, 0
        for j in range(N - 1, -1, -1):
            acc += d[j]
            a[orden[j]] = acc
        pila = [obj['arbol']]
        while pila:
            nodo = pila.pop()
            if 'h' in nodo:
                v = sum(x * y for x, y in zip(nodo['h'], d))
                if v >= 0:
                    pila.append(nodo['mayor'])
                if v <= 0:
                    pila.append(nodo['menor'])
            elif not lema4_directo(nodo, a, N, rectas, cache):
                fallas += 1
    return fallas


def acepta(obj, N, rectas, cache):
    cuenta = dict(arboles=0, hojas=0, cortes_fijos=0, cortes_ec=0, selecciones_ec=0, profundidad=0, errores=0)
    try:
        cc.controlar_arbol(obj, N, rectas, cache, cuenta)
        return True
    except (cc.Falla, ValueError, TypeError, KeyError, IndexError, ZeroDivisionError):
        return False


def main():
    N, ruta, casos, semilla = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(semilla)
    rectas = cc.geometria(N)
    cache = {}
    arboles = [json.loads(x) for x in open(ruta)]
    orig = sum(acepta(o, N, rectas, cache) for o in arboles)
    fn = sum(numerico(o, N, rectas, cache, rng, 50) for o in arboles)
    print(f'originales: {len(arboles)} árboles, aceptados {orig}, hojas con falla numérica {fn} (50 pesos por árbol)')
    for nombre, mutar in CLASES:
        rech = acep = fa = fr = 0
        while rech + acep < casos:
            obj = copy.deepcopy(rng.choice(arboles))
            if not mutar(obj, rng):
                continue
            if acepta(obj, N, rectas, cache):
                acep += 1
                fa += numerico(obj, N, rectas, cache, rng, 50)
            else:
                rech += 1
                fr += numerico(obj, N, rectas, cache, rng, 50)
        print(f'{nombre}: rechazados {rech} de {casos}; hojas con falla numérica: '
              f'{fa} en los aceptados, {fr} en los rechazados')


if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    main()
