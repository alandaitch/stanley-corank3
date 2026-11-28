"""Proyecciones amplias del presupuesto de área con momento puro certificado."""
from collections import defaultdict
from math import comb,isqrt
from pathlib import Path
from sys import argv
def bounds(J,k,K,e,c,H,a):
    V=k+K-6;G=K-2*a
    if G<0 or G>V or (a==2 and c) or (a==3 and not c) or (not a and H!=K) or (a and H>J+2) or k-3+a<=4:return
    ns=1-int(a==3) if c else 3-comb(a,2);t=3 if c else 2
    if ns and J+2<2*t or not H:return
    bottom=H+2*(e-1);top=min(H+(e-1)*min(H,J+2),V*e,(V+isqrt(V*V+4*V*e*(e-1)))//2)
    base=3*V-a*G-(not a)*G-2*(e-(not a))
    return base+bottom+ns*(t-1)*(2-(J+2-2*t)),base+top+ns*(t-1)*2
def emit(J,k,K,e,c,hs):
    options=[b for H in hs for a in range(4) if (b:=bounds(J,k,K,e,c,H,a)) and b[0]<=b[1]]
    if not options:return
    lo=min(b[0] for b in options);hi=max(b[1] for b in options)
    area=k*K+comb(k,2)-e+1-c
    nums=list(range(3,J+3));coeff=lambda m:comb(m,2)-1
    data=[]
    for z in nums:
        for q in [[int(m==z) for m in nums],[int(m<=z) for m in nums],
                  [(m-2)*int(m<=z) for m in nums],[coeff(m)*int(m<=z) for m in nums],
                  [int(m>=z) for m in nums],[max(0,m-z+1) for m in nums]]:
            # Se reserva una secundaria máxima; el resto se relaja fraccionariamente.
            v=area-coeff(J+2);mn=min((v*x)//coeff(m) for m,x in zip(nums,q))+q[-1]
            mx=max((v*x)//coeff(m) for m,x in zip(nums,q))+q[-1]
            if q==[m-2 for m in nums]:mn=max(mn,lo);mx=min(mx,hi)
            data.extend((mn,mx))
    print(J,k,K,e,c,*data,flush=True)
def main():
    tab=defaultdict(set);J=int(argv[2])
    for l in Path(argv[1]).read_text().splitlines():
        w=l.split()
        if len(w)!=6 or w[:2]!=['r',str(J)]:continue
        k,K,e,H=map(int,w[2:])
        if e>1:tab[k,K,e].add(H)
    for (k,K,e),hs in sorted(tab.items()):
        for c in (0,1):emit(J,k,K,e,c,hs)
if __name__=='__main__':main()
