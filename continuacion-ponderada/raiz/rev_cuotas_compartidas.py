"""Reconstrucción racional y comparación exhaustiva del ejemplo de seis puntos."""
from collections import Counter
from itertools import accumulate, combinations, product


def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))

def run():
    points=[(0,0,1),(1,0,1),(0,1,1),(1,0,0),(0,1,0),(1,2,0)]
    lines={tuple(i for i,p in enumerate(points) if not det(x,y,p)) for x,y in combinations(points,2)}
    rows=[(2,1,1,1),(2,1,1),(1,1,1)]
    cuts=[tuple(accumulate(row))[:-1] for row in rows]
    def arcs(i,g,h):
        return all(any(d in (c,c+1) and (g<=di)==(h<=ci) for di,d in enumerate(cuts[i]))
                   for ci,c in enumerate(cuts[i+1]))
    tracks=[t for t in product(*(range(len(row)) for row in rows)) if all(arcs(i,t[i],t[i+1]) for i in range(2))]
    typed=[tuple(row[j] for row,j in zip(rows,t)) for t in tracks]
    found=nominal=volume=0
    for i,u in enumerate(tracks):
        for j in range(i+1,len(tracks)):
            v=tracks[j]
            if any(x==y for x,y in zip(u,v)):continue
            if sorted(typed[i]+typed[j])!=[1,1,1,1,2,2]:continue
            found+=1
            nominal+=sorted(typed[i])==sorted(typed[j])==[1,1,2]
            for a,b in ((2,1),(1,3),(7,2),(8,1)):
                w=[b,b,b,a,a,b];M=sum(w)
                mon=set()
                for s,row in enumerate(rows):
                    parts=[q*b+(a-b)*(h in (u[s],v[s])) for h,q in enumerate(row)]
                    for cut in list(accumulate(parts))[:-1]:
                        mon.update(product(range(cut),range(sum(parts)-cut),range((s+1)*b)))
                P=Counter({0:1})
                for L in lines:P[M-sum(w[t] for t in L)]-=1
                for t,vv in enumerate(w):P[M-vv]+=sum(t in L for L in lines)-1
                P[M]=-sum(P.values())
                got=[Counter(map(sum,mon))[h] for h in range(M-2)]
                expected=[P[h] for h in range(M-2)]
                for _ in range(3):expected=list(accumulate(expected))
                assert got==expected
                volume+=len(mon)
    assert found>0 and nominal==0
    print('rectas',len(lines),'caminos',len(tracks),'familias agregadas',found,'nominales',nominal,'monomios',volume)

if __name__=='__main__':run()
