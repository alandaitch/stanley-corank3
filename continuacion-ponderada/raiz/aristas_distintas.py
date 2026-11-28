"""Apila pesos libres en una recta y sus secantes, con anclas distintas."""
from collections import Counter
from itertools import combinations,product,accumulate
from random import Random
from math import comb

def modelo(pesos_fuera,pesos_sobre,anclas):
    k=len(pesos_fuera);m=len(pesos_sobre);todos=set(range(k+m))
    L=frozenset(range(k,k+m))
    pares=list(combinations(range(k),2))
    assert len(L)>=2 and set(anclas)<=set(pares)
    assert len(set(anclas.values()))==len(anclas) and all(0<=a<m for a in anclas.values())
    lineas=[L]+[frozenset((x,y,k+a)) for (x,y),a in anclas.items()]
    usados={frozenset(ab) for r in lineas for ab in combinations(sorted(r),2)}
    lineas.extend(frozenset(ab) for ab in combinations(sorted(todos),2) if frozenset(ab) not in usados)
    w=pesos_fuera+pesos_sobre
    orden=sorted(range(k),key=lambda x:(-w[x],x));pos={v:i for i,v in enumerate(orden)}
    def llave(e):
        a,b=sorted(pos[v] for v in e)
        return (-b,a)
    oblig=sorted(pares,key=llave)
    libres=[k+i for i in range(m) if i not in anclas.values()]
    filas=[]
    Q=set(todos);altura=0;vertices=[];prev=None
    for i,p in enumerate(orden):
        Q.remove(p)
        fila=[{v} for v in libres]
        for edge in oblig:
            g=set()
            if edge in anclas:g.add(k+anclas[edge])
            if p in edge:g.update((set(edge)-{p})&Q)
            if g:fila.append(g)
        grupos=[a&Q for a in lineas if p in a and a&Q]
        assert sorted(map(sorted,fila))==sorted(map(sorted,grupos))
        cortes=list(accumulate(sum(w[j] for j in g) for g in fila))[:-1]
        assert prev is None or all(any(c<=l<=c+w[p] for l in prev) for c in cortes)
        prev=cortes;altura+=w[p];W=sum(w[x] for x in Q)
        vertices.extend((W-c-1,c-1,altura-1) for c in cortes)
    assert Q==L
    return lineas,w,vertices

def prueba():
    rng=Random(7741);stats=Counter()
    for k in range(2,13):
        for j in range(7):
            pairs=list(combinations(range(k),2));rng.shuffle(pairs)
            n=rng.randrange(len(pairs)+1) if j else len(pairs)
            m=max(2,n+rng.randrange(3));anc={edge:i for i,edge in enumerate(pairs[:n])}
            w1=[rng.randint(1,7) for _ in range(k)];w2=[rng.randint(1,6) for _ in range(m)]
            lines,w,vertices=modelo(w1,w2,anc);W=sum(w)
            nums=Counter({0:1})
            for L in lines:nums[W-sum(w[v] for v in L)]-=1
            for v,c in enumerate(w):nums[W-c]+=sum(v in L for L in lines)-1
            H=[sum(c*comb(d-v+2,2) for v,c in nums.items() if d>=v) for d in range(W-2)]
            # Cortamos por cada altura distinta, donde conocemos toda la escalera.
            ex=Counter();antes=0
            for z in sorted(set(a[2] for a in vertices)):
                tops=sorted((a,b) for a,b,zz in vertices if zz==z)
                a0=-1
                for a,b in tops:
                    offset=a0+1+antes
                    for mask in product((0,1),repeat=3):
                        d=offset+sum(i*t for i,t in zip(mask,(a-a0,b+1,z-antes+1)))
                        ex[d]+=(-1)**sum(mask)
                    a0=a
                antes=z+1
            assert all(nums[v]==ex[v] for v in range(W-2))
            stats['espacios']+=1;stats['monomios']+=sum(H)
    print(dict(stats))
if __name__=='__main__':prueba()
