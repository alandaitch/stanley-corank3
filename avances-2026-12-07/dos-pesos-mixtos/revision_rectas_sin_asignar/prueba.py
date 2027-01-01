"""Control por recubrimientos de parejas y por cotas finitas. Python 3.12."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product, permutations

def incidence(blocks, m):
    return tuple(sum(bool(x & (1<<i)) for x in blocks) for i in range(m))

def designs(m):
    # Todas las particiones de las parejas en bloques completos, incluso rango dos.
    pairs = tuple((1<<i)|(1<<j) for i,j in combinations(range(m),2))
    choices = [[] for _ in pairs]
    for B in range(1<<m):
        P = sum(1<<i for i,C in enumerate(pairs) if B&C == C)
        if P:
            choices[(P&-P).bit_length()-1].append((B,P))
    def visit(todo):
        if todo==0:
            yield ()
            return
        for B,P in choices[(todo&-todo).bit_length()-1]:
            if P&todo==P:
                for rest in visit(todo-P):
                    yield (B,)+rest
    yield from visit((1<<len(pairs))-1)

def check(L,f,S):
    m = len(f)
    for B in L:
        r = sum(bool(T&B) for T in S)
        b = sum(f[i]-1 for i in range(m) if B>>i&1)
        if r-1 < b:
            return False
        assert r == b+1
        assert sum(T&B==B for T in S)==1
    assert sorted(L)==sorted(S)
    return True

def covers(m):
    spaces = tuple(designs(m))
    C = Counter()
    for L in spaces:
        if len(L)==1:
            continue
        C['geometrias']+=1
        f = incidence(L,m)
        # Las parejas ya son únicas. Completamos con unitarios y vacíos.
        for B in spaces:
            h = incidence(B,m)
            if any(a>b for a,b in zip(h,f)):
                continue
            S = B + tuple(1<<i for i in range(m) for _ in range(f[i]-h[i]))
            if len(S)>len(L):
                continue
            C['alternativas']+=1
            C['con_vacios']+=int(len(S)<len(L))
            S += (0,)*(len(L)-len(S))
            if check(L,f,S):
                C['recuperadas']+=1
        # Parejas no necesariamente únicas, hasta m=4.
        if m<=4:
            P=[T for T in range(1<<m) if T.bit_count()==2]
            multi=[T for T in range(1<<m) if T.bit_count()>=2]
            for k in range(1,len(L)+1):
                for B in combinations_with_replacement(multi,k):
                    if not all(any(X&T==T for X in B) for T in P):
                        continue
                    h=incidence(B,m)
                    if any(a>b for a,b in zip(h,f)):
                        continue
                    S=B+tuple(1<<i for i in range(m) for _ in range(f[i]-h[i]))
                    if len(S)>len(L):
                        continue
                    S+=(0,)*(len(L)-len(S))
                    C['por_interseccion']+=1
                    C['recuperadas_directas']+=int(check(L,f,S))
        # En el ensayo finito, puntos de L con pesos T+(i mod 3), resto uno.
        for B in L:
            k=B.bit_count()
            T=k*(m-k)+1
            a=[T+i%3 if B>>i&1 else 1 for i in range(m)]
            v=sorted((sum(w for i,w in enumerate(a) if H>>i&1) for H in L), reverse=True)
            b=sum(f[i]-1 for i in range(m) if B>>i&1)
            need=sum((f[i]-1)*w for i,w in enumerate(a) if B>>i&1)
            assert sum(v[1:b])<need<=sum(v[1:b+1])
            C['rectas_finitas']+=1
    assert C['geometrias']==C['recuperadas']
    if m<=4:
        assert C['recuperadas_directas']==C['geometrias']
    print('Puntos',m,sorted(C.items()))

def high():
    # Solo se imponen los cortes (1) de cada componente sobre nodos grandes.
    C=Counter()
    for m in range(3,7):
        for f in range(2,m):
            for h in combinations_with_replacement(range(1,m), f):
                if sum(h)!=m-1:
                    continue
                for k in range(3):
                    for c in combinations_with_replacement(range(max(h)),k):
                        H=f+k
                        # La prueba arbórea vale para T>m−1.
                        T=m
                        M=tuple(T+t for t in h+c)
                        edges=tuple((i,j) for i,j in combinations(range(H),2))
                        def choices(d):
                            return [e for e in edges if min(M[i] for i in e)>d]
                        def add(j,E):
                            if j==k:
                                yield E
                                return
                            for i,l in choices(T+c[j]):
                                yield from add(j+1,E+((i,l,T+c[j]),))
                        for P in combinations_with_replacement(choices(T),f-1):
                            for E in add(0,tuple((i,l,T) for i,l in P)):
                                C['ensayos']+=1
                                conn=list(range(H))
                                for i,j,d in E:
                                    a,b=conn[i],conn[j]
                                    conn=[a if u==b else u for u in conn]
                                valid=True
                                for label in set(conn):
                                    U=[i for i,x in enumerate(conn) if x==label]
                                    M0=[M[i] for i in U]
                                    D=sum(d for i,j,d in E if i in U and j in U)
                                    if sum(M0)-D<max(M0):
                                        valid=False
                                        break
                                if not valid:
                                    continue
                                C['arboles']+=1
                                C['con_cancelaciones']+=int(k>0)
                                assert len(set(conn))==1 and len(E)==H-1
                                W=sum(M)-sum(d for i,j,d in E)
                                assert W==T+m-1
                                # Ni siquiera una arista de peso m adicional cabe.
                                assert W-m<max(M)
    print('Cortes en los nodos grandes',sorted(C.items()))

def degree():
    C=Counter()
    # Soportes de las dos incidencias internas, una salida por color presente.
    for A,B in product(range(1,7),repeat=2):
        for mask in range(8):
            out=tuple(i for i in (1,2,4) if mask&i)
            if (A&B)|mask!=7:
                continue
            for P in permutations((B,)+out):
                U=(A,)+P
                C['ordenes']+=1
                odd=False
                for i,j,k in permutations(range(len(U)),3):
                    if U[i]&1 and U[j]&2 and U[k]&4 and (j-i)%len(U)>(k-i)%len(U):
                        odd=True
                        break
                if odd:
                    continue
                C['sin_inversiones']+=1
                assert len(out)>=2
    # El conteo de h admite chicos con muchas aristas entre sí.
    for h in range(1,16):
        for c in range(1,3*h+2):
            for q in range(1,h+c+1):
                for inside in range(c+h-q+1):
                    if 2*inside+q<2*c:
                        continue
                    C['cortes']+=1
                    assert q<=2*h
    print('Grado y lados',sorted(C.items()))

def mixing():
    # Mezcla 1:2, una cancelación de masa variable, pesos distintos.
    C=Counter()
    for m in range(3,7):
        a=[2**i for i in range(m)]
        for L in designs(m):
            if len(L)==1:
                continue
            b=sum((f-1)*z*z for f,z in zip(incidence(L,m),a))
            w=tuple(sum(z for i,z in enumerate(a) if (H>>i)&1) for H in L)
            # Permutaciones cíclicas, incluidas las asignaciones originales.
            for k in range(len(L)):
                t=w[k:]+w[:k]
                u=[x+2*y for x,y in zip(w,t)]
                tau=1+2*(2+k)
                J=sum(z*z for z in u+[tau])-tau*tau-9*b
                gap=sum((x-y)**2 for x,y in zip(w,t))
                assert 9*sum(a)**2-J==2*gap
                assert (J>=9*sum(a)**2)==(k==0)
                C['mezclas']+=1
                C['igualdades']+=int(k==0)
    print('Polarización',sorted(C.items()))

if __name__=='__main__':
    assert __debug__
    mixing()
    high()
    degree()
    for m in range(3,7):
        covers(m)
