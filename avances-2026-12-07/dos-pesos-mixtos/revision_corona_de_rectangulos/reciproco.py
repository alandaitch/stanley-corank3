"""Control independiente de la construcción OCREX2."""
from collections import Counter

cuenta=Counter()

def borde(P,l,b,r,t,coef):
    P[l,b]+=coef
    P[r,t]+=coef
    P[l,t]-=coef
    P[r,b]-=coef

def escalera(P,q,L,coef):
    for j in range(1,q):
        borde(P,0,(j-1)*L,(q-j)*L,j*L,coef)

def giro(rects):
    return [(b,l,t,r) for l,b,r,t in rects]

def monotonia_vertical(R):
    fin={}
    ini={}
    for l,b,r,t in R:
        fin.setdefault(t,[]).append((l,r,r+t))
        ini.setdefault(b,[]).append((l,r,r+t))
    for y in set(fin)&set(ini):
        U=sorted(fin[y])
        V=sorted(ini[y])
        i=j=0
        while i<len(U) and j<len(V):
            a,b,w=U[i]
            c,d,e=V[j]
            if max(a,c)<min(b,d):
                cuenta['contactos']+=1
                assert w<=e
            i+=b<=d
            j+=d<=b

def comprobar(q,D,C):
    m=q//2
    S=D+C
    rects=[]
    for i in range(m):
        x=i*D
        h=(q-i-1)*S
        for t in range(q-1-i):
            rects.append((x,h-(t+1)*C,x+D,h-t*C))
        if i:
            rects.append((x,h+D,i*S,h+S))
            for k in range(i):
                rects.append((x+k*C,h,x+(k+1)*C,h+D))
    rects+=giro(rects)
    x=m*D
    y=m*S
    z=(q-m)*C+x
    rects.append((x,x,y,z))
    if q%2:
        rects.append((y,x,z,y))
        for k in range(m):
            u=x+k*C
            rects.extend([(u,z,u+C,z+D),(z,u,z+D,u+C)])
    P=Counter()
    escalera(P,q,S,-1)
    escalera(P,q,D,1)
    perfil=Counter()
    def producto(p,r,n):
        perfil[0]+=n
        perfil[p]-=n
        perfil[r]-=n
        perfil[p+r]+=n
    producto(D,C,-q*(q-1))
    for j in range(1,q):
        producto(j*C,C,-1)
    for l,b,r,t in rects:
        assert 0<=l<r and 0<=b<t
        borde(P,l,b,r,t,1)
        producto(r-l,t-b,1)
    assert not any(P.values()) and not any(perfil.values())
    monotonia_vertical(rects)
    monotonia_vertical(giro(rects))
    cuenta['rectangulos']+=len(rects)
    cuenta['casos']+=1
    if D==(m-1)*C: cuenta['igualdad']+=1

for q in range(2,31):
    for C in (1,3,8):
        for t in (0,1,C,C+1):
            D=(q//2-1)*C+t
            if D:comprobar(q,D,C)
for k,u in sorted(cuenta.items()):
    print(k,u)
