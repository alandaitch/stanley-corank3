"""Proyección por rayos. PRYX1–2. Python 3.12 con aserciones activas."""
from collections import Counter
from random import Random


def dos(q,a,b):
    """Giro de dos rectas, §2. Sitios con primeras dos coordenadas en P(q,a+b)."""
    s = a+b
    if a>b:
        a,b = b,a
    if q*a<=s:
        return [(i*a,q*s-i*a-j*b,j*b)
                for i in range(1,q+1) for j in range(1,q+1) if i+j<2*q]
    if (q*a)//s*s<(q-1)*a:
        a,b = b,a
    assert (q-1)*a<=q*a//s*s<=q*a
    P = []
    for i in range(1,q+1):
        for j in range(1,q+1):
            z = q*s-i*a-j*b
            if not z:
                continue
            if i==q:
                P.append(((q-1)*a+j*b,a,z))
            else:
                P.append((i*a,j*b,z))
    return P


def agregar(P,q,D,C,stats):
    """Los sitios usan exponentes aumentados en uno."""
    assert D>0 and C>0 and D>=(q-2)*C
    N = q*(D+C)
    R = [(x,y,z+q*C) for x,y,z in P]
    viejas = [(j*D,(q-j)*D) for j in range(1,q)]
    for t in range(q):
        M = q*D+t*C
        E = []
        for j in range(1,q):
            d = q-j
            E.append((j*D,d*D+min(t,d)*C))
            if t>=d:
                E.append((j*D+(t-d+1)*C,d*D+(d-1)*C))
        limpias = []
        for x,y in E:
            if limpias and limpias[-1][0]==x:
                assert limpias[-1][1]>y and t==q-1 and D==(q-2)*C
                stats['supresiones'] += 1
                continue
            limpias.append((x,y))
        assert all(any(u>=x and v>=y for u,v in limpias) for x,y in viejas)
        saltos = Counter()
        a,b = 0,M
        for x,y in limpias+[(M,0)]:
            assert x>a and y<b
            saltos[M-a-y] += 1
            a,b = x,y
            if y:
                if x+y<M:
                    assert (x,y) in viejas
                    saltos[M-x-y] -= 1
                    stats['heredadas'] += 1
                else:
                    assert x+y==M
                    R.append((x,y,N-M))
        esperado = Counter({D:q})
        if t:
            esperado[t*C] += 1
        assert saltos==esperado
        viejas = limpias
        stats['filas'] += 1
    return R


def verificar(q,pesos,P):
    """Numerador completo por barrido de la unión de cajas."""
    S = sum(pesos)
    N = q*S
    k = (len(pesos)-1)*(q*q-1)
    assert len(set(P))==len(P)==k
    for x,y,z in P:
        assert min(x,y,z)>0 and x+y+z==N
        assert (x+S-1)//S+(y+S-1)//S<=q
    previsto = Counter({0:1,N:-k})
    previsto[N-S] -= q*q
    for a in pesos:
        previsto[N-q*a] -= 1
        previsto[N-a] += q*q
    obtenido = Counter()
    anterior = 0
    for superior in sorted({z for _,_,z in P}):
        alto = 0
        for x,y in sorted(((x,y) for x,y,z in P if z>=superior),reverse=True):
            if y>alto:
                for h,s in [(anterior,1),(superior,-1)]:
                    obtenido[h+alto] += s
                    obtenido[h+alto+x] -= s
                    obtenido[h+y] -= s
                    obtenido[h+y+x] += s
                alto = y
        anterior = superior
    assert previsto==obtenido


def construir(q,pesos,stats):
    assert q>=2 and 2<=len(pesos)<=q+1 and min(pesos)>0
    P = dos(q,*pesos[:2])
    for b in range(2,len(pesos)+1):
        if b>=3:
            P = agregar(P,q,sum(pesos[:b-1]),pesos[b-1],stats)
        verificar(q,pesos[:b],P)
        stats['sistemas'] += 1
        stats['sitios'] += len(P)
    return P


def ensayos():
    rng = Random(161)
    datos = Counter()
    for q in range(2,12):
        for i in range(8):
            if q==2:
                a = [rng.randint(1,40) for _ in range(3)]
            elif i<4:
                C = rng.randint(2,12)
                D = (q-2)*C
                u = rng.randint(1,D-1)
                a = [u,D-u,C]
            else:
                a = [1,q*q+1]
            while len(a)<q+1:
                a.append(rng.randint(1,sum(a)//(q-2)))
            construir(q,a,datos)
    print('Cadenas',sorted(datos.items()))
    datos.clear()
    for q in range(2,29):
        for a in range(1,8):
            for b in range(a,10):
                P = dos(q,a,b)
                assert len(P)==q*q-1
                s = a+b
                assert all((x+s-1)//s+(y+s-1)//s<=q for x,y,z in P)
                datos['pares'] += 1
    print('Giro de entrada',sorted(datos.items()))


if __name__=='__main__':
    ensayos()
