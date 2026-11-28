"""Todas las secundarias contienen hasta cuatro copias. Clasifica los lápices de dobles."""
from collections import defaultdict
from itertools import product
from math import comb
from pathlib import Path
from sys import argv
def profiles(J,k,K,e,H):
    V=k+K-8;M=J+2
    for types in [(4,), (3,2,2,2), (2,)*6]:
        delta=sum(a-1 for a in types)
        for a in set(types)|{0,1}:
            G=K-2*a;U=V-G
            if G<0 or U<0 or k-4+a<=4 or (not a and H!=K) or (a and H>M):continue
            remaining=list(types)
            if a>1:remaining.remove(a)
            if any(2*v>M for v in remaining):continue
            pure=e-(not a)
            if pure<0:continue
            top=H if a else min(M,H)
            # Plenos de dos unitarios en una recta con un solo doble.
            capA=min(U//2,U-max(0,H-int(G>0))) if a else 0
            capB=min(V//2,V-max(H,G)) if a<4 else 0
            if capA<0 or capB<0:continue
            if M<4:capA=capB=0
            for n4 in range(pure+1):
                if n4 and top<4:continue
                for n3 in range(pure-n4+1):
                    n2=pure-n4-n3
                    if n3 and top<3:continue
                    if a and max([0,2*int(n2>0),3*int(n3>0),4*int(n4>0)])!=H:continue
                    P=comb(V,2)-comb(G,2)-6*n4-3*n3-n2
                    if not 0<=P<=a*capA+(4-a)*capB:continue
                    crosses=min(P,(4-a)*min(G,U,capB))
                    if G*U>crosses+n2+2*n3+3*n4:continue
                    count3=n3+a*U+(4-a)*V-2*P
                    count4=n4+P+len(remaining)
                    ns=[count3,count4][:J]
                    if ns[-1]<=0 or (J==1 and count4):continue
                    assert sum((comb(m,2)-1)*v for m,v in enumerate(ns,3))==k*K+comb(k,2)-e-3+delta
                    yield (J,k,K,e,4-delta,*ns)
def main():
    seen=set()
    for line in Path(argv[1]).read_text().splitlines():
        j,k,K,e,H=map(int,line.split()[1:])
        if j>2 or K<=6 or k+K-4<=9:continue
        for data in profiles(j,k,K,e,H):
            if data not in seen:seen.add(data);print('f',*data)
if __name__=='__main__':main()
