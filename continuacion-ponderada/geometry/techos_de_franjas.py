"""Desplaza el corte terminal al ensancharse una fila de la escalera."""
from collections import Counter
from math import ceil
from itertools import combinations
from random import Random
from franjas_por_mitades import strip
from franjas_de_anchos_variables import actual_space


def relaxed_profile(rows):
    n=len(rows)-1
    if n==1:return [(1,)]*rows[1]
    m=n//2
    top=[(n,)]*rows[n]
    rest=rows[:m+1]
    active=[]
    for i in range(1,m):
        if rows[n-i]:
            active.append(i)
            top.extend([(i,n)]*rows[n-i])
            rest[i]-=rows[n-i]
            if rest[i]<0:return None
    if any(b-a>1 for a,b in zip(active,active[1:])):return None
    if active and any(rest) and active[-1]<m-1:return None
    small=relaxed_profile(rest)
    if small is None:return None
    if len(small)%2:return None
    h=len(small)//2
    return top+[x+tuple(m+t for t in y) for x,y in zip(small[:h],small[h:])]


def roof(groups,lines,d,cycle=False,reverse=False,keep_order=False,regular_filler=None,packed_filler=None):
    if not keep_order:groups=sorted(groups,reverse=reverse)
    size=sum(groups)
    tracks=[[] for j in range((size+d-1)//d)]
    price=Counter()
    regular=Counter()
    width=0
    for index,g in enumerate(groups):
        old=width
        width+=groups[index-1] if index else 0
        for j in range((width+d-1)//d):
            v=min(max(old-j*d,0),d)
            u=min(width-j*d,d)
            if 0<v<d:
                cost=u-v-1
                if not 0<=cost<g:return None,price
                for k in range(v+1,u):
                    tracks[j].append((k,u))
                    price.update((k,u-k))
            else:
                cost=0
            if u<d:
                for h in range(g-cost):
                    v=(h-(g-cost-1))%u if cycle else 0
                    if v:
                        tracks[j].append((v,u))
                        price.update((v,u-v))
                    else:
                        tracks[j].append((u,))
                        price[u]+=1
            else:
                regular[j]+=g-cost
    b=Counter()
    for line in lines:
        b.update(range(1,len(line)))
    if max(b)>d:return None,price
    remaining=[0]+[b[j]-price[j] for j in range(1,d+1)]
    odd=d//(d&-d)
    if min(remaining)<0:return None,price
    if packed_filler is not None:
        left=packed_filler(remaining,sorted(regular.items()))
    elif regular_filler is not None:
        left=regular_filler(remaining)
    elif odd==1:
        left=relaxed_profile(remaining)
        if left is None:return None,price
    else:
        if any(remaining[j]<remaining[j+1] for j in range(1,d-1)):return None,price
        if any(v%odd for v in remaining):return None,price
        left=strip(remaining)
    assert len(left)==sum(regular.values())
    for j, h in sorted(regular.items()):
        tracks[j].extend(left[:h])
        del left[:h]
    assert not left
    # Allés enteros sobre la escalera física. Las alturas difieren por prefijo de rayos.
    board={};offset=0
    for j,rows in enumerate(tracks):
        for k,cuts in enumerate(reversed(rows)):
            for x in range(cuts[-1]):
                board[d*j+x,k]=x+1 in cuts
        # Acaban abajo en y=0 para todas las columnas.
    dist=Counter()
    actual={}
    for (x,y),mark in sorted(board.items(),key=lambda z:-(sum(z[0]))):
        n=0 if mark else 1+min(actual.get((x+1,y),10**9),actual.get((x,y+1),10**9))
        actual[x,y]=n
        dist[n]+=1
    expected=Counter()
    for line in lines:
        expected.update({j:len(line)-1-j for j in range(len(line)-1)})
    assert dist==expected,(groups,d,dist,expected)
    return len(board),price


def main():
    rng=Random(614401);fig=Counter();exclusive=[]
    for trial in range(180):
        d=rng.choice([2,4,8,16])
        n=rng.randrange(5,13)
        groups=[rng.randint(2,d+3) for _ in range(n)]
        lock=set();ll=[]
        for _ in range(30):
            I=rng.sample(range(n),rng.randint(3,min(n,d+1)))
            line=[(i,rng.randrange(groups[i])) for i in I]
            pairs={frozenset(p) for p in combinations(line,2)}
            if pairs.isdisjoint(lock):
                lock|=pairs
                ll.append(line)
        lines=actual_space(groups,ll)
        for D in (d,):
            result,cnt=roof(groups,lines,D)
            if result is None:result,cnt=roof(groups,lines,D,True)
            fig['espacios']+=1
            if result is not None:
                fig['tableros']+=1
                fig['casillas']+=result
                fig['con parte larga en transición']+=any(k>=3 and v for k,v in cnt.items())
    print(dict(fig))
    for q in (3,5,7,11):
        g=[q]*(q+1)
        ls=actual_space(g,[[(i,(a+b*i)%q) for i in range(q)]+[(q,b)]
               for a in range(q) for b in range(q)])
        print('PG',q,[(d,roof(g,ls,d)[0] is not None) for d in range(q,2*q+2)])

def quo(x,y,q):
    modulus={4:7,8:11,16:19}[q]
    v=0
    while y:
        if y&1:v^=x
        y//=2;x*=2
        if x>=q:x^=modulus
    return v


def dense():
    from franjas_de_anchos_variables import folded_area
    for q in (4,8,16):
        rng=Random(q+303)
        stat=Counter()
        first=False
        for i in range(100):
            groups=[rng.choice([q-1,q,q,q+1]) for _ in range(q+1)]
            lines=[]
            for x in range(q):
                for y in range(q):
                    line=[(j,x^quo(y,j,q)) for j in range(q)]+[(q,y)]
                    line=[(j,t) for j,t in line if t<groups[j]]
                    if len(line)>=3:lines.append(line)
            ls=actual_space(groups,lines)
            target=max(len(L)-1 for L in ls)
            if q<target:continue
            # Una sola desigualdad de signo adverso para toda permutación excluye el algoritmo anterior.
            absent=False
            for pow2 in range(1,q.bit_length()):
                r=1<<pow2
                minimum=sum(min(u*(v%r),v*(u%r)) for u,v in combinations(groups,2))
                if minimum>sum(folded_area(len(L)-1,r) for L in ls):absent=True
            for mode in (False,True):
                area,_=roof(groups,ls,q,mode)
                if area is not None:
                    stat['casos resueltos']+=1
                    stat['sólo con ciclos']+=int(mode)
                    stat['descartan todos los órdenes anteriores']+=int(absent)
                    if absent and not first:
                        first=True
                        print('Ejemplo estricto',groups,'ciclo',mode,'área',area)
                    break
        print('Modificaciones de PG(2,%d)'%q,dict(stat))

def modular_test():
    rng=Random(88104)
    result=Counter()
    for d,Q in ((2,7),(4,17),(8,23),(16,37)):
        for _ in range(8):
            n=rng.randint(d+1,2*d+5)
            choices=[v for v in range(max(d-1,Q//2),Q+1) if v%d in (0,d-1)]
            groups=[rng.choice(choices) for j in range(n)]
            # Los bloques largos de cada tanda usan pendientes del cuerpo primo.
            raw=[]
            for start in range(0,n,d+1):
                k=min(n-start,d+1)
                for a in range(Q):
                    for b in range(Q):
                        line=[(start+i,(a+b*i)%Q) for i in range(k)
                              if (a+b*i)%Q<groups[start+i]]
                        if len(line)>=3:raw.append(line)
            lines=actual_space(groups,raw)
            gs=sorted([v for v in groups if v%d==0])
            minus=sorted([v for v in groups if v%d],reverse=True)
            gs+=minus
            batches=[minus[i:i+d] for i in range(1,len(minus),d)]
            cost_limit=sum(v[0]+max(0,len(v)-2) for v in batches)
            if sum(len(L)>=d for L in lines)<cost_limit:continue
            area,price=roof(gs,lines,d,keep_order=True)
            assert area is not None
            assert price[d-1]==cost_limit,(gs,d,price,cost_limit)
            assert all(price[j]<=price[j+1] for j in range((d+1)//2,d-1))
            deltas=[price[d-j]-price[j] for j in range(1,(d+1)//2)]
            assert all(a>=b for a,b in zip(deltas,deltas[1:])) and all(v>=0 for v in deltas)
            result['geometrías']+=1
            result['sitios']+=area
            result['más de una tanda']+=len(batches)>1
    print('Dos residuos modulares',dict(result))

if __name__=='__main__':main();dense();modular_test()
