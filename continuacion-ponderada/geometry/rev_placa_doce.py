"""Mosaico residual de altura 12. Recorre cada sitio y propaga los inventarios posibles."""
from functools import cache
from itertools import product
from collections import Counter

H=12
stride=49
deltas=(0,1,stride,stride**2)

@cache
def inventory(w,l,r):
    if not w:
        return int(all(not l or z%l <= 1+(z%r if r else 7) for z in range(H)))
    # La frontera recuerda siempre el vecino norte, o el recién elegido vecino oriental.
    # La fila superior completa está marcada. Sólo queda inferir las once inferiores.
    states={tuple(0 for _ in range(w)):1}
    for z in range(1,H):
        for x in reversed(range(w)):
            nx={}
            for frontier,mask in states.items():
                east=frontier[x+1] if x+1<w else (z%r if r else 8)
                north=frontier[x]
                for d in [0,min(east,north)+1]:
                    if d>=4 or (x==0 and l and d+1<z%l):continue
                    to=frontier[:x]+(d,)+frontier[x+1:]
                    nx[to]=nx.get(to,0) | (mask<<deltas[d])
            states=nx
    result=0
    for bits in states.values():result|=bits
    return result

def main():
    tally=Counter()
    for ns in product(range(12),range(6),range(12),range(9)):
        total=sum((i+1)*v for i,v in enumerate(ns))
        if total%H:continue
        whole=total//H
        forced={m for m,cap in ((3,8),(4,6)) if ns[m-1]>=cap}
        yes=False
        for w in range(min(whole,4)+1):
            for a in range(whole-w+1):
                b=whole-w-a
                for p,q in [(3,4),(4,3)]:
                    l=p if a else 0
                    r=q if b else 0
                    if not forced<={l,r}:continue
                    small=list(ns);small[p-1]-=(H//p)*a;small[q-1]-=(H//q)*b
                    if min(small)<0:continue
                    index=sum(sum(small[t:])*deltas[t] for t in (1,2,3))
                    if (inventory(w,l,r)>>index)&1:
                        yes=True;break
                if yes:break
            if yes:break
        assert yes,(ns,forced)
        tally[(3 in forced,4 in forced)]+=1
    print(dict(tally),'total',sum(tally.values()),'módulos',inventory.cache_info().currsize)

if __name__=='__main__':main()
