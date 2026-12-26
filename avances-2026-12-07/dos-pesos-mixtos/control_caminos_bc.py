"""Control finito de las palabras de CAMINOS_BC.md. No es necesario para la prueba."""

from itertools import product
from rev_estrellas import contacto, cortes, cubre


def verificar(n):
    p,r = 2*n+1, 2*n
    def inventario(x,j,a,b):
        assert cortes(x)[-1] == (a+b,a) and x.count("X") == j
    def perfil(x,j,libres):
        inventario(x,j,p,r)
        for letra in "BC":
            assert libres.count(letra) <= x.count(letra) <= libres.count(letra)+1
    f = [0,-1,-2,-1]*n+[0,1]
    g = [0,1,0,-1]*n+[0,1]
    def patron(x,t):
        return all(2*d-m == t[m] for m,d in cortes(x.replace("L","BB").replace("S","CC")))
    e = "X"*r + "B"
    perfil(e,r,"B")
    assert patron(e,g)
    raices, interiores, altos, hojas, bajas = [], [], [e], [], []
    terminales = []
    for j in range(r):
        h = n-1-j//2
        w = "X"*j
        t = "SL"*h
        a = t + ("C" if j%2 else "SB") + w + "L"
        perfil(a,j,"")
        assert patron(a,f)
        raices.append(a)
        d = t + ("C"+w+"B" if j%2 else "S"+w+"L")
        z = w + ("CB" if j%2 else "SL") + t
        for x in (d,z):
            inventario(x,j,p-1,r)
            assert contacto(x) and x.count("B") < 2 and x.count("C") < 2
        bajas.append((d,z))
        a = w+("C"+"LS"*h if j%2 else "B"+t+"S")+"BB"
        perfil(a,j,"BB")
        assert patron(a,g)
        altos.append(a)
        perfil("B"+d,j,"B")
        terminales.append("B"+d)
        terminales.append("C"+w+"L"+t if j%2 else "C"+w+"CL"+t+"B")
        for u,v in product("BC",repeat=2):
            if j == r-1 and u+v=="CC":
                continue
            if j%2:
                x = "CCL"+"SL"*(h-1)+"C"+w+"L" if u+v=="CC" else "C"+w+"B"+t+"B"
            else:
                x = "SB"+w+"B"+t+"B" if u+v=="BB" else "C"+w+"CL"+t+"B"
            perfil(x,j,u+v)
            assert patron(x,f) and x[0 if u=="C" else -1] == u
            interiores.append(x)
            if u=="B":
                y = "B"+x[:-1]
                perfil(y,j,u+v)
                assert patron(y,g)
                altos.append(y)
        a = "C"+w+(t+"L" if j%2 else "CL"+t+"B")
        b = "C"+w+"B"+t+"B" if j%2 else w+"SL"+t+"B"
        perfil(a,j,"C")
        perfil(b,j,"B")
        hojas.append((a,b))
    hojas.append((None,e))
    numero = 0
    def paso(x,y,s):
        nonlocal numero
        assert cubre(x,y,s), (n,x,y,s)
        numero += 1
    for d,z in bajas:
        paso(z,e,1)
        for y in raices:
            paso(d,y,1)
    for x,y in product(raices+interiores,interiores):
        paso(x,y,1)
        paso(x,y,-1)
    for a,b in hojas:
        for x in raices+interiores:
            if a:
                paso(x,a,-1)
            paso(x,b,1)
        for y in raices:
            if a:
                paso(a,y,1)
            paso(b,y,-1)
    for x in altos:
        assert x[0] in "BX" and x[-1] in "BLX"
        for y in terminales:
            paso(x,y,-1)
        for y in altos:
            paso(x,y,-1)
            paso(x,y,1)
        paso(x,e,1)
        for y in interiores+raices:
            paso(x,y,-1)
            paso(y,x,1)
    for x,y in product(terminales,raices):
        paso(x,y,-1)
    return numero


if __name__ == "__main__":
    print(sum(verificar(n) for n in [1,2]), "comparaciones")
