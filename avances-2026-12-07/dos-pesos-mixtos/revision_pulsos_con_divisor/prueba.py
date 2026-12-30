"""Control independiente de PDI1 con reservas ajustadas y contactos entre todos los pasos."""
from collections import Counter
from itertools import combinations


def pdi(c, B, forma, parcial):
    K, b = sum(B), max(B)
    assert K % c == 0 and B[:2] == [1, b]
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
    neg = [j for j in range(c, b) for _ in range(gamma[j])]
    M = (2*len(neg)+2) if parcial else 4*K**4
    sobre = K*len(bandas) + M*c*(c-1)//2
    f = c-sobre % c
    perdida = (sobre+f)//c
    ajuste = {j: K*(perdida-M*(c-1-j))-gamma[j] for j in range(1,c)}
    A = [j for j in ajuste for _ in range(ajuste[j])]
    D = [j for j in ajuste for _ in range(-ajuste[j])]
    H = max(2+2*(len(A)+len(D)), M+1)
    R = H+perdida
    for i in B:
        for cs, veces in [(c,K*R), (1,1), (u+42,1)]:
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

    def pulso(h,j,pos):
        for t in range(2*h):
            l = set(range(j+1,K)) if t in [0,h] else set()
            if t in [h-1,h]:
                l.add(j)
            for i in range(1,j+1):
                if (t in [2*h-i,2*h-1] if pos else (t in [h-i-1,h] or (i,t)==(1,h-1))):
                    l.add(j-i)
            row(l)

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
    ordinaria(b)
    for j in neg:
        pulso(b,j,False)
    for _ in range(M-2-2*len(neg)):
        ordinaria(b)
    for i in range(1,c):
        for _ in range(M):
            ordinaria(b+i)
    for _ in range(f):
        ordinaria(1)
    for j in sorted(A,reverse=True):
        pulso(c,j,True)
    ordinaria(c)
    for j in D:
        pulso(c,j,False)
    for _ in range(H-1-2*(len(A)+len(D))):
        ordinaria(c)
    for i in range(1,len(B)):
        for _ in range(c*(R-M*(i==1))):
            dividida(B[i],[c]*(K//c))
    ordinaria(b)
    for h in [1,u+42]:
        dividida(h,B)
    assert alto == K*R*c + u*E + 1+u+42
    assert v==q,(c,B,forma,v-q,q-v)
    return Counter(tableros=1, celdas=sum(q.values()), pulsos_positivos=len(A),
                   pulsos_negativos=len(D)+len(neg), M_original=int(not parcial))


if __name__ == '__main__':
    assert __debug__
    res = Counter()
    for c,B in [(2,[1,3]),(2,[1,5]),(3,[1,2,1,1,1]),(3,[1,4,1]),(4,[1,5,2]),
                (2,[1,6,1,2]),(3,[1,5,3]),(5,[1,2,2,2,1,1,1])]:
        for forma in range(3):
            res.update(pdi(c,B,forma,True))
    res.update(pdi(2,[1,3],0,False))
    for i in sorted(res):
        print(i,res[i])
    print('Sin diferencias.')
