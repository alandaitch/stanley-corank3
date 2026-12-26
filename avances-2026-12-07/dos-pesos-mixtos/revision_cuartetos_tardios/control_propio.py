"""Control independiente de desigualdades, composiciones y ventanas. Python 3.10."""
from collections import Counter
from math import comb
from random import Random


def techo(z,d):
    return -(-z//d)


def parametros(M,k,n):
    L = k*(M-5)//(M-1) if M>6 else 0
    O = max([0]+[k*(2*M-6-a)*(a-5)//(2*(a-1)) for a in range(6,M+1)])
    G = min(O,M-1) if n-L-2*(M-1)<=3 else 0
    return L,O,G


def desigualdades():
    dominio = costura = recorte = transiciones = 0
    minimos = [10**9]*3
    for k in range(4,165):
        for K in range(5,2*k+2):
            n = K+k
            for M in range(5,min(k+1,K,33)+1):
                dominio += 1
                T = k*(k+K-M)-(k-1)*(M+4)+k*M
                assert T==k*(k-4+K-M)+M+4
                E = max(n-1,(K-1)*(M-1)+1,techo(T,20))
                beta = techo(k,M-4)
                X = max(E+2*beta,techo(T+7*E,9))
                L,O,G = parametros(M,k,n)
                if (X+3*beta>=3*k+min(3,M-6)*L+1 and
                    X>=2*k+min(2,M-6)*L+n-6 and E>=k+1+L+(n-5)//3):
                    costura += 1
                    continue
                recorte += 1
                acumulado = 0
                dif2 = X+3*beta-3*k-O-1
                assert dif2>=0
                for f in range(k+1,0,-1):
                    transiciones += 1
                    t = int(f<=k)+acumulado
                    U = max(t+1,techo(k+t,M-4))
                    V = max(E,U)
                    Y = max(V+2*U,techo(T+7*V,9))
                    dif3 = Y-2*k-O-(n-f-6 if f<=k else 1)
                    pares = max(0,techo(k-f-2*M+5,2)-O)
                    dif5 = V-k-1-(n-f-3)//3-G+pares
                    assert min(dif3,dif5)>=0,(k,K,M,f,dif3,dif5)
                    minimos = [min(x,y) for x,y in zip(minimos,(dif2,dif3,dif5))]
                    if f<=k:
                        acumulado += max(0,n-f-2*(M-1))//4
    print("dominio",dominio,"costura",costura,"recorte",recorte,
          "elecciones de f",transiciones,"holguras mínimas 2,3,5",*minimos)


def niveles(F,r):
    return sorted([i for l in F for i in range(r,l)],reverse=True)


def verificar(n,K,P,S,Y,modo,R):
    k = n-K
    F = P+S+Y
    M = max(F)
    pedido = Counter()
    for a in F:
        pedido.update(range(1,a))
    otro = Counter()
    for a in S+Y:
        otro.update(range(1,a))
    t,triples,dobles = sum(c for j,c in otro.items() if j>=4)-k,otro[3],otro[2]
    assert 0<=t<triples<=dobles
    U = niveles(P,2)
    if U:
        U.append(1)
    U.extend([0]*(k-len(U)))
    V = niveles(S,5)+niveles(Y,5)
    assert len(V)<k
    V.extend([4]*(k-len(V)))
    B = [n-s-1-v for s,v in enumerate(V)]
    C = [min(b+j for j,b in enumerate(B[s:])) for s in range(k)]
    assert all(u<=c<=b for u,c,b in zip(U,C,B))
    L,O,G = parametros(M,k,n)
    assert sum(b>c for b,c in zip(B,C))<=L
    assert sum(b-c for b,c in zip(B,C))<=O
    if any(b>c for b,c in zip(B,C)):
        R['salto'] += 1
    franjas = [[(U[s],C[s])]+([(C[s],B[s])] if modo==0 else []) for s in range(k)]
    cortes = [set(range(u,b+1))-{0} for u,b in zip(U,B)]
    libres = [set(range(u,b)) for u,b in zip(U,B)]
    cuad = [set() for s in range(k)]

    def quitar(s,x,a):
        for y in range(x,x+a):
            libres[s].remove(y)
            if y>x:
                cortes[s].remove(y)

    def pendientes(s):
        if not s:
            return set()
        return {x for x in cortes[s] if x not in cortes[s-1] and x+1 not in cortes[s-1]}

    def prefijo(s,l,h):
        return next((x for x in range(l,h) if x in libres[s]),h)

    f = k
    for s in reversed(range(k)):
        for l,h in reversed(franjas[s]):
            for x in range(l,h-3,4):
                if t:
                    t -= 1
                    f = s
                    quitar(s,x,4)
                    cuad[s].add(x+4)
    assert not t
    if f==k:
        R['sin_cuartetos'] += 1
    if any(C[s]<B[s] for s in range(f,k)):
        R['salto_activo'] += 1
    faltan = []
    for s in range(f+1,k):
        for l,h in franjas[s]:
            x = prefijo(s,l,h)
            if h-x==3:
                if x>l or pendientes(s).intersection({x+1,x+2}):
                    quitar(s,x,3)
                    triples -= 1
                    R['trio_tardio'] += 1
                else:
                    faltan.append((s,x))
    assert triples>=0
    for s,x in faltan:
        if triples:
            quitar(s,x,3)
            triples -= 1
    for s in reversed(range(f)):
        for l,h in franjas[s]:
            for x in range(l,h-2,3):
                if triples:
                    if s+1==f<k and x+1 in cuad[f]:
                        R['descarte'] += 1
                    else:
                        quitar(s,x,3)
                        triples -= 1
    assert triples==0
    for s in range(k):
        for x in sorted(pendientes(s)):
            quitar(s,x-1,2)
            dobles -= 1
            R['pareja_fija'] += 1
    assert dobles>=0
    for s in range(k):
        for x in range(U[s],B[s]-1):
            if dobles and x in libres[s] and x+1 in libres[s] and (modo or x+1!=C[s]):
                quitar(s,x,2)
                dobles -= 1
    assert dobles==0
    cuenta = Counter()
    for s in range(k):
        assert not pendientes(s) and cortes[s]
        F = [0]+sorted(cortes[s])+[n-1-s]
        cuenta.update(y-x for x,y in zip(F,F[1:]))
    assert cuenta==pedido,(cuenta,pedido,n,K,P,S,Y)


def planos(q):
    P = set(range(q*q+q+1))
    L = [set(range(q*q,q*q+q+1))]
    L += [{q*q+q}|{i*q+j for j in range(q)} for i in range(q)]
    L += [{q*q+s}|{i*q+(s*i+a)%q for i in range(q)} for s in range(q) for a in range(q)]
    return P,L


def datos(Q,L,p,q):
    clases = lambda x:[R for R in L if x in R and R&Q]
    a = clases(p)
    b = clases(q)
    A = max(a,key=lambda l:len(l&Q))
    if max(len(x&Q) for x in b)>len(A&Q):
        return datos(Q,L,q,p)
    l0 = max([A]+L,key=lambda l:len(l&Q))
    K = len(l0&Q)
    P = [len(x&Q) for x in a if x!=A]
    S = [len(x&Q) for x in b if p not in x]
    Y = [len(x&Q) for x in L if x!=l0 and len(x&Q)>=2 and
         (x==A or (p not in x and q not in x))]
    return len(Q),K,P,S,Y


def muestra():
    azar = Random(2951)
    R = [Counter(),Counter()]
    casos = 0

    def probar(n,K,P,S,Y):
        nonlocal casos
        assert sum(comb(j,2) for j in P+S+Y)==comb(n,2)-comb(K,2)
        for modo in range(2):
            verificar(n,K,P,S,Y,modo,R[modo])
        casos += 1

    for q in (5,7,11,13):
        X,L = planos(q)
        cuenta = 0
        for j in range(120):
            p,v,*resto = azar.sample(sorted(X),len(X))
            n = azar.randint(3*q,len(X)-2)
            Q = set(resto[:n])
            n,K,P,S,Y = datos(Q,L,p,v)
            k = n-K
            if sum(max(0,a-5) for a in S+Y)<k<=sum(max(0,a-4) for a in S+Y):
                probar(n,K,P,S,Y)
                cuenta += 1
        print("orden del plano",q,"restricciones",cuenta)
    realizables = casos
    for M in range(5,16):
        for k in range(2*M+4,80,3):
            n = M+k
            P = [M-1]+[1]*(k-M+1)
            S = [min(M,7)]+[1]*(n-min(M,7))
            Y = [M]
            while len(niveles(S+Y,5))+(M-5)<k and M>=6:
                Y.append(M)
            Y += [5]*(k+2)
            Y += [2]*(comb(n,2)-comb(M,2)-sum(comb(j,2) for j in P+S+Y))
            if sum(comb(j,2) for j in P+S+Y)!=comb(n,2)-comb(M,2):
                continue
            probar(n,M,P,S,Y)
    for M in range(7,19):
        for k in range(3*M,9*M,9):
            n = M+k
            P = [1]*k
            S = [M]*(k//(M-1))
            if M+sum(S)>n:
                S.pop()
            S.extend([1]*(n-sum(S)))
            Y = [M]
            saldo = comb(n,2)-comb(M,2)-sum(comb(j,2) for j in P+S+Y)
            if saldo<0 or len(niveles(S+Y,5))>=k:
                continue
            Y.extend([5]*(saldo//10)+[2]*(saldo%10))
            if sum(max(0,j-4) for j in S+Y)<k:
                continue
            probar(n,M,P,S,Y)
    print("geometrías",realizables,"perfiles numéricos",casos-realizables)
    for modo in range(2):
        print(("costura","recorte")[modo],*sorted(R[modo].items()))


if __name__=='__main__':
    assert __debug__
    desigualdades()
    muestra()
