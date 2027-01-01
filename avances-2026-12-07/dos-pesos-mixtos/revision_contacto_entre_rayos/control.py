"""Control independiente de Contacto entre rayos."""
from itertools import permutations
from random import Random
from collections import Counter

azar = Random(628253)


def plano(q):
    R = [[(x,y) for y in range(q)] for x in range(q+1)]
    L = [{(x,(m*x+d)%q) for x in range(q)} | {(q,m)}
         for m in range(q) for d in range(q)]
    assert all(1 == len(U&V) for i,U in enumerate(L) for V in L[i+1:])
    rng = list(range(q+1))
    azar.shuffle(rng)
    return [azar.sample(R[i],q) for i in rng],L


def listas(R, L, a, pesos):
    sol = []
    for i in range(a):
        futuro = set(sum(R[i+1:],[]))
        for p in R[i]:
            seg = [F&futuro for F in L if p in F]
            assert set.union(*seg) == futuro and sum(map(len,seg)) == len(futuro)
            assert all(len(G)==len(R)-i-1 for G in seg)
            azar.shuffle(seg)
            sol.append((p,i,seg))
    largas = []
    for (u,i,A),(v,j,B) in zip(sol,sol[1:]):
        if i==j:
            assert all(sum(pesos[x] for x in C)<=pesos[v]+1 for C in A)
        else:
            primero = next(C for C in A if v in C)
            resto = primero-{v}
            A.remove(primero)
            A.sort(key=lambda G: sum(pesos[x] for x in G))
            hs = [sum(pesos[x] for x in G) for G in A]
            largas.append(sum(t>pesos[v]+1 for t in hs))
            assert sum(t for t in hs if t>pesos[v]+1)<=sum(pesos[x] for x in R[j])
            A.insert(0,primero)
            B.remove(resto)
            B.insert(0,resto)
    alturas = [(pesos[p],[sum(pesos[x] for x in C) for C in seg]) for p,_,seg in sol]
    pruebas = 0
    for (_,A),(c,B) in zip(alturas,alturas[1:]):
        for j in range(len(B)):
            t = sum(B[:j+1])
            assert any(t<=sum(A[:i+1])<=t+c for i in range(len(A)))
            pruebas += 1
    return alturas,pruebas,largas


def marcas(q):
    R,L = plano(q)
    pesos = {}
    tot = 0
    for G in reversed(R):
        for x in G:
            pesos[x] = max(1,tot)+azar.randrange(2)
        tot += sum(pesos[x] for x in G)
    alt,_,_ = listas(R,L,q,pesos)
    celdas = []
    for w,hs in alt:
        h = sum(hs)
        celdas.extend([bytearray(h) for j in range(w)])
        for i in range(len(hs)):
            celdas[-1][sum(hs[:i+1])-1]=1
    hist = Counter()
    prox = [10**9]*(len(celdas[0])+1)
    for col in reversed(celdas):
        pts = [10**9]*(len(celdas[0])+1)
        for y in range(len(col)-1,-1,-1):
            pts[y] = 0 if col[y] else 1+min(pts[y+1],prox[y])
            hist[pts[y]] += 1
        prox = pts
    pedido = Counter()
    for F in L:
        W = sum(pesos[x] for x in F)
        for j in range(W-1):
            pedido[j] += W-j-1-sum(max(0,pesos[x]-1-j) for x in F)
    assert pedido == hist
    print("Marcas",q,sum(hist.values()),len(hist))


def familia(q,a):
    r = q//2
    b = q+1-a
    T = q*q+1
    V = 2**(a*q+2)
    R,L = plano(q)
    pesos = {x:1 for G in R[a:] for x in G}
    ind = azar.sample(range(a*q+1),a*q+1)
    c = T*(V+2**ind.pop())
    D = b+2
    for i in reversed(range(a)):
        M = (r-1)*D
        for k,x in enumerate(R[i]):
            h = M if not k else M-1 if k<r else D
            pesos[x] = T*(V*h+2**ind.pop())
        D += M
    assert not ind
    assert sum((w//T)%V for w in pesos.values())+(c//T)%V == V//2-1
    alt,ventanas,largas = listas(R,L,a,pesos)
    assert alt[-1][1]==[b]*q
    assert largas == [r-1]*(a-2)+[0]
    # Para toda permutación, incluso ofreciendo el D menor sin más rayos.
    # El testigo consecutivo compara solo con el máximo del otro miembro.
    fallos = 0
    for orden in permutations(range(a)):
        for pos in range(1,a):
            i = orden[pos]
            M,N = sorted([pesos[x] for x in R[i]],reverse=True)[:2]
            if any(abs(i-j)==1 and M<(q-1)*max(pesos[x] for x in R[j])
                   and 0<M-N<max(pesos[x] for x in R[j]) for j in orden[pos+1:]):
                fallos += 1
                break
        else:
            raise AssertionError(orden)
    # Residuos exactos de prefijos al salir del pesado. Incluyen aun el total.
    for rad in (True,False):
        mod = b if rad else q
        ini = {j*mod-k for j in range(q+1) for k in (0,1)}
        largo = a+2 if rad else 2
        fin = {largo*(b-1)+t*(q-b)-k for t in (0,1) for k in (0,1)}
        assert max(fin)+1<T and not ((fin|{v+1 for v in fin}) & ini)
    print("Plano",q,a,"ventanas",ventanas,"largas",largas,"órdenes excluidos",fallos)


if __name__=='__main__':
    assert __debug__
    for q in (2,3):
        marcas(q)
    for q in (11,13,17,19):
        for a in range(4,min(7,(q-1)//2)):
            familia(q,a)
