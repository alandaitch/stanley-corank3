"""Control de ciclos de colores libres con pesos y órdenes arbitrarios."""
from itertools import permutations,product,combinations,accumulate
from collections import Counter
from random import Random

def eleccion(V,c,w):
    t=min(V,key=w.__getitem__)
    m=len(V)
    for h in (t,min((V[(V.index(t)-1)%m],V[(V.index(t)+1)%m]),key=w.__getitem__)):
        for d in (1,-1):
            i=V.index(h)
            U=[V[(i+k*d)%m] for k in range(m)]
            C=[c[(i+k*d-(d<0))%m] for k in range(m)]
            if w[U[-2]]<w[h]:continue
            for j in range(1,m-1):
                if w[U[j]]>=w[h] and (C[0]-C[j])*(C[-1]-C[0])>=0:
                    return U,C,j,int(t!=h)
    raise AssertionError()

def cortes(W,w):
    return [0,*accumulate(sum(w[x] for x in g) for g in W)]

def control(S,V,c,aux,w,todo):
    v,C,j,relevo=eleccion(V,c,w)
    h=v[0]
    B=C[-1]
    m=len(v)
    lado=C[0]<B
    rev=not lado
    G=[[u] for u in S]
    if rev:G.reverse()
    lineas=[{a,b,color,*aux[frozenset((a,b))]} for a,b,color in zip(V,V[1:]+V[:1],c)]
    for a,b in combinations(S+V+sum(aux.values(),[]),2):
        if not any(a in F and b in F for F in lineas):lineas.append({a,b})
    presentes=set(S)
    n=sum(w.values())
    real=Counter({0:1})
    T=1-len(w)
    for L in lineas:
        real[n-sum(w[q] for q in L)]-=1
        T+=len(L)-1
    for q in w:
        real[n-w[q]]+=sum(q in L for L in lineas)-1
    real[n]-=T
    pieza=Counter({0:1})
    for a,b in combinations(S,2):pieza[sum(w[q] for q in S if q not in (a,b))]-=1
    for a in S:pieza[sum(w[q] for q in S if q!=a)]+=len(S)-2
    pieza[sum(w[q] for q in S)]-=(len(S)-1)*(len(S)-2)//2
    historial=[(v[0],G)]
    def paso(u,H):
        p,A=historial[-1]
        prev=cortes(A,w)
        curr=cortes(H,w)
        assert curr[-1]==prev[-1]+w[p]
        assert all(any(t<=s<=t+w[p] for s in curr) for t in prev)
        historial.append((u,H))
    for i,p in enumerate(v[:-1]):
        W=[a for block in historial[-1][1] for a in block]
        A=C[i]
        ultima=i==m-2
        if i==j:W.remove(h)
        before=(i>0)
        if i>j and A==B:
            before=(W.index(h)>W.index(B))
        W.insert(W.index(A)+int(not before),p)
        if i==j:
            W.insert(W.index(B)+int(W.index(C[-2])>W.index(B)),h)
        corte={max(W.index(A),W.index(p))}
        assert abs(W.index(A)-W.index(p))==1
        if ultima:
            assert abs(W.index(h)-W.index(B))==1
            corte.add(max(W.index(h),W.index(B)))
        G=[]
        for l,x in enumerate(W):
            if l in corte:G[-1].append(x)
            else:G.append([x])
        usados=aux[frozenset((p,v[i+1]))] if not ultima else []
        for q in usados:
            paso(q,G)
            G=[([q]+block if i==0 else block+[q]) if A in block else block[:] for block in G]
            for block in G:
                if A in block and len(block)>=3 and h in W:
                    # La vecindad requerida de h se conserva hasta el movimiento o cierre.
                    if i>0:
                        block.remove(A)
                        block.insert(len(block) if before else 0,A)
        paso(v[i+1],G)
    for u,mark in [(v[-2],C[-2]),(h,B)]:
        prev=v[-1]
        for q in aux[frozenset((u,v[-1]))]:
            nuevo=[]
            for block in historial[-1][1]:
                if mark in block:nuevo.append(block+[prev])
                else:nuevo.extend([[x] for x in block])
            paso(q,nuevo)
            prev=q
    for q,grupos in historial:
        assert {frozenset(A) for A in grupos}=={frozenset(L&presentes) for L in lineas if q in L and L&presentes}
        assert q not in presentes
        K=cortes(grupos,w)
        total=K[-1]
        cols=Counter({0:1,total:len(grupos)-1})
        for i in range(1,len(K)):
            cols[total+K[i-1]-K[i]]-=1
        nueva=Counter(cols)
        for d,mul in pieza.items():nueva[d+w[q]]+=mul
        for d,mul in cols.items():nueva[d+w[q]]-=mul
        pieza=nueva
        presentes.add(q)
    assert all(pieza[d]==real[d] for d in pieza.keys()|real.keys())
    todo['casos']+=1
    todo['segundo']+=relevo
    todo['antes']+=int(j<m-2)
    todo['privados']+=sum(map(len,aux.values()))
    todo['pasos']+=len(historial)

def ensayar(C,P,H,todo):
    m=len(P)
    S=list(range(max(2,max(C)+1)))
    V=list(range(len(S),len(S)+m))
    w={x:7**(1+x) for x in S}
    w.update(dict(zip(V,P)))
    k=len(w)
    aux={}
    for i,v in enumerate(V):
        aux[frozenset((v,V[(i+1)%m]))]=list(range(k,k+H[i]))
        for a in range(k,k+H[i]):w[a]=1+(19*a)%47
        k+=H[i]
    control(S,V,list(C),aux,w,todo)

def main():
    r=Random(654783)
    for m in range(3,6):
        t=Counter()
        for C in product(range(4),repeat=m):
            if any(C[j]==C[j-1] for j in range(m)):continue
            for P in permutations(range(1,m+1)):
                ensayar(C,P,[0]*m,t)
        print('Órdenes',m,dict(t))
    t=Counter()
    for _ in range(2000):
        m=r.randint(3,16)
        k=r.randint(3,8)
        C=[]
        for j in range(m):
            C.append(r.choice([x for x in range(k) if x not in C[-1:] and (not C or j!=m-1 or x!=C[0])]))
        P=[r.randint(1,15)**3 for _ in range(m)]
        H=[0]*m
        for j in r.sample(range(m),m):
            if not H[j-1] and not H[(j+1)%m]:H[j]=r.randint(1,3)
        ensayar(C,P,H,t)
    print('Con privados',dict(t))

if __name__=='__main__':main()
