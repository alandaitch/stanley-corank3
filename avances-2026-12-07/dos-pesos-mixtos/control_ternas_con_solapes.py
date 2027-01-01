"""Controle el refuerzo por celdas individuales. Python 3.10+."""
from collections import Counter


def costo(n, t):
    mu = ((n-1)*(n-2)+4)//6
    s = t-mu
    if s <= 0:
        return 0
    if n%3:
        return 2*s-min(2, s)
    return 2*(s+1)-min(3, s+1)


def minimos(n):
    # Recorra los orígenes, conservando solo vecinos que aún afectan decisiones futuras.
    celdas = [(x, y) for y in range(n-2) for x in range(n-2-y)]
    indice = {v:i for i, v in enumerate(celdas)}

    def bit(x, y):
        return 1 << indice[x, y] if (x, y) in indice else 0

    limite = n*(n-1)//6
    dp = {(0, 0):0}
    for r, (x, y) in enumerate(celdas):
        a, b, c = bit(x-1, y), bit(x, y-1), bit(x+1, y-1)
        mascara = 0
        for i, j in celdas[r+1:]:
            mascara |= bit(i-1, j) | bit(i, j-1) | bit(i+1, j-1)
        d = {}
        for (h, t), v in dp.items():
            k = (h & mascara, t)
            d[k] = min(v, d.get(k, 1000))
            if (b&h and c&h) or t == limite:
                continue
            # El primer punto puede estar cubierto por a o b, el segundo por c.
            w = v + bool(h & (a|b)) + bool(h & c)
            k = ((h | (1 << r)) & mascara, t+1)
            d[k] = min(w, d.get(k, 1000))
        dp = d
    print("n", n, "mínimos", [dp[0,t] for t in range(limite+1)])
    for t in range(limite+1):
        A = n*(n-1)//2-3*t
        c = dp[0, t]
        assert 2*c >= n-4-A and 5*c >= 3*(n-6-A)
        if n >= 8:
            assert c == costo(n, t)


def construya(n):
    clases = [set(), set(), set()]
    m = n-3
    for x in range(m+1):
        for y in range(m-x+1):
            clases[(x-y)%3].add((x, y, m-x-y))
    mu = ((n-1)*(n-2)+4)//6
    lado = 0
    if n%3:
        inicial = clases[0]
        dos, = [v for v in clases[2] if max(v)==m]
        uno, = [v for v in clases[1] if max(v)==m]
        lado = dos.index(m)
        nuevos = [uno,dos]+sorted(v for v in clases[1] if v[lado]==0 and max(v)<m)
    else:
        inicial = clases[1]
        nuevos = sorted(v for v in clases[0] if max(v)==m)
        nuevos.extend(sorted(v for v in clases[0] if v[lado]==0 and max(v)<m))
    total = 0
    for t in range(mu+1, n*(n-1)//6+1):
        B = inicial | set(nuevos[:t-len(inicial)])
        assert len(B)==t
        C = Counter()
        for x,y,z in B:
            assert not ((x+1,y,z-1) in B and (x,y+1,z-1) in B)
            C.update([(x+1,y,z),(x,y+1,z),(x,y,z+1)])
        assert 3*t-len(C)==costo(n,t)
        total += 1
    return total


if __name__ == "__main__":
    for n in range(6,16):
        minimos(n)
    print("Construcciones", sum(construya(n) for n in range(8,61)))
