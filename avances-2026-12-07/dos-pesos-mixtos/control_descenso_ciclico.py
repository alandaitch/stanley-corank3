"""Control finito de las duraciones, los lados y el descenso. Python 3.10+."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb

EJES = range(3)


def ternas(grado):
    for i in range(grado + 1):
        for j in range(grado - i + 1):
            yield i, j, grado - i - j


def revisar(n, sitios):
    ideal = set()
    for sitio in sitios:
        ideal.update(product(*(range(x) for x in sitio)))
    num = Counter({(0, 0, 0): 1})
    for celda in ideal:
        for e in product((0, 1), repeat=3):
            num[tuple(x + y for x, y in zip(celda, e))] -= (-1) ** sum(e)
    dur = {}
    for p in sitios:
        for i in EJES:
            base = max((q[i] for q in sitios if q != p and
                        all(q[j] >= p[j] for j in EJES if i != j)), default=0)
            b = list(p)
            b[i] = base
            assert num[tuple(b)] < 0
            dur[p, i] = p[i] - base
    assert all(dur.values())
    ciclos = set()
    simples = 0
    for b, coef in num.items():
        if coef <= 0 or sum(b) >= n:
            continue
        assert coef == 1 and b not in ideal
        m = n - sum(b)
        lados = {}
        for i in EJES:
            if b[i]:
                vecino = list(b)
                vecino[i] -= 1
                assert tuple(vecino) in ideal
                lados[i] = [p for p in sitios if p[i] == b[i] and
                            all(p[j] > b[j] for j in EJES if j != i)]
                assert lados[i]
        util = False
        for i, lado in lados.items():
            j, k = sorted(set(EJES) - {i})
            if any(max(p[3-i-l] for p in lado) > max(p[3-i-l] for p in lados[l])
                   for l in lados if i != l):
                continue
            util = True
            a = sorted(lado, key=lambda p: p[j])
            trozos = [dur[p, j] for p in a] + [dur[a[-1], k]]
            assert sum(trozos) == m and max(trozos) < m
            assert [p[j] for p in a] == [b[j]+sum(trozos[:z+1]) for z in range(len(a))]
        if util:
            simples += 1
        else:
            assert len(lados) == 3
            signos = [max(p[k] for p in lados[i])-max(p[k] for p in lados[j])
                      for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]]
            assert min(signos) > 0 or max(signos) < 0
            ciclos.add(b)
    perfil = Counter()
    for b, v in num.items():
        if sum(b) < n:
            perfil[n-sum(b)] += v
    # Generadores numéricos desde los soportes negativos del perfil agregado.
    semigrupo = {0}
    generadores = [m for m in perfil if perfil[m] < 0]
    for m in range(1, n+1):
        if any(m-a in semigrupo for a in generadores):
            semigrupo.add(m)
    faltan = set(dur.values()) - semigrupo
    if faltan:
        assert min(faltan) in {n-sum(b) for b in ciclos}
    else:
        assert all(c in semigrupo for p in sitios for c in p)
    return (len(dur), simples, ciclos, bool(faltan),
            [sum(sum(x) == d for x in ideal) for d in range(n-2)])


def uniformes():
    casos = 0
    for s in range(3, 6):
        for a in product(range(1, 4), repeat=s):
            div = 8 * sum(a) * 2**s
            ap = [div*x + 2**s - 2**i for i, x in enumerate(a)]
            def cajas(pesos):
                return [(sum(pesos[:i]), sum(pesos[i:j]), sum(pesos[j:]))
                        for i, j in combinations(range(1, s), 2)]
            p = cajas(ap)
            assert [tuple(x//div for x in v) for v in p] == cajas(a)
            # Agrupamos por término de inclusión y exclusión.
            # El signo no cambia al pasar a las cajas divididas.
            for k in range(1, len(p)+1):
                for lote in combinations(p, k):
                    w = tuple(map(min, zip(*lote)))
                    for e in product((0, 1), repeat=3):
                        assert sum(x*y for x, y in zip(w, e))//div == sum(
                            (x//div)*y for x, y in zip(w, e))
            casos += 1
    return casos


def main():
    totales = [0]*5
    for n in range(3, 8):
        candidatos = [p for p in ternas(n) if min(p) > 0]
        for r in range(1, len(candidatos)+1):
            for p in combinations(candidatos, r):
                d, u, c, f, _ = revisar(n, p)
                for i, v in enumerate((1, d, u, len(c), int(f))):
                    totales[i] += v
    print("Familias no vacías, duraciones, lados útiles (ausentes), ciclos, fallas", totales)
    sitios = sorted(set(permutations((2, 5, 5))) | set(permutations((3, 3, 6))) | {(4, 4, 4)})
    _, _, ciclos, f, h = revisar(12, sitios)
    assert f and ciclos == set(permutations((2, 3, 4)))
    assert h == [comb(d+2, 2)-3*comb(max(0, d-4), 2)-6*comb(max(0, d-6), 2)
                 for d in range(10)]
    print("Seis puntos dobles", h, sorted(ciclos))
    base = [p for p in ternas(6) if 0 < min(p) and max(p) < 4]
    assert revisar(6, base)[4] == [1, 3, 6, 7]
    assert revisar(12, [tuple(2*x for x in p) for p in base])[4] == h
    print("Descensos de uniformes", uniformes())


if __name__ == "__main__":
    main()
