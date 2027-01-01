"""Número mínimo de solapes en presencia de ternas, por barrido exacto."""
from math import comb


def costes(n):
    # Un bit por pareja (cantidad de ternas, coste). Cada una añade a lo sumo tres.
    W=3*comb(n-1,2)+1
    capas={0:1}
    for d in range(n-2,-1,-1):
        nuevos={}
        for x in range(1<<d):
            pasos=x.bit_count()
            sitios=x|(x<<1)
            dobles=2*pasos-sitios.bit_count()
            alcanzados=0
            for y,h in capas.items():
                if y&(y>>1)&x:
                    continue
                alcanzados|=h<<((y&sitios).bit_count())
            nuevos[x]=alcanzados<<(pasos*W+dobles)
        capas=nuevos
    for t in range(comb(n,2)//3+1):
        b=(capas[0]>>(W*t))&((1<<W)-1)
        if b:
            yield t,(b&-b).bit_length()-1


def pares(n):
    for x in range(1<<(n-2)):
        H0=n-1-(x|(x<<1)).bit_count()
        r=2-(x&1)-(x>>(n-3))
        for y in range(1<<(n-3)):
            H1=n-2-(x|y|(y<<1)).bit_count()
            c1=x.bit_count()+2*y.bit_count()+H1-(n-2)
            assert y.bit_count()<=H0-r+c1


def nivel(m):
    return [(i,j,m-i-j) for i in range(m+1) for j in range(m-i+1)]


def sube(v,i):
    return tuple(x+(k==i) for k,x in enumerate(v))


def construccion(n):
    m=n-3
    mu=(comb(n-1,2)+2)//3
    ceros=[v for v in nivel(m) if (v[0]-v[1])%3==0]
    unos=[v for v in nivel(m) if (v[0]-v[1])%3==1]
    assert len(ceros)==mu
    vertices=[v for v in nivel(m) if v.count(0)==2]
    if n%3:
        extra=[v for v in vertices if v not in ceros]
        opuesto=next(v for v in extra if v not in unos)
        extra.extend(v for v in unos if v.count(0)==1 and v[opuesto.index(m)]==0)
        B=ceros
    else:
        extra=vertices+[v for v in ceros if v.count(0)==1 and v[0]==0]
        B=unos
    assert len(B)+len(extra)>=comb(n,2)//3
    M=set(B)
    puntos={sube(v,i) for v in B for i in range(3)}
    assert len(puntos)==3*len(B)
    prohibidos=[{sube(v,i) for i in range(3)} for v in nivel(m-1)]
    for v in extra[:comb(n,2)//3-len(B)]:
        M.add(v)
        puntos.update(sube(v,i) for i in range(3))
        assert not any(P<=M for P in prohibidos)
        t=len(M)
        if t>mu:
            s=t-mu
            c=3*t-len(puntos)
            assert c==(2*s-min(2,s) if n%3 else 2*(s+1)-min(3,s+1))
            yield t,c


for n in range(6,16):
    if n<=13: pares(n)
    datos=dict(costes(n))
    for t,c in datos.items():
        A=comb(n,2)-3*t
        assert 2*c>=n-4-A and 5*c>=3*(n-6-A)
    if n>=8:
        assert dict(construccion(n))=={t:c for t,c in datos.items() if c}
    print('masa',n,'máximo sin solapes',max(t for t,c in datos.items() if c==0),
          'mínimos positivos',[(t,c) for t,c in datos.items() if c])

print('perfiles con solapes construidos de n=8 a n=80',sum(1 for n in range(8,81) for _ in construccion(n)))
