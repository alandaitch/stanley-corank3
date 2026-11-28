from residuos_cinco import palabras,pulsos
from fractions import Fraction as F
from math import ceil
def main():
    cache={}
    for seq in palabras(10,6,3):
        P=len(seq);D=[pulsos(seq,j) for j in (1,2,3)];mx=list(map(max,D))
        deltas=[F(seq.count(j),P)-v for j,v in zip((1,2,3),(F(1,3),F(1,5),F(1,10)))]
        for u in range(P):
            score=0
            for d,m,delta in zip(D,mx,deltas):
                q=d[(u+1)%P]-d[u]
                coeff=max(F(m),F(m-q,2),F((m-q)*5-d[u],8))
                score=max(score,ceil(2*coeff/(delta*P**2)))
            if u not in cache or cache[u][0]>score:cache[u]=score,seq
    print('umbral',max(v[0] for v in cache.values()),flush=True)
    for u,(s,seq) in sorted(cache.items()):print(u,s,''.join(map(str,seq)),flush=True)
if __name__=='__main__':main()
