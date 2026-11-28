"""Recorre filas y cortes directamente sobre las rectas de Fano."""
from itertools import combinations_with_replacement, permutations
from collections import Counter
def permsums(groups,w):
    weights=tuple(sum(w[i] for i in g) for g in groups)
    return {(a,a+b) for a,b,c in permutations(weights)}
def main():
    triples=[{(i+j)%7 for j in (0,1,3)} for i in range(7)]
    anchors=sorted(triples[0]);outs=sorted(set(range(7))-set(anchors));stats=Counter()
    for weights in combinations_with_replacement(range(1,8),4):
        u=sum(weights)+1;w=dict(zip(anchors,(u,2*u,4*u)));w.update(zip(outs,weights))
        for ordered in permutations(outs):
            live=set(range(7));previous=None
            for center in ordered:
                live.remove(center)
                groups=[e&live for e in triples if center in e]
                rows=permsums(groups,w)
                if previous is not None:
                    rows={cuts for cuts in rows if any(all(any(0<=v-c<=w[center] for v in old) for c in cuts) for old in previous)}
                previous=rows
            assert bool(previous)==(w[ordered[-1]]==w[ordered[-2]])
            stats.update(ordenes=1,pilas=int(bool(previous)))
    print(dict(stats))
if __name__=='__main__':main()
