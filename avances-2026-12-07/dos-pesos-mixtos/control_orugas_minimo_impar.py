"""Control local de ORUGAS_MINIMO_IMPAR. No requiere generar matroides."""

from itertools import product
from rev_estrellas import contacto, cortes, cubre


def comprobar(n, mayor):
    p = 2*n+1+(mayor=="B")
    r = 2*n+1+(mayor=="C")
    f = [0,-1,0,1] if mayor=="B" else [0,-1,-2,-1]
    def regular(x):
        return all(2*d-m == f[m%4] for m,d in cortes(x.replace("L","BB").replace("S","CC")))
    def perfil(x,j,libres="",base=False):
        assert cortes(x)[-1] == (p+r-base,p-base) and x.count("X") == j, (n,mayor,j,x)
        for letra in "BC":
            assert libres.count(letra) <= x.count(letra) <= libres.count(letra)+1, (x,libres)
        if libres:
            assert x[0 if libres[0]=="C" else -1]==libres[0]
    normales,bases = [],[]
    especiales = {"B":[],"C":[]}
    for j in range(2*n+2):
        h = n-j//2
        w = "X"*j
        t,u = "SL"*h,"LS"*h
        z = "SL"*(h-1)
        if mayor=="C":
            a = t+("C" if j%2 else "SB")+w
            b = "C"+w+"B"+z+"S" if j%2 else "S"+w+u
            y = "C"+w+"B"+z+"SB" if j%2 else "C"+w+"C"+u+"B"
            inter = {v:y for v in ("BB","BC","CB","CC")}
            if j%2:
                inter["CC"] = "CCL"+z+"C"+w
            else:
                inter["BB"] = "SB"+w+"B"+z+"SB"
            esp = "C"+w+t if j%2 else w+t+"SB"
            tipo = "C" if j%2 else "B"
        else:
            a = w+("B"+t if j%2 else "C"+u+"L")
            b = w+t if j%2 else w+"C"+u+"B"
            y = "CL"+z+"C"+w+"B" if j%2 else w+"C"+u+"BB"
            inter = {v:y for v in ("BB","BC","CB","CC")}
            if j%2:
                inter["BB"] = w+"B"+z+"SBB"
            else:
                inter["CB"] = "CB"+w+"B"+t
                inter["CC"] = "CLC"+w+"CL"+z
            esp = w+u+"B" if j%2 else "C"+w+u+"L"
            tipo = "B" if j%2 else "C"
        perfil(a,j)
        assert regular(a) and a[-1] in "XLB"
        normales.append(a)
        if j<=2*n or (r==1 and j==1):
            perfil(b,j,base=True)
            assert contacto(b)
            bases.append(b)
        if j==2*n+1:
            assert esp==a and tipo==mayor
            continue
        perfil(esp,j,tipo)
        especiales[tipo].append(esp)
        otro = "C" if tipo=="B" else "B"
        perfil(y,j,otro)
        assert regular(y)
        for v,x in inter.items():
            if v.count("B")>p-j or v.count("C")>r-j:
                continue
            perfil(x,j,v)
            assert regular(x), (x,n,j,v)
            if v[-1]=="B":
                assert x[-1] in "XLB"
            normales.append(x)
    cuenta = 0
    def comparar(x,y,s):
        nonlocal cuenta
        assert cubre(x,y,s), (n,mayor,x,y,s)
        cuenta += 1
    for x,y in product(bases,normales):
        comparar(x,y,1)
    for x,y,s in product(normales,normales,(-1,1)):
        comparar(x,y,s)
    for tipo, xs in especiales.items():
        signo = 1 if tipo=="B" else -1
        for x,y in product(normales,xs):
            comparar(x,y,signo)
            comparar(y,x,-signo)
        for i,y in enumerate(xs):
            for x in xs[:i+1]:
                s = 1 if mayor=="C" else -1
                comparar(x,y,s)
                comparar(y,x,-s)
    return cuenta


if __name__ == "__main__":
    print(sum(comprobar(n,m) for n,m in product(range(3),"BC")), "comparaciones")
