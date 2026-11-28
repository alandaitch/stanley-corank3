"""Comprueba cada intervalo de las tres paredes en módulos de cuatro elementos."""
from itertools import combinations_with_replacement,accumulate

def one(h,l,x,b,c,M,L):
    # x domina las cantidades b,c de pares mixtos.
    r=max(x-b,x-c)//2
    neutral=[(M,M)]*((h-x)//2)+[(L,M)]*(x-2*r)+[(L,L)]*((l-x)//2)
    modules=[('m',j,[]) for j in range(r)]
    if r>=2:desc=modules[:1]+[('n',0,[e]) for e in neutral]+modules[1:]
    elif r==1:
        good=[e for e in neutral if M in e]
        if good:
            end=good[0];neutral.remove(end)
            desc=modules+[('n',0,[e]) for e in neutral]+[('n',0,[tuple(sorted(end))])]
        else:desc=[('m',0,neutral)]
    else:
        good=[e for e in neutral if M in e];assert len(good)>=2
        first,last=good[:2];neutral.remove(first);neutral.remove(last)
        desc=[('n',0,[tuple(sorted(first,reverse=True))])]+[('n',0,[e]) for e in neutral]+[('n',0,[tuple(sorted(last))])]
    S=[[],[],[]]
    for tag,j,mids in desc:
        if tag=='n':
            for v in S:v.extend(mids)
        else:
            S[0].extend([(M,L),*mids,(L,M)])
            for i,mixed in enumerate((b,c),1):
                pp=[(M,L),(L,M)] if j>=(x-mixed)//2 else ([(M,M),(L,L)] if i==1 else [(L,L),(M,M)])
                S[i].extend([pp[0],*mids,pp[1]])
    w=sum((list(v) for v in S[0]),[]);assert w[0]==w[-1]==M
    assert all(sum(u!=v for u,v in s)==k for s,k in zip(S,(x,b,c)))
    W=sum(w);P=list(accumulate(w))
    for axis,s in enumerate(S):
        cuts=set(accumulate(sum(pair) for pair in s))-{W}
        for i in range(len(w)-2):
            lo,hi=(P[i],P[i+1]) if axis==0 else (P[i],P[i]+M) if axis==1 else (P[i+1]-M,P[i+1])
            assert any(lo<=v<=hi for v in cuts)
    return len(w)-2

def main():
    k=slots=0
    for n in range(4,39,2):
        for h in range(3,n+1):
            l=n-h;valid=[x for x in range(min(h,l)+1) if (h-x)%2==0]
            for b,c,x in combinations_with_replacement(valid,3):
                for M,S in ((19,5),(6,5),(137,1)):
                    k+=1;slots+=3*one(h,l,x,b,c,M,S)
    print('ternas ponderadas',k,'ventanas',slots)
if __name__=='__main__':main()
