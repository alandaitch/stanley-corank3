"""Orden explícito para una ancla compartida por cualquier emparejamiento exterior."""
from itertools import combinations
from random import Random
from ancla_doble_siempre import validate
def realize(n,E):
    # Barrido de las columnas j. En una columna se ordenan los aumentos por altura y fila.
    deg=[0]*n;out=[]
    for j in range(1,n):
        for i in sorted([i for i in range(j) if (i,j) in E],key=lambda i:(deg[i],i)):
            deg[i]+=1;out.append(((i,j),))
    return out
def make(n,Bs,order=None):
    order=order or list(range(len(Bs)))
    allE=set(combinations(range(n),2));S=set(e for B in Bs for e in B)
    K={(i,k) for v,k in S for i in range(v)}
    assert not K&S
    return realize(n,K)+[Bs[j] for j in order]+list(reversed(realize(n,allE-(K|S))))
def main():
    rng=Random(512849);ex=0
    for n in range(4,30):
        for j in range(8):
            vv=list(range(n));rng.shuffle(vv)
            s=rng.randrange(2,n//2+1)
            M=tuple(tuple(sorted((vv[2*i],vv[2*i+1]))) for i in range(s))
            validate(list(range(n)),make(n,[M]));ex+=1
    print('Emparejamientos arbitarios, todos pesos, dominios verificados',ex)
if __name__=='__main__':main()
