"""Ensayos ilustrativos de TRES_COLAS. El control deductivo está en control_tres_colas.py."""

from bisect import bisect_left
from collections import Counter
from itertools import product
from math import comb, isqrt
import sys

sys.dont_write_bytecode = True
from control_prefijos_dobles import demandas, apto, area
from control_torre_por_corridas import U, ejecutar


def avanzar(x, y, claves, j):
    # Bits 1,2,4 representan a las cadenas lambda, nu, mu.
    c = claves[j]
    if c == 7:
        return x+1, y+1
    if c in (3, 5):
        return x+1, y
    if c == 6:
        return x, y+1
    if c:
        if x % 2 and y % 2:
            if c == 1:
                return x+1, y-1
            if c == 4:
                return x-1, y+1
        return x, y
    if not x+y:
        return x, y
    if x % 2 and y % 2:
        # Anticipar la próxima visita al conjunto de estados pares.
        cambia = False
        for k in range(j+1, len(claves)):
            d = claves[k]
            if d == 7:
                cambia = not cambia
            elif d not in (1, 2, 4):
                if (d in (3, 5)) != cambia:
                    return x, y-1
                break
        return x-1, y
    if x % 2 or (not y % 2 and x):
        return x-1, y
    return x, y-1


def marcas(claves):
    x = y = perdida = H = L = 0
    M = [(x, y)]
    for j, c in enumerate(claves):
        n = x+y
        x, y = avanzar(x, y, claves, j)
        assert min(x, y) >= 0 and x+y == max(0, n+c.bit_count()-1)
        perdida += x % 2 + y % 2
        H += c.bit_count()
        L += int(bool(c & 2))
        M.append((x, y))
    assert 6*perdida <= 7*H+5*L
    return M


def armar(k, K, R, cadenas, claves, delta, C):
    M = marcas(claves)
    barras = [(i, len(l)+1) for i, l in enumerate(cadenas) if l]
    if cadenas[2]:
        barras.append(barras.pop(2))
    n = k+K
    unidad = (-1, 1)
    libres = n-1-sum(h for _, h in barras)
    barras[2:2] = [unidad]*libres
    anteriores = set()
    perfil = Counter()
    C['parejas'] += delta
    for j in range(k):
        assert sum(h for _, h in barras) == n-j-1
        assert len(barras) > 1
        if cadenas[2] and cadenas[2][0] > j:
            assert barras[-1][0] == 2
        assert barras[0][0] == 0
        x, y = M[j]
        nu = next((i for i, (b, h) in enumerate(barras) if b == 1), None)
        inicio = 1+x if nu is None else nu+1
        assert barras[1:1+x] == [unidad]*x
        assert barras[inicio:inicio+y] == [unidad]*y
        final = barras[:]
        for i, h in ((inicio, y), (1, x)):
            d = min(delta, h//2)
            final[i:i+2*d] = [(-2, 2)]*d
            delta -= d
        assert len(final) > 1
        total = 0
        cortes = set()
        for _, h in final:
            perfil[h] += 1
            total += h
            cortes.add(total)
        cortes.remove(total)
        if j:
            assert all(c in anteriores or c+1 in anteriores for c in cortes)
        anteriores = cortes
        C['pisos'] += 1
        if j+1 == k:
            break
        bajas = [i for i, (b, h) in enumerate(barras) if b >= 0 and j+1 in cadenas[b]]
        c = claves[j]
        if c:
            pivote = next(i for i in bajas if barras[i][0] == c.bit_length()-1)
        elif bajas:
            pivote = bajas[-1]
        elif x+y:
            pivote = 1 if M[j+1][0] < x else inicio
        else:
            pivote = barras.index(unidad)
        if c == 1 and x % 2 and y % 2:
            pivote = inicio
        deslizar = c == 4 and x % 2 and y % 2 and nu is not None and nu not in bajas
        if pivote not in bajas:
            bajas.append(pivote)
        for i in sorted(bajas, reverse=True):
            b, h = barras[i]
            if h == 1:
                assert i == pivote
                barras.pop(i)
                continue
            barras[i] = (b, h-1) if h > 2 else unidad
            if i < pivote:
                barras.insert(i+1, unidad)
            elif i > pivote:
                barras.insert(i, unidad)
        if deslizar:
            C['deslizamientos'] += 1
            assert barras[nu-1] == unidad and barras[nu][0] == 1
            barras[nu-1], barras[nu] = barras[nu], barras[nu-1]
    assert delta == 0
    assert [sum(q for h, q in perfil.items() if h >= i+2) for i in range(len(R))] == R


def construir(k, K, m, P, S, C):
    R = demandas(m)
    E, J = sum(m.values()), len(R)
    assert apto(k, K, m, R)
    def pagar(v, lista):
        if v:
            lista.append(v)
            return libres.pop(bisect_left(libres, v))-v
        return 0
    D = [d-U(P, i+2) for i, d in enumerate(R)]
    Y = [d-U(S, i+2) for i, d in enumerate(D)]+[0]
    b = sum(d >= k for d in D)
    assert b >= 4
    assert any(Y[i-1] < (i+1)*min(sum(c > i+1 for c in S)-1, (Y[i]+i+1)//(i+2))
               for i in range(b+1, J+1))
    e = next(i for i in range(1, J+1) if Y[i-1]-Y[i] <= i)
    assert b < e
    h = [Y[e-1]+e-i for i in range(1, e)]+Y[e-1:J]
    a = sum(d-v >= k for d, v in zip(D, h))
    assert 0 < a < e
    C['casos'] += 1
    C['máximo a'] = max(C['máximo a'], a)
    libres = list(range(1, k))+[k]*(K-a-1)
    lam, mu, nu = [], [], []
    coste = 0
    for i in range(a, J):
        coste += pagar(D[i]-h[i], lam)
        coste += pagar(U(P, i+2), mu)
        coste += pagar(h[i], nu)
    F = libres[::-1]
    w = K-max(max(P), max(S))
    assert all(F[i] >= k-max(i-w, 0) for i in range(a+1))
    assert F[2*a+1] > h[a]
    V = [v-k-q for v, q in zip(R[:a], h)]
    r = sum(x > y for x, y in zip(V, F[1:]))
    assert r > 0
    del libres[-1-r:]
    for i in range(r, a):
        coste += pagar(V[i], mu)
    pagos_mu = F[1:1+r]+V[r:]
    N = [v-k-w for v, w in zip(R[:a], pagos_mu)]
    F = libres[::-1]
    l = max([0]+[i for i in range(1, a+1) if N[i-1] > F[i]])
    assert 1 <= l <= r
    del libres[-1-l:]
    pagos_nu = [min(k,F[l]+l-i) for i in range(1,l+1)]
    for v in N[l:]:
        coste += pagar(v, nu)
    pedidos = (lam, nu, mu)
    X, L, Z = map(len, pedidos)
    H = X+Z+L
    assert coste <= X*Z+L*(X+Z)
    claves = [sum((1 << j) for j in range(3) if t in pedidos[j]) for t in range(1,k)]
    assert sum(x+y for x,y in marcas(claves)) == coste
    cadenas = [[k]*a+[d-v for d,v in zip(D[a:], h[a:]) if d>v],
               pagos_nu+N[l:]+[v for v in h[a:] if v],
               [v for v in pagos_mu if v]+[U(P, i+2) for i in range(a,J) if U(P, i+2)]]
    T = 2+isqrt(a*E-1)
    W = l*H+comb(l,2)
    assert W+T+(7*H+5*L)//6 <= E
    delta = max(0, (coste+T+W-E+1)//2)
    if delta and l>1:
        assert delta <= D[0]-D[1]-5-isqrt(2*(a-1)*E//3)
    restos = [v-w for v, w in zip(N, pagos_nu)]
    delta = min(delta, restos[0])
    restos[0] -= delta
    C['casos con rebaja'] += int(delta > 0)
    while any(restos):
        while not restos[-1]:
            restos.pop()
        assert min(restos) > 0 and all(x>y for x,y in zip(restos,restos[1:]))
        t = len(restos)
        ofertas = [min(k,libres[-1-t]+t-i) for i in range(1,t+1)]
        pagos = [min(d,w) for d,w in zip(restos, ofertas)]
        q = sum(x==y for x,y in zip(pagos, ofertas))
        assert pagos[:q] == ofertas[:q]
        if q:
            del libres[-1-q:]
        for i in range(q,t):
            libres.pop(bisect_left(libres,pagos[i]))
            if i==0:
                libres.pop(bisect_left(libres,pagos[i]))
        cadenas.append(pagos)
        restos = [d-w for d,w in zip(restos,pagos)]
    for lista in cadenas:
        assert all(x>y or x==y==k for x,y in zip(lista,lista[1:]))
    for rayos, lista, t in [(P,cadenas[2],r), (S,cadenas[0],a)]:
        alturas = {j:lista[j-2] if j-2<len(lista) else 0 for j in range(2,max(rayos)+1)}
        espectro = {j:0 if j-1<=t else k+1 for j in alturas}
        ejecutar(rayos,k,alturas,espectro,C)
    armar(k,K,R,cadenas,claves,delta,C)


def pruebas():
    C = Counter()
    for q in (7,11,13,17,19):
        for h in range(q+4, q+10):
            K = h+1
            n0 = q*q+q+1
            k = n0+4*h
            m = Counter({h:4,q+1:n0})
            m[2] = area(k,K)-sum(comb(g,2)*f for g,f in m.items())
            P = [h]+[1]*(k+K-2*h)
            S = [h,h]+[1]*(k+K-2*h)
            construir(k,K,m,P,S,C)
    print('Planos y rectas disjuntas', sorted(C.items()))
    C = Counter()
    for J in (10,14,20,25,30):
        K = J+2
        for b in range(4, min(10,J-2)):
            E = K*K+1
            ocupacion = 4*comb(K,2)+(E-4)*comb(b+2,2)
            k = 1
            while area(k,K) < ocupacion:
                k += 1
            p, s = divmod(area(k,K)-ocupacion,comb(b+2,2))
            m = Counter({K:4,b+2:E-4+p,2:s})
            P = [K]+[1]*(k-K)
            S = [K,K]+[1]*(k-K)
            construir(k,K,m,P,S,C)
    print('Perfiles aritméticos', sorted(C.items()))


if __name__ == '__main__':

    pruebas()
    C = Counter()
    armar(4,7,[13,4,1],[[4,1],[4,1],[4,2,1]],[7,4,0],1,C)
    print('Deslizamiento aislado', sorted(C.items()))
    repeticiones = 0
    for v in product(range(8), repeat=6):
        marcas(v)
        repeticiones += 1
    print('Secuencias de pérdidas', repeticiones)
