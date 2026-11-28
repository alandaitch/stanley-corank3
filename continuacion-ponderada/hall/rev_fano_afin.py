"""Pinta clases Fano y evalúa exactamente las posibles cajas afines dilatadas."""
from itertools import combinations,product,permutations
from collections import Counter
P=range(1,8);lines={tuple(sorted((x,y,x^y))) for x,y in combinations(P,2)}
nonrainbow=Counter();bad=0
for f in product(range(3),repeat=7):
    if len(set(f))!=3:continue
    if any(len({f[x-1] for x in l})==3 for l in lines):bad+=1;continue
    nonrainbow[tuple(sorted(Counter(f).values()))]+=1
assert set(nonrainbow)=={(1,2,4)}
boxes=set(permutations((1,2,4)));I=set().union(*(set(product(*(range(j) for j in b))) for b in boxes))
# La independencia del dual equivale a que el complemento contiene una base primal.
from math import comb
f=[sum(not any(set(P).difference(S)<=set(L) for L in lines) for S in combinations(P,d)) for d in range(5)]
h=[sum(f[s]*(-1)**(d-s)*comb(4-s,d-s) for s in range(d+1)) for d in range(5)]
print('coloraciones sin líneas tricolores',sorted(nonrainbow.items()),'con líneas tricolores',bad)
print('h dual Fano',h,'h con las seis cajas máximas permitidas',sorted(Counter(sum(v) for v in I).items()))
assert h==[1,3,6,10,8] and sum(sum(v)==4 for v in I)==6
