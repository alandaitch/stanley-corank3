"""Control auxiliar de UMTX1. Solo bibliotecas estándar."""
from collections import Counter
from itertools import accumulate,combinations
from math import gcd


def rectangulo(w,h,k=0):
    return Counter(x+y+k for x in range(w) for y in range(h))


def parche(c,t,anchos,bases,cimas,marcas,ref):
    global piezas,celdas
    extremos = list(accumulate(anchos))
    w = extremos[-1]
    piso,techo = min(bases)-c,max(cimas)+c
    for x,a,b in zip(extremos,bases,cimas):
        marcas.extend((x,y) for y in range(a,piso-c-1,-c))
        marcas.extend((x,y) for y in range(b+c,techo+2*c,c))
    assert all(c<=x<=w for x,y in marcas)
    assert all(max(abs(x-u),abs(y-v),abs(x+y-u-v))>=c
               for (x,y),(u,v) in combinations(marcas,2))
    marcas = set(marcas)
    ixs = [i for i,l in enumerate(anchos) for _ in range(l)]
    edades = [10*w]*(w+1)
    q = Counter()
    for y in range(techo+c,piso-1,-1):
        for x in range(w,0,-1):
            i = ixs[x-1]
            e = 0 if (x,y) in marcas else 1+min(edades[x-1],edades[x])
            edades[x-1] = e
            if y>techo:
                continue
            assert 0<=e<=c+t-2
            if bases[i]<y<=cimas[i]:
                q[e] += 1
            else:
                z = bases[i] if y<=bases[i] else cimas[i]
                assert e == extremos[i]-x+(z-y)%c
    assert q==ref,(c,t,anchos,bases,cimas,q-ref,ref-q)
    piezas += 1
    celdas += w*(techo-piso+1)


def controlar(c,b,t):
    p = c+1
    s = b-p
    rp,rb = rectangulo(p,c),rectangulo(b,c)
    def D(j):
        return Counter(range(c,2*c))+Counter([c+j])

    for h in range(max(1,c-2),c+1):
        for r in range(1,c+1):
            ref = rectangulo(b,c-r,r)+rp+rectangulo(p,r)-D(r-1)
            parche(c,t,[b,p,t],[r,0,h],[c,c+r-1,h],
                   [(b+r,c),(b+p,c+r-1)],ref)

        parche(c,t,[p,b,t],[0,1-c,h+1-c],[2*c+1,c+1,h+1-c],
               [(c,p),(p,2*c+1),(p+c,1),(p+b,c+1)],rp+rp+rb+rb+D(0))
    for j in range(s+1,c):
        r = j-s-1
        m = (t-r+c-1)//c if r else 1
        marcas = [(c,p),(p,2*c+1),(p+b+t,1+r)]
        if r:
            marcas.extend((p+b+r+k*c,1-k*c) for k in range(m))
        else:
            marcas.append((p+b,1))
        ref = rp+rp+D(j)+rectangulo(b,c-r,r)+rectangulo(t,r)
        for _ in range(m):
            ref += rectangulo(t,c)
        parche(c,t,[p,b,t],[0,1-c+r,1-m*c],[2*c+1,1,1+r],marcas,ref)


def reemplazo(c,b):
    global bloques
    s = b-c-1
    ref = rectangulo(b,c)+rectangulo(b,c)+Counter(range(b,b+c-1))
    ref.subtract(range(2*c-1,2*c+s))
    assert min(ref.values())>=0
    assert ref==rectangulo(b,c)+rectangulo(b+1,c-1)+rectangulo(1,c,c-1)
    w = c+b+1
    for fase in range(b):
        marcas = [(c,y) for y in range(fase-b,4*c+b,b)]
        for y in (0,2*c-1):
            marcas.extend([(c+b,y+c),(w,y+2*c-1)])
        q = Counter()
        for y in range(1,2*c):
            for x in range(1,w+1):
                e = min(u+v-x-y for u,v in marcas if u>=x and v>=y)
                assert 0<=e<=c+b-2
                if x<=c:
                    assert e==c-x+(fase-y)%b
                else:
                    q[e] += 1
        assert q==ref
        bloques += 1


if __name__ == '__main__':
    piezas = celdas = bloques = ternas = 0
    for c in range(2,9):
        for b in range(c+2,2*c+1):
            reemplazo(c,b)
            for t in range(b,2*c+4):
                if gcd(c,t)==1:
                    controlar(c,b,t)
                    ternas += 1
    print('c=2..8, c+2 <= b <= 2c, b <= t <= 2c+3, gcd(t,c)=1')
    print('Ternas',ternas)
    print('Operaciones de una fila',piezas)
    print('Celdas, incluidos los márgenes',celdas)
    print('Bloques con todas las fases de la columna de ancho c',bloques)
