"""Cuenta rectas racionales por segunda diferencia en direcciones primitivas."""
from itertools import combinations
from math import gcd
from collections import Counter

def num(d,u,v,m):
    def walks(k):return max(0,d-(k-1)*abs(u))*max(0,d-(k-1)*abs(v))
    return walks(m)-2*walks(m+1)+walks(m+2)
def census(d):
    H=Counter()
    for u in range(d):
        for v in range(1-d,d):
            if not u and v<=0 or gcd(u,v)!=1:continue
            for m in range(2,d+1):
                n=num(d,u,v,m)
                if n:H[m]+=n
    seen={}
    pts=[(x,y) for x in range(d) for y in range(d)]
    for i,j in combinations(pts,2):
        u,v=j[0]-i[0],j[1]-i[1];a=gcd(u,v);u//=a;v//=a
        if u<0 or (u==0 and v<0):u,v=-u,-v
        line=(u,v,v*i[0]-u*i[1]);seen.setdefault(line,set()).update((i,j))
    assert Counter(map(len,seen.values()))==H
    return sum(H.values())
def main():
    small=sum(census(d) for d in range(3,11));large=0;lower=0
    for v in (3,5,7):
        for M in (3,5,7,9):
            d=36*(v+1)*(M+1)**3
            for m in range(3,M+1):
                lo=(d+m-1)//m;hi=2*d//(2*m-1)
                counted=sum(num(d,1,z,m) for z in range(lo,hi+1))
                assert 18*m**3*counted>=d**3 and counted>(v+1)*d*d
                large+=1;lower+=counted
    print('rectas geométricas enumeradas',small,'cotas enteras',large,'rectas certificadas',lower)
if __name__=='__main__':main()
