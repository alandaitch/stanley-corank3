"""Control del criterio completo con triples arcoíris."""
from itertools import combinations
from random import Random
from collections import Counter
from tres_pesos_sin_arcoiris import test
def main():
    rng=Random(2643);stats=Counter()
    for k in range(250):
        c,a=rng.randrange(2,7),rng.randrange(2,7);l=2*rng.randrange(1,4);sizes=(c,a,l);N=sum(sizes);color=[0]*c+[1]*a+[2]*l
        triples=[];free=set(combinations(range(N),2));cand=list(combinations(range(N),3));rng.shuffle(cand);counts=Counter()
        for tr in cand:
            pairs=set(combinations(tr,2));kind=tuple(sorted(color[i] for i in tr))
            if len(set(kind))==3 and counts[kind]==l:continue
            if pairs<=free and rng.randrange(4):
                free-=pairs;counts[kind]+=1;triples.append(set(tr))
        rainbow=counts[0,1,2]
        if not rainbow or any(2*((counts[g,g,2]+l-1)//l)+1>sizes[g] for g in (0,1)):
            stats['fuera_del_criterio']+=1;continue
        w=sorted(rng.sample(range(1,15),3));vol=test(sizes,[w[1],w[2],w[0]],triples,rainbow)
        stats.update(espacios=1,triples_arcoiris=rainbow,monomios=vol,diez_tipos=int(len([n for n in counts.values() if n])==10))
    print(dict(stats))
if __name__=='__main__':main()
