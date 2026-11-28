"""Contrasta los órdenes producidos con los grupos originales de 3 masas en espacios reales."""
from collections import Counter
from functools import cache
from itertools import accumulate
from random import Random
from ciclo_guardas import arc_seed, witness


def compressed(cycles,w):
    todo=list(cycles);out=[]
    while todo:
        c=todo.pop()
        pair=next(((i,j) for i in range(len(c)) for j in range(i+2,len(c),2) if w[c[i]]==w[c[j]]),None)
        if pair is None:
            out.append(c);continue
        i,j=pair
        pieces=(c[i:j],c[j:]+c[:i])
        for seg in pieces:todo.append(seg[1:]+seg[:1] if i%2 else seg)
    return out


def ordinary(c,w,start,protected=False):
    # Prefijo común par: menor primero. Frontera entre dos guardas: mayor primero.
    z=c.index(start);n=len(c);out=[start]
    for j in range(1,n//2):
        out+=sorted((c[(z-j)%n],c[(z+j)%n]),key=w.__getitem__,reverse=protected)
    return out+[c[(z+n//2)%n]]


def avoiding(c,w,guard,start,direction):
    i=c.index(guard);path=c[i+1:]+c[:i]
    if direction=='centro':
        mid=len(path)//2;out=[path[mid]]
        for j in range(1,mid+1):out+=sorted((path[mid-j],path[mid+j]),key=w.__getitem__,reverse=True)
        return out
    out=[start]
    for s in arc_seed(path,start):
        if len(s)==len(path):break
        l,r=path.index(s[0]),path.index(s[-1])
        if l==0:out.extend(path[r+1:r+3])
        elif r==len(path)-1:out.extend([path[l-1],path[l-2]])
        else:out+=sorted([path[l-1],path[r+1]],key=w.__getitem__)
    return out


def pair_order(gr,tau,cap):
    # Puede haber coincidencias numéricas sin que coincidan las identidades.
    types=list(Counter(gr));initial=tuple(gr.count(v) for v in types)
    sums=list(accumulate(tau))
    @cache
    def test(left):
        j=len(gr)-sum(left)
        if j==len(gr)-1:return True
        current=sum((a-b)*v for a,b,v in zip(initial,left,types))
        for i,v in enumerate(types):
            if left[i] and sums[2*j+1]<=current+v<=sums[2*j]+cap:
                nxt=list(left);nxt[i]-=1
                if test(tuple(nxt)):return True
        return False
    return test(initial)


def bounded(ws,gr,M,N,f):
    counts=Counter(ws);counts[M]-=1;counts[N]-=1;counts[f]-=1
    order=[f];n=len(ws)
    def choose():
        if len(order)==n-2:
            return any(pair_order(gr[0],order,g) and pair_order(gr[1],order,h) for g,h in ((M,N),(N,M)))
        for x in sorted(counts,reverse=True):
            if not counts[x] or (len(order)%2 and order[-1]<x):continue
            counts[x]-=1;order.append(x)
            if choose():return True
            order.pop();counts[x]+=1
        return False
    if n==2:return []
    assert choose(),(ws,gr,M,N,f)
    return order


def groups(cycles,w):
    return [[w[c[i]]+w[c[(i+1)%len(c)]] for c in cycles for i in range(col,len(c),2)] for col in range(2)]


def make(w,raw):
    g0=groups(raw,w);allids=list(range(len(w)));desc=sorted(allids,key=w.__getitem__,reverse=True)
    top=w[desc[0]];highs=[i for i in desc if w[i]==top]
    if len(set(w))<=2 or len(highs)>=3:cyc=raw
    else:cyc=compressed(raw,w)
    assert all(Counter(a)==Counter(b) for a,b in zip(g0,groups(cyc,w)))
    locate={v:j for j,c in enumerate(cyc) for v in c};every=set(range(len(cyc)))
    if len(highs)>=3:
        by=Counter(locate[v] for v in highs)
        if len(by)==1:
            c=cyc[locate[highs[0]]]
            m,n=next((u,v) for i,u in enumerate(highs) for v in highs[i+1:] if (c.index(u)-c.index(v))%2==0)
            f=next(v for v in highs if v not in (m,n))
        else:
            m,n,f=next((u,v,t) for u in highs for v in highs for t in highs
                       if len({u,v,t})==3 and locate[u]!=locate[v] and locate[t]!=locate[u])
    else:
        m,n,f=desc[:3]
        if len(highs)==1:
            second=[v for v in desc[1:] if w[v]==w[n]]
            if len(second)>=4:n,f=[x for x in second if locate[x]!=locate[m]][:2]
        elif locate[m]!=locate[n] and locate[m]==locate[f]:m,n=n,m
        elif locate[m]==locate[n]:
            f=next((v for v in desc[2:] if w[v]==w[f] and locate[v]!=locate[m]),f)
    maxv,secondv,fv=w[m],w[n],w[f]
    free=every-{locate[m],locate[n]}
    prefix=[];extra=[]
    for j in sorted(free,key=lambda j:j!=locate[f]):
        c=cyc[j];z=f if f in c else c[0]
        if locate[f] in free:prefix+=ordinary(c,w,z)
        else:extra+=ordinary(c,w,z,True)
    if locate[m]!=locate[n] and locate[f]!=locate[m]:
        a,b=cyc[locate[n]],cyc[locate[m]]
        beg=f if f in a else next(v for v in a if v!=n)
        sequence=prefix+avoiding(a,w,n,beg,'abrir')+extra+avoiding(b,w,m,None,'centro')
        tau=[w[x] for x in sequence];mode='guardas separadas'
    elif locate[m]==locate[n] and abs(cyc[locate[m]].index(m)-cyc[locate[m]].index(n))%2==0:
        c=cyc[locate[m]];beg=f if f in c else next(v for v in c if v not in (m,n))
        a,b,x=map(c.index,(m,n,beg));seq,_,_=witness([w[v] for v in c],a,b,x)
        steps=(b-a)%len(c)-1 if 0<(x-a)%len(c)<(b-a)%len(c) else (a-b)%len(c)-1
        tau=[w[v] for v in prefix+[c[j] for j in seq[:steps]]+extra+[c[j] for j in seq[steps:]]]
        mode='guardas pares'
    elif locate[m]==locate[n] and locate[f] in free and len(cyc[locate[m]])<=12:
        c=cyc[locate[m]];sub=sorted((w[v] for v in c),reverse=True)
        tau=[w[v] for v in prefix]+([] if len(c)==2 else bounded(sub,groups([c],w),*sub[:3]))
        mode='núcleo acotado'
    else:
        ws=list(w);b=min(x for x in w if x)
        gr=[part.copy() for part in g0];removed=0
        while len(ws)>12:
            assert 2*b in gr[0] and 2*b in gr[1] and ws.count(b)>=2
            ws.remove(b);ws.remove(b);gr[0].remove(2*b);gr[1].remove(2*b);removed+=1
        tau=bounded(ws,gr,maxv,secondv,fv)
        if removed:
            at=next(i+2 for i in range(0,len(tau),2) if min(tau[i:i+2])>=b)
            tau[at:at]=[b,b]*removed
        mode='núcleo reducido'
    assert len(tau)==len(w)-2 and tau[0]==fv and sorted(tau+[maxv,secondv])==sorted(w)
    assert any(pair_order(g0[0],tau,a) and pair_order(g0[1],tau,b) for a,b in ((maxv,secondv),(secondv,maxv)))
    return mode


def example(rng,n,i):
    vals=sorted(rng.sample(range(1,20),3));h,k,l=(rng.choice((1,1,2,2,3,4)),rng.randint(1,7),0)
    if h+k>=n:h=k=1
    w=[vals[2]]*h+[vals[1]]*k+[vals[0]]*(n-h-k)
    if i%4==0:w[-1]=0
    rng.shuffle(w);cols=[];seen=set()
    for col in range(3):
        while True:
            seq=list(range(n));rng.shuffle(seq);es={tuple(sorted(seq[j:j+2])) for j in range(0,n,2)}
            if not es&seen:break
        seen|=es;cols.append({x:y for a,b in es for x,y in ((a,b),(b,a))})
    # Los 3 emparejamientos disjuntos son las rectas verdaderas de un espacio lineal.
    # Elegimos una horizontal que separe los mayores; sólo B,C se usan luego.
    desc=sorted(range(n),key=w.__getitem__,reverse=True);m,z=desc[:2]
    A=next(col for col in range(3) if cols[col][m]!=z)
    bc=[col for j,col in enumerate(cols) if j!=A];cycles=[];unused=set(range(n))
    while unused:
        p=min(unused);c=[]
        while p in unused:
            unused.remove(p);c.append(p);p=bc[(len(c)-1)%2][p]
        cycles.append(c)
    return make(w,cycles)

if __name__=='__main__':
    rng=Random(18011);counts=Counter()
    for n in range(6,32,2):
        for i in range(20):counts[example(rng,n,i)]+=1
    print(dict(counts))
