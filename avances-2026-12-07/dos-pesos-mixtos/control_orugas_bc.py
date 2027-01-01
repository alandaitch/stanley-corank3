"""Verifica transiciones entre tipos de palabras en ORUGAS_BC.md."""

from itertools import product
from rev_estrellas import cortes, cubre


def verificar(n):
    p,r = 2*n+1,2*n
    grupos = {k:[] for k in ("f","g","b","a","c","d","h")}
    f = [0,-1,-2,-1]*n+[0,1]
    g = [0,1,0,-1]*n+[0,1]

    def incluir(x, familia):
        assert cortes(x)[-1] == (p+r,p)
        for m,d in cortes(x.replace("L","BB").replace("S","CC")):
            z = 2*d-m
            if familia in ("f","g"):
                assert z == (f if familia=="f" else g)[m]
            if familia in ("b","a","d"):
                assert z in (f[m],g[m])
        grupos[familia].append(x)

    for j in range(r):
        h = n-1-j//2
        t,u = "SL"*h, "LS"*h
        w = "X"*j
        if j%2:
            incluir("C"+w+"B"+t+"B","f")
            incluir("B"+t+"C"+w+"B","g")
            incluir(w+"C"+u+"BB","g")
            incluir("BC"+w+"B"+t,"g")
            incluir("C"+w+t+"L","c")
            incluir("C"+w+"L"+t,"d")
        else:
            incluir("C"+w+"CL"+t+"B","f")
            incluir("BC"+w+"CL"+t,"g")
            incluir(w+"B"+t+"SBB","g")
            incluir(w+t+"SLB","b")
            incluir("B"+t+"S"+w+"L","a")
            incluir(w+u+"LSB","h")
        incluir(t+("C" if j%2 else "SB")+w+"L","f")
    e = "X"*r+"B"
    incluir(e,"g")
    incluir(e,"b")
    incluir(e,"h")
    casos = 0
    def revisar(x,y,s):
        nonlocal casos
        assert cubre(x,y,s), (n,x,y,s)
        casos += 1
    for i,j,s in [("f","b",1),("g","a",-1),("f","c",-1),("g","d",-1),
                  ("g","h",1),("h","g",-1),("c","f",1)]:
        for x,y in product(grupos[i],grupos[j]):
            revisar(x,y,s)
    for k in ("f","g","a","b","d"):
        for x in grupos[k]:
            for y in grupos["f"]:
                revisar(x,y,-1)
            for y in grupos["g"]:
                revisar(x,y,1)
    for k in ("a","b","c","d","h"):
        for i,y in enumerate(grupos[k]):
            for x in grupos[k][:i+1]:
                revisar(x,y,1 if k in ("b","c") else -1)
    for x in grupos["c"][-1:]:
        revisar(x,e,1)
    return casos


if __name__ == "__main__":
    print(sum(verificar(n) for n in (1,2)), "comparaciones")
