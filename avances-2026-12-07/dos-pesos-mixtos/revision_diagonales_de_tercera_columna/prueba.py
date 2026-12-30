"""Revisión DTC2. Pruebas de contacto con dos columnas ordinarias."""
from collections import Counter

stats = Counter()


def simulate(k,c,a,h):
    b = (k+1)*c-a
    r = c-a
    lo = [h-a, b+a-c, 0, -r, h-r]
    hi = [h-a, b+c, b+c+a, c+2*a, h-r]
    shift = lambda z: [(i*b+t)%c for i,t in enumerate(z,1)]
    s = shift(lo)
    assert s[2]==s[3] and (s[1]-s[2])%c==a
    assert shift(hi)==[s[0],s[2],s[3],s[1],s[4]]
    marks = {(2*b+a,b),(4*b,a),(4*b-r,c+a)}
    for i in range(k):
        marks.add((2*b+(i+1)*c,b+a-i*c))
    for i,(bot,top) in enumerate(zip(lo,hi),1):
        marks.update((i*b,y) for y in range(bot,-2*c,-c))
        marks.update((i*b,y) for y in range(top,b+5*c,c))
    q = Counter()
    v = [10**7]*(5*b+2)
    for y in range(b+4*c,-2*c,-1):
        for x in reversed(range(1,5*b+1)):
            v[x] = 0 if (x,y) in marks else min(v[x],v[x+1])+1
            if y>=b+3*c:
                continue
            i = (x-1)//b
            if lo[i]<y<=hi[i]:
                q[v[x]] += 1
            else:
                off = lo[i] if y<=lo[i] else hi[i]
                assert v[x] == (off-y)%c+(-x)%b
    assert q==Counter({j:(k+6)*min(j+1,b+c-1-j,c) for j in range(b+c-1)})
    stats["pruebas"]+=1
    stats["celdas interiores"]+=sum(q.values())
    stats["celdas y entorno"]+=(b+5*c-1)*5*b


for c in range(3,13):
    for a in range(1,(c+1)//2):
        for k in (1,2,3,6):
            for h in (1,c):
                simulate(k,c,a,h)
for a in range(1,31):
    c = 3*a
    for k in range(1,30):
        b = k*c+2*a
        for s in (a,2*a):
            for t in (0,a,2*a):
                v,h = (s-b)%c, (t-b-1)%c+1
                assert (h<v)==(s==a and t==0)
                stats["residuos"]+=1

print(dict(stats))
