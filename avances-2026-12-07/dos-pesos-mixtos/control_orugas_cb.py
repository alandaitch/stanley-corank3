"""Comparaciones locales de ORUGAS_CB.md."""

from itertools import product
from rev_estrellas import cubre, cortes, contacto


def comprobar(n):
    p,r = 2*n,2*n+1
    f = [0]+[-1,-2,-3,-2]*n+[-1]
    hmedio = [0]+[-1,0,-1,-2]*n+[-1]
    e = "C"+"X"*p
    grupos = {i:[] for i in ("f","u","b","c","m","r","g","base")}
    grupos["u"].append(e)
    for j in range(p):
        h = n-1-j//2
        w,t,u = "X"*j,"SL"*h,"LS"*h
        a = "S"+w+("B"+t if j%2 else "C"+u+"L")
        grupos["f"].append(a)
        grupos["r"].append(a)
        grupos["f"].append("C"+t+"C"+w+"B" if j%2 else "S"+w+"C"+u+"BB")
        if j%2:
            if h:
                grupos["f"].append("S"+w+"BS"+"LS"*(h-1)+"BB")
            grupos["b"].append("XS"+"X"*(j-1)+u+"B")
            grupos["g"].append(w+"B"+t+"CC")
        else:
            grupos["f"] += ["CS"+u+"B"+w+"B","CC"+w+"C"+u+"L"]
            grupos["c"].append("CS"+w+u+"L")
            grupos["m"].append("C"+"SL"+t+w)
            grupos["g"].append(w+"C"+u+"LCC")
        grupos["u"].append("C"+w+("C" if j%2 else "BS")+u+"B")
        grupos["base"].append("S"+w+("" if j%2 else "CB")+t)
    for x in grupos["base"]:
        assert contacto(x)
    for i,q in [("f",f),("u",hmedio)]:
        for x in grupos[i]:
            assert all(2*d-m==q[m] for m,d in cortes(x.replace("S","CC").replace("L","BB")))
    total = 0
    for a,b,s in [("base","r",1),("f","u",1),("u","f",-1),("u","u",1),
                  ("f","b",1),("b","f",-1),("b","u",1),("f","c",-1),
                  ("c","f",1),("u","m",-1),("m","f",-1),("m","u",1),
                  ("f","m",1),("u","g",1),("g","u",-1)]:
        for x,y in product(grupos[a],grupos[b]):
            assert cubre(x,y,s), (n,a,b,s,x,y)
            total += 1
    for i,s in [("b",-1),("c",-1),("m",1)]:
        for j,y in enumerate(grupos[i]):
            for x in grupos[i][:j+1]:
                assert cubre(x,y,s)
                total += 1
    for i,s in [("c",1),("f",1),("u",-1),("b",1),("m",1)]:
        for x in grupos[i]:
            assert cubre(x,e,s), (i,x,s)
            total += 1
    return total


if __name__ == "__main__":
    print(sum(comprobar(n) for n in (1,2)), "comparaciones")
