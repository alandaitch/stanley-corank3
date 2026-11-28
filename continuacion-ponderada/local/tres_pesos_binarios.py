"""Reconstruye las tres paredes desde emparejamientos efectivos y comprueba el cubo."""
from collections import Counter
from itertools import combinations,accumulate,permutations
from random import Random
from math import gcd,comb
from pathlib import Path
import json

def regular(active_b,active_c,ll=0):
    neutral=['LL']*ll
    return (['HL',*neutral,'LH'],
            ['HH',*neutral,'LL'] if active_b else ['HL',*neutral,'LH'],
            ['LL',*neutral,'HH'] if active_c else ['HL',*neutral,'LH'])
def extend(out,block):
    for dest,src in zip(out,block):dest.extend(src)
def sort_types(g):
    return tuple(sorted(''.join(sorted(u)) for u in g))
def even(T):
    G=[Counter(g) for g in T];x=G[0]['HL'];r=[(x-g['HL'])//2 for g in G[1:]];k=max(r)
    other=G[0].copy();other['HL']-=2*k
    blocks=[];neutral_ll=other.pop('LL',0)
    for j in range(k):blocks.append(regular(j<r[0],j<r[1],neutral_ll if j==0 else 0))
    neutral=[]
    for typ,count in other.items():neutral.extend([typ]*count)
    if not blocks:
        assert len(neutral)>=2
        arr=[neutral[0],*['LL']*neutral_ll,*neutral[1:]]
        arr[0]=''.join(sorted(arr[0]));arr[-1]=''.join(sorted(arr[-1],reverse=True))
        return [arr[:] for _ in range(3)]
    out=[[],[],[]]
    for u in neutral:extend(out,([u],[u],[u]))
    for block in blocks:extend(out,block)
    return out

def key(t):return tuple(sorted(t))
def odd(T,h,l,cert):
    x=[g.count('HL') for g in T];k=max(0,(x[0]-3)//2)
    g1=[Counter(g) for g in T];modules=[]
    for j in range(k):
        convert=[]
        for g in g1:
            if g['HL']>=2:g['HL']-=2;convert.append(False)
            else:g['HH']-=1;g['LL']-=1;convert.append(True)
            assert min(g.values())>=0
        assert not convert[0]
        modules.append(regular(*convert[1:]))
    h-=2*k;l-=2*k
    hh=min(min(g['HH'] for g in g1),(h-3)//2)
    ll=min(min(g['LL'] for g in g1),max(0,(l-3)//2))
    for g in g1:g['HH']-=hh;g['LL']-=ll
    h-=2*hh;l-=2*ll
    R=[key(g.elements()) for g in g1];assert h in range(3,6) and l in range(1,6)
    acc=cert.get((h,l,*R))
    if acc is None:
        acc=cert[(h,l,R[0],R[2],R[1])]
        # Intercambiar XY/YZ requiere reflejar el orden común y revertir los grupos.
        acc=[[u[::-1] for u in v[::-1]] for v in [acc[0],acc[2],acc[1]]]
    o=[list(u) for u in acc]
    cut=next(i+1 for i in range(len(o[0])-1) if o[0][i][1]!='O' and o[0][i+1][0]!='O')
    for t in o:t[cut:cut]=['LL']*ll
    out=[['HH']*hh for _ in range(3)];extend(out,o)
    for block in modules:extend(out,block)
    return out

def test(w,edges,central,cert,rng,stats,full):
    n=len(w);W=sum(w);low=min(w);high=max(w)
    assert high>low
    h=w.count(high);l=n-h;extra=n%2
    kinds=['H' if v==high else 'L' for v in w]+(['O'] if extra else [])
    truegroups=[];types=[]
    for color in range(3):
        groups=list(edges[color]);in_use={v for p in groups for v in p}
        free=[v for v in range(n+extra) if v not in in_use];rng.shuffle(free)
        groups.extend(zip(free[::2],free[1::2]));truegroups.append(groups)
        types.append(sort_types([kinds[i]+kinds[j] for i,j in groups]))
    col=sorted(range(3),key=lambda c:-types[c].count('HL'))
    types=[types[c] for c in col]
    out=odd(types,h,l,cert) if extra else even(types)
    assert all(sort_types(v)==g for v,g in zip(out,types))
    def value(u):return sum(high if v=='H' else low if v=='L' else 0 for v in u)
    seq=[value(v) for s in out[0] for v in s if v!='O']
    assert seq[0]==seq[-1]==high
    prefix=list(accumulate(seq))[:-1]
    walls=[]
    for ev,c,order in zip(truegroups,col,out):
        gs=truegroups[c].copy()
        mass=[]
        true={frozenset(e) for e in edges[c]}
        for s in order:
            e=next(e for e in gs if sorted(kinds[i] for i in e)==sorted(s));gs.remove(e)
            if frozenset(e) in true:mass.append(sum(w[i] for i in e))
            else:mass.extend(w[i] for i in e if i<n)
        walls.append(list(accumulate(mass))[:-1])
    # A en XZ, B en XY, C en YZ (orientación directa de C).
    for x,z0 in combinations(prefix,2):
        y=z0-x;z=W-z0
        assert any(x<=c and z<=W-c for c in walls[0])
        assert any(x<=c and y<=W-c for c in walls[1])
        assert any(y<=c and z<=W-c for c in walls[2])
    stats['espacios']+=1;stats['cajas']+=len(prefix)*(len(prefix)-1)//2
    if not full:return
    an=[central[i] for i in [col[2],col[0],col[1]]]
    box=[]
    for x,t in combinations(prefix,2):box.append((x+an[0],t-x+an[1],W-t+an[2]))
    for s in range(3):
        axis=[1,2,0][s];u,v=[j for j in range(3) if j!=axis]
        for c in walls[s]:
            a=an[:];a[u]+=c;a[v]+=W-c;box.append(a)
    for k in range(3):
        a=an[:];a[k]+=W;box.append(a)
    N=W+sum(an)
    assert all(sum(g)==N for g in box)
    # Numerador de la región de cajas. Barrido de los inicios de filas y columnas.
    xgrid=sorted({0,*[v[0] for v in box]});ygrid=sorted({0,*[v[1] for v in box]})
    num=Counter()
    for i,X in zip(xgrid,xgrid[1:]):
        for j,Y in zip(ygrid,ygrid[1:]):
            z=max([0]+[v[2] for v in box if v[0]>=X and v[1]>=Y])
            for k in range(4):
                for S in combinations((X-i,Y-j,z),k):num[i+j+sum(S)]+=(-1)**k
    L=[];unused=set(combinations(range(n+3),2))
    for c,es in enumerate(edges):
        for i,j in es:
            f=tuple(sorted((i,j,n+c)));pairs=set(combinations(f,2))
            assert pairs<=unused;unused-=pairs;L.append(f)
    L.extend(unused);V=w+central;geo=Counter({0:1})
    for f in L:geo[N-sum(V[i] for i in f)]-=1
    for i,x in enumerate(V):geo[N-x]+=sum(i in f for f in L)-1
    assert all(num[j]==geo[j] for j in range(N-2))
    stats['ideales']+=1;stats['monomios']+=sum(v*comb(N-i,3) for i,v in geo.items() if N-i>=3)
def main():
    cert={}
    for h,l,(a,b,c,w) in json.loads(Path(__file__).with_name('impar_binario.cert.json').read_text()):
        cert[h,l,tuple(a),tuple(b),tuple(c)]=w
    rg=Random(7221);s=Counter()
    for n in range(4,60):
        for rep in range(12):
            h=rg.randrange(3,n);b=rg.randint(1,7);M=rg.randint(b+1,3*b+9)
            w=[M]*h+[b]*(n-h);rg.shuffle(w);m=[];used=set()
            for j in range(3):
                a=list(range(n));rg.shuffle(a);es=[]
                for u,v in zip(a[::2],a[1::2]):
                    p=frozenset((u,v))
                    if p not in used and rg.randrange(9)!=0:es.append((u,v));used.add(p)
                m.append(es)
            test(w,m,[rg.randint(1,35) for _ in range(3)],cert,rg,s,n<=16 and rep<=2)
    print(dict(s))
if __name__=='__main__':main()
