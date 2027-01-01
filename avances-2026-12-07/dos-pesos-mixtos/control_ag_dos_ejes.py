"""Codex (OpenAI), IA. Ningún humano revisó este texto.
Comprobación independiente de AG_DOS_EJES. Sin dependencias externas.
"""
from itertools import permutations, product
from functools import cache

ternas="012 036 048 057 138 147 156 237 246 258 345 678".split()
Q="01235678"
M=100
T=M*M
datos=((2,14,1),(2,14,0),(2,10,0),(0,2,2),(0,2,0),(2,6,0),(2,0,0),(2,2,0))
pesos={x:u*T+v*M+w for x,(u,v,w) in zip(Q,datos)}
assert all(sum({a,b}.issubset(t) for t in ternas)==1 for a,b in permutations(Q+"4",2))

@cache
def masa(w):
    assert len(w)==len(set(w))
    return sum(pesos[x] for x in w)

D=masa(Q)
def verificar_orden():
    polys=[]
    for v in product([0,1],repeat=8):
        u,b,c=(sum(x*y for x,y in zip(v,col)) for col in zip(*datos))
        polys.append((u*T+b*M+c,2*M*u+b,u))
    for f,g in product(polys,repeat=2):
        if f[0]>g[0]:
            assert all(x>=y for x,y in zip(f,g))
        if f[0]==g[0]:
            assert f==g
    print("Orden de todas las sumas de subconjuntos constante para M >= 100.")

def bloques(p,letras):
    return tuple(sorted("".join(sorted(set(t)&set(letras))) for t in ternas
                        if p in t and set(t)&set(letras)))
def cortes(b):
    return tuple(masa("".join(b[:i])) for i in range(1,len(b)))

def pasa(prev,sig,width):
    return all(any(x<=y<=x+width for y in sig) for x in prev)

def imposibilidad():
    finales=[cortes(b) for b in permutations(bloques("4",Q))]
    total=0
    for p in Q:
        resto=Q.replace(p,"")
        pen=[cortes(b) for b in permutations(bloques(p,resto))]
        pendientes=[C for C in pen if any(pasa(C,F,pesos[p]) for F in finales)]
        for q in resto:
            for b in permutations(bloques(q,resto.replace(q,""))):
                total+=len(pen)*len(finales)
                assert not any(pasa(cortes(b),C,pesos[q]) for C in pendientes)
    print("Últimas tres filas examinadas, contando todas las continuaciones",total)

def comprobar(orden,tabla,pares):
    assert sorted(orden)==list(Q) and len(tabla)==8
    G=[]
    filas=[]
    for i,(p,S) in enumerate(zip(orden,tabla)):
        b=S.split()
        assert tuple(sorted(b))==bloques(p,orden[:i])
        C=cortes(b)
        if i:
            assert pasa(filas[-1],C,pesos[orden[i-1]])
        filas.append(C)
        G.extend((masa(orden[i:]),t,masa(orden[:i])-t) for t in C)
    def dentro(u):
        return any(all(x<y for x,y in zip(u,C)) for C in G)
    assert tuple(sorted(g for g,x,z in pares))==bloques("4",Q)
    s=0
    r=q=D
    for g,X,Z in pares:
        l=s
        s+=masa(g)
        assert r>=masa(X) and q>=masa(Z)
        r,q=masa(X),masa(Z)
        assert r+q==D-s
        assert not dentro((r,l,q))
        assert not r*q or dentro((r-1,s-1,q-1))
    cortes_posibles=set()
    for b in permutations(bloques("4",Q)):
        cortes_posibles.update(cortes(b))
    for i,j in [(0,1),(0,2),(1,2)]:
        assert any(all(not c[i]<=a<=D-c[j] for a in cortes_posibles) for c in G)
    print(orden,"válidos los bloques, ventanas, pares y tres obstáculos axiales.")

if __name__=="__main__":
    print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
    verificar_orden()
    imposibilidad()
    comprobar("35087162",["","3","3 5","0 3 5","05 3 8","0 5 7 38","03 15 78","37 58 6 01"],
              [("08","162","38"),("17","3526",""),("35","26",""),("26","","")])
    comprobar("75613280",["","7","5 7","56 7","1 7 5 6","1 37 5 6","67 13 25","12 36 57 8"],
              [("17","3280","56"),("35","280","6"),("26","08",""),("08","","")])
