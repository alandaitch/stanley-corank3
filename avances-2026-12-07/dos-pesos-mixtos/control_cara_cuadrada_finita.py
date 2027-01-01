"""Controles de CARA_CUADRADA_FINITA.md. Python 3.12 con aserciones y z3-solver."""
from collections import Counter
import z3


def rect(x, y, w, h):
    return {(x+i,y+j) for i in range(1,w+1) for j in range(1,h+1)}


def producto(p, q, salto=0):
    return Counter(salto+i+j for i in range(p) for j in range(q))


def comprobar(a, celdas, marcas):
    dominios=set()
    for x,y in marcas:
        for i in range(a):
            for j in range(a-i):
                p=x-i,y-j
                assert p in celdas and p not in dominios
                dominios.add(p)
    edades={}
    for x,y in sorted(celdas,reverse=True):
        if (x,y) in marcas:
            d=0
        else:
            d=1+min(edades.get((x+1,y),2*a),edades.get((x,y+1),2*a))
        assert d<=2*a-2
        edades[x,y]=d
    hist=Counter(edades.values())
    assert all(hist[i]==(i+1)*len(marcas) for i in range(a))
    return edades,hist


def bloques(a,u):
    w,h=a+u,2*a-u
    celdas=rect(0,0,3*w,3*h)
    marcas={(i*w+x,j*h+y) for i in range(3) for j in range(3)
            for x,y in [(a,a),(w,h)]}
    _,hist=comprobar(a,celdas,marcas)
    r=producto(a,a)
    assert hist==Counter({k:9*v for k,v in (r+r+producto(u,a-u,a)).items()})
    return len(celdas)


def banda_v(a,u,K,M):
    w,h=a+u,a-u
    celdas=set()
    marcas=set()
    for k in range(K):
        y=a+k*h
        g=h if k else a
        celdas.update(rect(-k*a,y-g,M*w,g))
        marcas.update((j*w-k*a,y) for j in range(1,M+1))
    edades,_=comprobar(a,celdas,marcas)
    interior=rect(w-a,a,w,h)
    hist=Counter(edades[p] for p in interior)
    assert hist+producto(u,u,2*h)==producto(a,a)
    return len(celdas)


def banda_q(a,u,K,M):
    w,h,c=2*a+u,2*a-u,a-2*u
    b=next(x for x in range(h,a*h+1,h) if (x+u)%a==0)
    celdas=set()
    marcas=set()
    for k in range(K):
        for j in range(M):
            x=j*w-k*c
            y=k*h
            marcas.update((x+i,y+l) for i,l in ((0,0),(-a,u),(u,a-u),(u-a,a)))
            zonas=[rect(x-2*a,y-a+u,w,h-u),
                   rect(x-(a if k==0 else u),y-a,a+u if k==0 else 2*u,u),
                   rect(x-2*a-(c if k<K-1 else 0),y+a-u,h if k<K-1 else a+u,u)]
            if k==0:
                zonas.extend([rect(x-a,y-a-b,a+u,b),rect(x-2*a,y-a-b,a,b+u)])
                for d in range(y-a-b,y-a,h):
                    marcas.update([(x,d+a),(x+u,d+h)])
                for d in range(y-a-b,y-a+u,a):
                    marcas.add((x-a,d+a))
            if k==K-1:
                zonas.extend([rect(x-2*a,y+a,a+u,b),rect(x+u-a,y+a-u,a,b+u)])
                for d in range(y+a,y+a+b,h):
                    marcas.update([(x-a,d+a),(x+u-a,d+h)])
                for d in range(y+a-u,y+a+b,a):
                    marcas.add((x+u,d+a))
            for zona in zonas:
                assert celdas.isdisjoint(zona)
                celdas.update(zona)
    esperadas=set()
    for k in range(K):
        extra=b if k==0 else 0
        alto=h+extra+(b+u if k==K-1 else 0)
        esperadas.update(rect(-2*a-k*c,k*h-a-extra,M*w,alto))
    assert celdas==esperadas
    edades,_=comprobar(a,celdas,marcas)
    interior=rect(w-2*a-c,h-a,w,h)
    hist=Counter(edades[p] for p in interior)
    r=producto(a,a)
    assert hist+producto(u,u,a)==r+r+r+r
    return len(celdas)


def cono(a):
    w=[z3.Real(f'p{j}') for j in range(a-1)]
    prueba=z3.Solver()
    prueba.add(z3.Or(*[p!=0 for p in w]))
    def valor(q):
        return sum(w[j-a]*n for j,n in q.items())
    for u in range(1,a//2+1):
        prueba.add(valor(producto(u,a-u,a))<=0)
        prueba.add(valor(producto(u,u,a))>=0)
        prueba.add(valor(producto(u,u,2*a-2*u))>=0)
    assert prueba.check()==z3.unsat


def main():
    assert __debug__
    K,M=5,5
    conteos=[0,0,0]
    total=0
    for a in range(2,17):
        for u in range(1,a//2+1):
            for i,num in enumerate([bloques(a,u),banda_v(a,u,K,M),banda_q(a,u,K,M)]):
                conteos[i]+=num
            total+=1
    print('Pruebas por familia',total)
    print('Celdas de S, V, Q',*conteos)
    for a in range(2,41):
        cono(a)
    print('Conos interiores para a desde 2 hasta 40')


if __name__=='__main__':
    main()
