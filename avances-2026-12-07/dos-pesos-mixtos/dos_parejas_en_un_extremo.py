"""Comprobaciones DPUEX. Python 3.10 o posterior, -B y aserciones activas."""
from collections import Counter
from itertools import combinations, accumulate
from bisect import bisect_left
from random import Random

R = Random(201370)
tot = Counter()


def equilibrar(U, peso, bajo, alto):
    # bajo, alto son los extremos del intervalo multiplicados por dos.
    m = len(U)
    s = sum(map(peso, U))
    z = sorted(((peso(v)*m-s)*2, i, v) for i, v in enumerate(U))
    b, a = bajo*m, alto*m
    e = 0
    V = []
    while z:
        t, i, v = z.pop(-1 if e+z[-1][0] <= a else 0)
        e += t
        assert b <= e <= a
        V.append(v)
    return V


def preparar(T,F):
    # Complementos ficticios y colas comunes de las filas m<n.
    n = len(T)
    todo = set(range(n))
    plan = {}
    for m,E in enumerate(F+[{}]):
        if m >= n:
            break
        B = sorted(todo-set(E.values()))
        U = sorted(set(range(m))-E.keys())
        G = dict(E)
        G.update(zip(U,R.sample(B,len(U))))
        libres = sorted(todo-set(G.values()),key=lambda i:-T[i])
        plan[m] = (G,libres,[])
    for m in range(n % 2,min(len(F),n-13),2):
        necesarios = set()
        for k in (m,m+1):
            G,libres,_ = plan[k]
            necesarios.update(G.values())
            necesarios.add(libres[0])
        j = min(2*m+14,n)
        objetivo = sum(sorted(T,reverse=True)[:j])
        S = necesarios.copy()
        z = sum(T[i] for i in S)
        for i in sorted(todo-S,key=lambda i:-T[i] if m <= 2 else T[i]):
            if (len(S) < j if m <= 2 else z+T[i] <= objetivo):
                S.add(i)
                z += T[i]
        assert objetivo-max(T) <= z <= objetivo
        assert (m+14 <= len(S) <= 3*m+13) if m else len(S) == 14
        cola = sorted(todo-S)
        for k in (m,m+1):
            G,libres,_ = plan[k]
            plan[k] = (G,[i for i in libres if i in S],cola)
        tot['colas no vacías'] += int(bool(cola))
    return plan


def palabra(T, Q, E, variante, delta, a, eta, sitios=None, plan=None):
    # En E[x]=y la letra x de Q se empareja de verdad con la letra y de T.
    n = len(T)
    m = len(Q)
    assert len(E) == len(set(E.values()))
    A = sorted(set(range(m))-E.keys())
    B = sorted(set(range(n))-set(E.values()))
    R.shuffle(A)
    R.shuffle(B)
    P = [(q, t, None) for q,t in E.items()]
    if sitios is not None:
        omitir = next(i for i in sitios if i not in E)
        lista = []
        libres = B.copy()
        for i in sitios:
            if i in E:
                lista.append(Q[i]+T[E[i]])
            else:
                parte = ([Q[i]] if i < m else [])+([T[libres.pop()]] if i != omitir else [])
                R.shuffle(parte)
                lista.extend(parte)
        assert not libres
        return lista
    if m == 0:
        return T[:]
    while A and B:
        P.append((A.pop(), B.pop(), None))
    U = [(q, None, None) for q in A]
    cola = []
    if variante == 2 and m < n:
        G,B,cola = plan[m]
        P = [(i,t,None) for i,t in G.items()]
    R.shuffle(P)
    peso = lambda v: Q[v[0]]+(0 if v[1] is None else T[v[1]])+sum(T[j] for j in v[2] or [])
    centro = lambda z, d: equilibrar(z, peso, -d, d)
    H = bool((m-n) % 2)
    e = delta+eta
    inicio, fin = [], []
    if variante == 1:
        assert m >= n+1
        if m == n+1:
            bloques = P[:2]+centro(P[2:],delta)+U
            return [x for x,t,z in bloques]
        I = P[2:]+U[2:]
        if m == n+2:
            R1 = centro(I,delta)
        elif H:
            R1 = equilibrar(I,peso,-a+3*delta,a+5*delta)
        else:
            R1 = equilibrar(I,peso,-a-5*delta,a-3*delta)
        bloques = P[:2]+R1+U[:2] if H else U[:2]+R1+P[:2]
    elif m < n:
        d = n-m
        v = min(P,key=peso)
        P.remove(v)
        reserva = B[:13]
        adicionales = sorted(B[13:],key=lambda i:T[i])
        tot['extras'] += len(adicionales)
        unidad,resto = divmod(len(adicionales),m)
        assert unidad+(resto > 0) <= 2
        v = (v[0],v[1],adicionales[:unidad])
        adicionales = adicionales[unidad:]
        for i,(q,t,_) in enumerate(P):
            k = unidad+int(i < resto)
            P[i] = (q,t,adicionales[:k])
            adicionales = adicionales[k:]
            assert peso(P[i]) >= peso(v)
            tot['bloques con dos adicionales'] += int(k == 2)
        assert not adicionales
        (inicio if H else fin).extend(T[i] for i in (reserva if H else reserva[::-1]))
        fin.extend(T[t] for t in cola)
        B1 = 2*(e if d <= 13 else 2*a+3*eta+delta)
        J = (-B1,0) if H and d > 1 else (0,B1)
        R1 = equilibrar(P,peso,*J)
        bloques = R1+[v] if H else [v]+R1
    elif m == n:
        v = min(P,key=peso)
        P.remove(v)
        bloques = [v]+equilibrar(P,peso,-2*e,0)
    elif m-n <= 5 or n < 5:
        R1 = equilibrar(P,peso,0,2*e) if m == n+1 else centro(P,e)
        bloques = R1+U if H else U+R1
    else:
        I = P[5:]+U[5:]
        R1 = centro(I,a+eta+delta)
        bloques = P[:5]+R1+U[:5] if H else U[:5]+R1+P[:5]
    assert sorted(q for q,t,z in bloques) == list(range(m))
    assert all(t == E[q] for q,t,z in bloques if q in E)
    lista = inicio[:]
    for q,t,z in bloques:
        parte = [Q[q]]
        if t is not None:
            if q in E:
                parte[0] += T[t]
            else:
                parte.append(T[t])
                tot['ficticias'] += 1
        if z is not None:
            parte.extend(T[j] for j in z)
        lista.extend(reversed(parte) if H else parte)
    lista.extend(fin)
    return lista


def certificado(T,Q,filas,variante,a,eta,delta,colineal):
    n = len(T)
    D = sum(T)
    N = D+sum(Q)
    plan = preparar(T,filas) if variante == 2 else None
    sentido = T[:]
    primera = None
    if variante == 2 and len(Q) >= 2:
        primera = palabra(T,Q[:1],filas[1],2,delta,a,eta,plan=plan)
        sentido = [u if u < Q[0] else u-Q[0] for u in primera if u != Q[0]]
        assert sorted(sentido) == sorted(T)
    X = list(accumulate(sentido))
    V = set() if colineal else {(x,D-y,N-D+y-x) for x,y in combinations(X[:-1],2)}
    if len(Q) > n+1 and variante == 1:
        sitios = palabra(T,Q[:n+1],filas[n+1],1,delta,a,eta)
        assert sorted(sitios) == list(range(n+1))
    else:
        sitios = R.sample(range(n+1),n+1)
    assert min(Q[:-1], default=10**6) >= (4*a+8*delta if variante == 1 else 25*a)
    assert a >= (4*delta if variante == 1 else 10*max(delta,eta))
    assert sorted(Q[:-1]) == Q[:-1]
    assert max(Q[:-1], default=0)-min(Q[:-1], default=0) <= delta
    previo = None
    for m,E in enumerate(filas):
        if variante == 1 and m <= n+1:
            if m == n+1:
                # Fijar explícitamente la H de salida en el orden calculado,
                # escribiendo T antes de Q en todas las parejas ficticias.
                assert sitios[-1] not in E
                A = []
                for q in sitios[:-1]:
                    A.extend([Q[q]+a] if q in E else [a,Q[q]])
                A.append(Q[sitios[-1]])
            else:
                A = palabra(T,Q[:m],E,1,delta,a,eta,sitios)
        elif m == 0:
            A = sentido
        elif m == 1:
            A = primera
        else:
            A = palabra(T,Q[:m],E,variante,delta,a,eta,plan=plan)
        cortes = list(accumulate(A,initial=0))
        assert cortes[-1] == D and len(A) == m+n-len(E)
        if previo is None:
            assert all(any(x <= u <= D-y for u in cortes) for x,y,z in V)
        else:
            for x in previo:
                t = cortes[bisect_left(cortes,x)]
                assert x <= t <= x+Q[m-1], (variante,n,m,x,t,Q[m-1],A,previo,T)
            tot['ventanas'] += len(previo)
        V.update((x,D-x,N-D) for x in cortes[1:-1])
        D += Q[m]
        previo = cortes
    return V


def control(W,L,V):
    N = sum(W)
    pares = set(combinations(range(len(W)),2))
    for z in L:
        for e in combinations(sorted(z),2):
            pares.remove(e)
    L = L+list(pares)
    k = 1-len(W)+sum(len(z)-1 for z in L)
    assert k == len(V) and all(min(v) > 0 and sum(v) == N for v in V)
    meta = Counter({0:1,N:-k})
    for w in W:
        meta[N-w] -= 1
    for l in L:
        meta[N-sum(W[i] for i in l)] -= 1
        for i in l:
            meta[N-W[i]] += 1
    H = Counter()
    previo = 0
    for z in sorted({v[2] for v in V}):
        y0 = 0
        for x,y in sorted(((x,y) for x,y,h in V if h >= z),reverse=True):
            if y <= y0:
                continue
            for t,s in ((previo,1),(z,-1)):
                H[t+y0] += s
                H[t+y] -= s
                H[t+y0+x] -= s
                H[t+y+x] += s
            y0 = y
        previo = z
    assert H == meta
    tot['maximales'] += k


def ejemplo(n,r,variante,modo,extra=False):
    if variante == 1:
        delta = R.randint(0,5)
        eta = 0
        a = max(1,4*delta)
        M = 4*a+8*delta
    else:
        eta = R.randint(1,3)
        delta = eta
        a = 10*eta
        M = 25*a
    T = [R.randint(a,a+eta) for j in range(n)]
    if extra:
        T = [a]*(n//2)+[a+eta]*(n-n//2)
    Q = sorted(R.randint(M,M+delta) for j in range(r-1))+[R.randint(1,9)]
    L = []
    colineal = variante == 1 and modo == 1
    if colineal:
        L.append(list(range(n)))
    F = [{} for i in range(r)]
    s = r if r % 2 else r-1
    for t,h in enumerate(R.sample(range(s),s)[:n]):
        aristas = [((h-j) % s,(h+j) % s) for j in range(1,(s+1)//2)]
        if s < r:
            aristas.append((h,s))
        R.shuffle(aristas)
        k = len(aristas) if modo == 0 else R.randint(0,len(aristas))
        if extra:
            k = 0
        for x,y in aristas[:k]:
            i,j = sorted((x,y))
            F[j][i] = t
            L.append((t,n+i,n+j))
    V = certificado(T,Q,F,variante,a,eta,delta,colineal)
    control(T+Q,L,V)
    tot['DPUEX'+str(variante)] += 1


def esfuerzo():
    # Cada fila puede probarse como partición, aunque la sucesión completa
    # no proceda de una geometría. Las ventanas deben valer igualmente.
    for n in (24,40,60,80):
        T = [10]*(n//2)+[11]*(n-n//2)
        r = n+30
        Q = [250]*(r//2)+[251]*(r-r//2)
        F = []
        for m in range(r):
            k = min(m,n)
            F.append(dict(zip(range(m-k,m),range(k))))
        certificado(T,Q,F,2,10,1,1,False)
        tot['listas auxiliares'] += 1


if __name__ == '__main__':
    for n in range(2,14):
        for variante in (1,2):
            for modo in range(3):
                ejemplo(n,2*n+9,variante,modo)
                ejemplo(n,R.randint(1,n+4),variante,modo)
    for n in (14,15,16,17,18,21,22,25,26,32):
        ejemplo(n,n+10,2,0)
        ejemplo(n,n-13,2,1)
    ejemplo(24,30,2,1,True)
    reales = tot['ventanas']
    dobles = tot['bloques con dos adicionales']
    colas = tot['colas no vacías']
    esfuerzo()
    print('ventanas en geometrías',reales)
    print('dobles en geometrías',dobles)
    print('colas no vacías en geometrías',colas)
    for k in sorted(tot):
        print(k,tot[k])
