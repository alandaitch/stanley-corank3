"""Control independiente de RPP1 con reservas ajustadas y contactos entre todos los pasos."""
from collections import Counter
from itertools import combinations


def rpp(c, B, n, forma):
    K, b = sum(B), max(B)
    W = sum(B[:n])
    assert W % c == 0 and B[0] == 1 and W >= 2*c
    P, V = K-W, W-c
    assert P > 0 and (b <= c+1 or V >= b)
    a = max(b,c)-1
    # Formas del exterior sobre un centro no simple o sin él.
    E = int(forma != 0)
    u = 2*K+19
    bandas, lineas = [], []
    if E:
        grupos = [B] if forma == 1 else [B[:2]]+[[x] for x in B[2:]]
        bandas = [(u, list(map(sum, grupos)))]
        lineas = [[u]+g for g in grupos]
    for i, j in combinations(range(len(B)), 2):
        if forma == 1 or (forma == 2 and j == 1):
            continue
        bandas.append((0, [B[i]+B[j]]))
        lineas.append([B[i], B[j]])
    gamma = Counter()
    q = Counter()
    for g in lineas:
        ext = g[1:] if g[0] == u else g
        for j in range(sum(g)-1):
            q[j] += sum(g)-1-j - sum(max(i-1-j, 0) for i in g)
            gamma[j] += sum(max(i-1-j, 0) for i in ext)
    neg = [j for j in range(c,b-1) for _ in range(gamma[j]+P+2*K)]
    M = 2*W*((2*len(neg)+2*W)//(2*W)) if neg else 0
    beta = V*M
    T = M*(c*b+c*(c-1)//2)
    lam = max(beta, W*((K*len(bandas)+3*a+W*c-1)//(W*c)))
    f = lam*c-K*len(bandas)-3*a
    Z = K*lam+beta*(c-1)//2
    ajuste = {j: Z-beta*(c-1-j)-gamma[j]-(P+2*K)*(j<a) for j in range(1,c)}
    A = [j for j in ajuste for _ in range(ajuste[j])]
    D = [j for j in ajuste for _ in range(-ajuste[j])]
    H = 2+2*(len(A)+len(D))
    R = beta+lam+Z+H*W+T
    assert R % W == 0
    for i in B:
        for cs, veces in [(c,R), (1,1), (u+42,1)]:
            for x in range(i):
                for y in range(cs):
                    q[x+y] += veces
    alto = 0
    age = [10**9]*K
    v = Counter()
    def row(l):
        nonlocal alto
        alto += 1
        fin=10**9
        for x in range(K-1,-1,-1):
            fin = 0 if x in l else min(fin, age[x])+1
            age[x] = fin
            v[fin] += 1

    def ordinaria(h):
        row(range(K))
        for _ in range(h-1):
            row(())

    def dividida(h, w):
        row({sum(w[:i])-1 for i in range(1,len(w)+1)})
        for _ in range(h-1):
            row(())

    def pulso(h,j,pos,width):
        for t in range(2*h):
            l = set(range(j+1,width)) if t in [0,h] else set()
            if t in [h-1,h]:
                l.add(j)
            for i in range(1,j+1):
                if (t in [2*h-i,2*h-1] if pos else (t in [h-i-1,h] or (i,t)==(1,h-1))):
                    l.add(j-i)
            yield l

    # Escalera. Sus celdas son todas marcas.
    v[0] = sum(a*b for a,b in combinations(B,2))
    for h, g in bandas:
        for y in range(K+h-1,-1,-1):
            l = set(range(K-sum(g)))
            x = len(l)
            for w in g:
                l.update(x+i for i in range(w) if i+y>=w+h-2)
                x += w
            row(l)
    def ordinar(h,w):
        for i in range(h):
            yield set() if i else set(range(w))

    def uno():
        for j in sorted(A,reverse=True):
            yield from pulso(c,j,True,W)
        yield from ordinar(c,W)
        for j in D:
            yield from pulso(c,j,False,W)
        yield from ordinar(c,W)

    def dos():
        if not M:
            return
        yield from ordinar(b,V)
        for j in neg:
            yield from pulso(b,j,False,V)
        for _ in range(M-1-2*len(neg)):
            yield from ordinar(b,V)
        for j in range(b+1,b+c):
            for _ in range(M):
                yield from ordinar(j,V)

    conservadas={sum(B[n:i])-1 for i in range(n+1,len(B)+1)}
    for _ in range(f):
        ordinaria(1)
    for i in range(a):
        row(range(W if i else K))
    for y,l in enumerate(uno()):
        row(l if y%c else l|{W+x for x in conservadas})
    ordinaria(a)
    for y,l in enumerate(dos()):
        m={P+c+x for x in l}|{P+c-1}
        row(m if y%c else m|conservadas)
    quedan = [R]*n+[lam]*(len(B)-n)
    quedan[0]-=Z+H*W+T
    quedan[B.index(b)]-=beta
    y=0
    cortes={P+c*i-1 for i in range(1,W//c+1)}
    for i,w in enumerate(B):
        assert quedan[i]>=0 and quedan[i]%W==0
        for _ in range(quedan[i]//(W//c)):
            for j in range(w):
                m = cortes if j==0 else set()
                row(m if y%c else m|conservadas)
                y+=1
    assert H*c+T+y==(R-lam)*c
    ordinaria(a)
    for h in [1,u+42]:
        dividida(h,B)
    assert alto == R*c + u*E + 1+u+42
    assert v==q,(c,B,forma,v-q,q-v)
    return Counter(tableros=1, celdas=sum(q.values()), pulsos_altos=len(neg),
                   pulsos_bajos=len(A)+len(D), tramo_dos=int(T>0))


if __name__ == '__main__':
    assert __debug__
    res = Counter()
    for c,B,n in [(2,[1,3,1],2),(3,[1,2,1,2,2,2],4),(3,[1,1,2,2,4],4),
                   (4,[1,5,2,3,1],3),(2,[1,4,1,1],3),(2,[1,3,2,4],3)]:
        for forma in range(3):
            res.update(rpp(c,B,n,forma))
    for i in sorted(res):
        print(i,res[i])
    print('Sin diferencias.')
