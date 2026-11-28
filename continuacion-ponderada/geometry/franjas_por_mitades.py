"""Construye tramos por bisección y verifica todas las distancias en la escalera."""
from collections import Counter
from itertools import accumulate,combinations
from math import gcd
from random import Random

def strip(freq, divisible=False):
    # freq[j] es la demanda de partes de ancho j; el máximo puede ser excepcional.
    r=len(freq)-1
    assert all(freq[j]>=freq[j+1] for j in range(1,r-1))
    area=sum(j*c for j,c in enumerate(freq))
    assert area%r==0
    rows=[(r,)]*freq[r]
    if r==1:return rows
    a=r//2;b=r-a
    rest=list(freq[:a+1])
    for i in range(1,(r-1)//2+1):
        pairs=freq[r-i]
        assert pairs<=rest[i]
        rows.extend([(i,r)]*pairs)
        rest[i]-=pairs
    height=area//r-len(rows)
    if not height:return rows
    if a==b and not divisible:
        small=strip(rest)
        assert len(small)==2*height
        lower,upper=small[:height],small[height:]
    else:
        assert all(v%r==0 for v in rest)
        lower=strip([a*(v//r) for v in rest],True)
        upper=strip([b*(v//r) for v in rest]+[0]*(b-a),True)
    assert len(lower)==len(upper)==height
    rows.extend(x+tuple(a+t for t in y) for x,y in zip(lower,upper))
    return rows

def validate_strip(rows,r):
    for old,new in zip(rows,rows[1:]):
        assert all(x in new or x+1 in new for x in old)
    actual=Counter()
    for cut in rows:
        assert cut[-1]==r
        actual.update(y-x for x,y in zip((0,)+cut,cut))
    return actual

def board(groups,flat,d):
    W=sum(groups)
    b=[0]+[sum(len(q)>j for q in flat) for j in range(1,d+1)]
    rows=strip(b)
    assert validate_strip(rows,d)==Counter({j:b[j] for j in range(1,d+1) if b[j]})
    segments=[]
    for i,g in enumerate(groups):
        height=sum(groups[:i])
        if height:segments.extend([height]*(g//d))
    # Las franjas se leen de derecha a izquierda a altura creciente.
    used=0;east=[];counts=Counter()
    for height in segments:
        part=rows[used:used+height]
        used+=height
        for x in reversed(range(d)):
            col=[];north=10**9
            for j,cut in enumerate(part):
                y=height-1-j
                east_value=east[y] if y<len(east) else 10**9
                val=0 if x+1 in cut else 1+min(north,east_value)
                assert val==min(c-1-x for c in cut if c>x)
                counts[val]+=1;col.append(val);north=val
            east=col[::-1]
    assert used==len(rows)
    expected=Counter()
    for L in flat:expected.update({j:len(L)-1-j for j in range(len(L)-1)})
    assert counts==expected
    return sum(counts.values()),any(b[j]%d for j in range(1,d+1))

def geom(d,cyclic,rng):
    s=rng.randint(5,11)
    if rng.randrange(2):
        gs=[d]*s
    else:
        gs=[d*rng.choice([1,1,2]) for _ in range(s)]
    used=set();long=[]
    for step in range(60):
        indexes=rng.sample(range(s),rng.randint(3,min(s,d+1)))
        arc=[(i,rng.randrange(gs[i])) for i in indexes]
        orbit=[]
        for shift in range(d if cyclic else 1):
            new=frozenset((i,(j//d)*d+(j+shift)%d) for i,j in arc)
            orbit.append(new)
        newpairs={frozenset(p) for line in orbit for p in combinations(line,2)}
        if used.isdisjoint(newpairs):used.update(newpairs);long.extend(orbit)
    assert len(used)==sum(len(x)*(len(x)-1)//2 for x in long)
    for i in range(s):
        for j in range(i):
            for x in range(gs[i]):
                for y in range(gs[j]):
                    pair=frozenset(((i,x),(j,y)))
                    if pair not in used:long.append(pair)
    return board(gs,long,d)

def main():
    rng=Random(6684102);totals=Counter()
    for d in (2,4,8,16,32,3,5,6,7,9,10,12,14,15,21):
        for j in range(5):
            area,odd=geom(d,d&(d-1)!=0,rng)
            totals['espacios']+=1
            totals['casillas']+=area
            totals['sin divisibilidad completa']+=odd
    print(dict(totals))
    data=0
    for r in range(1,64):
        factor=r
        while not factor%2:factor//=2
        for trial in range(30):
            counts=sorted([rng.randrange(3*r+1)*factor for _ in range(r-1)],reverse=True)+[rng.randrange(r+1)*factor]
            if not counts:continue
            diff=(-sum((j+1)*a for j,a in enumerate(counts)))%r
            counts[0]+=diff
            row=strip([0]+counts)
            assert validate_strip(row,r)==Counter({j+1:a for j,a in enumerate(counts) if a})
            data+=1
    print('Perfiles de franjas adicionales',data)
if __name__=='__main__':main()
