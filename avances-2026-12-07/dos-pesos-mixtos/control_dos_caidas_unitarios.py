"""Control local de DOS_CAIDAS_UNITARIOS.md. Python 3.10+, sin dependencias."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
import platform

RNG = Random(29122026)
cuentas = Counter()

def completar(pesos, largas):
    pares = set(combinations(sorted(pesos), 2))
    lineas = []
    for L in largas:
        L = tuple(sorted(L))
        P = set(combinations(L, 2))
        assert len(L) >= 3 and P <= pares
        pares -= P
        lineas.append(L)
    return lineas + sorted(pares)

def perfil(pesos, lineas):
    """Cuenta subconjuntos generadores por cardinalidad y transforma la serie."""
    n = sum(pesos.values())
    masas = Counter(sum(pesos[p] for p in L) for L in lineas)
    incidencias = Counter(p for L in lineas for p in L)
    puntos = Counter()
    for p in pesos:
        puntos[pesos[p]] += incidencias[p]-1
    h = [0]*(n-2)
    for j in range(3, n+1):
        m = comb(n, j) - sum(c*comb(w,j) for w,c in masas.items())
        m += sum(f*comb(a,j) for a,f in puntos.items())
        assert m >= 0
        for t in range(j-2):
            h[n-j+t] += m * (-1)**t * comb(j-3,t)
    return h

def sombra(S):
    return S | {(x-1,y) for x,y in S if x} | {(x,y-1) for x,y in S if y}

def construir(pesos, largas, A=None):
    lineas = completar(pesos, largas)
    n = sum(pesos.values())
    W = n-4
    u = sum(a == 1 for a in pesos.values())
    if A is None:
        A = max(lineas,key=lambda L:sum(pesos[p]==1 for p in L))
    a = sum(pesos[p]==1 for p in A)
    b = len(A)-a
    v = u-a
    s = len(pesos)-len(A)
    k = n-a-2*b
    M = {L:sum(pesos[p] for p in L) for L in lineas}
    F = sum(sum(pesos[p]==1 for p in L) for L in lineas)-u
    D = sum(max(0,w-3) for w in M.values())-n+3
    g = W-sum(max(0,w-4) for w in M.values())+sum(w==3 for w in M.values())
    assert A in M and a == max(sum(pesos[p]==1 for p in L) for L in lineas)
    assert u>=40 and min(len(pesos)-len(L) for L in lineas)>=4
    assert W >= sum(max(0,w-4) for w in M.values()) and D>=0
    assert g>=0
    if F>=2*(W+min(k,W)):
        cuentas["caso directo"]+=1
        X = [w-4 for L,w in M.items() if L!=A and w>4]
        X.extend([0]*(W-sum(X)-max(M[A]-4,0)))
        RNG.shuffle(X)
        if M[A]>4:
            X.append(M[A]-4)
        alturas=[]
        for c in X:
            if c==0:
                alturas.append(W-len(alturas))
            else:
                alturas.extend([W-len(alturas)-c]*c)
        assert len(alturas)==W
        B={(i,j) for i,z in enumerate(alturas) for j in range(z)}
        Q=sorted(((x,y) for x,y in B if x%2 and y%2),key=lambda p:(sum(p),p))
        assert 4*len(Q)>=len(B)-W-min(k,W)
        assert len(B)-4*D==(F+3*g)//2
        assert len(Q)>=D
        S=set(Q[:D])
        C=B-{(x-i,y-j) for x,y in S for i in range(2) for j in range(2)}
        opciones=[]
        for color in range(3):
            P={(x,y) for x,y in C if (x+2*y)%3==color}
            opciones.append(P | (C-sombra(P)))
        P=min(opciones,key=len)
        pedido=(len(C)+F)//3
        assert len(P)<=pedido<=len(C)
        S |= P | set(sorted(C-P)[:pedido-len(P)])
        profundidad=0
    else:
        cuentas["retirada"]+=1
        assert a>=34 and v<=6 and b>k+max(1,comb(v,2))
        prohibidos={p for L in largas if tuple(sorted(L))!=A for p in L}
        q=next(p for p in A if pesos[p]==2 and p not in prohibidos)
        pp={p:z for p,z in pesos.items() if p!=q}
        ll=[tuple(p for p in L if p!=q) for L in largas]
        C,P,profundidad=construir(pp,ll,tuple(p for p in A if p!=q))
        profundidad+=1
        B={(x,y+2) for x,y in C}|{(x,y)for x in range(k) for y in range(2)}
        S={(x,y+2) for x,y in P}
        z=s-v
        S.update((x,1) for x in range(1,2*z,2))
        S.update((x,1) for x in range(2*z,k))
    assert sombra(B)==B and sombra(sombra(S))==B
    assert len(B)-len(sombra(S))==D and len(sombra(S))-len(S)==2*D+g
    assert sum(1 for x,y in S if x>=k or x+y>W-1)==0
    return B,S,profundidad

def caso(pesos, largas, grupo):
    lineas=completar(pesos, largas)
    h=perfil(pesos,lineas)
    assert h[-4]<=h[-3]>=h[-2]
    B,S,d=construir(pesos,largas)
    cuentas["profundidad máxima"]=max(d,cuentas["profundidad máxima"])
    r=len(h)-1
    nivel={(x,y,r-x-y) for x,y in S}
    for i in range(r,-1,-1):
        assert len(nivel)==h[i], (i,len(nivel),h[i])
        nivel={(x-1,y,z)for x,y,z in nivel if x}|{(x,y-1,z)for x,y,z in nivel if y}|{(x,y,z-1)for x,y,z in nivel if z}
    assert not nivel
    cuentas[grupo]+=1
    cuentas["coeficientes verificados"]+=len(h)
    cuentas["máximos verificados"]+=len(S)

def libres():
    for t in range(12):
        u=40+t
        b=17+t%5
        pesos={i:1+(i>=u)for i in range(u+b)}
        largas=[]
        # Triángulos retirados disjuntos y otras rectas que comparten puntos.
        for i in range(0,24,6):
            largas.append(tuple(range(i,i+6)))
        largas.append((0,6,12,18,u))
        largas.append((1,7,13,19,u+1))
        largas.append((2,8,14,20,u+2))
        largas.append((3,9,15,21,u+3))
        largas.append(tuple(range(u+4,u+9)))
        largas.append((u+9,u+10,u+11))
        caso(pesos,largas,"sin punto común")
    # Igualdad en el presupuesto W para las líneas de tamaño >4.
    # Matriz parcial de aristas: cada bloque de 5 dobles consume seis unidades.
    u=40; b=45
    pesos={i:1+(i>=u) for i in range(u+b)}
    dobles=list(range(u,u+b))
    largas=[tuple(dobles[5*i:5*i+5]) for i in range(9)]
    largas.extend(tuple(dobles[5*i+j] for i in range(5)) for j in range(5))
    largas.extend(tuple(dobles[5*i+(i+j)%5] for i in range(5))for j in range(5))
    largas.extend(tuple(dobles[5*i+(2*i+j)%5] for i in range(5))for j in range(2))
    assert sum(sum(pesos[p]for p in L)-4 for L in largas)==sum(pesos.values())-4
    caso(pesos,largas,"presupuesto exacto")

def dominantes():
    for a,b,s,v in [(40,24,4,0),(40,32,4,1),(40,36,4,2),(40,26,5,0),(40,34,5,1),(42,39,6,0)]:
        pesos={i:1+(a<=i<a+b or i>=a+b+v) for i in range(a+b+s)}
        t=a+b
        for extra in [[],[(0,t,t+1),(a,t+2,t+3)]]:
            caso(pesos,[tuple(range(t))]+extra,"recta dominante")

if __name__=="__main__":
    assert __debug__
    print("Python",platform.python_version(),flush=True)
    libres()
    dominantes()
    for k,v in sorted(cuentas.items()):
        print(k,v)
