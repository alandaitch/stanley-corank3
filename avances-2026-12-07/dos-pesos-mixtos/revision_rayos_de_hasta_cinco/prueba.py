"""Comprobación independiente de Rayos de hasta cinco, §§3–5."""


def Q(x):
    return x*(x-1)//2

def profiles(cap, maximum, v):
    yield v
    for x in range(3, min(cap, maximum)+1):
        yield from profiles(cap-x, x, v+(x,))

def direct(v, m, L, H, B, T, twon):
    # Cuento todos los pares aún presentes en la lista de CR.
    # Hasta el recorte j la parte común podría haber perdido lo más posible,
    # pero la misma cantidad se suma a M. Se amortiza al pasar de j a j+1.
    k = m-L
    for j in range(v[0]-2):
        req = T + (j+1)*m - Q(j+2)
        pair0 = sum(Q(x)-Q(max(x-j,2)) for x in v)
        pair1 = sum(Q(x)-Q(max(x-j-1,2)) for x in v)
        if B+pair1 >= req:
            continue
        c = 0
        for x in v:
            i = x-j-2
            if c>=k or i<=0:
                break
            # Si un rayo es el que falla, R_i recortado no supera c.
            den = i*(i+1)
            t = twon - 2*pair0 - (H+i)*c
            if (t+den-1)//den + pair1 < req:
                return False
            c += x
    return True

def full(v, m, L, H, B, T, twon):
    """Compruebo también la actualización de cotas del §5 en los perfiles finos."""
    if len(v)>1:
        B = max(B,1+v[0]*v[1])
    for j in range(v[0]-1):
        if j and B + sum(Q(x)-Q(max(2,x-j)) for x in v) < T + j*m - Q(j+1):
            continue
        fail = []
        c = 0
        for x in v:
            if c>=m-L or x<j+3:
                break
            i = x-j-2
            maxR = c + j + sum(max(0, min(j,u-1-i)) for u in v)
            if maxR >= H-1-i:
                den = i*(i+1)
                fail.append(-(((H+i)*maxR - twon)//den))
            c += x
        if not fail:
            return True
        B = max(B,min(fail))
    return False

for h in range(3,6):
    b=h-2
    M=(8*b+1)*b*(b+1)+b+1
    allcases=fine=exact=also=rescued=0
    for m in range(22 if h==5 else 11,M):
        for L in range(h,(3*m-1)//4+1):
            k=m-L
            twon=k*(m+L-1)
            for H in range(3,min(L,k+1)+1):
                allcases+=1
                T=k//2+Q(H-1)
                B=max((H-1)*(L-1)+1,k*L-Q(k))
                for j in range(b):
                    i=b-j
                    t=twon-(H+i)*(k-1)
                    den=i*(i+1)
                    req=T+(j+1)*m-Q(j+2)
                    if max(B+Q(h)-Q(h-j-1),(t+den-1)//den + h-j-1)<req:
                        break
                else:
                    continue
                fine+=1
                for v in profiles(m-h,min(h,H),(h,)):
                    if sum(v)-len(v)>k+(h-1)*(h==L):
                        continue
                    exact+=1
                    d=direct(v,m,L,H,B,T,twon)
                    s=full(v,m,L,H,B,T,twon)
                    if not d:
                        rescued+=1
                    if s:
                        also+=1
                    assert s,(h,m,L,H,v)
    print(h,M,allcases,fine,exact,also,rescued)
