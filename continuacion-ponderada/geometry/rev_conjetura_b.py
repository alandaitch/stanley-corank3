"""Búsqueda independiente por capas para la dominancia de RESULTADO, sección 5."""
from itertools import permutations, product,accumulate
from functools import cache
from collections import Counter
from rev_pg_bandas import proj

wgt=(12,2,0,8,11,1,6,10,7,9,5,4,3)
rango={p:i for i,p in enumerate(wgt)}
# Los bits, en esta implementación, siguen directamente el orden de pesos.
lineas=[sum(1<<rango[p] for p in L) for L in proj()]
pleno=2**13-1

@cache
def series(A):
    return tuple((A&((1<<s)-1)).bit_count() for s in range(1,14))

@cache
def filas(Z,p):
    R=Z^(1<<p)
    gr=[R&L for L in lineas if (L>>p)&1 and L&R]
    assert sum(gr)==R  # Las partes son disjuntas.
    return [tuple(accumulate(order))[:-1] for order in permutations(gr)]

@cache
def ventana(a,b,p):
    # a es el corte inferior, b el superior. El complemento pierde el punto p.
    return all(0<=x-y<=(j>=p) for j,(x,y) in enumerate(zip(series(a),series(b))))


def corrida(ini):
    init=pleno^(1<<ini)
    cur={(init,F) for F in filas(pleno,ini)}
    info=[len(cur)]
    while cur:
        prox=set()
        for Z,infer in cur:
            for p in range(13):
                if (Z>>p)&1==0: continue
                R=Z^(1<<p)
                for sup in filas(Z,p):
                    if all(any(ventana(a,b,p) for a in infer) for b in sup):
                        if any(R&~L==0 for L in lineas):
                            return True,info
                        prox.add((R,sup))
        cur=prox;info.append(len(cur))
    return False,info


def concreto(offset):
    w=[offset+13-i for i in range(13)]
    def val(A):return sum(w[i] for i in range(13) if A>>i&1)
    @cache
    def buscar(Z,prev):
        for p in range(13):
            if Z>>p&1:
                R=Z^(1<<p)
                for sup in filas(Z,p):
                    cc=tuple(map(val,sup))
                    if prev and not all(any(b<=a<=b+w[p] for a in prev) for b in cc):continue
                    if any(R&~L==0 for L in lineas):return ((wgt[p],cc),)
                    resto=buscar(R,cc)
                    if resto:return ((wgt[p],cc),)+resto
        return ()
    out=buscar(pleno,())
    return out,buscar.cache_info().currsize


if __name__=='__main__':
    total=0
    for x in range(13):
        ok,counts=corrida(x)
        assert not ok
        total+=sum(counts)
        print('primer centro',wgt[x],'estados por profundidad',counts,flush=True)
    print('estados con etiqueta inicial',total,flush=True)
    stack,es=concreto(0)
    print('pesos estrictamente descendentes 13,...,1; pila',stack,'estados',es)
    assert stack
