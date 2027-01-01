"""Ensayo geométrico con rayos procedentes de planos proyectivos primos."""
from collections import Counter
from itertools import combinations
from random import Random


def geometria(b):
    # p y q serán puntos al infinito de las familias vertical y horizontal.
    inf = {(-1,l) for l in range(-1,b)}
    total = inf | {(x,y) for x in range(b) for y in range(b)}
    lineas = [inf] + [{(-1,-1)} | {(a,y) for y in range(b)} for a in range(b)]
    for l in range(b):
        for a in range(b):
            lineas.append({(-1,l)} | {(x,(l*x+a)%b) for x in range(b)})
    return sorted(total-{(-1,-1),(-1,0)}),lineas


def datos(Q,lineas):
    n = len(Q)
    P,S,B = [], [], []
    for i,L in enumerate(lineas):
        h = len(Q & L)
        if i == 0:
            d = h
        if h >= 2:
            B.append(h)
        if not i or not h:
            continue
        if (-1,-1) in L:
            P.append(h)
        if (-1,0) in L:
            S.append(h)
    P,S = sorted(P,reverse=True), sorted(S,reverse=True)
    if not P or not S or (B and max(B)==n):
        return None
    if S[0]>P[0]:
        P,S = S,P
    P = sorted(P+([d] if d else []),reverse=True)
    A,*P = P
    B.sort(reverse=True)
    K = B.pop(0)
    assert K < n and sum(P)+A == sum(S)+d == n
    assert sum(x*(x-1) for x in B) == (n-K)*(n+K-1)
    return n,K,B,A,d,P,S


def pared(W,k,grupos):
    arr = [h for a in grupos for h in range(a-1,-1,-1)]
    return [W-i-1-j for i,j in enumerate(arr) if i<k]


def prueba_pilas(n,k,etiquetas,P,S):
    # Primera cadena a la derecha y segunda a la izquierda.
    def partes(j):
        return [sum(t>=j for t in u)+1 for u in etiquetas]
    b = partes(1)
    fila = b[:1]+[1]*(n-1-sum(b))+b[2:]+b[1:2]
    assert len(fila)>=2 and all(fila)
    previo = set()
    muros = [pared(n,k,T) for T in (S,P)]
    perfil = Counter()
    for j in range(1,k+1):
        if j>1:
            viejos = partes(j-1)
            actuales = partes(j)
            baja = [i for i,(x,y) in enumerate(zip(viejos,actuales)) if x>y]
            if not baja:
                i = indices.index(None)
                del indices[i]
            else:
                for pos in sorted((indices.index(i) for i in baja),reverse=True)[1:]:
                    indices.insert(pos+1,None)
            indices = [t if t is None or actuales[t]>1 else None for t in indices]
            fila = [1 if i is None else actuales[i] for i in indices]
        else:
            indices = [0]+[None]*(n-1-sum(b))+list(range(2,len(b)))+([1] if len(b)>1 else [])
        assert len(fila)>=2 and sum(fila)==n-j
        perfil.update(fila)
        for i,x in enumerate([fila[0],fila[-1]]):
            assert n-j-x <= muros[i][j-1]
        cortes = {sum(fila[:i]) for i in range(1,len(fila))}
        if j>1:
            assert all(x in previo or x+1 in previo for x in cortes)
        previo = cortes
    return perfil


def cadenas(n,K,R,s):
    k = n-K
    J = len(R)-1
    filas = list(range(1,k))+[k]*K
    restos = R[:]
    r = max(i for i in range(s+1) if i==0 or R[i]>=2*k-i)
    salida = []
    if any(R):
        actual = []
        for j in range(1,J+1):
            p = k if j<=s else min(k,n-j-r-2)
            t = min(p, R[j])
            actual.append(t)
            filas.remove(t)
            restos[j] -= t
        filas.remove(min(x for x in filas if x>=actual[0]))
        salida.append(actual)
    while any(restos):
        p = max(i for i,v in enumerate(restos) if v)
        assert all(restos[i-1]>restos[i] for i in range(2,p+1))
        assert len(filas)>=p+1
        f = filas[::-1][:p+1]
        ronda2 = len(salida)==1
        if ronda2:
            assert all(f[i]>=min(k,n-s-i-2) for i in range(r+1))
            assert all(f[i]>=k-i for i in range(p+1))
            if r:
                assert f[0]-f[1]<=1
        actual = []
        regular = True
        for j in range(1,p+1):
            forzado = ronda2 and j<=r
            oferta = f[j] if forzado else min(k,f[p]+p-j)
            t = min(restos[j],oferta)
            if t<oferta:
                regular = False
            if regular or forzado:
                filas.remove(f[j])
                if j==1:
                    filas.remove(f[0])
            else:
                assert t<oferta
                for _ in range(2 if j==1 else 1):
                    filas.remove(min(v for v in filas if v>=t))
            actual.append(t)
            restos[j]-=t
        salida.append(actual)
    for u in salida:
        assert all(a>b or a==b==k for a,b in zip(u,u[1:]))
    for i in range(1,s+1):
        u = salida[0][i-1]
        v = salida[1][i-1] if len(salida)>1 and i<=len(salida[1]) else 0
        assert u==min(k,R[i])
        assert v>=min(k,n-s-i-2,max(0,R[i]-k))
    return r,salida


def comprobar(ej,cuenta):
    if not ej:
        return
    n,K,B,A,d,P,S = ej
    k,J = n-K,B[0]-2
    R = [0]+[sum(max(0,h-1-i) for h in B) for i in range(1,J+1)]
    if J==0:
        return
    s0 = max(0,max(P+S)-2)
    for s in sorted({1,J,s0,(J+1)//2}-{0}):
        r,sol = cadenas(n,K,R,s)
        cuenta['prefijos']+=1
        if r==0: cuenta['r=0']+=1
        if r==s: cuenta['r=s']+=1
        if R[s]<k: cuenta['lambda_s<k']+=1
        if r and len(sol[1])>=r and sol[1][r-1]<min(k,n-s-r-2):
            cuenta['mu_r recortada']+=1
        if s!=s0:
            continue
        def ultimo(T,i):
            H = [x for h in T for x in range(h-1,-1,-1)]
            return min(k,max([0]+[j+1 for j,x in enumerate(H) if x>i]))
        if any(R[i]<ultimo(S,i) or
               (ultimo(P,i) and R[i]<k+ultimo(P,i)) for i in range(1,s+1)):
            continue
        ans=prueba_pilas(n,k,sol,P,S)
        assert ans==Counter(j for h in B for j in range(1,h))
        cuenta['pilas']+=1
        if s>=3: cuenta['pilas s>=3']+=1
        if r<s: cuenta['pilas r<s']+=1


def main():
    rnd=Random(4621)
    for b,N in [(3,600),(5,1500),(7,900),(11,250)]:
        U,L = geometria(b)
        cuenta=Counter()
        for _ in range(N):
            size=rnd.randint(5,len(U))
            Q=set(rnd.sample(U,size))
            comprobar(datos(Q,L),cuenta)
        print(b,N,dict(sorted(cuenta.items())))


if __name__=='__main__':
    assert __debug__
    main()
