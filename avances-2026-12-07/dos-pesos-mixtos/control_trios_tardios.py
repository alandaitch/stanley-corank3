"""Control aritmético y de perfiles numéricos de Tríos tardíos. Python 3."""
from collections import Counter
from math import comb
from random import Random


def presupuestos():
    # En el rango de posible fallo E<=2k, M>=6.
    casos, cercanos = 0, []
    for k in range(1, 27):
        for K in range(6, 12):
            for M in range(6, K + 1):
                for E in range(max(k+K-1, (K-1)*(M-1)+1), 2*k+1):
                    if 12*E < k*(k-3)+M+3:
                        continue
                    casos += 1
                    tau = (M-4)*k//(M-1)
                    O = max(tau, 2+(k+K-5)//3, M-1+(k+K-5)//M)
                    if E <= k+O:
                        cercanos.append((K, M, k, E))
                        assert K == M == 6 and k in (18, 19)
                        assert 12*E < k*(k-1)+9
    print("Presupuestos", casos, "requieren cuenta final", cercanos)


def altos(grupos, umbral):
    return sorted([i for g in grupos for i in range(umbral, g)], reverse=True)


def probar(K, k, P, S, Y, opuesto):
    n = K+k
    q = altos(S, 4)
    tau = len(q)
    v = q + altos(Y, 4)
    assert len(v) < k
    v += [3]*(k-len(v))
    u = altos(P, 2)
    if u:
        u.append(1)
    assert len(u) <= k
    u += [0]*(k-len(u))
    l = u[:]
    B = [n-s-1-v[s] for s in range(k)]
    salto = tau > 0 and B[tau-1]-B[tau] > 1
    corr = salto and (B[tau]-u[tau-1]) % 3 == 1
    if corr:
        a, b = tau-1, tau
        while a and u[a-1] == u[a]:
            a -= 1
        while b < k and u[b] == u[b-1]-1:
            b += 1
        for s in range(a,b):
            l[s] += 1
    assert all(l[i]-l[i+1] in (0,1) for i in range(k-1))
    assert all(B[i] >= l[i] for i in range(k))
    if salto:
        assert (B[tau]-l[tau-1]) % 3 != 1
    O = sum(l)-sum(u)
    R = [g for g in P+S+Y if g >= 2]
    r = len(altos(S+Y, 3))-k
    par = sum(x>=3 for x in S+Y)
    assert 0 <= r < par
    E = comb(n,2)-comb(K,2)-sum(comb(g,2)-1 for g in R)
    assert E >= k+O+1 and E+2*par >= 2*k+O+1
    # Definimos explícitamente las listas de partes y verificamos las ventanas.
    T = [0]*k
    saldo = r
    for s in range(k-1,-1,-1):
        T[s] = min(saldo, (B[s]-l[s])//3)
        saldo -= T[s]
    assert saldo == 0
    L = [B[s]-l[s]-3*T[s] for s in range(k)]
    pares = [0]*k
    for s in range(1,k):
        for t in range(T[s-1]):
            x = l[s-1]+3*t+1
            if x >= l[s]+3*T[s] and x <= B[s]:
                assert L[s] == 2 and x == B[s]-1
                pares[s] = 1
    forzadas = sum(pares)
    saldo = par-forzadas
    assert saldo >= 0
    for s in (reversed(range(k)) if opuesto else range(k)):
        t = min(saldo, L[s]//2-pares[s])
        saldo -= t
        pares[s] += t
    assert saldo == 0
    hist = Counter()
    previos = set()
    for s in range(k):
        fila = ([u[s]] if u[s] else []) + [1]*(l[s]-u[s]) + [3]*T[s]
        fila += [2]*pares[s] + [1]*(L[s]-2*pares[s]) + [v[s]]
        assert min(fila) > 0 and sum(fila) == n-1-s and len(fila)>=2
        assert fila[0] >= 1 and (u[s] < 2 or fila[0] == u[s])
        assert fila[-1] == v[s]
        hist.update(fila)
        cortes, c = set(), 0
        for w in fila[:-1]:
            c += w
            cortes.add(c)
        assert not s or all(c in previos or c+1 in previos for c in cortes)
        previos = cortes
    assert hist[1] == E
    del hist[1]
    assert hist == Counter(altos(R,2))
    return salto, corr, O, forzadas


def perfiles():
    # K y M son tamaños de rectas de Q. A puede ser menor que K.
    # Se toman d=0 y perfiles que pasan cotas necesarias. No se exige que
    # toda muestra sea realizable por un matroide.
    rnd = Random(3172)
    cuenta, maximos = Counter(), [0,0]
    for _ in range(24000):
        K = rnd.randint(5, 12)
        A = rnd.randint(5,K)
        k = rnd.randint(K-1, 5*K)
        n = K+k
        P, S = [], []
        for lista, masa, extra in [(P,n-A,1),(S,n,0)]:
            while masa > 0 and len(lista) < 5:
                tope = min(A, masa-max(0,K-1-len(lista)-extra))
                if tope <= 1:
                    break
                g = rnd.randint(min(5,tope) if not lista else 2,tope)
                lista.append(g)
                masa -= g
            lista.extend([1]*masa)
        Y = [A] if A<K else []
        Y += [rnd.randint(5,K) for _ in range(rnd.randint(1,5))]
        if len(altos(S+Y,4)) >= k:
            continue
        faltan = max(0, k-len(altos(S+Y,3)))
        Y += [4]*(faltan+rnd.randint(0,k//3+1))
        Y += [3]*rnd.randint(0,k//3)
        R = [g for g in P+S+Y if g>=2]
        M = max(R)
        pares = comb(n,2)-comb(K,2)-sum(comb(g,2) for g in R)
        if pares < 0:
            continue
        E = pares+len(R)
        if E < max(n-1,(K-1)*(M-1)+1):
            continue
        if any(len(altos(S+Y,i+1))-k > comb(b,2)-i*b
               for i in range(1,M-1) if (b:=sum(g>i+1 for g in S+Y))):
            continue
        salto, corr, O, pagos = probar(K,k,P,S,Y,rnd.randrange(2))
        cuenta["perfiles"] += 1
        cuenta["A<K"] += A<K
        cuenta["salto"] += salto
        cuenta["corrimiento"] += corr
        cuenta["pareja obligatoria"] += pagos>0
        maximos = [max(maximos[0], O), max(maximos[1], pagos)]
    print("Muestras",dict(cuenta),"máximos de corrimiento y parejas",maximos)


if __name__ == "__main__":
    presupuestos()
    perfiles()
