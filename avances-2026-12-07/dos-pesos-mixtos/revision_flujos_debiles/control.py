"""Verifique los flujos débiles en multigrafos pequeños. Python 3.10+ y NetworkX 3.6.1."""
from itertools import combinations_with_replacement as cwr, combinations, product
from functools import cache
from collections import Counter
import networkx as nx

def partes(n,q,t,c):
    if n==0:
        if q==0:
            yield ()
        return
    if not c or n>c*t or q>n*t or q*c<n*n:
        return
    for h in range(min(t,n),0,-1):
        for p in partes(n-h,q-h*h,h,c-1):
            yield (h,)+p

def aristas(M,P,ini=0):
    if not P:
        yield ()
        return
    d = P[0]
    for r,(i,j) in enumerate(cwr(range(len(M)),2)):
        if r>=ini and d<=M[i]:
            for E in aristas(M,P[1:],r if len(P)>=2 and d==P[1] else 0):
                yield ((i,j,d),)+E

@cache
def distribuciones(n,k):
    return [B for B in product(range(n+1),repeat=k) if sum(B)==n]

@cache
def plano(E,soporte):
    G=nx.complete_graph([-1,-2,-3,-4])
    G.add_edges_from(E)
    for c,R in enumerate(soporte):
        for x in R:
            G.add_edge(-1-c,x)
    return nx.check_planarity(G)[0]

def perfil(M,E):
    P=Counter(M)
    P.subtract(d for i,j,d in E)
    return P


def indice(M):
    return range(len(M))


def comprima(M,E,B,f):
    # f da la imagen de cada nodo, o None para las componentes retiradas.
    I=sorted(set(f)-{None})
    grupos=[[i for i in indice(M) if f[i]==a] for a in I]
    A=tuple(max(M[i] for i in S) for S in grupos)
    C=tuple((I.index(f[i]),I.index(f[j]),d) for i,j,d in E if f[i] is not None)
    R=tuple(tuple(sum(b[i] for i in S) for S in grupos) for b in B)
    return A,C,R


@cache
def secuencias(M,E,B):
    # Enumeración de todas las contracciones internas disponibles.
    assert all(i!=j and 0<d<=min(M[i],M[j]) for i,j,d in E)
    igual=[h for h,(i,j,d) in enumerate(E) if d in (M[i],M[j])]
    G=nx.Graph()
    G.add_edges_from((i,j) for i,j,d in E)
    G.add_edges_from((i,-1) for i in indice(M) if any(b[i] for b in B))
    assert nx.is_connected(G)
    for mask in range(1,1<<len(M)):
        U={i for i in indice(M) if mask>>i&1}
        W=sum(M[i] for i in U)-sum(d for i,j,d in E if i in U and j in U)
        assert W>=max(M[i] for i in U)
        assert all(W>=sum(b[i] for i in U) for b in B)
        if not igual:
            # En el dual final no hay puentes ni cortes de dos aristas.
            tam=sum((i in U)!=(j in U) for i,j,d in E)+sum(b[i]>0 for i in U for b in B)
            assert tam>=3
    if not igual:
        assert not list(nx.articulation_points(G))
        return 1
    total=0
    for h in igual:
        i,j,d=E[h]
        f=[i if a==j else a for a in indice(M)]
        A,C,R=comprima(M,E[:h]+E[h+1:],B,f)
        assert perfil(A,C)==perfil(M,E)
        total+=secuencias(A,C,R)
    return total


def verifique(M,E,B):
    vivos={i for i in indice(M) if any(b[i] for b in B)}
    for _ in M:
        for i,j,d in E:
            if i in vivos or j in vivos:
                vivos.update([i,j])
    P=perfil(M,E)
    if len(vivos)!=len(M):
        G=nx.Graph()
        G.add_nodes_from(set(indice(M))-vivos)
        G.add_edges_from((i,j) for i,j,d in E if i not in vivos)
        for Z in nx.connected_components(G):
            assert Counter(M[i] for i in Z)==Counter(d for i,j,d in E if i in Z)
    A,C,R=comprima(M,E,B,[i if i in vivos else None for i in indice(M)])
    assert P==perfil(A,C)
    return len(vivos)<len(M),secuencias(A,C,R)


def recorra(n,k,max_e):
    res=Counter()
    for M in cwr(range(1,n+2),k):
        r=sum(M)-n
        t=sum(h*h for h in M)-n*n
        mascaras = [{i for i in range(k) if mask>>i&1} for mask in range(1,2**k)]
        for P in partes(r,t,max(M),max_e):
            for E in aristas(M,P):
                res['int']+=1
                cortes=[sum(M[i] for i in S)-sum(d for i,j,d in E if i in S and j in S) for S in mascaras]
                if min(cortes)<0:
                    continue
                B=[b for b in distribuciones(n,k) if all(sum(b[i] for i in S)<=W for S,W in zip(mascaras,cortes))]
                ints=tuple(sorted({(i,j) for i,j,d in E if i!=j}))
                for bc in cwr(B,3):
                    resp=tuple(tuple(i for i in range(k) if b[i]) for b in bc)
                    if not plano(ints,resp):
                        res['no plano']+=1
                        continue
                    res['aceptado']+=1
                    otras,total=verifique(M,E,bc)
                    res['otras']+=otras
                    res['secuencias']+=total
                    if any(i==j for i,j,d in E):
                        res['lazo']+=1
                    if any(d==M[i] for i,j,d in E):
                        res['igual']+=1
                    else:
                        res['estricto']+=1
    return res


def fano():
    filas = (("7",),("6","7"),("5","6","7"),("56","47"),("3","57","46"),("23","67","45"))
    padres = ((0,0),(0,1,1),(0,2),(0,0,1),(0,1,2))
    posiciones = []
    for p, grupos in zip(range(6,0,-1),filas):
        clases = {tuple(sorted({h,p^h}&set(range(p+1,8)))) for h in range(p+1,8)}
        assert clases=={tuple(map(int,g)) for g in grupos}
        posiciones.extend((p,g) for g in grupos)
    assert len(posiciones)==14
    planos = 0
    for k in range(1,8):
        def peso(g):
            return sum(int(c)<=k for c in str(g))
        M=tuple(peso(p)+peso(g) for p,g in posiciones)
        E=[]
        B=[[0]*14 for _ in range(3)]
        cur=0
        for j, grupos in enumerate(filas):
            p=6-j
            for r,g in enumerate(grupos):
                if r:
                    E.append((cur+r-1,cur+r,peso(p)))
                if j:
                    t=cur-len(filas[j-1])+padres[j-1][r]
                    E.append((t,cur+r,peso(g)))
                if p==1:
                    B[1][cur+r]=peso(g)+(peso(1) if r==len(grupos)-1 else 0)
            B[0][cur+len(grupos)-1]=B[2][cur]=peso(p)+(peso(7) if not j else 0)
            cur+=len(grupos)
        assert all(sum(b)==k for b in B)
        assert all(0<=d<=min(M[i],M[j]) for i,j,d in E)
        for mask in range(1<<14):
            W=sum(M[i] for i in range(14) if mask>>i&1)
            W-=sum(d for i,j,d in E if mask>>i&mask>>j&1)
            assert W>=max(sum(b[i] for i in range(14) if mask>>i&1) for b in B)
        S=Counter(d for d in M if d)
        S.subtract(d for i,j,d in E if d)
        L={tuple(sorted((i,j,i^j))) for i,j in combinations(range(1,8),2)}
        masas=[sum(i<=k for i in X) for X in L]
        objetivo=Counter(m for m in masas if m)
        objetivo[1]-=2*k
        assert objetivo==S
        assert plano(tuple((i,j) for i,j,d in E),tuple(tuple(i for i in range(14) if b[i]) for b in B))
        planos+=1
    print("Fano, capas", planos, "subconjuntos por capa",1<<14)


if __name__=="__main__":
    print("n   planos   no_planos  otras_componentes  lazos  igualdades  secuencias")
    total=Counter()
    columnas=("aceptado","no plano","otras","lazo","igual","secuencias")
    for n in range(1,6):
        fila=sum((recorra(n,k,4) for k in range(1,4)),Counter())
        print(n,*(fila[c] for c in columnas))
        total.update(fila)
    print("Total",*(total[c] for c in columnas))
    fano()
