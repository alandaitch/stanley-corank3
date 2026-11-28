"""Comprueba incrustaciones por diferencias y elimina pesos auxiliares en pilas genuinas."""
from collections import Counter
from itertools import combinations
from random import Random
from concatenar import completo,local,verificar,colineal,grupos,cabe,cortes

def sidon(m):
    paso=2*m*m+1
    S=tuple(paso*i+i*i for i in range(m))
    v=2*S[-1]+1
    assert len({(u-w)%v for u in S for w in S if u!=w})==m*(m-1)
    return S,v

def auditar_incrustacion(m,largas):
    S,v=sidon(m);orig=completo(set(range(m)),largas)
    # Las rectas ordinarias del ambiente se representan implícitamente.
    usados=set();interiores=set()
    for L in orig:
        if len(L)<=2:continue
        R=sorted(S[i] for i in L)
        for t in range(v):
            Z={(x+t)%v for x in R}
            pares=set(map(frozenset,combinations(Z,2)))
            assert not usados&pares
            usados.update(pares)
            J=frozenset(i for i in range(m) if S[i] in Z)
            if len(J)>2:interiores.add(J)
    assert interiores=={l for l in orig if len(l)>2}
    return v,len(usados)

def proyectar(S,L,w,tr):
    P=set(S);ls=set(l&S for l in L if len(l&S)>=2);out=[];Z=set(P)
    for p,orden in tr:
        if colineal(Z,ls):break
        if p not in Z:continue
        out.append((p,tuple(frozenset(g&Z) for g in orden if g&Z)))
        Z.remove(p)
    assert out and colineal(Z,ls)
    return verificar(P,ls,w,out)

def main():
    rng=Random(11943);st=Counter()
    for m in range(4,9):
        P=set(range(m));largas=[]
        for _ in range(3*m):
            r=set(rng.sample(range(m),rng.randrange(3,min(m,6))))
            if all(len(r&l)<=1 for l in largas):largas.append(r)
        v,np=auditar_incrustacion(m,largas)
        print('originales',m,'grupo cíclico',v,'pares en rectas largas',np)
    # Fano cíclico da pilas reales con espesores auxiliares positivos.
    P=set(range(7));L=completo(P,[{i,(i+1)%7,(i+3)%7} for i in range(7)])
    for k in range(3,7):
        for S in map(set,combinations(sorted(P),k)):
            if colineal(S,L):continue
            w={p:rng.randint(1,6) for p in sorted(S)}
            t=1+len(P-S);a={p:t*w[p] if p in S else 1 for p in P}
            pila=local(P,L,a)
            assert pila
            st['pilas']+=1;st['monomios proyectados']+=proyectar(S,L,w,pila)
            st['pilas con centro auxiliar']+=any(p not in S for p,cs in pila)
    print(dict(st))
if __name__=='__main__':main()
