"""Relectura de piezas TSCX y controles de la construcción de separación tres.
Uso con Python 3.10 o posterior y la ruta del certificado como argumento."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from sys import argv

@lru_cache(None)
def determinante(m):
    if not m:
        return 1
    return sum((-1)**j * a * determinante(tuple(r[:j]+r[j+1:] for r in m[1:]))
               for j, a in enumerate(m[0]) if a)

def euclides(a,b):
    if not b:
        return abs(a), (1 if a>=0 else -1), 0
    q,r = divmod(a,b)
    d,x,y = euclides(b,r)
    return d, y, x-q*y

def comprueba(serie):
    n = len(serie)
    d = len(serie[0])
    # Formamos explícitamente una relación de coeficientes estrictamente positivos.
    pos = [0]*n
    for I in combinations(range(n),d+1):
        M = tuple(serie[j] for j in I)
        c = [(-1)**i*determinante(M[:i]+M[i+1:]) for i in range(d+1)]
        if min(c)*max(c) >= 0:
            for j,v in zip(I,c):
                pos[j] += abs(v)
    assert min(pos)>0
    def vector(C):
        return [sum(x*y for x,y in zip(C,V)) for V in zip(*serie)]
    assert vector(pos)==[0]*d
    # Formamos por Cramer y Bézout una combinación integral para cada vector básico.
    sol = [[0]*n for _ in range(d)]
    divisor = 0
    for I in combinations(range(n),d):
        M = tuple(serie[j] for j in I)
        t = determinante(M)
        if t == 0: continue
        divisor,u,v = euclides(divisor,t)
        for h in range(d):
            row = tuple(int(j==h) for j in range(d))
            sol[h] = [a*u for a in sol[h]]
            for i,j in enumerate(I):
                sol[h][j] += v*determinante(M[:i]+(row,)+M[i+1:])
        if divisor == 1:
            break
    assert divisor==1
    # Reemplazo por coeficientes no negativos y comprobación directa de ambas polaridades.
    for h,C in enumerate(sol):
        for signo in (-1,1):
            k = max(-(signo*x//a) for x,a in zip(C,pos))
            P = [signo*x+k*a for x,a in zip(C,pos)]
            assert min(P)>=0
            assert vector(P)==[signo*int(i==h) for i in range(d)]
    return 2*d

def piezas(ruta):
    series = defaultdict(list)
    tamanos = usos = num = 0
    with open(ruta,encoding='ascii') as f:
        for linea in f:
            bb,uu,gg,*mascaras = linea.split()
            b,u,g = map(int,[bb,uu,gg])
            a = min(3,u)
            B = b+1
            H = len(mascaras)
            W = b+u
            assert H%3==0 and H
            topes = (u-1,W-1,W+g-1)
            marcas = {(x,H+2) for x in topes}
            marcas.update((W+g-1,y) for y in range(2,H,3))
            for y,s in enumerate(mascaras):
                v = int(s,16)
                assert 0<=v<1<<W
                marcas.update((x,y) for x in range(W) if v>>x&1)
            dif = [0]*(B+1)
            for x,y in product(range(W),range(H)):
                # Distancias a todas las marcas alcanzables en una envoltura explícita.
                edad = min(i+j-x-y for i,j in marcas if i>=x and j>=y)
                normal = next(t for t in topes if t>=x)-x+2-y%3
                assert 0<=edad<=B and (y or edad==normal)
                dif[edad]+=1
                dif[normal]-=1
            assert sum(dif)==0 and all(dif[i]==(i+1)*dif[0] for i in range(a))
            series[b,u,g].append(tuple(dif[:1]+dif[a:B]))
            tamanos += H*W
            num += 1
    assert set(series)=={(b,u,g) for b in (4,5) for u in range(1,b+1)
                        for g in range(max(4,u),b+1)}
    for key in sorted(series):
        V = series[key]
        m = comprueba(V)
        print("Terna",*key,"piezas",len(V),"generadores con signo",m)
        usos += m
    print("Periodicidad",num,"celdas",tamanos,"generadores con signo",usos)

def partes(n,a,b):
    for i in range(n//a+1):
        if (n-i*a)%b == 0:
            return [a]*i+[b]*((n-i*a)//b)
    raise AssertionError((n,a,b))

def relleno(S,x,y,w,h,B):
    if w>=6:
        for t in partes(w,3,4):
            relleno(S,x,y,t,h,B)
            x += t
        return
    par = {3:(3,4),4:(3,5),5:((3,4) if B==6 else (4,4))}[w]
    for n in partes(h,*par):
        assert w+n<=B+2 or sorted((w,n))==[4,5]
        S.add((x+w-1,y+n-1))
        if sorted((w,n))==[4,5]:
            S.add((x+2,y+2))
        y += n

def edades(S,altos):
    cuenta = Counter()
    derecha = {}
    for x in reversed(range(len(altos))):
        arriba = {}
        for y in reversed(range(altos[x])):
            z = 0 if (x,y) in S else 1+min(derecha.get(y,10**7),arriba.get(y+1,10**7))
            assert z<10**7
            cuenta[z] += 1
            arriba[y] = z
        derecha = arriba
    assert cuenta[0]==len(S)
    return cuenta

def adicionales():
    casos = area = 0
    for pesos in combinations_with_replacement((3,4,5),6):
        b = max(pesos)
        if pesos[-2]<4:continue
        K = sum(pesos)
        B = b+1
        for d in (0,1,2,3,4,5,17,301):
            # Variación del grupo, su complemento se deja como segundo grupo si d>=3.
            for p in range(1,7):
                if d==0 and p==1:continue
                S = set()
                G = [pesos[:p]]
                if d>=3 and p<6:G.append(pesos[p:])
                def grupo(x,y,partes,l,H):
                    for t in partes:
                        y0 = l-x-t+1
                        assert y0>=2
                        S.add((x+t-1,y+y0))
                        relleno(S,x,y+y0+1,t,H-y0-1,B)
                        x += t
                y = 0
                if d>=3:
                    x=0
                    H=K+20+d
                    for g in G:
                        w=sum(g)
                        grupo(x,0,g,w+d-2+x,H)
                        x+=w
                    y += H
                else:
                    l=sum(G[0])+d-2
                    if l>B:
                        V=max(3,l-B)
                        if V==5:V=6
                        assert l-1>=V and K-V>=5
                        H=4*((K+23)//4)
                        relleno(S,0,0,K-V,H,B)
                        grupo(K-V,0,partes(V,3,4),l+K-V,H)
                        y+=H
                    if d:
                        S.update(((2,y+2),(2+d,y+2)))
                        relleno(S,0,y+3,3+d,12,B)
                        relleno(S,3+d,y,K-3-d,15,B)
                        y+=15
                # Se agrega una banda bajo la escalera y se llena cada columna hasta su cima.
                x=0
                alturas=[]
                for i,t in enumerate(pesos):
                    h=8+sum(pesos[i+1:])
                    relleno(S,x,y,t,h,B)
                    x+=t
                    alturas+=[y+h]*t
                q=edades(S,alturas)
                esperado=Counter()
                for g in G:
                    suma=0
                    for t in g+(d,):
                        esperado.update(i+j for i in range(suma) for j in range(t))
                        suma+=t
                for j in (1,2):
                    assert (j+1)*q[0]-q[j]==(j+1)*esperado[0]-esperado[j]
                assert all(q[j]==esperado[j] for j in set(q)|set(esperado) if j>B)
                casos+=1
                area+=sum(alturas)
    print("Parte manual",casos,"celdas",area)

if __name__=="__main__":
    piezas(argv[1])
    adicionales()
