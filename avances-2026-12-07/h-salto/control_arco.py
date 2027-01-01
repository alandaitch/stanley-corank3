"""Control de arcos sobre incidencias reales. Un núcleo y tope de tiempo.
7 de diciembre de 2026. Codex, a pedido de Alan Daitch.
Ningún humano revisó este código.
"""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb
import signal


def exigir(ok, *contexto):
    if not ok:
        raise ArithmeticError(contexto)


def pg(p):
    # Coordenadas homogéneas en F_p para p primo o F_2[X]/(X²+X+1) para p=4.
    def add(x, y):
        return x ^ y if p == 4 else (x+y) % p

    def mul(x, y):
        if p != 4:
            return (x*y) % p
        a = (x << 1) ^ (7 if x >= 2 else 0)
        return (x if y & 1 else 0) ^ (a if y & 2 else 0)

    def dot(v, z):
        a, b, c = (mul(x,y) for x,y in zip(v,z))
        return add(add(a,b),c)

    P = [(1,x,y) for x,y in product(range(p), repeat=2)]
    P += [(0,1,y) for y in range(p)] + [(0,0,1)]
    L = [frozenset(v for v in P if dot(v,z)==0) for z in P]
    arc = [(1,x,mul(x,x)) for x in range(p)] + [(0,0,1)]
    if p in (2,4):
        arc.append((0,1,0))
    return P, L, arc


def binario(d):
    P = list(range(1,2**d))
    L = set(frozenset((x,y,x^y)) for x,y in combinations(P,2))
    arc = [x for x in P if x >= 2**(d-1)]
    return P, list(L), arc


def ag(p, d):
    P = list(product(range(p), repeat=d))
    L = {frozenset(tuple((a+i*(b-a))%p for a,b in zip(x,y)) for i in range(p))
         for x,y in combinations(P,2)}
    arc = list(product(range(2),repeat=d)) if p == 3 else [(x,x*x%p) for x in range(p)]
    return P, list(L), arc


def comprobar_espacio(P,L,arc):
    q = len(L[0])-1
    t = (len(P)-1)//q
    exigir(all(len(F)==q+1 for F in L) and len(P)==t*q+1, 'uniformidad')
    pares = Counter(frozenset(e) for F in L for e in combinations(F,2))
    exigir(len(pares)==comb(len(P),2) and set(pares.values())=={1}, 'pares')
    exigir(all(len(F.intersection(arc))<=2 for F in L), 'arco')
    return q,t


def cadenas(W,ls):
    # D' con un retiro por etiqueta y dos para la primera.
    K = max(ls)
    k = W-K
    resto = sorted(ls,reverse=True)[1:]
    R = [sum(max(0,z-1-i) for z in resto) for i in range(1,max(resto)-1)]
    need = R.copy()
    libres = list(range(1,k)) + [k]*K
    salida = []
    while any(need):
        p = len(need)
        exigir(len(libres)>p, 'filas',W,K,p)
        oferta = [min(k, libres[-1-p]+p-i) for i in range(1,p+1)]
        n = next((i for i in range(p) if need[i] < oferta[i]),p)
        pagado = oferta[:n]+[a for a in need[n:] if a]
        if n:
            del libres[-n-1:]
        for i in range(n,p):
            if need[i]:
                for _ in range(2 if i==0 else 1):
                    libres.remove(next(x for x in libres if x>=need[i]))
        need = [need[i]-oferta[i] for i in range(n)]
        exigir(all(a>b or a==b==k for a,b in zip(pagado,pagado[1:])), 'cadena')
        salida.append(pagado)
    for i,a in enumerate(R):
        exigir(sum(v[i] for v in salida if len(v)>i)==a,'demanda',i)
    return k,salida


def base(W,ls,q,limite):
    k,C = cadenas(W,ls)
    marcas = [1+len(c) for c in C]
    # El índice cero, si vive, se coloca último.
    fila = [(i,marcas[i]) for i in range(1,len(C))]
    fila += [(None,1)]*(W-1-sum(marcas))
    if C:
        fila.append((0,marcas[0]))
    G = set()
    for s in range(1,k+1):
        pi = [a for _,a in fila]
        exigir(sum(pi)==W-s and len(pi)>=2 and pi[-1]>=limite,'piso',W,s,pi)
        previo = 0
        for l in accumulate(pi[:-1]):
            G.update((x,y,s-1) for x in range(W-s-l) for y in range(previo,l))
            previo=l
        if s == k:
            break
        afectados = [z for z,(i,_) in enumerate(fila) if i is not None and s in C[i]]
        if not afectados:
            fila.remove((None,1))
            continue
        nueva = []
        for z,(i,a) in enumerate(fila):
            if z not in afectados:
                nueva.append((i,a))
            else:
                nueva.append((i if a>2 else None, a-1))
                if z != afectados[-1]:
                    nueva.append((None,1))
        fila = nueva
    return G


def controlar(G, pesos,L):
    n = sum(pesos.values())
    hist = Counter()
    for x,y,z in G:
        exigir((not x or (x-1,y,z) in G) and (not y or (x,y-1,z) in G)
                and (not z or (x,y,z-1) in G), 'cierre',x,y,z)
        j = x+y+z
        exigir(j<=n-3 and (j==n-3 or (x+1,y,z) in G or (x,y+1,z) in G
                           or (x,y,z+1) in G), 'pureza',x,y,z,n)
        hist[j] += 1
    # Numerador por rectas sobre la restricción realmente presente en este paso.
    masas,grados = Counter(), Counter()
    for F in L:
        S = F.intersection(pesos)
        if len(S)>=2:
            masas[sum(pesos[x] for x in S)] += 1
            grados.update(S)
    esperado = Counter({0:1})
    for m,c in masas.items():
        esperado[n-m] -= c
    for x,j in grados.items():
        esperado[n-pesos[x]] += j-1
    for d in range(n-2):
        observado = hist[d]-3*hist[d-1]+3*hist[d-2]-hist[d-3]
        exigir(observado==esperado[d],'h',d,observado,esperado[d])


def ensayo(P,L,arc,r,w,a,tot):
    A = arc[:r]
    q,t = comprobar_espacio(P,L,A)
    Q = set(P).difference(A)
    W = len(Q)
    ls = [len(F & Q) for F in L if len(F & Q)>=2]
    pesos = dict.fromkeys(Q,w)
    if max(ls)==W:
        exigir((q,t,r)==(2,3,4),'colineal')
        G = set()
        tot['colineal'] += 1
    else:
        K = max(ls)
        l = max(1,q-1 if r<=t else q-2)
        if q>=3 and r<=t:
            R = sum(max(0,z-q+1) for z in ls)-max(0,K-q+1)
            exigir(R>=2*len(L)-r*t-2>=W-K,'cota',q,t,r,R)
        simple = base(W,ls,q,l)
        G = {(x*w+i,y*w+j,z*w+k) for x,y,z in simple for i,j,k in product(range(w),repeat=3)}
        controlar(G,pesos,L)
        tot['fondos'] += 1
        tot['monomios_fondo'] += len(G)
    for j,p in enumerate(A):
        clases = [(q-1)*w+(a[i] if i<j else 0) for i in range(r-1)] + [q*w]*(t-r+1)
        reales = [sum(pesos.get(z,0) for z in F) for F in L if p in F]
        exigir(sorted(clases)==sorted(reales),'clases',p,clases,reales)
        M = sum(pesos.values())
        B = {(y,z) for c in accumulate(clases[:-1]) for y in range(M-c) for z in range(c)}
        exigir(all((y,z) in B for x,y,z in G if x==0),'pared',q,t,r,j)
        G = {(x+a[j],y,z) for x,y,z in G} | {(x,y,z) for x in range(a[j]) for y,z in B}
        pesos[p]=a[j]
        controlar(G,pesos,L)
        tot['pegados'] += 1
        tot['monomios_pegados'] += len(G)
    tot['finales'] += 1


def main():
    signal.alarm(100)
    tot=Counter()
    casos = [(f'PG2_{p}',pg(p)) for p in (2,3,4,5)]
    casos += [('F2_4',binario(4)),('F2_5',binario(5)),('AG2_3',ag(3,2)),
              ('AG3_3',ag(3,3)),('AG2_5',ag(5,2))]
    for nombre,(P,L,A) in casos:
        q,t = comprobar_espacio(P,L,A)
        print(nombre,len(P),q,t,len(A),flush=True)
        for r in sorted({1,2,3,len(A)-1,len(A)}):
            for w in (1,2):
                a = [1+(i*3+w)%5 for i in range(r)]
                ensayo(P,L,A,r,w,a,tot)
    print(dict(tot))


if __name__ == '__main__':
    main()
