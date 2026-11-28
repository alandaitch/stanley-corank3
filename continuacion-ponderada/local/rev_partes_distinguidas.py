"""Reconstitución de pisos y sus escaleras con pesos independientes sobre una recta."""
from collections import Counter
from itertools import accumulate,combinations
from math import comb
from random import Random
from perfil_simple import incidence,numerator


def polygons(targets,ordinary,normal):
    # Celdas (identidad, masa unitaria). Los extras de cada centro se insertan al leer.
    G=targets[0].copy()
    G.extend([None]*ordinary[0])
    if len(normal)==2:
        second=next(i for i,g in enumerate(G) if g and g[0]==-2)
        G.append(G.pop(second))
    yield G
    for target,count in zip(targets[1:],ordinary[1:]):
        new=dict(target);loss=[]
        for i,g in enumerate(G):
            if g is not None and new.get(g[0],1)<g[1]:loss.append(i)
        if loss:
            pivot=loss[len(loss)//2];t=[]
            for i,g in enumerate(G):
                if i in loss and i>pivot:t.append(None)
                if g is None:t.append(None)
                elif g[0] in new:t.append((g[0],new[g[0]]))
                else:t.append(None)
                if i in loss and i<pivot:t.append(None)
        else:
            t=list(G);t.pop(t.index(None))
        G=t
        assert G.count(None)==count and dict(x for x in G if x is not None)==new
        yield G


def verify(weights,long,k,t,c,mode):
    lines=incidence(c+k+t,long)
    centers=list(range(t));xy=set(range(t+c))
    gets=[];e=[]
    for p in centers:
        g=[len(set(L)-xy) for L in lines if p in L and set(L)-xy]
        assert sum(g)==k
        drops=[sum(max(0,j-u) for j in g) for u in range(1,max(g))]
        assert len(set(drops))==len(drops) and 0 not in drops
        gets.append([sum(n>=s for n in drops) for s in range(1,k+1)])
    for L in lines:
        if len(L)>=3 and not(set(L)&set(centers)) and set(L)!=xy:e.append(len(L))
    # Calculamos por separado el conteo de parejas ordinarias fuera de la recta.
    charged=sum(sum(h[0:1]) for h in gets)+sum(l-1 for l in e)
    assert charged<=k*(k-1)
    limits=[c+k-s-sum(g[s-1] for g in gets) for s in range(1,k+1)]
    if t==2:assert min(limits)>=c
    assert min(limits)>=c-comb(t-1,2)
    if mode==0:
        chains=[list(range(l-2,0,-1)) for l in e]
    elif mode==1:
        triples=e.count(3)
        nfull,left=divmod(triples,k)
        chains=[list(range(l-2,0,-1)) for l in e if l>=4]+[[k] for _ in range(nfull)]
        if left:chains.append([left])
    else:
        from math import ceil
        needs=[sum(max(0,l-j-1) for l in e) for j in range(1,max(e,default=2)-1)]
        chains=[]
        for start in range(0,max(needs,default=0),k):
            chains.append([min(x-start,k) for x in needs if x>start])
        assert sum(1+len(row) for row in chains)<=3*k//2-1
    assert all(all(a>b or a==b==k for a,b in zip(ch,ch[1:])) for ch in chains)
    for j in range(1,max(e,default=2)-1):
        assert sum(ch[j-1] for ch in chains if len(ch)>=j)==sum(max(0,l-j-1) for l in e)

    floor=[];fills=[]
    for s,Lcap in enumerate(limits,1):
        blocks=[(-p-1,1+h[s-1]) for p,h in enumerate(gets)] # centre de poids un dans la base
        for j,ch in enumerate(chains):
            alive=sum(m>=s for m in ch)
            if alive:blocks.append((j,1+alive))
        floor.append(blocks);fills.append(c+t+k-s-sum(n for _,n in blocks))
    if min(fills)<0:
        if mode==0:assert c<charged and (t!=2 or c<sum(l-1 for l in e))
        if mode==1:assert c<comb(k-1,2)+1
        if mode==2:assert c<comb(t-1,2)+3*k//2-1
        return None
    simple_boxes=[];scale=weights[-1]
    former=set();cuts_checked=0
    for s,G in enumerate(polygons(floor,fills,centers),1):
        mass=[scale if g is None else scale*g[1]+(weights[-g[0]-1]-scale if g[0]<0 else 0) for g in G]
        tot=sum(mass);assert tot==sum(weights)-s*scale
        cuts=list(accumulate(mass))[:-1]
        # Ninguna permutación de centros entre pisos, por construcción.
        if s>1:assert all(c in former or c+scale in former for c in cuts)
        simple_boxes.extend((c,tot-c,s*scale) for c in cuts);former=set(cuts);cuts_checked+=len(cuts)
        if t==2:
            assert G[0][0]==-1 and G[-1][0]==-2
    # Histograma de la unión real de cajas; se mide por intervalos z y columnas x.
    N=sum(weights);D=Counter();last=0
    for top in sorted(set(Z for X,Y,Z in simple_boxes)):
        rectangles=sorted(((X,Y) for X,Y,Z in simple_boxes if Z>=top),reverse=True)
        envelope=[];height=0
        for x,y in rectangles:
            if y>height:
                envelope.append((x,y));height=y
        for i,(x,y) in enumerate(envelope):
            left=envelope[i+1][0] if i+1<len(envelope) else 0
            for h in range(last,top):
                for j in range(left,x):D[h+j]+=1;D[h+j+y]-=1
        last=top
    hist=list(accumulate(D[j] for j in range(N-2)))
    num=numerator(weights,lines,0)
    reference=[num[j] for j in range(N-2)]
    for _ in range(3):reference=list(accumulate(reference))
    assert hist==reference
    return cuts_checked,sum(hist),charged


def random_case(rng,case):
    t=2 if case%3==0 else rng.randrange(3,8);k=rng.randrange(2,14)
    c=(k*(k-1) if case%17==0 else rng.randrange(0,23))
    if case%17==0:k=min(k,8);c=k*(k-1)
    n=t+c+k;A=list(range(t+c));off=list(range(t+c,n))
    seen=set(combinations(A,2));L=[A]
    for _ in range(5*k):
        a=rng.choice(A+[None]);line=sorted(rng.sample(off,rng.randrange(2,min(k,6)+1))+
                                                ([a] if a is not None else []))
        if len(line)<3:continue
        pairs=set(combinations(line,2))
        if pairs&seen:continue
        L.append(line);seen|=pairs
    b=rng.randint(1,4);w=[rng.randrange(1,19) for _ in range(t)]+[b]*(n-t)
    return t,tuple(verify(w,L,k,t,c,mode) for mode in range(3))
def sharp(k):
    # (2^i,4^i) sur la parabole. Une pente par couple, toutes distinctes.
    points=[(2**i,4**i) for i in range(k)]
    slopes={(y1-y0)//(x1-x0) for (x0,y0),(x1,y1) in combinations(points,2)}
    assert len(slopes)==comb(k,2)
    P=comb(k,2);t=P-1
    for c in (P-k+1,P-k+2):
        A=list(range(t+c));off=list(range(t+c,t+c+k))
        lines=[A]+[[i,*pair] for i,pair in enumerate(combinations(off,2))]
        result=verify([3]*(P-1)+[1]*(c+k),lines,k,t,c,1)
        assert (result is not None)==(c==P-k+2)
if __name__=='__main__':
    rng=Random(380124);ct=Counter();mon=win=0;permode=Counter()
    for case in range(230):
        t,answers=random_case(rng,case)
        for mode,res in enumerate(answers):
            if res is None:continue
            a,b,_=res;ct[t]+=1;permode[mode]+=1;mon+=b;win+=a
    print('Casos genuinos',230,'certificados por método',sorted(permode.items()),
          'por cantidad de centros',sorted(ct.items()),'cortes',win,'monomios',mon)
    for k in range(3,11):sharp(k)
    print('Ejemplos racionales agudos en las dos fronteras: k=3,...,10')
