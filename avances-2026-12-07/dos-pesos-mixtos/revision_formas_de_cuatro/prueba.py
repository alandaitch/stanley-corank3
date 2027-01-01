"""Verificación independiente de dos listas de centros y dos puntos pesados."""
from collections import Counter
from itertools import combinations, product
from math import comb


def matroid(weights,groups):
    lines=[set(g) for g in groups if len(g)>2]
    assert all(len(a&b)<=1 for a,b in combinations(lines,2))
    lines+=[set(z) for z in combinations(range(len(weights)),2)
            if not any(set(z)<=q for q in lines)]
    n=sum(weights)
    # Conteo de complementos por procedencia en los flats propios.
    def count(pts,j):
        return comb(sum(weights[p] for p in pts),j)
    h=[0]*(n-2)
    for j in range(3,n+1):
        short=sum(count(L,j) for L in lines)-sum(
            (sum(i in L for L in lines)-1)*comb(w,j) for i,w in enumerate(weights))
        for a in range(j-2):
            h[n-j+a]+=(-1)**a*comb(j-3,a)*(comb(n,j)-short)
    return h,lines


def check(I,h):
    freq=Counter(map(sum,I))
    assert sum(freq.values())==sum(h)
    assert all(freq[j]==v for j,v in enumerate(h))
    for v in I:
        last=True
        for j in range(3):
            if v[j]:
                assert v[:j]+(v[j]-1,)+v[j+1:] in I
            if v[:j]+(v[j]+1,)+v[j+1:] in I:
                last=False
        assert last==(sum(v)==len(h)-1)


def two_heavy():
    n=0
    for z in range(3,10):
        for a,b in product(range(z-1,z+2),repeat=2):
            for ext in product(range(1,4),repeat=4):
                w=[a,b,2,*ext]
                h,L=matroid(w,[(0,1,2),(0,3,4),(1,5,6),(2,3,5)])
                trunc=[min(z,x) for x in w]
                i=sum(w)-z-1
                delta=h[i]-(h[i-1] if i else 0)
                assert delta==sum(trunc)-z-sum(max(0,sum(trunc[p] for p in t)-z) for t in L)
                outside=sum(max(0,sum(trunc[p] for p in t)-z) for t in L if 0 not in t and 1 not in t)
                pay=2+3*int(a>=z)+3*int(b>=z)
                assert delta+pay+outside==sum(2-x for x in trunc[3:])
                n+=1
    print('Identidad de los dos pesos',n)


def stair(parts):
    A=set()
    c=0
    for l in parts:
        c+=l
        A.update(product(range(c),range(sum(parts)-c)))
    return A


def kernel(s,g,u,v,free):
    """Dos proyecciones, incluidas las ramas de desborde de DC."""
    d=s+g
    width=lambda k:max(0,k-2)
    r1=max(map(width,u))
    r2=max(map(width,v))
    B=sum(map(width,free))
    cost=sum(2*k-3 for k in u+v if k>=3)+2*B
    assert cost<=2*s and (not r1+r2 or cost<2*s)
    gen=[(0,0,s)] if g>=3 else []
    extra=r1+r2+B-(d-2)
    special=False
    if extra>0:
        if r1+r2:
            # En el ejemplo activo la parte del primer lado es única.
            assert r1>0 and sum(k>=3 for k in u)==1 and g==0
            u=sorted(u,reverse=True)
            r1=0
        elif max(map(width,free))>=extra:
            w=max(free)
            gen.append((0,0,d-w))
            free=free.copy()
            free.remove(w)
        else:
            assert d==s==B and all(k==3 for k in free)
            gen.extend([(0,0,d-3),(2,0,d-5)])
            free=free[2:]
            special=True
    for i,parts in enumerate([u,v]):
        b=g
        for k in parts:
            if k>=3:
                gen.append((b*i,b*(1-i),d-b-k))
            b+=k
    b=r1
    for k in free:
        gen.append((b,d-b-k,0))
        b+=k-2
    assert b+r2<=d-2
    I={(x,y,z) for x in range(d-2) for y in range(d-2-x) for z in range(d-2-x-y)
       if not any(x>=a and y>=b and z>=c for a,b,c in gen)}
    assert {(y,z) for x,y,z in I}<=stair([g]+u)
    assert {(x,z) for x,y,z in I}<=stair([g]+v)
    return I,u,v,extra,special


def run(name,s,g,weights,rays,free,rows):
    """Rays da los grupos reales de al menos dos. Rows indica las listas redistribuidas."""
    d=s+g
    inside=list(range(s,d+len(weights)))
    full=[inside]+free+[(d+i,)+tuple(G) for i,L in enumerate(rays) for G in L]
    h,lines=matroid([2]*d+weights,full)
    assert h[-4]>=h[-5]
    assert min(d+len(weights)-len(L) for L in lines)>=6

    orig=Counter()
    allfree=list(map(len,free))
    for a,L in zip(weights,rays):
        for G in L:
            orig[a,len(G)]+=1
            if len(G)>=3:
                allfree.append(len(G))
        orig[a,1]+=s-sum(map(len,L))
    planned=Counter()
    for series in rows:
        for a,U in series:
            assert sum(U)==s
            planned.update((a,k) for k in U)
    assert planned==orig
    u=rows[0][0][1]
    v=rows[1][0][1]
    for k in u+v:
        if k>=3:
            allfree.remove(k)
    I,U,V,overflow,special=kernel(s,g,u,v,allfree)
    simple=[list(range(s,d))]+free+[G for L in rays for G in L]
    check(I,matroid([1]*d,simple)[0])
    I={tuple(2*t+e for t,e in zip(v,eps)) for v in I for eps in product((0,1),repeat=3)}
    check(I,matroid([2]*d,simple)[0])
    mass=0
    for axis,R in enumerate(rows):
        for j,(a,L) in enumerate(R):
            if not j:
                L=[U,V][axis]
            E=stair([2*g+mass]+[2*x for x in L])
            assert {(v[1-axis],v[2]) for v in I}<=E
            shifted={v[:axis]+(v[axis]+a,)+v[axis+1:] for v in I}
            layer={(i,y,z) if not axis else (y,i,z) for y,z in E for i in range(a)}
            assert shifted.isdisjoint(layer)
            I=shifted|layer
            mass+=a
    check(I,h)
    print(name,'doses',sum(v for (a,k),v in orig.items() if k==2),
          'desborde',max(overflow,0),'especial',int(special),'grado',len(h)-1,'celdas',len(I))


two_heavy()
# Dos partes de triples unidos, dos largas de unitarios repetidas y tres
# doses repartidos entre las dos cadenas.
run('mezcla',9,3,[4,3,3,1,1,1],
    [[],[(0,3)],[(1,4)],[(0,1,2)],[(3,4,5)],[(0,4),(1,5),(2,3)]],
    [(6,7,8)],
    [[(4,[1]*9),(1,[1,1,2,2,3]),(1,[1]*6+[3])],
     [(3,[1]*5+[2,2]),(3,[1]*9),(1,[2]+[1]*7)]])
run('visibles',9,1,[4,1,1],
    [[(0,1,2)],[(3,4,5)],[(0,3,6,7)]],[(1,4,8)],
    [[(4,[1]*6+[3]),(1,[1]*6+[3])],[(1,[1]*5+[4])]])
# Plano de Fano en el núcleo, todo libre. B=s y todos los anchos uno.
fano=[(i,(i+1)%7,(i+3)%7) for i in range(7)]
run('Fano',7,0,[4,3,1],[[],[],[]],fano,
    [[(4,[1]*7),(1,[1]*7)],[(3,[1]*7)]])
# Una resolución de las parejas de ocho exteriores en siete filas.
pairs=[[(7,i)]+[((i-j)%7,(i+j)%7) for j in range(1,4)] for i in range(7)]
run('emparejamientos',8,2,[4]+[1]*7,[[]]+pairs,[],
    [[(4,[1]*8)],[(1,[2]*4)]*7])
# Nueve exteriores, una parte larga visible y siete conos libres.
planes=[tuple(3*x+(a*x+b)%3 for x in range(3)) for a,b in product(range(3),repeat=2)]
run('activo',9,0,[4,1,1],[[planes[0]],[],[]],planes[1:8],
    [[(4,[1]*6+[3]),(1,[1]*9)],[(1,[1]*9)]])
