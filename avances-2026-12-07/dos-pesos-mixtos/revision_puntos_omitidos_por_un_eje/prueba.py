"""Control independiente. Puntos omitidos por un eje, Python >= 3.9."""
from itertools import combinations, product, chain
from collections import Counter, defaultdict
from functools import lru_cache
from math import prod

m=4
E=(1<<m)-1
a=tuple(5**4+5**i for i in range(m))
points=tuple(1<<i for i in range(m))
w=[sum(t for p,t in zip(points,a) if p & x) for x in range(E+1)]
assert len(set(w))==len(w)
assert [z for z in product(range(5),repeat=m) if sum(k*t for k,t in zip(z,a))==w[E]]==[(1,)*m]
def volume(top):
    return prod(w[t] for t in top)

@lru_cache(None)
def floor_options(top,coord):
    return [i for i in coord if i!=top and i & ~top==0]

def has_partition(S,V):
    # Orígenes entre alturas existentes, además componentes de la etiqueta superior.
    axes=list(zip(*S))
    def rec(sofar,v):
        if len(sofar)==len(S):
            return v==V
        top=S[len(sofar)]
        for low in product(*(floor_options(t,(0,)+a) for t,a in zip(top,axes))):
            if any(all(w[l]<w[tt] and w[ll]<w[t] for l,t,ll,tt in zip(low,top,lls,tts))
                   for lls,tts in sofar):
                continue
            vv=v+prod(w[t]-w[l] for t,l in zip(top,low))
            assert vv<=V
            if rec(sofar+[(low,top)],vv): return True
        return False
    return rec([],0)

def numerator(S):
    ds=Counter()
    V=0
    for n in range(1,len(S)+1):
        a=(-1)**(n+1)
        for A in combinations(S,n):
            v=tuple(min(c,key=w.__getitem__) for c in zip(*A))
            V+=a*volume(v)
            for x,y,z in product(*((0,w[t]) for t in v)):
                ds[x+y+z]+=a*(-1)**((x!=0)+(y!=0)+(z!=0))
    return tuple(sorted((t,v) for t,v in ds.items() if v)), V

classify=defaultdict(list)
for long in [0,7,11,13,14]:
    L=tuple([p|q for p,q in combinations(points,2) if (p|q)&~long]+([long] if long else []))
    T=1-m+sum(bin(l).count("1")-1 for l in L)
    ds=Counter({0:1,w[E]:-T})
    for p in points: ds[w[E^p]]=sum(bool(l&p) for l in L)-1
    for l in L: ds[w[E^l]]=-1
    key=tuple(sorted((t,v) for t,v in ds.items() if v))
    classify[T,key].append(L)
stats=Counter()
def crossing(S,x,F,p):
    a=[(y,z) for t,y,z in S if w[t]>=w[x]]
    c=sorted(((u,v) for u,v in a if not any(w[y]>w[u] and w[z]>=w[v] or w[y]>=w[u] and w[z]>w[v] for y,z in a)),key=lambda z:w[z[0]])
    cuts={u & F for u,v in c if 0<(u&F)<F}
    assert len(cuts) in (0,bin(F).count("1")-1)
    gaps=list(zip([0]+[u for u,v in c],[v for u,v in c]+[0]))
    assert all(not (u & v) for u,v in gaps)
    mark=[u|v for u,v in gaps if not p&(u|v)]
    assert len(mark)==1
    return marks_special(mark[0],cuts,F,p)
def marks_special(y,cuts,F,p):
    assert (y&F)==(F^p if cuts else 0)
    return y

def inspect(S,L):
    A=[0]+sorted({x for x,y,z in S},key=w.__getitem__)
    F=E
    for x in A: F &=~x
    if not F: return
    stats["con omitidos"]+=1
    if any(x&~y for x,y in zip(A,A[1:])): stats["sin cadena"]+=1
    for p in points:
        if not F&p: continue
        U=E^p
        assert w[U]>w[A[-1]]
        rays=tuple(l^p for l in L if l&p)
        off=[R for R in rays if F&~(R|p)==0] if F!=p else []
        if F!=p: assert len(off)==1
        if F!=p and off[0]==F^p:
            stats["recta completa"]+=1
            assert A[-1]==E^F
            if len(A)-1==m-bin(F).count("1")+1: stats["altura extra"]+=1
        B=A+[U]
        end=[crossing(S,x,F,p) for x in A[1:]]+[0]
        edges=[]
        i=0
        while i<len(end):
            j=i+1
            while j<len(end)-1 and end[j]==end[i]: j+=1
            assert not end[i]&(B[i]|B[j])
            edges.append((end[i]|B[i],end[i]|B[j],i,j))
            i=j
        used={}
        for R in rays:
            y=U^R
            s=0
            while y!=U:
                st=next(k for k,e in enumerate(edges) if e[0]==y and k not in used)
                x,y,i,j=edges[st]
                assert w[x]<w[y]
                used[st]=R
                if off:
                    assert (off[0]==R)==(not end[i]&F)
                s+=w[B[j]]-w[B[i]]
            assert s==w[R]
        assert len(used)==len(edges)
        stats["flechas"]+=len(used)
        stats["caminos"]+=len(rays)
sites=[(x,y,E^x^y) for x in range(1,E) for y in range(1,E) if not x&y and x|y!=E]
assert len(sites)==36
for T in (2,3):
    for S in combinations(sites,T):
        key,V=numerator(S)
        if (T,key) in classify and has_partition(S,V):
            for L in classify[T,key]:
                stats['familias']+=1
                inspect(S,L)
print(sorted(stats.items()))

# Para d=r+1 se agrupan las particiones de capas por las imágenes de sus partes.
def partitions(v):
    if not v: yield ()
    else:
        t=v&-v
        for pu in partitions(v-t):
            yield (t,)+pu
            for i,x in enumerate(pu): yield pu[:i]+(x+t,)+pu[i+1:]

def det(A):
    if not A: return 1
    return sum((-1)**i*t*det([row[:i]+row[i+1:] for row in A[1:]]) for i,t in enumerate(A[0]))

for r in range(2,5):
    E=(1<<r)-1
    stats=Counter()
    pp=list(partitions((1<<(r+1))-1))
    for ordered in combinations(range(1,E),r):
        li=(0,)+ordered+(E,)
        cols=[tuple(int((b>>i)&1)-int((a>>i)&1) for i in range(r)) for a,b in zip(li,li[1:])]
        if not any(det(list(c)) for c in combinations(cols,r)): continue
        stats["columnas"]+=1
        sets=[]
        for mask in range(1<<(r+1)):
            dd=tuple(sum(c[i] for j,c in enumerate(cols) if mask>>j&1) for i in range(r))
            sets.append(sum(d<<j for j,d in enumerate(dd)) if min(dd)>=0 and max(dd)<=1 else -1)
        dis=defaultdict(list)
        for pu in pp:
            ray=tuple(sorted((sets[b],b) for b in pu))
            if ray[0][0]>0: dis[tuple(a for a,b in ray)].append(tuple(b for a,b in ray))
        exchanges=set()
        for sols in dis.values():
            assert len(sols)<=2
            stats[len(sols)]+=1
            if len(sols)==2:
                changes=[(a&~b,b&~a) for a,b in zip(*sols) if a!=b]
                assert len(changes)==2 and changes[0]==changes[1][::-1] and min(changes[0])>0
                exchanges.add(tuple(sorted(changes[0])))
        assert len(exchanges)<=1
    print("r",r,"listas",stats["columnas"],"únicas",stats[1],"dobles",stats[2])
