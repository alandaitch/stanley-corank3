"""Controles auxiliares de Cuatro unitarios por superposición. Python 3.12."""
from collections import Counter
from itertools import combinations, product
from math import comb
from platform import python_version

# Variables en el orden (a,b,d,e,f,c) del §3. Centros 0,1,2,3.
edges=((0,1),(0,2),(1,2),(0,3),(1,3),(2,3))

def caps(n,t):
    return tuple(n-sum(w for w,ij in zip(t,edges) if i in ij) for i in range(4))

def parity_check():
    counts=Counter()
    for q in range(9):
        for m in range(7):
            masks=[z for z in product((0,1),repeat=6) if sum(z)==m]
            minimum=min(sum(f%2 for f in caps(0,z)) for z in masks)
            for T in range(14):
                if (q+T)%2 or q+T<minimum: continue
                use_pair=(m==2 and T==0) or (m==6 and T<=1)
                if use_pair: assert q>=2
                for mixed in (0,1):
                    # Si las dos paridades están presentes, se puede formar una
                    # pareja mixta. Ensayamos ambas paridades para el mayor.
                    best=99
                    for z in masks:
                        a,b,d,e,f,c=z
                        if b!=e and b!=mixed or d!=f and d!=mixed: continue
                        f1,f2,f3,f4=caps(0,z)
                        rest=q-2*use_pair
                        for q1 in range(rest+1):
                            n1=(f1-q1)%2
                            n2=(f2-rest+q1)%2
                            n3=(f3-use_pair)%2
                            n4=n3+(b-e)%2+(d-f)%2
                            assert (f4-use_pair-n4)%2==0
                            best=min(best,n1+n2+n3+n4)
                    assert best<=T
                    counts['con dos treses' if use_pair else 'ordinarios']+=1
    print('Paridades',dict(counts))

def check_capacities():
    # Todas las asignaciones pequeñas en que el máximo es una recta muy larga.
    from itertools import combinations_with_replacement
    count=0
    for p in combinations_with_replacement(range(9),5):
        for room in range(21):
            t=p+(32-room,)
            s=32-sum(t)+sum(x>0 for x in t)
            if not 0<=s<3: continue
            if not any(max(p[i]+p[j],p[k]+p[l])<=room
                       for i,j in combinations(range(5),2)
                       for k,l in combinations([u for u in range(5) if u not in (i,j)],2)):continue
            a,b,e,d,f,c=t[5],t[3],t[0],t[2],t[1],t[4]
            cap=caps(32,(a,b,d,e,f,c))
            assert min(cap)>=0 and min(cap[2:])>=2*s
            count+=1
    print('Capacidades con un tamaño dominante',count)

def lines(n,t,private,free):
    # Geometrías concretas. Grupos compartidos disjuntos. Se buscan las
    # incidencias de las demás rectas de tamaños prescritos sin reutilizar pares.
    Q=set(range(n))
    data=[]
    pos=0
    for k,ij in zip(t,edges):
        if k: data.append(set(range(pos,pos+k))|{n+i for i in ij})
        pos+=k
    assert pos<=n
    tasks=sorted([(k,n+i) for i,p in enumerate(private) for k in p if k>=2]+
                 [(k,None) for k in free],key=lambda z:-z[0])
    def search():
        if len(data)==start+len(tasks): return True
        k,p=tasks[len(data)-start]
        allowed=Q-set().union(*(A for A in data if p in A))
        for group in combinations(sorted(allowed),k):
            A=set(group) if p is None else set(group)|{p}
            if all(len(A&B)<=1 for B in data):
                data.append(A)
                if search(): return True
                data.pop()
        return False
    start=len(data)
    assert search()
    assert all(len(A&B)<=1 for A,B in combinations(data,2))
    for x,y in combinations(range(n+4),2):
        if not any(x in A and y in A for A in data):data.append({x,y})
    assert caps(n,t)==tuple(map(sum,private))
    assert sum(max(0,len(A)+len(A&Q)-4) for A in data)<=2*n
    return data

def staircase(blocks):
    U=set()
    r=0
    total=sum(blocks)
    for k in blocks:
        r+=k
        U.update(product(range(r),range(total-r)))
    return U

def pure(U,degree):
    def shift(u,i,h):
        return u[:i]+(u[i]+h,)+u[i+1:]
    for u in U:
        assert all(x==0 or shift(u,i,-1) in U for i,x in enumerate(u))
        assert (sum(u)==degree)==all(shift(u,i,1) not in U for i in range(len(u)))

def h_actual(n,data):
    # f por soportes generadores, seguido de la transformación f -> h.
    masks=[sum(1<<i for i in A) for A in data if len(A)>2]
    f=Counter()
    for b in range(1<<(n+4)):
        if b.bit_count()<3 or any(b&M==b for M in masks):continue
        d=(b&((1<<n)-1)).bit_count()
        missing=2*n+4-d-b.bit_count()
        for x in range(d+1):
            f[missing+x]+=comb(d,x)*2**x
    r=2*n+1
    return Counter({i:sum((-1)**(i-j)*comb(r-j,i-j)*f[j] for j in range(i+1)) for i in range(r+1)})

def test(name,n,original,private,free,t,v,interior,last):
    data=lines(n,original,private,free)
    assert sorted(original)==sorted(t) and caps(n,t)==tuple(map(sum,v))
    assert sorted(sum(private,[]))==sorted(sum(v,[]))
    a,b,d,e,f,c=t
    assert b>=e and d>=f
    # Ordenamos cada cara desde el eje de índice menor al de índice mayor
    # en los cortes. Éstos son prefijos para el primer exponente.
    full=[[a]+interior[0]+[b],[a]+interior[1]+[d],[b]+interior[2]+[d]]
    # Cara 1 en Y,Z. El primer bloque limita Z, el último Y.
    # Cara 2 en X,Z. El primer bloque limita Z, el último X.
    # Cara 3 en X,Y. El primer bloque limita Y, el último X.
    for i,g in enumerate((e,f,c)):
        assert sorted(interior[i])==sorted(v[i]+([g] if g else []))
    assert sorted(last)==sorted([2*e+1,2*f+1,2*c+1]+[2*x for x in v[3]])
    cones=set()
    for i,row in enumerate(full):
        j,k=[x for x in range(3) if i!=x]
        pos=0
        for length in row:
            if length>=3:
                p=[0,0,0]
                p[j]=pos
                p[k]=n-pos-length
                cones.add(tuple(p))
            pos+=length
        assert pos==n
    # Para los ejemplos las libres son triples. Buscar lugares permitidos.
    extras=free+[x for x in v[3] if x>=3]
    assert all(k==3 for k in extras)
    triangle={u for u in product(range(n-2),repeat=3) if sum(u)<=n-3}
    G={u for u in triangle if all(any(x<y for x,y in zip(u,p)) for p in cones)}
    for cut in combinations(sorted(x for x in G if sum(x)==n-3),len(extras)):
        rest=G-set(cut)
        if all(any(u[:i]+(u[i]+1,)+u[i+1:] in rest for i in range(3))
               for u in rest if sum(u)==n-4):
            G=rest
            break
    else: raise AssertionError(name)
    pure(G,n-3)
    J={tuple(2*x+y for x,y in zip(p,z)) for p in G for z in product((1,2),repeat=3)}
    for i,row in enumerate(full):
        for u in staircase([2*k for k in row]):
            j,k=[x for x in range(3) if i!=x]
            p=[0,0,0]
            p[j],p[k]=u[0]+1,u[1]+1
            J.add(tuple(p))
    for i,w in enumerate((d,b,a)):
        for h in range(2*(n-w)+1):
            J.add(tuple(h if k==i else 0 for k in range(3)))
    pure(J,2*n)
    outer=staircase(last)
    assert {(x,y) for x,y,z in J}==staircase([2*b+1]+[2*h for h in interior[2]]+[2*d+1])<=outer
    U={(x,y,z+1) for x,y,z in J}|{(x,y,0) for x,y in outer}
    pure(U,2*n+1)
    assert Counter(map(sum,U))==h_actual(n,data)
    print(name,'dobles',n,'celdas',len(U),'maximales',sum(sum(u)==2*n+1 for u in U))

def samples():
    t=(1,1,1,1,1,1)
    v=[[3] for i in range(4)]
    test('dos treses',6,t,v,[],t,v,[[1,3],[3,1],[1,3]],[3,3,6,3])
    t=(1,0,1,0,1,1)
    v=[[2]*3,[2]*2,[3,2],[3,2]]
    test('dos malos',7,t,v,[],t,v,[[2]*3,[1,2,2],[1,3,2]],[1,3,6,4,3])
    t=(0,0,0,0,0,0)
    v=[[1]*7 for i in range(4)]
    test('siete libres',7,t,v,[3]*7,t,v,v[:3],[1]+[2]*7+[1,1])
    old=(0,3,1,2,0,1)
    new=(0,1,3,0,1,2)
    p=[[3]+[1]*3,[2]+[1]*8,[1]*6,[1]*8]
    v=[[3]+[1]*7,[2]+[1]*5,[1]*5,[1]*8]
    test('permutacion',11,old,p,[],new,v,[v[0],v[1]+[1],v[2]+[2]],
         [1,2]+[2]*5+[5,2,2,3])

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Se necesitan aserciones')
    print('Python',python_version())
    parity_check()
    check_capacities()
    samples()
