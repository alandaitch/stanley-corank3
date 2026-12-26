"""Verificación independiente de la losa y las desigualdades."""
from math import comb
from collections import Counter
from itertools import accumulate, product


def pagos(K, k, J, s, R):
    # Capacidades por multiplicidad en orden ascendente.
    cap = Counter({h: 1 for h in range(1, k)})
    cap[k] = K
    resto = R.copy()
    r = max([0]+[i for i in range(1, s+1) if R[i] >= 2*k-i])
    w = K-r-2
    cadenas = []
    while resto[1]:
        ronda = len(cadenas)
        c = Counter()
        hasta = max(i for i in resto if resto[i] > 0)
        assert all(resto[i] > resto[i+1] for i in range(1,hasta+1))
        f = sorted(cap.elements(), reverse=True)[:hasta+1]
        assert len(f) == hasta+1
        retiros = []
        reservas = []
        for i in range(1,hasta+1):
            if ronda == 0:
                oferta = k if i <= s else k-max(0,i-w)
                pago = min(resto[i], oferta)
                retiros.append(pago)
                if i == 1:
                    reservas.append(pago)
            elif ronda == 1 and i <= r:
                pago = min(resto[i], f[i])
                retiros.append(f[i])
                if i == 1:
                    retiros.append(f[0])
            else:
                oferta = min(k, f[hasta]+hasta-i)
                assert oferta <= f[i]
                pago = min(resto[i], oferta)
                for j in ((0, 1) if i == 1 else (i,)):
                    if pago == oferta:
                        retiros.append(f[j])
                    else:
                        reservas.append(pago)
            assert pago > 0 and (i == 1 or c[i-1] > pago or c[i-1] == pago == k)
            resto[i] -= pago
            c[i] = pago
        for y in retiros:
            assert cap[y] > 0
            cap[y] -= 1
        for y in reservas:
            z = next(j for j in range(y, k+1) if cap[j])
            cap[z] -= 1
        cadenas.append(c)
    assert not sum(resto.values())
    for i in range(1, s+1):
        assert cadenas[0][i] == min(k,R[i])
        assert cadenas[1][i] >= min(R[i]-k,k-max(0, i-K+s+2))
    return cadenas


def torre(P, k, n, cadena, tau, w, ajustar):
    T = lambda j: cadena[j-1]
    g = max(P)
    # Elegir los descensos y tandas por el número de fichas de cada altura.
    d = 0
    v = []
    ajustes = 0
    for j in range(g-1, 1, -1):
        c = sum(h>j for h in P)
        previo = d
        if ajustar and T(j) < k-max(0, j-1-ajustar[0]):
            ajustes += 1
            U = sum(max(h-j-1,0) for h in P)
            d = min(c,max(d,(T(j+1)-U+j)//(j+1)))
        else:
            d = c
        v += list(range(j,-1,-1))*(d-previo)+[j]*(c-d)
    v += [1,0]*(sum(h>1 for h in P)-d)+[0]*P.count(1)
    assert Counter(v) == Counter(i for h in P for i in range(h))
    v = list(range(tau+w-1,w-1,-1))+v
    assert v[-1] == 0
    techo = [w+tau-1-i for i in range(tau)]
    techo += [1+sum(x >= a for x in cadena.values()) for a in range(1,k+1)]
    assert all(i <= j for i,j in zip(v, techo))
    for i,(x,y) in enumerate(zip(v,v[1:])):
        assert y >= x-1
        if y >= x and x > 0:
            assert i < len(techo) and x == techo[i]
    z = [n-j-x for j,x in enumerate(v,1)]
    assert min(z) >= 0 and z[:tau] == [n-tau-w]*tau
    # Numerador binario a partir de las entradas del diagrama.
    num = Counter()
    for j,x in enumerate(z):
        num[j] += 1
        num[j+x] -= 1
        num[j+1] -= 1
        num[j+x+1] += 1
    rays = list(P)
    rays.remove(w)
    rays.append(tau+w)
    if sum(rays) < n:
        rays.append(n-sum(rays))
    rhs = Counter({0: 1, n:len(rays)-1})
    rhs.subtract(n-x for x in rays)
    assert num == rhs
    return ajustes


def comprobar(q, cambio, d0, a, b):
    # Listas de tamaños del plano sin bajas, con variantes aritméticas.
    n = q*q+q-2
    K, M = q+1, q+1
    H = q
    L = [K]*((q-1)**2-1)+[q]*(3*q-3)+[q-1]*3
    assert comb(K,2)+sum(comb(x,2) for x in L) == comb(n,2)
    tau = q-2
    n1 = n-tau
    k = n1-K
    J = M-2
    d = q-1 if not d0 else 0
    base = [q-1] if d else [1]*(q-1)
    Rr = [q-1]+[q]*(q-1)+[q-1]
    P = base+[q-1]+[q]*(q-3)+[a]+[1]*(2-a)
    S = [q-1]+[q]*(q-2)+[b]+[1]*(2-b+q-1-d)
    if cambio:
        # Descomponer todos salvo uno de los rayos privados en unos.
        z = P.count(q)
        P.remove(q)
        P = [i for i in P if i != q]+[q]+[1]*(q*(z-1))
    assert sum(P) == n1-q and sum(S) == n1-d and sum(Rr) == n
    cortes = list(accumulate(Rr))[:-1]
    # Verificar el conjunto prohibido por barrido independiente.
    permitidos = {x for r in cortes for x in range(max(1,r-tau),min(n1,r+1))}
    vetados = {l+1 for l,h in zip([0]+cortes,Rr) if h == q}
    assert set(range(1,n1))-permitidos == vetados
    x = a
    pi = [x]
    while x < n1-b:
        y = x+2 if x+2 <= n1-b and x+2 in permitidos else x+1
        pi.append(y-x)
        x = y
    pi.append(b)
    assert sum(pi) == n1 and set(list(accumulate(pi))[:-1]) <= permitidos
    F = Counter()
    for z in pi:
        F.update(range(z,z+tau))
    for c in range(1,tau):
        F[c] -= len(pi)-1
    B = Counter()
    for h in L:
        B.update(range(2,h))
    t = Counter({i:B[i]-F[i] for i in range(2,K+1)})
    if q >= 20 and a == b == 2:
        assert all((t[i]-2*i)*(i+1) >= n for i in range(2,H))
    E = K*k+comb(k,2)-sum(i*x for i,x in t.items())
    assert E == len(L)+sum(z >= 2 for z in pi)-1
    if not all(t[i] > 0 for i in range(2,J+2)) or E < k//2+comb(J,2)+2*J+1:
        return None
    R = Counter({i:sum(t[v] for v in range(i+1,K)) for i in range(1,J+1)})
    D = Counter({i:r-sum(max(0,h-i-1) for h in P) for i,r in R.items()})
    s = max(1,max(P)-2,max(S)-2)
    for i in range(2,J+1):
        Z = R[i]-k+i
        x = t[i]-2*i+1
        if Z > 0 and (x < 2 or Z > x+(i+1)*comb(x,2)):
            return None
    if D[s] < k or not all(D[i-1]-D[i] >= 2*i or i == s+1 and D[i] <= k-i for i in range(2,s+2)):
        return None
    cadenas = pagos(K,k,J,s,R)
    pedido = Counter()
    for j in range(1,k+1):
        anchos = [1+sum(x>=j for x in c.values()) for c in cadenas if c[1] >= j]
        pedido.update(anchos)
        assert sum(anchos) <= n1-j and max(anchos,default=0) < K
    assert pedido == t
    ajustes = torre(P,k,n,cadenas[1],tau,a,(K-s-2,))
    torre(S,k,n,cadenas[0],tau,b,None)
    return ajustes


def principal():
    for q in (7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31):
        validos = 0
        ajustes = 0
        sin_lado = 0
        for x, y, a, b in product(range(2),range(2),(1,2),(1,2)):
            z = comprobar(q,x,y,a,b)
            if q >= 20 and a == b == 2:
                assert z is not None
            if z is not None:
                validos += 1
                sin_lado += y
                ajustes += z
        print('orden',q,'aceptados',validos,'d=0',sin_lado,'ajustes',ajustes)
    # Barrido de los extremos del número de bajas.
    total = 0
    for q in range(20,1001):
        for a in {0, q//5-4}:
            n = q*q+q-2-a
            m = q*q+q-(a+3)*(q+1)
            assert 5*m >= 4*n and 2*n >= (q+1)*(q+5)
            assert q-1-a >= 2
            total += 1
    print('extremos del corolario',total)


if __name__ == '__main__':
    principal()
