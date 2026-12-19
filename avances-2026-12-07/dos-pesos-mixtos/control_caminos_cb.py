"""Verificación local de CAMINOS_CB.md, sin generación de matroides."""

from itertools import product

from rev_estrellas import contacto, cortes, cubre


def comprobar(n):
    p,r = 2*n, 2*n+1
    f = [0]+[-1,-2,-3,-2]*n+[-1]
    g = [0,-1,0,1]*n+[0,-1]
    def patron(x,q):
        return all(2*d-m == q[m] for m,d in cortes(x.replace("L","BB").replace("S","CC")))
    def perfil(x,j,libres,base=False):
        assert cortes(x)[-1] == (p+r-base,p-base) and x.count("X") == j, (n,j,x)
        for u in "BC":
            assert libres.count(u) <= x.count(u) <= libres.count(u)+1, (x,libres)
    e = "C"+"X"*p
    perfil(e,p,"C")
    xs,ys = [],[]
    hmedio = [0]+[-1,0,-1,-2]*n+[-1]
    trans = [e]
    altas, medias = [e], [e]
    hojas = []
    bajas = []
    for j in range(p):
        h = n-1-j//2
        w = "X"*j
        t,u = "SL"*h, "LS"*h
        x = "S"+w+("B"+t if j%2 else "C"+u+"L")
        y = w+("BS" if j%2 else "CLS")+u
        for a,q in ((x,f),(y,g)):
            assert patron(a,q), (a,q)
            perfil(a,j,"")
        xs.append(x)
        ys.append(y)
        z = "S"+w+("" if j%2 else "CB")+t
        b = w+("" if j%2 else "CB")+"S"+u
        for a in (z,b):
            perfil(a,j,"",True)
            assert contacto(a)
        bajas.append((z,b))
        for v in ("BB","BC","CB","CC"):
            if v=="BB" and h==0 and j%2:
                continue
            if j%2:
                a = "S"+w+"BS"+"LS"*(h-1)+"BB" if v=="BB" else "C"+t+"C"+w+"B"
            else:
                a = {"BB":"S"+w+"C"+u+"BB", "BC":"S"+w+"C"+u+"BB",
                     "CB":"CS"+u+"B"+w+"B", "CC":"CC"+w+"C"+u+"L"}[v]
            perfil(a,j,v)
            assert a[0 if v[0]=="C" else -1] == v[0] and patron(a,f), (j,a,v)
            xs.append(a)
        y = w+("B"+t if j%2 else "C"+u+"L")+"CC"
        perfil(y,j,"CC")
        assert patron(y,g)
        ys.append(y)
        a = "C"+w+("C" if j%2 else "BS")+u+"B"
        perfil(a,j,"BC")
        trans.append(a)
        assert patron(a,hmedio)
        a = "C"+w+("BC" if j%2 else "LS")+u
        b = "C"+t+"C"+w+"B" if j%2 else "CSL"+t+w
        for q in (a,b):
            perfil(q,j,"C")
        altas.append(a)
        medias.append(b)
        a = "XS"+"X"*(j-1)+u+"B" if j%2 else "S"+w+"C"+u+"BB"
        b = "C"+t+"C"+w+"B" if j%2 else "CS"+w+u+"L"
        perfil(a,j,"B")
        perfil(b,j,"C")
        hojas.append((a,b))
    ys.append("X"*p+"C")
    cuenta = 0
    def prueba(x,y,s):
        nonlocal cuenta
        assert cubre(x,y,s), (n,s,x,y)
        cuenta += 1
    for x,y in product(xs,xs):
        assert x[-1] in "BL"
        prueba(x,y,1)
        prueba(x,y,-1)
    for x,y in product(ys,ys):
        prueba(x,y,1)
    for x in xs:
        prueba(e,x,-1)
        for a,b in hojas:
            prueba(x,a,1)
            prueba(x,b,-1)
            prueba(a,x,-1)
            prueba(b,x,1)
        for y in trans:
            prueba(x,y,1)
        for z,_ in bajas:
            prueba(z,x,1)
    for y in ys:
        prueba(e,y,1)
        prueba(y,e,-1)
        for x in trans:
            prueba(x,y,1)
        for _,b in bajas:
            prueba(b,y,1)
    for x in trans:
        prueba(x,e,-1)
        for y in xs+medias:
            prueba(x,y,-1)
    for x in ys:
        for y in altas:
            prueba(x,y,-1)
    for x in altas:
        for y in ys:
            prueba(x,y,1)
        prueba(x,e,-1)
    for x in medias:
        for y in xs:
            prueba(x,y,-1)
    for _,b in bajas:
        prueba(b,e,1)
    return cuenta


if __name__ == "__main__":
    print(sum(comprobar(n) for n in (1,2)), "comparaciones")
