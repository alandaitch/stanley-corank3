"""Control de RAEX1. Solo bibliotecas estándar."""
from collections import Counter
from math import gcd


def rectangulo(ancho,alto):
    return Counter(x+y for x in range(ancho) for y in range(alto))


def techo(x,c):
    return (x+c-1)//c


def periodo(c,b,t,j):
    p = c+1
    w = p+b+t
    r = max(0,j-(b-c))
    m = techo(t-r,c) if r else 1
    bases = [0,1-c+r,1-m*c]
    xfinal = [p,p+b,w]
    alturas = bases.copy()
    marcas = list(zip(xfinal,bases))

    def ordinarios(i,hasta):
        inicio = alturas[i]
        assert inicio<=hasta and (hasta-inicio)%c==0
        marcas.extend((xfinal[i],y) for y in range(inicio+c,hasta+1,c))
        alturas[i] = hasta

    def ial(monto,base):
        n = techo(t-monto,c)
        v = n*c+monto
        ordinarios(1,base+v-c)
        ordinarios(2,base)
        marcas.extend((p+b+monto+k*c,base+n*c-k*c) for k in range(n))
        marcas.append((w,base+v))
        alturas[1:] = base+n*c,base+v

    marcas.extend([(c,p),(p,2*c+1)])
    alturas[0] = 2*c+1
    if j==0:
        marcas.extend([(p+c,1),(p+b,1+c)])
        alturas[1] = 1+c
    elif r:
        ial(r,bases[2])
        ial(c-r,alturas[2]+techo(3*w,c)*c)

    hasta = alturas[0]+techo(max(alturas)+3*w,c)*c
    ordinarios(0,hasta)
    for _ in range(c-1):
        alturas[0] += p
        marcas.append((p,alturas[0]))
    h = techo(max(alturas)+5*w,c)*c
    for i in range(3):
        ordinarios(i,bases[i]+h+techo(3*w,c)*c)
    assert len(marcas)==len(set(marcas))
    marcas = set(marcas)
    tipos = [0]*p+[1]*b+[2]*t
    q = Counter()
    edades = [10*w]*(w+1)
    for y in range(h+w,min(bases),-1):
        for x in range(w,0,-1):
            e = 0 if (x,y) in marcas else 1+min(edades[x],edades[x-1])
            edades[x-1] = e
            base = bases[tipos[x-1]]
            if base<y<=base+h:
                assert 0<=e<=c+t-2
                q[e] += 1
    assert sum(q.values())==w*h
    assert all(q[i]==(i+1)*q[0] for i in range(c))
    rp = rectangulo(p,c)
    ref = rp+rectangulo(b,c)+rectangulo(t,c)
    ref = Counter({i:a*(h//c) for i,a in ref.items()})
    ref.subtract(rp)
    ref.update(range(c,2*c))
    ref[c+j] += 1
    ref.update({i:c-1 for i in range(c,2*c+1)})
    if r:
        for y in (r,c-r):
            ref.update(rectangulo(t,y))
            ref.subtract(rectangulo(b,y))
        ref.subtract(rectangulo(t,c))
        ref.update(rectangulo(b,c))
    assert ref==q,(c,b,t,j,ref-q,q-ref)
    return w*h


if __name__=='__main__':
    n = ncomun = celdas = 0
    for c in range(2,9):
        for b in range(c+2,2*c+1):
            for t in range(b,2*c+4):
                if gcd(t,c)==1:
                    continue
                for j in [0,*range(b-c,c)]:
                    celdas += periodo(c,b,t,j)
                    n += 1
                    ncomun += gcd(c,b,t)>1
    print('2 <= c <= 8, c+2 <= b <= 2c, b <= t <= 2c+3')
    print('Ciclos con gcd(c,t)>1',n)
    print('De ellos, ciclos con gcd(c,b,t)>1',ncomun)
    print('Celdas en los ciclos',celdas)
