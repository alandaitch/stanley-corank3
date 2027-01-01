"""Verificación independiente con coordenadas y barrido por cantidad de exteriores."""
from collections import Counter

def ages(pattern,interior):
    # El primer renglón es el superior. Rellenar con marcas el rectángulo
    # que queda a la izquierda y por encima de la figura.
    width=max(map(len,pattern))
    lines=['0'*width]+[line.rjust(width,'0') for line in pattern]
    if interior:
        lines=[row+'0' for row in lines]
    stats=Counter()
    for y,line in enumerate(lines):
        for x,value in enumerate(line):
            if value=='0':
                continue
            def marked(i,j):
                return i<len(line) and j>=0 and lines[j][i]=='0'
            d=min(k for k in (1,2,3)
                  if k==3 or any(marked(x+j,y+j-k) for j in range(k+1)))
            assert d==int(value),(pattern,y,x,d,value)
            stats[d]+=1
    return stats[2],stats[1]

def bands():
    body='11210210 22210210 21021210 21002210 02112100 00222100'.split()
    top='00000000 00111000 11222100'.split()+body[1:]
    end='00210210 00021210 00002210'.split()
    for s in range(1,130):
        board=top+body*(s-1)+end
        assert len(board)==6*s+5
        assert ages(board,True)==(17*s+7,15*s+7)
    print('129 bandas de ocho columnas')

def guard():
    packet='000 111 222 210 021 002'.split()
    count=0
    for k in range(8,26):
        for P in range(1,9):
            for h in range(1,2*P+1):
                # Elegir todos los anchos totales y repartirlos con
                # extremos alternados. Cada altura puede cambiar en ambos sentidos.
                for w in range(3*h,1+(k-3)*h):
                    if w%5 and k>13 and w not in (3*h,(k-3)*h):
                        continue
                    d=w-3*h
                    parts=[3]*h
                    order=list(range(0,h,2))+list(range(1,h,2))[::-1]
                    for i in order:
                        d0=min(d,k-6)
                        parts[i]+=d0
                        d-=d0
                    assert d==0
                    lines=packet*P
                    for i,v in enumerate(parts):
                        for j in range(3):
                            lines[3*i+j]=str(j)*(v-3)+('100' if i+j==0 else '210')+lines[3*i+j]
                    assert ages(lines,False)==(6*P+w-1,5*P+w)
                    count+=1
    print(count,'pilas al borde')

def tuples():
    # t=m+e, e>=1. Elegir primero s y después repartir sus puntos.
    # Si v<=13, s<=2v+6<=32. En otro caso s<=k<36.
    for s in range(6,36):
        for v in range(s):
            for h in range(s-v):
                j=s-v-h
                k=s+h+2*j
                if v>=14 and k>=36:
                    continue
                for e in range(1,j+1):
                    for m in range(max(2,j-e),1+(v+9-h)//2-e):
                        t=m+e
                        lo=max((m-1)*e,((t-1)*e+m-1)//m)
                        for b in range(h,10+v-2*t):
                            hi=min((t-1)*(t-2)//2,(4+v+e-b)//2)
                            if lo>hi:
                                continue
                            yield s,v,h,j,k,m,t,b,lo,hi

def finite():
    count=[0]*5
    value=[10**9]*5
    slope=[10**9]*5
    def record(i,f,d):
        assert f>=0 and d>=0
        count[i]+=1
        value[i]=min(value[i],f)
        slope[i]=min(slope[i],d)
    for s,v,h,j,k,m,t,b,lo,hi in tuples():
        a=140-v
        b0,t0=b-h,t-j
        B=a+2*b0+3*t0-4
        W=B+k
        f=(s+v)*a-s*(s-1)//2+v*(b0+t0-1)
        y=(j-h)*a+(t-j)*s+j*(b0+t0+s-2)+h*(s-1)
        if m>t0:
            y-=m*(m-2)
        record(0,f-2*(W+k),s+v-2)
        record(1,k*(B-2)-3*y,k-3*(j-h))
        if h or lo<=1+v*(v-1)//2+b0*v:
            record(2,f-y-2*W-8*k,s+v-j+h-2)
        q=hi-h*(a-s+1)
        if q>0:
            record(3,k-8,0)
            record(4,B-6*(q+1),1+6*h)
    for i in range(5):
        print('Fila',i+1,'tuplas',count[i],'mínimos',value[i],slope[i])

if __name__=='__main__':
    for W in range(145,157):
        for tau in range(1,7):
            X=(W+1)//2+tau
            s=sum((X-u-5)//6 for u in (7,15,23))
            assert s==X//2-11 and s>=(W//3+tau+1)//2
    print('Capacidades corregidas en 72 pares de residuos')
    bands()
    guard()
    finite()
