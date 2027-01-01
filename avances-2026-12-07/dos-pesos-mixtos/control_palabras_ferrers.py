"""Control de segmentos iniciales por subconjuntos de piezas."""
from collections import Counter
from control_recorte_esquinas import listas
from control_rectangulos_por_rectas import masas, verificar


def comprobar(r, m, c):
    reales = [(m[x], m[y], m[p], m[q]) for x, y, p, q in r]
    dom = []
    ant = []
    for j, (x, y, p, q) in enumerate(r):
        u, v, b, d = reales[j]
        dom.append(sum(1 << k for k, (U, V, B, D) in enumerate(reales)
                       if k != j and U < u+b and V < v+d))
        ant.append(sum(1 << k for k, (X, Y, P, Q) in enumerate(r)
                       if (Q & q and P & x) or (P & p and Q & y)))
    alto = [sum(a) for a in reales]
    inicial = all(alto[i] <= alto[j] for j, pre in enumerate(ant)
                  for i in range(len(r)) if pre >> i & 1)
    geo = verificar(r, m, pesos)
    assert not inicial or geo
    c['recubrimientos'] += 1
    c['monotonía geométrica'] += geo
    c['monotonía en palabras'] += inicial

    for z in range(1 << len(r)):
        c['conjuntos'] += 1
        ids = [i for i in range(len(r)) if z >> i & 1]
        es = all(not (ant[i] & ~z) for i in ids)
        ideal = all(not (dom[i] & ~z) for i in ids)
        filas = [0]*len(pesos)
        for i in ids:
            _, _, p, q = r[i]
            for h in range(len(pesos)):
                if p >> h & 1:
                    filas[h] |= q
        f = all(not (a & ~b and b & ~a) for a in filas for b in filas)
        assert es == (ideal and f)
        c['iniciales'] += es


if __name__ == '__main__':
    for n in (3, 4, 5):
        c = Counter()
        for k, r in enumerate(listas(n)):
            if n == 5 and k % 97:
                continue
            for pesos in [(1,)*n, tuple(128-2**i for i in range(n)), tuple(3**i for i in range(n))]:
                comprobar(r, masas(pesos), c)
        print(n, dict(c))
    pesos = (1, 2, 3, 1)
    r = [(0, 0, 1, 4), (0, 4, 1, 8), (0, 12, 1, 2),
         (1, 0, 2, 8), (1, 8, 2, 4), (3, 0, 4, 8)]
    c = Counter()
    comprobar(r, masas(pesos), c)
    assert c['monotonía geométrica'] and not c['monotonía en palabras']
    print('Ejemplo', dict(c))
