"""CATOZ1. Los bloques de AETE2 se releen como control auxiliar."""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement,combinations
from math import gcd
from pathlib import Path

def det(M):
    a=list(map(list,M));f=1;sgn=1
    for i in range(len(a)-1):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return 0
        if i!=k:
            a[i],a[k]=a[k],a[i];sgn*=-1
        for j in range(i+1,len(a)):
            for l in range(i+1,len(a)):
                h=a[j][l]*a[i][i]-a[i][l]*a[j][i]
                assert h%f==0
                a[j][l]=h//f
        f=a[i][i]
    return sgn*a[-1][-1]

def cone(K,L):
    d=len(L[0])
    idx=gcd(*(det(m) for m in combinations(L,d)))
    assert idx>0
    for m in combinations(L,d-1):
        vals=[det(m+(v,)) for v in L]
        assert not any(vals) or min(vals)<0<max(vals)
    print(K,len(L),'vectores',d,'dimensión')
def certificado():
    grupos=defaultdict(list)
    n=0
    for fila in Path('piezas_ampliar_edades_en_tiras.txt').read_text().splitlines():
        if not fila:continue
        c,g,t,v=map(int,fila.split()[:4])
        masks=[int(s,16) for s in fila.split()[4:]]
        H=len(masks)
        if c<6:continue
        assert H%c==0 and c<g<=t and v in (0,t)
        X=g+t
        M={(x,H+c) for x in [g,X]}
        if v:M.update((X+v,y) for y in range(c,H+c+1,c))
        for y,u in enumerate(masks,1):
            assert not u%2**(c-1) and u<2**X
            M.update((x+1,y) for x in range(X) if u>>x&1)
        q=Counter()
        for x in range(1,X+1):
            edge=g if x<=g else X
            near=[(p-x,y) for p,y in M if p>=x]
            for y in range(1,H+1):
                z=min(d+r-y for d,r in near if r>=y)
                ordinary=edge-x+(-y)%c
                assert z<=c+t-2
                if y==1:assert z==ordinary
                q[z]+=1
                q[ordinary]-=1
        assert all(q[j]==(j+1)*q[0] for j in range(c)) and sum(q.values())==0
        grupos[c,g,t,v].append(tuple(q[j] for j in [0,*range(c,c+t-2)]))
        n+=1
    for k,v in grupos.items():cone(k,v)
    print(n,'bandas y',len(grupos),'clases')
    return [(c,(g,t,v) if v else (g,t)) for c,g,t,v in grupos]

def comprobar(L):
    def cabe(c,sub):
        return any(j==c and not(Counter(t)-Counter(sub)) for j,t in L)
    for k in [14,15]:
        libres=set()
        n=0
        for c in range(6,k+2):
            for sub in combinations_with_replacement(range(c+1,k+3-c),3):
                if not cabe(c,sub): libres.add((c,sub[-1]))
                n+=1
        print('k',k,'ternas',n,'pares no cubiertos por la prueba de terna',sorted(libres))
        if k==14:assert not libres
        else:assert libres=={(6,11),(7,10)}

comprobar(certificado())
