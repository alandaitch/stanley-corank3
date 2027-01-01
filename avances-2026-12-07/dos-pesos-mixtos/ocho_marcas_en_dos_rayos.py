"""OMRX1–2. Control con aritmética entera y aserciones activas."""
from collections import Counter
from itertools import combinations, combinations_with_replacement

cuenta = Counter()


def ordenar(w):
    w = sorted(w)
    if len(w) == 2:
        return w
    p = w[-3:]
    for i,j in combinations(range(3),2):
        a,b = p[i],p[j]
        if 2*b<=3*a or b>=2*a:
            return [p[3-i-j]]+w[:-3]+[a,b]
    raise AssertionError


def caso_ordinario(q,a,T):
    return not (a%T and T%a) or T>=(q-2)*a or a>=(q-1)*T


def especial(a,T):
    c = T-a
    assert 0<2*c<=a
    S = a+T
    P = [(T,a),(2*a,T+c),(a,S),(2*a,2*T),(T,2*T+a),
         (2*a,3*T+c),(a,2*S),(2*a-c,4*T)]
    P += [(3*a,4*T)]
    reg = {(i*a,j*T) for i in (3,4) for j in range(1,5)}
    marcas = set(P)|reg
    for l,r,indices in ((0,a,[1,3,4,5,7,8]),(a,T,[1,2,4,5,6,8]),
                       (T,2*a-c,[2,4,6,8]),(2*a-c,2*a,[2,4,6,9])):
        if l==r:
            continue
        y = 0
        for i in indices:
            X,Y = P[i-1]
            assert r<=X and Y>y
            assert min(u+v for u,v in marcas if u>=r and v>y)==X+Y
            y=Y
        assert y==4*T
    return marcas


def franja(q,a,T,modo):
    if modo=='especial':
        assert q==4
        puntos = especial(a,T)
    else:
        puntos = set()
        for t in range(q):
            r = t*a%(a+T)
            u = r if modo=='fases' and r<T else 0
            assert u%a==0
            for j in range(1,q+1):
                v = max(0,u-(j-1)*a)
                puntos.add((j*a,t*T+(v or T)))
    cuenta[modo] += 1
    assert len(puntos)==q*q and (q*a,q*T) in puntos
    if modo!='regular':
        assert all(x>=(-y)%(a+T) for x,y in puntos)
    return puntos


def comprobar(q,w,cruces):
    b = len(w)
    marcas = set()
    esperado = Counter()
    alturas = []
    for i,a in enumerate(w[:-1]):
        T = sum(w[i+1:])
        if not i:
            modo='regular'
        elif caso_ordinario(q,a,T):
            modo='fases'
        else:
            assert i==b-2
            modo='especial'
        puntos = franja(q,a,T,modo)
        marcas.update((len(alturas)+x,y) for x,y in puntos)
        alturas.extend([q*T]*(q*a))
        for u in range(a):
            for v in range(T):
                esperado[u+v] += q*q

    # Distancias reales sobre el tablero completo. Guardar el inicio
    # de cada columna del ideal y su extremo para el cruce de peso cero.
    real = Counter()
    entrada = Counter()
    salida = Counter()
    W = q*sum(w)
    prev = [W]*(W+2)
    for i in reversed(range(len(alturas))):
        col = [W]*(W+2)
        for y in range(alturas[i],0,-1):
            x = i+1
            d = 0 if (x,y) in marcas else 1+min(prev[y],col[y+1])
            col[y] = d
            real[d] += 1
            assert W-x-y-d>=0
            entrada[x+y-2] += 1
            salida[W-2-d] += 1
        prev=col
    assert esperado==real
    cuenta['tableros'] += 1
    cuenta['celdas'] += sum(real.values())
    for c in cruces:
        n = W+c
        ideal = [0]*(n+1)
        for L,k in ((entrada,1),(salida,-1)):
            for z,v in L.items():
                h = z if k==1 else z+c
                ideal[h] += k*v
                ideal[h+1] -= 2*k*v
                ideal[h+2] += k*v
        geom = [0]*(n+1)
        geom[0]=1
        geom[n-sum(w)] -= q*q
        geom[W] += b-1
        for a in w:
            geom[W-q*a] -= 1
            geom[n-a] += q*q
        geom[n] -= q*q*(b-1)
        assert ideal==geom
        cuenta['numeradores'] += 1


def local(q,a,T,modo):
    pts=franja(q,a,T,modo)
    hist = Counter()
    h=q*T
    v=[h+q*a]*(h+2)
    for x in reversed(range(1,q*a+1)):
        for y in reversed(range(1,h+1)):
            v[y] = 0 if (x,y) in pts else min(v[y],v[y+1])+1
            hist[v[y]] += 1
            if modo=='fases' and x==q*a:
                assert v[y]==(-y)%T
    assert hist==Counter({j:q*q*min(j+1,a,T,a+T-1-j) for j in range(a+T-1)})


if __name__=='__main__':
    for a in range(1,13):
        for T in range(1,13):
            for q in range(2,10):
                if caso_ordinario(q,a,T):
                    local(q,a,T,'fases')
    for a in range(2,21):
        for c in range(1,a//2+1):
            local(4,a,a+c,'especial')
    print('Franjas',sorted(cuenta.items()))
    cuenta.clear()
    for b in range(2,6):
        for w in combinations_with_replacement(range(1,7),b):
            comprobar(4,ordenar(w),[0,1,9])
    print('Orden cuatro',sorted(cuenta.items()))
