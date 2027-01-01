"""Verificación finita de AISLADOS_ESTRELLAS, con el motor de rev_estrellas."""
from collections import Counter
from itertools import product
from rev_estrellas import bases, listas, cubre, entra, contacto


def familias(p,r,color,e0):
    a,b = p-(color=="B"),r-(color=="C")
    E = min(a,b,max(1,e0))
    opciones = [[color+x for x in bases(a,b,j)] for j in range(E+1)]
    fin = {d[e0]:d for d in listas(opciones,1)}
    return E,[(a,fin[a[e0]]) for a in listas(opciones,-1) if a[e0] in fin]


def aislados(p,r,indices,modo):
    # Orden no decreciente de s, con un solo índice de cada paridad si m=1.
    op = [[x for x in bases(p,r,j) if entra(min(p,r),p,r,x,modo)] for j in indices]
    return [dict(zip(indices,f)) for f in product(*op)
            if all(cubre(x,y,-1) for v,y in enumerate(f) for x in f[:v+1])]


def pedidos(i,j,especial):
    if especial:
        return (-1,1) if j==2 else (-1,)
    if max(i,j)<=1:
        return (-1,1)
    if i==j:
        return (0,)  # Cuando no hay cambio en ordinarios basta uno de los signos.
    return (-1,) if j<i else (1,)


def verificar():
    n = Counter()
    for p,r in product(range(1,6),repeat=2):
        m = min(p,r)
        if m>3 or abs(p-r)>2:
            continue
        for color in "BC":
            especial = (color=="C" and r==2 and p>=2)
            paridad = (p if color=="B" else r)%2
            indices = tuple(range(paridad,m+1,2))
            for e0 in range(1+min(p-(color=="B"),r-(color=="C"))):
                E,pares = familias(p,r,color,e0)
                for modo in (["C"] if m==1 else ["C","L"]):
                    for j in indices:
                        if especial and j==0 and modo=="L":
                            continue
                        iniciales = aislados(p,r,[0] if especial and j==0 else indices,modo)
                        for i in range(E+1):
                            for signo in pedidos(i,j,especial):
                                clave=(p,r,color,e0,modo,i,j,signo)
                                sol = next(((a,d,y,s) for a,d in pares for y in iniciales
                                            for s in ([-1,1] if signo==0 else [signo])
                                            if cubre(y[j],a[i],s)),None)
                                if sol is None:
                                    raise ValueError(clave)
                                a,d,y,s = sol
                                print(*clave,s,",".join(y.values()),",".join(a),",".join(d))
                                n[modo,especial] += 1
    for (modo,esp),v in sorted(n.items()):
        print(modo, "especial" if esp else "general", v)



def verificar_sufijo():
    # p, A, D, N, terminal especial para máximo par,
    # entradas j=2,3 para máximo par y máximos impares con XX o SL.
    datos = (
        (2,("CLC","CBX"),("CCL","CXB"),"SL","CXLCX",
            ("XXSB","XXXC"),("XXSB","XXXC"),("XXSB","XXCX")),
        (3,("CLBC","CLX"),("CLCB","CLX"),"SBL","CLXXCB",
            ("XXLS","XXXCB"),("XXLS","XXXCB"),("XXSL","XXXCB")),
        (4,("CLCL","CLXB"),("CCLL","CXLB"),"SLL","CXLLCX",
            ("XXLSB","XXLXC"),("XXLSB","XXLXC"),("XXLSB","XXXCL")),
    )
    for x,y in [("XX","XX"),("XX","SL"),("LS","XX"),("SL","SL")]:
        if not cubre(x,y,-1):
            raise ValueError(("ordinario de cambio inicial",x,y))
    for p,a,d,n,w,par,impar_x,impar_s in datos:
        opciones=[["C"+x for x in bases(p,1,j)] for j in (0,1)]
        if (a not in listas(opciones,-1) or d not in listas(opciones,1)
                or n not in bases(p,2,0) or w[0]!="C" or w[1:] not in bases(p+2,3,2)
                or not all(entra(2,p,2,x,"L") for x in a)):
            raise ValueError(("inventario",p))
        pasos=[(x,n) for x in d]
        pasos += [(x,d[1]) for x in a] + [(d[1],x) for x in (*d,n)]
        pasos += [(x+u,w) for x in a for u in ("LS","XX")]
        pasos += [(w,x+u) for x in (*d,n) for u in ("SL","XX")]
        for x,y in pasos:
            if not cubre(x,y,-1):
                raise ValueError(("paso",p,x,y))
        for y,entradas in ((w,par),(d[1]+"XX",impar_x),(d[1]+"SL",impar_s)):
            for j,x in enumerate(entradas,2):
                if x not in bases(p+1,4,j) or not contacto(x) or not cubre(x,y):
                    raise ValueError(("entrada",p,x,y))
        print("sufijo",p,len(pasos),"pasos y 6 entradas")


if __name__ == "__main__":
    verificar()
    verificar_sufijo()
