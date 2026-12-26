"""Control del reparto. No interviene en la prueba a mano."""
from collections import Counter
from itertools import combinations, accumulate
from math import comb


def perfiles(n):
    """Perfiles de rectas de las familias de subconjuntos de [n] con pares disjuntos."""
    def pares(s):
        return set(combinations(s, 2))
    candidatas = [(l, pares(s)) for l in range(n, 2, -1)
                  for s in combinations(range(n), l)]
    vistos = set()

    def sigue(idx, libres, largas):
        clave = largas + (2,) * len(libres)
        if clave not in vistos:
            yield clave
            vistos.add(clave)
        for j in range(idx, len(candidatas)):
            l, p = candidatas[j]
            if p <= libres:
                yield from sigue(j+1, libres-p, largas+(l,))

    yield from sigue(0, pares(range(n)), ())


def colores(contador):
    if not contador:
        yield ((), ())
        return
    l, h = contador[0]
    for a, b in colores(contador[1:]):
        for k in range(h+1):
            yield (l,)*k+a, (l,)*(h-k)+b


def cadenas(n, perfil):
    orden = sorted((e for e in (0, 1) if max(perfil[e], default=0) >= 3),
                   key=lambda e: -perfil[e][0])
    deudas = {e: [sum(max(0, l-1-i) for l in perfil[e])
                  for i in range(1, perfil[e][0]-1)] for e in orden}
    libres = list(range(1, n))
    bloques = []
    while any(deudas.values()):
        for e in orden:
            v = deudas[e]
            if not v:
                continue
            p = len(v)
            assert len(libres) > p and all(a > b for a, b in zip(v, v[1:]))
            u = [libres[-1-p]+p-i for i in range(1, p+1)]
            q = next((i for i in range(p) if v[i] < u[i]), p)
            pagos = u[:q]+v[q:]
            assert all(a > b for a, b in zip(pagos, pagos[1:]))
            bloques.append((e, pagos))
            if q:
                del libres[-1-q:]
            for i in reversed(range(q, p)):
                for _ in range(1+(i == 0)):
                    libres.remove(next(d for d in libres if d >= v[i]))
            deudas[e] = [a-b for a, b in zip(v, pagos) if a > b]
    return bloques


def columnas(n, perfil):
    bloques = cadenas(n, perfil)
    x = []
    color = {}
    proxima = {}
    bajas = [[] for _ in range(n)]
    for e, pagos in bloques:
        j = len(x)
        color[j] = e
        proxima[j] = j+1
        for h in pagos:
            bajas[h].append(j)
        x += [1+len(pagos)]+[0]*len(pagos)
    assert len(x) < n
    x += [1]*(n-1-len(x))
    filas = [x.copy()]
    for c in bajas[1:]:
        if not c:
            x[x.index(1)] = 0
        for j in c:
            assert x[j] >= 2
            x[j] -= 1
            if j != c[-1]:
                t = proxima[j]
                proxima[j] += 1
                assert x[t] == 0
                x[t] = 1
        filas.append(x.copy())
    libres = len(perfil[1])-sum(color.values())
    assert libres >= 0
    salida = []
    for j, v in enumerate(zip(*filas)):
        if not any(v):
            continue
        h = v.count(1)
        a = min(libres, h-(j in color))
        libres -= a
        e = color.get(j, 1)
        cuantos = a+(j in color and e == 1)
        t = (h-cuantos if not e else cuantos)
        if t == h:
            salida.append((e, v))
        elif not t:
            salida.append((1-e, v))
        else:
            s = v.index(1)+t
            d = sum(filas[s-1][:j])-sum(filas[s][:j])
            par = [(e, v[:s]+(0,)*(n-s)), (1-e, (0,)*s+v[s:])]
            salida.extend(par[::-1] if d else par)
    assert libres == 0
    for e in (0, 1):
        obs = Counter(h for c, v in salida if c == e for h in v if h)
        assert obs == Counter(h for l in perfil[e] for h in range(1, l))
    assert sum(e for e, _ in salida) <= min(n-1, len(perfil[1]))
    for s in range(n):
        assert sum(v[s] for e, v in salida) == n-1-s
        if s:
            assert set(accumulate(v[s-1]-v[s] for e, v in salida)) <= {0, 1}
    return salida


def serie(n, perfil, tabla, a, w):
    # Un centro privado por recta marcada, T colineal y al menos dos centros.
    m = max(2, len(perfil[1]))
    extra = m-sum(e for e, v in tabla)
    N = m*a+n*w
    num = Counter()
    for s in range(n):
        fila = [a]*extra+[e*a+w*v[s] for e, v in tabla if e or v[s]]
        fin = N-w
        parte = Counter({s*w: 1, fin: len(fila)-1})
        parte.subtract(fin-d for d in fila)
        for k, h in parte.items():
            num[k] += h
            num[k+w] -= h
    # Fórmula de los soportes de rango a lo sumo dos.
    rectas = [(m*a, m, 0)]
    rectas += [(l*w+e*a, e, l) for e in (0, 1) for l in perfil[e]]
    rectas += [(a+w, 1, 1)]*(m*n-sum(perfil[1]))
    real = Counter({0: 1})
    real[N] -= 1
    for k, h in [(a, m), (w, n)]:
        real[N-k] -= h
        real[N] += h
    for peso, i, j in rectas:
        real[N-peso] -= 1
        real[N-a] += i
        real[N-w] += j
        real[N] += 1-i-j
    assert num == real


def control():
    for n in range(1, 8):
        casos = Counter()
        for ls in perfiles(n):
            for perfil in colores(list(Counter(ls).items())):
                v = [a[0] for a in perfil if a and a[0] >= 3]
                if len(v) == 2:
                    J = sum(v)-3
                    L = ls[0]-ls[1]
                    if len(ls) < (n-1)//2+comb(J+1, 2)-comb(L+1, 2):
                        casos["fuera"] += 1
                        continue
                tabla = columnas(n, perfil)
                for a, w in [(3, 7), (11, 2)]:
                    serie(n, perfil, tabla, a, w)
                casos[len(v)] += 1
        print(n, dict(casos))
    for q in (2, 3, 5, 7, 11, 13):
        n = q*q+q+1
        for k in range(n+1):
            columnas(n, ((q+1,)*k, (q+1,)*(n-k)))
        print("plano", q, n+1)


if __name__ == "__main__":
    control()
