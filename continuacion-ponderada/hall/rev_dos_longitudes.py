"""Doble teselación con lados consecutivos, control directo contra incidencias."""
from itertools import product,combinations,accumulate
from collections import Counter,defaultdict
from random import Random

def space(q, kept):
    # Diseño transversal con cinco o siete grupos sobre un cuerpo primo.
    gs=[[(i,x) for x in range(kept if i==0 else q)] for i in range(s+1)]
    blocks=[]
    all_points=set().union(*map(set,gs))
    for a,b in product(range(q),repeat=2):
        blocks.append(sorted(all_points&{(i,(i*a+b)%q) for i in range(s+1)}))
    ls=set()
    for G in gs+blocks:
        pairs=set(combinations(sorted(G),2));assert not pairs&ls;ls|=pairs
    assert len(ls)==len(all_points)*(len(all_points)-1)//2
    return [len(G) for G in gs if G],Counter(map(len,blocks))

def calc(g,counts,s,sign):
    regions=defaultdict(list);dest=Counter();W=sum(g);y=0
    for h in g[:-1]:
        w=W-y-h;n=(w*sign)%s;p=s+sign
        widths=[p]*n+[s]*((w-p*n)//s); assert sum(widths)==w
        r.shuffle(widths);x=0
        for a in widths:regions[a].append((x,y,h));x+=a
        y+=h
    t=s+sign
    H=sum(h for _,_,h in regions[t]);assert 2*H%s==0
    fixed=s+int(sign==1);need=2*H//s
    if counts[fixed]<need:return 0
    home={s:counts.copy(),t:Counter({fixed:need})};home[s][fixed]-=need
    board=set();marks=set()
    for a,rr in regions.items():
        hsum=sum(h for _,_,h in rr);slope=sum(home[a].values())-2*len(rr)
        assert slope>=0 and (slope%2==0 or a%2)
        tape=[x for x in range(a-1) for _ in range(slope//2+(slope%2 and 2*x<a-1))]
        for x,y,h in rr:
            for i,j in product(range(a),range(h)):
                board.add((x+i,y+j))
                if i+1==a or j+1==h:marks.add((x+i,y+j))
            for j in range(min(h-a+1,len(tape))):marks.add((x+tape.pop(),y+j))
        assert not tape
    frontier=marks;rem=board-marks;tot=0
    for j in range(s):
        assert len(frontier)==sum(c*(l-j-1) for l,c in counts.items())
        tot+=len(frontier)
        frontier=rem&({(x-1,y) for x,y in frontier}|{(x,y-1) for x,y in frontier});rem-=frontier
    assert tot==len(board)
    return tot

if __name__=='__main__':
    r=Random(17238);stats=Counter()
    for s in (3,4,5,6):
        for q in [a for a in (7,11,13,17,19,23,29,31,37,41) if a>=s*(s-1)][:3]:
            for keep in (0,s+1,q//2,q-1,q):
                g,f=space(q,keep)
                if min(g)<s+1:continue
                r.shuffle(g);G=max(g);g.remove(G);g.append(G)
                p=calc(g,f,s,1);m=calc(g,f,s,-1)
                assert p or m
                stats.update(disenos=1,sitios=p+m,solo_mas=int(not m),solo_menos=int(not p),mixtos=int(len(f)==2))
    print(dict(stats))
