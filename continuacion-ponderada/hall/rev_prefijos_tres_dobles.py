"""Revisión del filtro final desde las alturas candidatas, con particiones explícitas."""
from functools import lru_cache
from math import comb,isqrt
from pathlib import Path
from collections import defaultdict
import sys


def packed(total,lo,hi,parts):
    assert parts*lo<=total<=parts*hi
    rest=total-parts*lo
    out=[]
    for _ in range(parts):
        add=min(rest,hi-lo);out.append(lo+add);rest-=add
    assert not rest
    return out


@lru_cache(None)
def pencil(total,minimum,J):
    if total<minimum:return None
    parts=max(minimum,(total+J-1)//J)
    concentrated=packed(total,1,J,parts) if parts else []
    def count(deg):
        # Costo mínimo para b grupos largos y la cantidad total exigida.
        return max(b for b in range(total//deg+1) if deg*b+max(0,minimum-b)<=total)
    return [(sum(max(0,g+1-j) for g in concentrated),count(j)) for j in range(1,J+1)]


model_extra = None
feasible_extra = None


def survives(J,k,K,e,H):
    if H<2:return True
    V=k+K-6; c=min(H,J+2);inc=min(H+c*(e-1),(V+isqrt(V*V+4*V*e*(e-1)))//2)
    if inc<H+2*(e-1):return False
    ordinary=packed(inc-H,2,c,e-1);extra=sum(ordinary)-2*len(ordinary)
    for a in range(4):
        inside=K-2*a;U=V-inside
        if not 0<=inside<=V or (a==0 and H!=K) or (a and H>J+2):continue
        if k-3+a<=4 or U<1:continue
        degrees=max(0,K-a-3);use=e-int(a==0)
        if use<degrees or use*(J+1)<U*degrees or use<inside*max(0,(U-(3-a)*(J-1)+J)//(J+1)):continue
        source=[]
        for i in range(3):
            source.append(pencil(U,H-int(inside>0),J) if i<a else pencil(V,H,J))
        if None in source:continue
        ls=ordinary+([H] if a else []); units=3*V-a*inside
        missing=max(0,comb(V,2)-comb(inside,2)-sum(comb(x,2) for x in ls))
        if units*(J-1)<2*missing:continue
        pairlines=3-max(0,a-1)
        q=0;upper=[];prefix=[]
        for j in range(1,J+1):
            mass=sum(max(0,x-j-1) for x in ls)+sum(s[j-1][0] for s in source)+2*pairlines
            if mass>=k:q=j
            cell=units*(j+J-1)-2*missing
            dh=(int(a>0 and H>=j+2)+min(e-1,extra//j)*int(j+2<=c))
            dp=min(sum(s[j-1][1] for s in source),cell//(J*j))
            upper.append(min(dh+dp+pairlines,(K*k+comb(k,2)+3*(V+1))//comb(j+2,2),min(e,comb(V,2)//comb(j+2,2))+3+3*V//j))
            prefix.append(min(j,H-2)*int(a>0)+min(extra,(e-1)*min(j,c-2))+cell//J+2*pairlines)
        if not q:continue
        T=k//2;ret=[]
        for i,d in enumerate(upper,1):
            # Busca h mediante la fórmula cerrada v + (i+1) C(v,2) <= d.
            ret.append(1+(i-1+isqrt((i-1)**2+8*(i+1)*d))//(2*(i+1)))
        for m in range(3,min(12,J+2)+1):
            T=min(T,(k+sum((m-j-1)*ret[j-1] for j in range(1,m-1)))//m)
        debt=0;diffsum=0
        for j,(d,b) in enumerate(zip(upper,prefix),1):
            diffsum+=d;debt+=1+isqrt(min(diffsum,b));T=min(T,(k+debt)//(j+2))
        if model_extra is not None:
            T=min(T,model_extra(k,q,upper,prefix,ret))
        need=e-comb(J,2)+comb(J-q,2)
        if need<=T and (feasible_extra is None or feasible_extra(k,q,upper,prefix,ret,need)):return True
    return False


def main():
    file=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'raiz/tres_dobles_alturas.dat'
    report=defaultdict(lambda:[0,0,0]);classes=0
    for line in file.read_text().splitlines():
        J,k,K,e,*hs=map(int,line.split());r=report[J];classes+=len(hs)
        survivors=[h for h in hs if survives(J,k,K,e,h)]
        r[0]+=bool(survivors);r[1]+=len(survivors)
        if survivors:r[2]=max(r[2],k+K-6)
    print('Alturas de entrada',classes)
    for j,r in sorted(report.items()):print(j,*r)
    assert max(j for j,r in report.items() if r[0])==13 and max(r[2] for r in report.values())==138
if __name__=='__main__':main()
