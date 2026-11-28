"""Arma certificados completos sobre espacios genuinos de varios bloques."""
from itertools import accumulate,combinations,permutations,product
from collections import Counter
from random import Random
from seis_dos_ordenes import admissible
from verifica_dos_ordenes import verify
AD=admissible()
def solve(block,weights,mode,R,assignment):
    points,G=block
    G1=[G[c] for c in assignment]
    orders=[[(o,list(accumulate(sum(weights[i] for i in p) for p in o))[:-1])
             for o in permutations(g)] for g in G1]
    M=max(weights[i] for i in points)
    cutoff=sorted(weights[i] for i in points)[-2]
    for s in permutations(points):
        N=weights[s[0]]
        if mode in ('sale','fijo') and N!=M:continue
        if mode=='nido' and N<cutoff:continue
        if mode=='sale' and weights[s[-1]]>R:continue
        P=list(accumulate((weights[i] for i in s),initial=0))
        for v in AD:
            t=tuple(s[i] for i in v);T=list(accumulate((weights[i] for i in t),initial=0))
            tail=weights[t[-1]]
            if mode=='final' and tail!=M:continue
            if mode=='nido' and sorted([N,tail])!=[cutoff,M]:continue
            d=R if mode=='sale' else tail
            mask=[]
            for color,g in enumerate(orders):
                if color==0:cond=[(P[i],T[i]) for i in (2,4)]
                elif color==1:cond=[(P[i],P[i-1]+d) for i in (2,4)]
                else:cond=[(T[i+1]-N,T[i]) for i in (2,4)]
                allowed=[(o,cs) for o,cs in g if all(x<=c<=y for c,(x,y) in zip(cs,cond))]
                if not allowed:break
                mask.append(allowed)
            else:
                for x,y,z in product(*mask):
                    records=[r[0] for r in (x,y,z)]
                    if mode!='nido':return [list(s),list(t),*[list(o) for o in records]],None
                    for j,k in enumerate((2,4)):
                        if set(s[:k])==set(t[:k]) and y[1][j]-P[k]<=d-R and T[k]-z[1][j]<=N-R:
                            return [list(s),list(t),*[list(o) for o in records]],j+1

def sample(n,rng,st):
    w=[rng.randint(1,7) for _ in range(6*n)]
    # Frecuentemente mantengamos los dos mayores pesos en el mismo bloque.
    if rng.randrange(2):w[0],w[1]=rng.randint(11,19),rng.randint(9,10)
    blocks=[]
    for k in range(n):
        V=list(range(6*k,6*k+6));used=set();G=[]
        for j in range(3):
            while True:
                rng.shuffle(V);E=[tuple(sorted((a,b))) for a,b in zip(V[::2],V[1::2])]
                if not used.intersection(E):break
            G.append(E);used.update(E)
        blocks.append((tuple(V),G))
    blocks.sort(key=lambda b:-max(w[i] for i in b[0]));main,tail=blocks[0],blocks[1:];R=max(w[i] for i in tail[0][0])
    for assignment in permutations(range(3)):
        chosen=solve(main,w,'sale',R,assignment) or solve(main,w,'nido',R,assignment)
        if chosen is None:continue
        top,cut=chosen
        middle=[[] for _ in range(5)]
        for k,block in enumerate(tail[::-1]):
            note=solve(block,w,'final' if cut is None and k==len(tail)-1 else 'fijo',R,assignment)
            assert note is not None
            for z,piece in zip(middle,note[0]):z+=piece
        if cut is None:full=[a+b for a,b in zip(top,middle)];st['salidas']+=1
        else:
            full=[a[:2*cut]+b+a[2*cut:] if j<2 else a[:cut]+b+a[cut:] for j,(a,b) in enumerate(zip(top,middle))]
            st['inserciones']+=1
        break
    else:raise AssertionError('certificado faltante')
    pi,tau,ag,bg,cg=full;s,t=[list(accumulate(w[i] for i in word)) for word in (pi,tau)];W=sum(w)
    a,b,c=[list(accumulate(sum(w[i] for i in e) for e in gs))[:-1] for gs in (ag,bg,cg)]
    loc={u:j for j,u in enumerate(tau)}
    assert all(sum(loc[x]<loc[u] for x in pi[i+1:])<=1 for i,u in enumerate(pi))
    for i,j in combinations(range(len(w)-1),2):
        X=s[i];Y=t[j]-X;Z=W-t[j]
        assert any(X<=v<=W-Z for v in a)
        assert any(X<=v<=W-Y for v in b)
        assert any(Y<=v<=W-Z for v in c)
    verify(pi,tau,w,st)
if __name__=='__main__':
 rng=Random(29741);stats=Counter()
 for j in range(65):sample(rng.randint(2,5),rng,stats)
 print(dict(stats))
