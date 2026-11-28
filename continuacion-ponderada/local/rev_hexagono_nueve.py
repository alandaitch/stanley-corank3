"""Reconstruye las filas de la familia hexagonal y sus intervalos entre prefijos."""
from collections import Counter
from functools import cache
from itertools import accumulate,combinations
from pathlib import Path


def matchings(vertices):
    if not vertices:
        yield frozenset();return
    i,*rest=vertices
    for j in rest:
        for ms in matchings([x for x in rest if x!=j]):
            yield ms|{(1<<i)|(1<<j)}
@cache
def coefficients(mask):
    m,e=divmod(mask,16)
    return (2*m.bit_count()+e,*[(m>>j).bit_count() for j in range(9)])
@cache
def lt(a,b):
    return all(x<=y for x,y in zip(coefficients(a),coefficients(b)))
@cache
def window(old,lower,step):
    c=list(accumulate(lower,initial=0))
    assert old!=0 and old//16&(step//16)==0
    if any(lt(old,z) and lt(z,old+step) for z in c[1:-1]):return True
    for a,b in zip(c,c[1:]):
        if not (lt(old,a) or lt(b,old+step) or lt(b-a,step+1)):return False
    return True

def main():
    H=Path(__file__).resolve().parent.parent/'hall'
    allm=set(matchings(list(range(6))))
    configs={tuple(sorted([u|128 for u in A]+[u|256 for u in B]+[448]))
             for A in allm for B in allm if A.isdisjoint(B)}
    seen=set();tr=0
    for line in (H/'siete_modulos_liberados.cert').read_text().splitlines():
        front,r0,r1,r2=line.split(' /');l,rest=front.removeprefix('cert ').split(' : ')
        ls=tuple(sorted(map(int,l.split())));flag,alpha,q=map(int,rest.split())
        assert ls in configs and 0<=flag<64 and 0<=alpha<2 and q in (7,8)
        key=(ls,flag,alpha);assert key not in seen;seen.add(key)
        rows=[tuple(map(int,r.split())) for r in (r0,r1,r2)]
        f=flag.bit_count()+alpha
        assert Counter(rows[0])==Counter([16*(1<<i)+(flag>>i&1) for i in range(6)]+[1]*alpha)
        def gs(q,S):
            gids=[];avail=S
            for m in ls:
                if m>>q&1 and m&S:gids.append(16*(m&S));avail^=m&S
            return gids+[16*(1<<j) for j in range(9) if avail>>j&1]+[2]*(f//2)+[1]*(f%2)
        assert Counter(rows[1])==Counter(gs(q,127))
        assert Counter(rows[2])==Counter(gs(15-q,127|(1<<q)))
        for i,p in ((0,6),(1,q)):
            pos=0
            for j,part in enumerate(rows[i]):
                if i==1 and part==2:
                    assert window(pos+1,rows[i+1],16<<p);tr+=1
                pos+=part
                if j+1<len(rows[i]):
                    assert window(pos,rows[i+1],16<<p);tr+=1
    assert len(seen)==len(configs)*128
    print('Hexágonos etiquetados',len(configs),'firmas completadas',len(seen),'ventanas centrales',tr)
if __name__=='__main__':main()
