"""Controles auxiliares. Requiere control_cuatro_unitarios_insertos.py."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from platform import python_version
from control_cuatro_unitarios_insertos import staircase, pure, h_actual

def capacity(n,b,a,d,f):
    return (n-b-a,n-a-d-f,n-b-d,n-b-f)

def parity_check():
    total=Counter()
    for n in [32,33]:
        for b in range(13):
            for x in combinations_with_replacement(range(10),3):
                X=sum(x)
                g=sum(t>0 for t in x)
                for T in range(11):
                    for q in range(7):
                        if T<3*q+b-2*(b>0)+2*X-4*g:continue
                        if 2*q+b+2*(X-g)>12:continue
                        o=sum(t%2 for t in capacity(n,b,*x))
                        if T+q<o or (T+q-o)%2:continue
                        for a in set(x):
                            y=list(x)
                            y.remove(a)
                            f,d=y
                            if (d-f)%2:continue
                            A,B,C,D=capacity(n,b,a,d,f)
                            # Probar cuánto cuesta ubicar las impares en las tres
                            # primeras filas. Cada una de la tercera consume un uno
                            # al subdividirla en la cuarta.
                            minimum=min((A-i)%2+(B-j)%2+2*((C-k)%2)+k
                                for i,j,k in product(range(q+1),repeat=3) if i+j+k==q)
                            assert minimum<=T and (minimum-T)%2==0
                            total['T menor que o' if T<o else 'T al menos o']+=1
    print('Paridades',dict(total))

def prepare(n,b,t,privates,free):
    # Etiquetas de los centros desde n. Grupos compartidos consecutivos.
    Q=set(range(n))
    lines=[set(range(b))|{n,n+2,n+3}]
    w=b
    for j,k in zip((n,n+2,n+3),t):
        if k: lines.append(set(range(w,w+k))|{j,n+1})
        w+=k
    assert w<=n
    lines.extend(set(A) for A in free)
    assert tuple(map(sum,privates))==capacity(n,b,*t)
    tasks=sorted(((k,n+i) for i,p in enumerate(privates) for k in p if k>1),reverse=True)
    def recurse(u):
        if u==len(tasks):return True
        k,p=tasks[u]
        valid=Q-set().union(*(A for A in lines if p in A))
        for z in combinations(sorted(valid),k):
            group=set(z)|{p}
            if all(len(group&A)<=1 for A in lines):
                lines.append(group)
                if recurse(u+1):return True
                lines.pop()
        return False
    assert recurse(0)
    assert all(len(A&B)<=1 for A,B in combinations(lines,2))
    for i,j in combinations(range(n+4),2):
        if not any(i in L and j in L for L in lines):lines.append({i,j})
    assert sum(max(0,len(A)+len(A&Q)-4) for A in lines)<=2*n
    return lines

def test(name,n,b,old,t,priv=None,V=None,free=()):
    a,d,f=t
    if priv is None:priv=[[1]*w for w in capacity(n,b,*old)]
    if V is None:V=[[1]*w for w in capacity(n,b,*t)]
    assert sorted(old)==sorted(t)
    assert sorted(sum(priv,[]))==sorted(sum(V,[]))
    assert tuple(map(sum,V))==capacity(n,b,a,d,f)
    lines=prepare(n,b,old,priv,free)
    rows=[[a]+V[0]+[b],[a]+V[1]+[f,d],[b]+V[2]+[d]]
    cones=set()
    for i,row in enumerate(rows):
        j,k=(u for u in range(3) if u!=i)
        start=0
        for width in row:
            if width>2:
                gen=[0,0,0]
                gen[j],gen[k]=start,n-start-width
                cones.add(tuple(gen))
            start+=width
        assert start==n
    S={u for u in product(range(n-2),repeat=3) if sum(u)<=n-3 and
       all(any(v<w for v,w in zip(u,p)) for p in cones)}
    if free:
        assert len(free)==n and all(len(A)==3 for A in free)
        S={u for u in S if sum(u)<n-3 or u[2]>0}
        S-={(0,0,n-3),(2,0,n-5)}
    pure(S,n-3)
    J={tuple(2*x+y for x,y in zip(u,v)) for u in S for v in product((1,2),repeat=3)}
    for i,row in enumerate(rows):
        j,k=(u for u in range(3) if u!=i)
        for x,y in staircase([2*t for t in row]):
            p=[0,0,0]
            p[j],p[k]=x+1,y+1
            J.add(tuple(p))
    for i,cut in enumerate((d,b,a)):
        for x in range(2*(n-cut)+1):J.add(tuple(x*(k==i) for k in range(3)))
    pure(J,2*n)
    E=staircase([2*b+2]+[2*k for k in V[3]]+[2*f+1])
    assert {(x,y) for x,y,z in J}==staircase([2*b+1]+[2*k for k in V[2]]+[2*d+1])<=E
    U={(x,y,z+1) for x,y,z in J}|{(x,y,0) for x,y in E}
    pure(U,2*n+1)
    assert Counter(map(sum,U))==h_actual(n,lines)
    print(name,'dobles',n,'celdas',len(U),'maximales',sum(sum(u)==2*n+1 for u in U))

def examples():
    test('dos compartidas largas',9,3,(3,1,0),(0,3,1))
    test('tres rayos',8,1,(2,0,1),(0,2,1))
    pairs=[[2]*4,[2]*3,[3,2,2],[1,2,2,2]]
    test('solo un uno',8,0,(0,1,1),(0,1,1),pairs,pairs)
    free=((0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5))
    test('siete libres',7,0,(0,0,0),(0,0,0),free=free)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Se necesitan aserciones')
    print('Python',python_version())
    parity_check()
    examples()
