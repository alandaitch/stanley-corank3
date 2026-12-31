"""Control independiente del cruce de tres columnas. Solo bibliotecas estándar."""
from collections import Counter
from math import gcd


def rectangulo(w,h,desfase=0):
    return Counter(x+y+desfase for x in range(w) for y in range(h))


def pieza(c,b,t):
    p = c+1
    m = (t-1)//c
    w = b+p+t
    B = c+t-2
    bordes = [b,b+p,w]
    altos = [0,0,0]
    marcas = []
    tramos = [[],[],[]]
    nb = 0

    def fase():
        return tuple(h%c for h in altos)

    def tramo(i,techo,objetivo):
        nonlocal nb
        inicio = altos[i]
        assert techo>=inicio
        if objetivo is None:
            assert (techo-inicio)%c==0
            marcas.extend((bordes[i],y) for y in range(inicio+c,techo+1,c))
        else:
            nb += sum(objetivo.values())
        if techo>inicio:
            tramos[i].append((inicio,techo,objetivo))
        altos[i] = techo

    def apilar(bases):
        desplazamiento = max(altos)+2*B+2-min(bases)
        desplazamiento += (altos[0]-bases[0]-desplazamiento)%c
        for i,h in enumerate(bases):
            tramo(i,h+desplazamiento,None)
        return desplazamiento

    rp = rectangulo(p,c)
    rb = rectangulo(b,c)
    rt = rectangulo(t,c)
    for r in range(c):
        assert fase()==(r,0,0)
        z = apilar((r,0,c-m*c))
        marcas.extend([(b+r,z+c),(b+c,z+c+r+1),
                       (b+p,z+2*c+r+1),(w,z+2*c)])
        marcas.extend((b+p+c+j*c,z+c-j*c) for j in range(m))
        tramo(0,z+c,rectangulo(b,c-r,r))
        qr = rp+rp+rectangulo(p,r)
        qr.update(range(c,2*c))
        qr[c+r] += 1
        tramo(1,z+2*c+r+1,qr)
        tramo(2,z+2*c,Counter({k:(m+1)*v for k,v in rt.items()}))

        assert fase()==(0,(r+1)%c,0)
        a = c-r-1
        if a:
            z = apilar((a,0,a))
            assert t+a>=c+a
            marcas.extend([(b+a,z+c),(b+p,z+c+a)])
            tramo(0,z+c,rectangulo(b,c-a,a))
            tramo(1,z+c+a,rp+rectangulo(p,a))
            tramo(2,z+c+a,None)
        assert fase()==((r+1)%c,0,0)

    H = max(altos)+((2*B+c)//c)*c
    for i in range(3):
        tramo(i,H,None)

    anteriores = []
    for x,y in sorted(marcas,key=lambda xy:xy[1]):
        assert c<=x<=w and c<=y<=H
        anteriores = [(u,v) for u,v in anteriores if y-v<c]
        for u,v in anteriores:
            assert max(abs(x-u),abs(x+y-u-v))>=c
        anteriores.append((x,y))

    destinos = set(marcas)
    porcolumna = [0]*b+[1]*p+[2]*t
    cuotas = [Counter(),Counter(),Counter()]
    todos = Counter()
    edades = [w+H]*(w+1)
    for y in range(H,0,-1):
        for x in range(w,0,-1):
            i = porcolumna[x-1]
            e = 0 if (x,y) in destinos else 1+min(edades[x],edades[x-1])
            edades[x-1] = e
            assert 0<=e<=B
            todos[e] += 1
            inicio,fin,objetivo = tramos[i][-1]
            if objetivo is None:
                assert e==(bordes[i]-x)+(fin-y)%c
            else:
                cuotas[i][e] += 1
        for i,fila in enumerate(tramos):
            inicio,fin,objetivo = fila[-1]
            if y==inicio+1:
                if objetivo is not None:
                    assert cuotas[i]==objetivo,(c,b,t,i,inicio,fin)
                    cuotas[i].clear()
                fila.pop()
    assert not any(tramos)
    assert sum(todos.values())==w*H
    assert todos[0]==len(marcas)
    assert all(todos[i]==(i+1)*todos[0] for i in range(c))
    referencia = rb+rp+rt
    cambio = Counter()
    for j in range(c):
        v = c*(c-1-j)-c*(c-1)//2
        for i in range(p,b):
            cambio[i+j] -= 2*v
    for k in range(B+1):
        esperado = H*referencia[k]+c*(c+1)*(c<=k<2*c)-c*rp[k]+cambio[k]
        assert c*todos[k]==esperado,(c,b,t,k)
    return w*H,nb,c,c-1


if __name__=='__main__':
    ternas = {(c,b,t) for c in range(2,7) for b in range(c+2,2*c+3)
              for t in range(b,2*c+4)}
    for c in range(7,10):
        for b,t in ((c+2,c+2),(2*c,2*c),(2*c+1,3*c),(3*c,4*c+1)):
            ternas.add((c,b,t))
    cuenta = [0]*4
    for terna in sorted(ternas):
        for i,v in enumerate(pieza(*terna)):
            cuenta[i] += v
    print('Ternas',len(ternas))
    print('Ternas con divisor común mayor que uno',sum(gcd(*t)>1 for t in ternas))
    print('Celdas totales',cuenta[0])
    print('Celdas en operaciones y ajustes, sin márgenes ordinarios',cuenta[1])
    print('Cruces',cuenta[2])
    print('Intercambios de alturas no triviales',cuenta[3])
