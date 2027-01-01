"""Verificador independiente. Python 3 sin bibliotecas externas."""
from collections import Counter
from itertools import accumulate
from functools import lru_cache

def partitions(limit, f=1):
    # Toda partición de masa <= limit viene de una palabra creciente.
    yield ()
    for u in range(f,limit+1):
        for tail in partitions(limit-u,u):
            yield (u,)+tail

def heights(new, c, s):
    # Quitar las celdas de cada diagonal según su intervalo.
    result=list(range(new,new-s,-1))
    x=0
    for l in c[::-1]:
        for y in range(1,l+1):
            result[x]-=l+1-y
            x+=1
    assert min(result)>=0
    assert 2*sum(result)==s*(2*new-s+1)-sum(i*(i+1) for i in c)
    return tuple(result)

def capacity(height, low, domino):
    # Cuadrados disponibles y existencia de sitio para dominó sin perder capacidad.
    s=len(height)
    if any(h<v for h,v in zip(height, low)):
        return -1
    q=0
    flex=False
    possible=False
    for i in range(0,s,2):
        top=height[i:i+2]
        bottom=low[i:i+2]
        if len(top)==1:
            if top[0]-bottom[0]>=2:
                possible=flex=True
            continue
        slots=max(0,(min(top)-max(bottom))//2)
        q+=slots
        if domino:
            for h,v in zip(top,bottom):
                if h-v>=2:
                    possible=True
                    if not slots or h-max(bottom)>=2*slots+2:
                        flex=True
    if not domino:
        return q
    if not possible:
        return -1
    return q if flex else q-1

def choices(s,G,y):
    for t in range(2):
        a=y+t
        if G>=3 and a<=s:
            yield 0,t,[0]*(s-a)+[3]*a
        if a+2<=s:
            yield 1,t,[3]*(a+2)+[0]*(s-a-2)
        for i in range(2,1+(a+4)//2):
            j=a+4-i
            if j<=s:
                yield 2,t,[6]*i+[3]*(j-i)+[0]*(s-j)

@lru_cache(maxsize=150000)
def possible(h,G,y):
    # Máscara de todos los valores de R=D-y admitidos, desde el mínimo
    # hasta la capacidad de la teselación, para todas las combinaciones.
    eligible=0
    for m,t,low in choices(len(h),G,y):
        q=capacity(h,low,t)
        if q>=0:
            eligible|=((2<<q)-1)<<(m+t)
    return eligible

def solve(s,b,g,c,stats):
    # c creciente
    e=int(b+g==0)
    G=2*b+g-1+3*e
    W=s+G
    H0=s-6 if b else s-8
    if c[-1]>H0 or c[-1]+c[-2]>=s:
        return
    if not g and len(c)<5:
        return
    tier=[u for u in c if u>=2]
    if len(tier)<3:
        return
    H=sum(tier[:3])+2*(not g)
    nt=max(3-b,0)
    triples=[u for u in tier if u>=3+(not b)]
    if len(triples)<nt:
        return
    ct=sum(triples[:nt])+4*e
    cd=max(0,H-ct)
    stats['total']+=1
    C=sum(c)
    S=sum(v*v for v in c)
    Fmin=s*e+max(s*(b+g), (s*(s-1+2*b+2*g)-S-4*C+2*cd+3*ct+2)//3)
    ymax=C-ct+s*e
    z=10 if e else (3 if G>=3 else 5)
    if Fmin-ymax>=2*(W+s+z):
        stats['directo']+=1
        return
    Dmax=s*e+(s*(s-1+5*b+2*g)+5*C-S-cd-6*ct)//12
    h=heights(W,c,s)
    B=sum(h)
    assert Fmin>=W+s,(s,b,g,c,'Fmin',Fmin,W+s)
    dn=min(Dmax,(2*B-Fmin)//8)
    assert dn<=sum(a//2 for a in h[1::2]),(s,b,g,c,'D',dn,h)
    stats['resto']+=1
    for y in range(1,ymax+1):
        r0=1+e
        r1=min(Dmax-y,(2*B-Fmin-5*y)//8)
        if r1<r0:
            continue
        need=(2<<r1)-(1<<r0)
        if (possible(h,G,y)&need)!=need:
            print('Fallo',s,b,g,c,h,y,r0,r1,bin(possible(h,G,y)),flush=True)
            raise ValueError
        stats['y']+=1
        stats['D,y']+=r1-r0+1

def formulas():
    for q in range(4):
        for l in range(max(1,2-q),60):
            c=max(0,l+q-4)
            D=max(l+q-3,0) if q<3 else 0
            R=int(l+q>=3 and q<3)
            L=(min(l-1,2),min(l,2),1,0)[q]
            F=(l,l+1,l,0)[q]
            assert F==2*L+D-R
            assert 3*F>=l*(l-1)+(2*l if q in (1,2) else 0)-c*c-4*c+(q*c if q>=2 else 0)
            assert 12*D<=l*(l-1)+(0,2*l,5*l,0)[q]+5*c-c*c-(0,0,c,6*c)[q]
            gamma=L-(0,l,2*l,0)[q]/max(l,25)
            assert 3*(c+gamma)+1e-8>=2*(l-1)
            assert c+gamma+1e-8>=l-4
    print('Desigualdades locales hasta 59 exteriores comprobadas.')

if __name__=='__main__':
    formulas()
    tot=Counter()
    for s in range(9,25):
        stats=Counter()
        for c in partitions(s):
            if len(c)<3 or c[-3]<2:
                continue
            for b in range(int(s<12),11):
                for g in range(11-b):
                    solve(s,b,g,c,stats)
        print(s,dict(stats),flush=True)
        tot.update(stats)
    print('Totales',dict(tot))
