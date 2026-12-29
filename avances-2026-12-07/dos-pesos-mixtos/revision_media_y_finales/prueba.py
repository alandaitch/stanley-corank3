"""Prueba independiente con múltiplos enteros de las medias."""
from collections import Counter
from bisect import bisect_left
from itertools import product,accumulate
from random import Random
from sys import version_info

rnd = Random(161488)
datos = Counter()

def ensayo(A,K,Delta,b,D,ws,filas,pares):
    # ws contiene solo los pesos acotados, el libre no interviene en las palabras.
    d = Delta+K
    U = b+d
    p = d+K
    R = 3*d+K+A
    assert b >= 2*A+4*d+2*K
    assert min(ws)>=b and max(ws)<=b+Delta
    S = D
    cortes = []
    anterior = None
    for m,(aportes,reserva,ordinarios) in enumerate(filas):
        assert len(aportes) == m and all(0 <= h <= K for h in aportes)
        assert 0 <= reserva <= min(A,K)
        assert all(0<x<=A for x in ordinarios)
        assert D == sum(aportes)+sum(ordinarios)+reserva
        if m:
            S += ws[m-1]
            assert aportes[-1] == anterior
        elif pares:
            anterior = reserva
            continue
        activos = list(zip(range(m),[x+y for x,y in zip(ws,aportes)]))
        tau = S-m*U
        g = S-reserva
        bloques = [(-1,reserva)] if reserva else []
        cola = [(-1,x) for x in ordinarios]
        media = False
        if not m:
            bloques += cola
        elif pares and m==1:
            anterior = reserva
            continue
        elif tau >= p:
            # En la lectura del extremo alto los centros bajos se leerán al revés.
            bajo = []
            for pos,i in enumerate(range(m-1,-1,-2)):
                while sum(x for _,x in bajo)<pos*U-A+1:
                    bajo.append(cola.pop())
                assert pos*U-A+1 <= sum(x for _,x in bajo) <= pos*U
                bajo.append(activos[i])
            for pos,i in enumerate(range(m-2,-1,-2),1):
                meta = pos*U+p
                while sum(x for _,x in bloques)+activos[i][1] < meta:
                    bloques.append(cola.pop())
                bloques.append(activos[i])
                assert meta <= sum(x for _,x in bloques) < meta+A
            bloques += cola+bajo[::-1]
            datos['iniciales'] += 1
            media = m<len(ws) and tau+ws[m]-U < p
        elif pares and m==2:
            bloques += cola+sorted(activos,key=lambda i:-i[1])
            media = True
            datos['entrada posterior'] += 1
        elif m==1:
            bloques += cola+activos
            media = True
            datos['primera posterior sin iniciales'] += 1
        else:
            media = True
            omega = ws[m-1]+anterior
            # N/m(m-1) da el valor centrado z.
            den = m*(m-1)
            N = max((m-1)*g,m*(S-ws[m-1]-anterior-reserva))
            assert N-(m-1)*g == max(g-m*omega,0)
            final = []
            if N > (m-1)*g:
                final.append(activos.pop())
                datos['se aparta el entrante'] += 1
            else:
                datos['se centra todo'] += 1
            pos,neg = [],[]
            for i,x in cola+activos:
                y = den*x-(i>=0)*N
                (pos if y>=0 else neg).append((y,i,x))
            e = 0
            while pos or neg:
                lista = pos if pos and (not neg or e<N-den*b) else neg
                y,i,x = lista.pop()
                bloques.append((i,x))
                e += y
                assert 0<=e<=N-den*b+max(den*A,den*U-N)
                if i>=0:
                    assert e<=den*(d+A)
            assert e==0
            bloques += final
        assert sum(x for _,x in bloques) == S
        assert sorted(i for i,_ in bloques if i>=0) == list(range(m))
        if reserva:
            assert bloques[0] == (-1,reserva)
        if media:
            suma = k = 0
            for i,x in bloques:
                k += i>=0
                suma += x
                # Centrar en la media efectiva, sin división.
                assert 0<=m*(suma-reserva)-k*g<=m*R
                datos['cortes respecto de la media'] += 1
        if m>=2 and tau<p and not (pares and m==2):
            old = S-ws[m-1]-anterior
            suma = k = 0
            for i,x in bloques:
                if i>=0:
                    assert (m-1)*suma >= k*old
                    assert (m-1)*(suma+x-ws[m-1]+R) <= (k+1)*old
                    k += 1
                    datos['zonas entre lecturas'] += 1
                suma += x
        # Pasar a una misma orientación física.
        if m%2:
            bloques.reverse()
        nuevos = list(accumulate(x for _,x in bloques))[:-1]
        if pares and m==2:
            a,c = ws[:2]
            for x in range(a+D-aportes[1]):
                z = min(a+D-2-x,D-1)
                j = bisect_left(nuevos,x+1)
                assert j<len(nuevos) and nuevos[j]<S-z
                datos['frontera de entrada'] += 1
        else:
            for x in cortes:
                j = bisect_left(nuevos,x)
                assert j<len(nuevos) and nuevos[j]<=x+ws[m-1]
                datos['ventanas'] += 1
        if not nuevos:
            datos['filas sin cortes'] += 1
        cortes,anterior = nuevos,reserva

def correr(A,K,Delta,D,ws,grupos):
    filas = []
    for m,(aportes,reserva) in enumerate(grupos):
        f = D-sum(aportes)-reserva
        assert f>=0
        ordinarios = []
        while f:
            x = rnd.randint(1,min(A,f))
            ordinarios.append(x)
            f -= x
        filas.append((aportes,reserva,ordinarios))
    b = 2*A+4*Delta+6*K
    for pares in (False,True):
        ensayo(A,K,Delta,b,D,ws,filas,pares)

def pequenas():
    for A,K,Delta,D in product((1,2),(1,2),(0,1),range(1,8)):
        b = 2*A+4*Delta+6*K
        for ws in product(range(b,b+Delta+1),repeat=2):
            for i,j,l,h in product(range(1+min(A,K)),range(1+min(A,K)),
                                   range(1+min(A,K)),range(K+1)):
                if max(i+j,j+l+h)>D:
                    continue
                correr(A,K,Delta,D,ws,[([],i),([i],j),([h,j],l)])
                datos['sistemas de tres centros'] += 1

def grandes():
    for _ in range(2100):
        r = rnd.randint(4,19)
        Delta = rnd.randint(0,14)
        K = rnd.randint(1,14)
        A = rnd.randint(1,22)
        b = 2*A+4*Delta+6*K
        ws = [rnd.randint(b,b+Delta) for _ in range(r-1)]
        U = b+Delta+K
        # Colocar la masa una unidad a cada lado del cambio, o sobre él.
        m = rnd.randint(0,r)
        D = m*U-sum(ws[:m])+Delta+2*K+rnd.choice((-1,0,1))
        D = max(D,1)
        grupos = []
        anterior = 0
        for i in range(r):
            resto = D-anterior
            reserva = rnd.randint(0,min(K,A,resto))
            resto -= reserva
            aportes=[]
            for _ in range(i-1):
                h = rnd.randint(0,min(K,resto))
                resto -= h
                aportes.append(h)
            if i:
                aportes.append(anterior)
            grupos.append((aportes,reserva))
            anterior = reserva
        correr(A,K,Delta,D,ws,grupos)
        datos['sistemas mayores'] += 1

if __name__=='__main__':
    print("Python", '.'.join(map(str,version_info[:3])))
    pequenas()
    grandes()
    for name,n in sorted(datos.items()):
        print(name,n)
