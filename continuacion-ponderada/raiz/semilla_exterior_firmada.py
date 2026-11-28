"""Contrasta el tablero firmado y el crecimiento exacto al prolongar una recta."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from una_clase_doble import finish

def boards(lines,A,centers,weights):
    points=set(weights);others=points-set(A);k=sum(weights[p] for p in others)
    weight=lambda L:sum(weights[p] for p in L)
    degrees=Counter(p for L in lines for p in L)
    heights={}
    for p in centers:
        gs=[weight(L)-weights[p] for L in lines if p in L and L!=A]
        holes=[sum(max(0,m-h) for m in gs) for h in range(1,max(gs))]
        heights[p]=[sum(z>=s for z in holes) for s in range(1,k+1)]
    external=[weight(L) for L in lines if not L&centers]
    needs=[sum(max(0,w-i-1) for w in external)
           -sum((degrees[q]-1)*max(0,weights[q]-i-1) for q in others) for i in range(1,k+1)]
    return k,heights,needs,degrees

def thresholds(raw,slopes,k,c,heights):
    lower=0
    # Suficiencia de positividad y descenso cuando la pendiente es positiva.
    for i,v in enumerate(slopes):
        if v>0:
            lower=max(lower,(1-raw[i]+v-1)//v)
            w=v-(slopes[i+1] if i+1<k else 0)
            if w:
                delta=raw[i]-(raw[i+1] if i+1<k else 0)
                lower=max(lower,(1-delta+w-1)//w)
    units=k-sum(slopes)-slopes[0]
    assert units>0
    levelmax=max((i+1 for i,(a,b) in enumerate(zip(raw,slopes)) if a or b),default=0)
    charge=sum(raw)+raw[0];loss=max(sum(h[s-1] for h in heights.values())-(k-s) for s in range(1,k+1))
    cost=charge+(levelmax+1)*(k-1)+k*(loss-c)
    return max(lower,0,(cost+units-1)//units)

def certify(lines,A,P,w,g,st):
    k,tw,base,deg=boards(lines,A,P,w);out=set(w)-set(A)
    slopes=[sum(w[p]>i for p in out) for i in range(1,k+1)]
    c=len(A)-len(P)
    assert {w[q] for q in out}==set(range(1,max(w[q] for q in out)+1))
    G=thresholds(base,slopes,k,c,tw);n0=max(w)+1;G+=g
    new=range(n0,n0+G)
    allw=dict(w);allw.update((q,1) for q in new)
    A2=A|set(new);L=[A2]+[l for l in lines if l!=A]+[frozenset((h,q)) for h in new for q in out]
    kk,HT,needs,degrees=boards(L,A2,P,allw)
    assert kk==k and HT==tw and needs==[a+G*b for a,b in zip(base,slopes)]
    while needs and not needs[-1]:needs.pop()
    assert all(a>b for a,b in zip(needs,needs[1:])) and all(a>0 for a in needs)
    chains=[[min(k,v-q) for v in needs if v>q] for q in range(0,max(needs,default=0),k)]
    scale=3
    weights={p:(w[p] if p in P else a*scale) for p,a in allw.items()}
    n=sum(weights.values());tot=c+G+k;num=Counter()
    for s in range(1,k+1):
        d=[(sum(x>=s for x in ch)+1) for ch in chains if ch[0]>=s]
        h=[ht[s-1] for ht in HT.values()]
        free=tot-s-sum(h)-sum(d);assert free>=0
        pieces=[weights[p]+scale*HT[p][s-1] for p in P]+[scale*z for z in d]+[scale]*free
        N=n-s*scale;assert sum(pieces)==N and len(pieces)>=2
        plane=Counter({0:1,N:len(pieces)-1})
        for v in pieces:plane[N-v]-=1
        for t,z in plane.items():num[(s-1)*scale+t]+=z;num[s*scale+t]-=z
    geometric=Counter({0:1})
    for line in L:geometric[n-sum(weights[q] for q in line)]-=1
    for p,v in weights.items():geometric[n-v]+=degrees[p]-1
    geometric[n]-=sum(geometric.values())
    assert +num==+geometric and -num==-geometric
    st['sistemas']+=1;st['pisos']+=k;st['maximo_de_puntos_agregados']=max(G,st['maximo_de_puntos_agregados'])
    st['necesidades_negativas_iniciales']+=int(any(v<0 for v in base))
    st['ascenso_inicial']+=int(any(v<z for v,z in zip(base,base[1:])))

def main():
    r=Random(6112873);st=Counter()
    for _ in range(170):
        t=r.randint(2,8);c=r.randrange(4);m=r.randint(3,10);size=r.randint(2,min(m,5))
        A=frozenset(range(t+c));P=set(range(t));outside=list(range(t+c,t+c+m))
        long=[tuple(A)];used=set(combinations(sorted(A),2))
        for q in range(4*m):
            pts=sorted(r.sample(outside,r.randint(2,min(5,m)))+([r.choice(sorted(A))] if r.randrange(3) else []))
            if len(pts)<3:continue
            pairs=set(combinations(pts,2))
            if not used&pairs:long.append(pts);used|=pairs
        vals=list(range(1,size+1))+[r.randint(1,size) for p in range(m-size)]
        r.shuffle(vals);w={q:r.randint(1,70) if q in P else 1 for q in A}
        w.update(zip(outside,vals));certify(finish(t+c+m,long),A,P,w,r.randrange(3),st)
    print(dict(st))

if __name__=='__main__':main()
