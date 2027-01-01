"""Control independiente de las particiones por subconjuntos. Otra instancia de Codex."""
from itertools import combinations, product
from collections import Counter
from math import isqrt

def simple(w,q):
    # Uniforme. Generador asignado a sus primeros q-1 puntos.
    for L in combinations(range(len(w)-1),q-1):
        borders=(-1,)+L
        b = tuple(sum(w[i+1:j]) for i,j in zip(borders,L))+(0,)
        sides = tuple(w[i] for i in L)+(sum(w[borders[-1]+1:]),)
        yield b,sides

def union(A,B):
    # Producto de ideales correspondientes a una suma directa.
    return [(a+b,x+y)for a,x in A for b,y in B]

def test(cajas, pref):
    # Criterio de caras inferiores para el orden, sin construir celdas.
    n=sum(sum(x) for x in cajas[0])
    q=len(cajas[0][0])
    done=[]
    for b,x in cajas:
        assert sum(b)+sum(x)==n and min(b)>=0 and min(x)>0
        p=tuple(i+j for i,j in zip(b,x))
        for a,v in done:
            assert any(i>=s or r>=j for i,j,r,s in zip(a,v,b,p))
        done.append((b,p))
    for j,(b,p) in enumerate(done):
        for i,t in enumerate(b):
            if t:
                assert any(u[i]==t and all(i==k or u[k]>=p[k] for k in range(q))
                           for a,u in done[:j if pref else len(done)])

def tree(cajas):
    parents={}
    for v,(b,x) in enumerate(cajas):
        if sum(b)==0:
            continue
        candidates=[(r,i) for r,(c,y) in enumerate(cajas)
                   for i in range(3) if c[i]+y[i]==b[i] and
                   all(b[j]==c[j] for j in range(3) if j!=i)]
        assert candidates
        parents[v]=candidates[-1]
    assert len(parents)==len(cajas)-1==len(set(parents.values()))
    return set(parents.values())

def prod(sides):
    vals=Counter({0:1})
    for v in sides:
        new=Counter()
        for i,b in vals.items():
            new[i+v]+=b
            new[i]-=b
        vals=new
    return vals

def testq(m,q,split):
    ind=list(range(m))
    msk=(1<<m)-1
    if m>1:
        D=isqrt((m-1)**(m-1)-1)+1
        B=m*m*D+3
        A=tuple((1<<i)+((1<<m) if m>=4 else 0) for i in ind)
        w=tuple(B**m*z+B**i for i,z in enumerate(A))
        assert sum(w)<B*min(w) and max(w)<=B**m*m*D+B**(m-1)
    else:
        w=A=(1,)
    def mass(S,v):
        return sum(t for i,t in enumerate(v) if S>>i&1)
    roots={mass(S,w):S for S in range(msk+1)}
    assert len(roots)==1<<m
    z=(1,)*m if m!=3 else (1,1,2)
    assert sorted(roots.values(),key=lambda S:mass(S,w))==sorted(roots.values(),key=lambda S:mass(S,A))
    seq=sorted(roots)
    assert all(mass(roots[p],z)<=mass(roots[r],z) for p,r in zip(seq,seq[1:]))
    def geom(v):
        if split:
            return union(list(simple(v[:-1],q-1)),list(simple(v[-1:],1)))
        return list(simple(v,q))
    cajas=geom(w)
    test(cajas,True)
    restored=[]
    supports=Counter()
    rs=Counter()
    for b,x in cajas:
        labels=tuple(roots[i] for i in b+x)
        assert sum(t.bit_count() for t in labels)==m
        assert sum(labels)==msk
        parts=labels[q:]
        for D in range(1,msk+1):
            if D & sum(parts)==D and all(D&r for r in parts):
                supports[D]+=1
        rs.update(prod(x))
        restored.append((tuple(mass(t,z) for t in labels[:q]),tuple(mass(t,z) for t in parts)))
    assert restored==geom(z)
    test(restored,True)
    gs=Counter()
    desired=Counter()
    for S in range(1<<m):
        if S.bit_count()>=q and (not split or S>>(m-1)):
            gs.update(prod([w[i] for i in ind if S>>i&1]))
            desired[S]=1
    assert gs==rs and desired==supports
    if q==3:
        used=tree(cajas)
        left=Counter()
        for v,(b,x) in enumerate(cajas):
            for i,t in enumerate(x):
                if (v,i) not in used:
                    left[roots[sum(x)-t]]+=1
                left[roots[t]]-=1
        ll={S for S in range(msk+1) if S.bit_count()==2}
        if split:
            ll={S for S in ll if S>>(m-1)}
            ll.add((1<<(m-1))-1)
        right=Counter(ll)
        for i in ind:
            right[1<<i]-=sum(S>>i&1 for S in ll)-1
        assert left==right
    return len(cajas),sum(desired.values())

sample=[
 ((0,0,0),(7,5,5)),((7,0,0),(3,1,6)),((7,1,0),(2,4,3)),
 ((0,5,0),(8,3,1)),((0,5,1),(5,2,4)),((0,0,5),(2,6,4)),((2,0,5),(5,3,2))]
test(sample,False)
print('Posiciones con hija en siete cajas',sorted(tree(sample)))
for q in range(1,9):
    cnt=boxes=gens=0
    for m in range(q,1+q+(4 if q>1 else 0)):
        for split in range(1+int(q>=3)):
            x,y=testq(m,q,split)
            cnt+=1
            boxes+=x
            gens+=y
    print('Rango',q,'ensayos',cnt,'cajas',boxes,'generadores',gens)
