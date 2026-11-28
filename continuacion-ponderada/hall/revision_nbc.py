"""Lee el molde de cortes como cajas y compara numeradores con enteros exactos."""
from itertools import permutations
from collections import Counter
from semilineal import matroidal,numerador


def main():
    L=[frozenset((v,(v+1)%7,(v+3)%7)) for v in range(7)]
    a=[1<<i for i in range(7)]
    Q,t=matroidal(a,L); stats=Counter()
    for perm in permutations(range(7)):
        pref=[0]
        for w in perm:pref.append(pref[-1]+a[w])
        cajas=[]
        for i in range(1,7):
            for j in range(i+1,7):
                A,B=perm[i],perm[j]
                linea=next(l for l in L if A in l and B in l)
                primero=next(p for p in perm if p in linea)
                if primero not in (A,B):continue
                cajas.append((pref[i],pref[j]-pref[i],pref[-1]-pref[j]))
        assert len(cajas)==t
        actual=numerador(cajas)
        if Q==actual:stats['iguales']+=1
        else:stats['distintos']+=1
        if perm==tuple(range(7)):
            e=next(j for j in range(sum(a)+1) if Q.get(j,0)!=actual.get(j,0))
            print('primera diferencia de numeradores en orden natural:',e,Q.get(e,0),actual.get(e,0))
    print(dict(sorted(stats.items())))

if __name__=='__main__':main()
