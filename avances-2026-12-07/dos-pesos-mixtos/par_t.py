"""Verificaciones auxiliares de DMPX1. Solo bibliotecas estándar."""
from collections import Counter
from itertools import combinations


def ajustes(c):
    def inicial(terna,tau):
        a,b,d = terna
        assert c-(b-d)%c >= (a-b-tau)%c
        return (b+tau)%c,(a-tau)%c,d

    def terminal(terna):
        a,b,d = terna
        return a,d,b

    def permutar(terna):
        a,b,d = terna
        if c-(b-d)%c >= (a-b)%c:
            salida = inicial(terna,0)
        else:
            v = inicial(terminal(terna),0)
            salida = terminal(inicial(terminal(v),0))
        assert salida == (b,a,d)
        return salida

    for a in range(c):
        for d in range(c):
            v = a,0,d
            permutar(v)
            if c-(-d)%c >= (a-1)%c:
                salida = permutar(inicial(v,1))
            else:
                v = inicial(terminal(v),1)
                v = inicial(terminal(v),1)
                salida = permutar(terminal(v))
            assert salida == ((a-1)%c,1,d)
    return c*c


def rectangulo(ancho,alto):
    return Counter(x+y for x in range(ancho) for y in range(alto))


def comprobar(c,t,j):
    p = c+1
    w = 2*p+t
    r = j-1
    m = (t-r+c-1)//c if r else 1
    base = [0,1-c+r,1-m*c]
    cima = [2*c+1,1,1+r]
    bordes = [p,2*p,w]
    marcas = [(c,p),(p,2*c+1),(w,1+r)]
    if r:
        marcas += [(2*p+r+k*c,1-k*c) for k in range(m)]
    else:
        marcas += [(2*p,1)]
    minimo,maximo = min(base)-2*c,max(cima)+2*c
    for x,a,b in zip(bordes,base,cima):
        marcas.extend((x,y) for y in range(a,minimo-c-1,-c))
        marcas.extend((x,y) for y in range(b+c,maximo+2*c,c))
    assert all(c <= x <= w for x,y in marcas)
    assert all(max(abs(x-u),abs(y-v),abs(x+y-u-v)) >= c
               for (x,y),(u,v) in combinations(marcas,2))
    marcas = set(marcas)
    columnas = [0]*p+[1]*p+[2]*t
    q = Counter()
    edades = [10*w]*(w+1)
    for y in range(maximo+c,minimo-1,-1):
        for x in range(w,0,-1):
            i = columnas[x-1]
            edades[x-1] = 0 if (x,y) in marcas else 1+min(edades[x-1],edades[x])
            if y > maximo:
                continue
            jx = edades[x-1]
            assert 0 <= jx <= c+t-2
            if base[i] < y <= cima[i]:
                q[jx] += 1
            else:
                a = base[i] if y <= base[i] else cima[i]
                assert jx == bordes[i]-x+(a-y)%c
    ref = Counter({i:c for i in range(c,2*c)})
    ref[c+j] += c
    rp,rt = rectangulo(p,c),rectangulo(t,c)
    up,ut = rectangulo(p,r),rectangulo(t,r)
    for k in range(c+t-1):
        ref[k] += (3*c-r)*rp[k]+(m*c+r)*rt[k]
        ref[k] += c*(ut[k]-up[k])-r*(rt[k]-rp[k])
        assert ref[k] == c*q[k], (c,t,j,k)
    return w*(maximo-minimo+1)


if __name__ == '__main__':
    ajustes_totales = sum(ajustes(c) for c in range(2,81))
    casos = celdas = 0
    for c in range(2,11):
        for t in range(c+1,4*c+2):
            for j in range(1,c):
                celdas += comprobar(c,t,j)
                casos += 1
    print('Pares de residuos para c=2..80', ajustes_totales)
    print('Parches para c=2..10, c+1 <= t <= 4c+1, 1 <= j < c', casos)
    print('Celdas, incluidos los márgenes', celdas)
