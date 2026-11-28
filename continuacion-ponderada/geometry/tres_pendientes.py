"""Pruebas exactas sobre la derivada de plantillas, incluidas pendientes fraccionarias."""
from itertools import combinations,product,accumulate,permutations
from collections import Counter
from random import Random


def sparse(dic):
    return {i:c for i,c in dic.items() if c}


def numer_tangente(cajas):
    """Primer coeficiente de V alrededor de uno por inclusión-exclusión exacta."""
    der=Counter()
    for m in range(1,len(cajas)+1):
        for sub in combinations(cajas,m):
            top=[min(v[j] for v in sub) for j in range(3)]
            for mask in product(range(2),repeat=3):
                u=sum(x for bit,(x,h) in zip(mask,top) if bit)
                h=sum(h for bit,(x,h) in zip(mask,top) if bit)
                der[u]+=(-1)**(m+1+sum(mask))*h
    return sparse(der)


def numer_plano(cajas):
    """Fórmula escalerada sin inclusión-exclusión."""
    P=sorted(set(cajas));esq=[]
    for v in P:
        if min(v)>0 and not any(v!=z and v[0]<=z[0] and v[1]<=z[1] for z in P):
            esq.append(v)
    if not esq:return {}
    N=Counter({0:1})
    N[esq[-1][0]]-=1;N[esq[0][1]]-=1
    for (x,y),(xx,yy) in zip(esq,esq[1:]):N[x+yy]-=1
    for z in esq:N[sum(z)]+=1
    return sparse(N)


def derivada_caras(cajas):
    centrales=[Z for Z in cajas if all(q>0 for q,h in Z)]
    A=tuple(q for q,h in centrales[0])
    D=Counter(numer_tangente(centrales))
    for eje in range(3):
        R=tuple(q for j,q in enumerate(A) if j!=eje)
        deg=[Z for Z in cajas if Z[eje][0]==0 and sum(q>0 for q,h in Z)==2]
        for h in range(1,1+max((Z[eje][1] for Z in deg),default=0)):
            P=[tuple(q for j,(q,hj) in enumerate(Z) if j!=eje) for Z in deg if Z[eje][1]>=h]
            D.subtract(numer_plano(P+[R]));D.update(numer_plano([R]))
    return sparse(D)


def modelos(rng):
    cnt=Counter()
    for _ in range(120):
        d=rng.choice((2,3,5))
        A=[d*rng.randint(1,7) for _ in range(3)]
        W=sum(A);fijos=rng.randint(4,9);cajas=[]
        for j in range(rng.randint(2,7)):
            if j==0 or rng.random()<.21:q=A
            elif rng.random()<.8:
                q=[0]*3;i=rng.randrange(3);q[i]=rng.randrange(1,W);q[(i+1)%3]=W-q[i]
            else:q=[0,W,0];rng.shuffle(q)
            c1,c2=sorted(rng.sample(range(1,fijos),2));r=(c1,c2-c1,fijos-c2)
            cajas.append(tuple(zip(q,r)))
        D=numer_tangente(cajas)
        assert D==derivada_caras(cajas)
        soporte={sum(A[j] for j in range(3) if idx>>j&1) for idx in range(8)}
        if any(q%d for Z in cajas for q,h in Z):
            assert any(z not in soporte for z in D)
            assert all(c>0 for z,c in D.items() if z not in soporte)
            cnt['semienteras_o_peores_detectadas']+=1
        cnt['pruebas']+=1
    return cnt


def uniforme(rng):
    cnt=Counter()
    # Para U_3,5 usamos cortes consecutivos; son seis cajas en cada plantilla.
    for R in permutations([(1,0),(5,0),(25,0),(0,2),(0,3)]):
        cuts=[(0,0)]
        for q,h in R:cuts.append((cuts[-1][0]+q,cuts[-1][1]+h))
        boxes=[]
        for i,j in combinations(range(1,5),2):
            ind=(0,i,j,5)
            boxes.append(tuple(tuple(cuts[v][c]-cuts[u][c] for c in range(2)) for u,v in zip(ind,ind[1:])))
        D=derivada_caras(boxes)
        Y=Counter();totq,toth=cuts[-1]
        for u,v in combinations(R,2):
            Y[totq-u[0]-v[0]]-=toth-u[1]-v[1]
        for q,h in R:Y[totq-q]+=3*(toth-h)
        Y[totq]-=6*toth
        assert D==sparse(Y)
        cnt['uniformes']+=1
    return cnt
if __name__=='__main__':
    r=Random(198348)
    print(dict(modelos(r)),dict(uniforme(r)))
