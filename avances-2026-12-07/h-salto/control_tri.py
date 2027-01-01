"""Controles de TRI y su variante para diseños de bloques de tamaño constante.

7 de diciembre de 2026. Codex, a pedido de Alan Daitch.
Ningún humano revisó este código. Un proceso, sin dependencias externas.
"""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb
import signal


def exigir(c, *datos):
    if not c:
        raise ArithmeticError(datos)


def fusiones(q, t, j, regla):
    if regla == 'plano':
        return 0 if q == 2 else j - int(j == 2)
    A = t * (t - 1) // (q + 1)
    if q == 2:
        return A // 2 - 1
    if regla == 'repartida':
        return (A*j + (q-1 if 2*j > q else 0))//q - int(j == 2)
    if q == 3:
        return (0, A - 1)[j - 1]
    if q == 4:
        return (0, A // 2 - 1, A)[j - 1]
    if j <= 2:
        return 0
    if j >= q - 2:
        return A - int(j == q - 2)
    return (A + int(2 * j > q)) // 2


def pila(q, t, regla):
    W = q * t - 2
    k = W - q - 1
    largo = comb(t - 1, 2)
    d = [0] + [fusiones(q, t, j, regla) for j in range(1, q)]
    exigir(d == sorted(d) and d[-1] <= largo, q, t, d)
    for s in range(1, k + 1):
        b, j = divmod(s, q)
        m = t - 2 - b
        if not j:
            pi = [q - 1] + [q] * m + [q - 1]
        else:
            prev = largo - comb(m + 1, 2)
            f = min(m, max(0, d[j] - prev))
            pi = [q - 1 - j] + ([1, 1] if q >= 3 and s == 2 else [j])
            pi += [q] * f + [q - j, j] * (m - f) + [q - 1 - j]
        yield [x for x in pi if x]


def revisar_pila(q, t, regla):
    W = q * t - 2
    lineas = (W + 3) * t // (q + 1)
    longitudes = Counter({q+1: lineas - 3*t + 3, q: 3*(t-2), q-1: 3})
    objetivo = {m: sum(c for l, c in longitudes.items() if l > m)
                - int(q + 1 > m) for m in range(2, q+1)}
    cortes_B = {i*q-1 for i in range(1, t)}
    prev = cortes_B
    partes = Counter()
    pisos = []
    for s, pi in enumerate(pila(q, t, regla), 1):
        exigir(sum(pi) == W - s and len(pi) >= 2 and min(pi) >= 1, q, t, s, pi)
        cortes = list(accumulate(pi[:-1]))
        exigir(all(x in prev or x+1 in prev for x in cortes), q, t, s, 'ventana')
        L = min(x for x in cortes_B if x >= s)
        exigir(max(W-s-pi[0], W-s-pi[-1]) <= W-L, q, t, s, 'caras')
        prev = set(cortes)
        partes.update(pi)
        pisos.append(cortes)
    del partes[1]
    exigir(partes == Counter(objetivo), q, t, regla, partes, objetivo)
    return pisos


def ideal_base(W, pisos):
    G = set()
    for z, cortes in enumerate(pisos):
        ant = 0
        for l in cortes:
            G.update((x,y,z) for x in range(W-z-1-l) for y in range(ant,l))
            ant = l
    return G


def control_ideal(A, d):
    hist = [0] * (d + 1)
    for x, y, z in A:
        j = x+y+z
        exigir(j <= d, 'grado', j, d)
        hist[j] += 1
        exigir((not x or (x-1,y,z) in A) and (not y or (x,y-1,z) in A)
                and (not z or (x,y,z-1) in A), 'cierre', x,y,z)
        exigir(j == d or (x+1,y,z) in A or (x,y+1,z) in A or (x,y,z+1) in A,
                'pureza', x,y,z,d)
    return hist


def por_rectas(q,t,w,a):
    # Generadores por complemento de los conjuntos contenidos en una recta.
    # Se corrige cada clase paralela que se restó t veces, y el conjunto vacío.
    W = q*t-2
    n = w*W + sum(a)
    b = (W+3)*t//(q+1)
    rectas = Counter({w*(q+1): b-3*t+3})
    for x in a:
        rectas[w*q+x] += t-2
    for x,y in combinations(a, 2):
        rectas[w*(q-1)+x+y] += 1
    clases = Counter(a)
    clases[w] += W
    gen = []
    for s in range(n+1):
        num = comb(n,s) - sum(c*comb(m,s) for m,c in rectas.items())
        num += (t-1)*sum(c*comb(m,s) for m,c in clases.items())
        if s == 0:
            num += b-1-(t-1)*(W+3)
        exigir(num >= 0 and (s >= 3 or num == 0), q,t,s,num)
        gen.append(num)
    # h del dual por independientes complementarios.
    hist = [0]*(n-2)
    for s in range(3,n+1):
        for j in range(s-2):
            hist[n-s+j] += (-1)**j*gen[s]*comb(s-3,j)
    return hist


def cubo(q,t,G,a,w):
    W = q*t-2
    B = {(x,y) for i in range(1,t) for x in range(W-(i*q-1)) for y in range(i*q-1)}
    I = {(x,) for x in range(W-q+1)}
    D = (G,B,I,{()})
    A = set()
    for low in product((False,True),repeat=3):
        for e in D[sum(low)]:
            v = iter(e)
            rangos = []
            for j, bajo in enumerate(low):
                if bajo:
                    rangos.append(range(a[j]))
                else:
                    ini = a[j] + w * next(v)
                    rangos.append(range(ini,ini+w))
            A.update(product(*rangos))
    hist = control_ideal(A, w*W+sum(a)-3)
    exigir(hist == por_rectas(q,t,w,a), 'serie N', q,t,w,a)
    return len(A)


def main():
    signal.alarm(105)
    cargas = [(1,(1,1,1)),(1,(2,5,3)),(2,(1,4,7)),(3,(4,2,1))]
    tot = Counter()
    for q in range(2,31):
        for t in range(q+1,81):
            if t*(t-1) % (q+1):
                continue
            for regla in (["general", "repartida"] + (["plano"] if t == q+1 else [])):
                pisos = revisar_pila(q,t,regla)
                tot[regla] += 1
                tot['pisos'] += len(pisos)
                if q*t > 36:
                    continue
                W = q*t-2
                G = ideal_base(W,pisos)
                hist = control_ideal(G,W-3)
                b = (W+3)*t//(q+1)
                lines = [(q+1,b-3*t+3),(q,3*(t-2)),(q-1,3)]
                for j,x in enumerate(hist):
                    y = comb(j+2,2)-sum(c*comb(j-W+m+2,2) for m,c in lines if j>=W-m)
                    exigir(x==y,q,t,j,x,y)
                tot['G'] += 1
                tot['monomios_G'] += len(G)
                for w,a in cargas:
                    tot['monomios_N'] += cubo(q,t,G,a,w)
                    tot['N'] += 1
                print('caso', q,t,regla,flush=True)
    print('totales',dict(tot))


if __name__ == '__main__':
    main()
