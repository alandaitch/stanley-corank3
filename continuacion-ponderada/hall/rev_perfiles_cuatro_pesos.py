"""Revisor por pares unitarios remanentes y generación descendente de divisores."""
from collections import Counter
from functools import lru_cache
from math import comb
from pathlib import Path
from gzip import decompress
from sys import argv
raiz=Path(__file__).resolve().parents[1]/'raiz'


def opciones(j,k,K,e,H):
    V=K+k-8
    familias=((4,), (2,2,2,3), (2,)*6)
    for bloques in familias:
        for a in range(5):
            G=K-2*a;U=V-G
            if min(G,U)<0 or k-4+a<=4 or (H!=K if a==0 else H>j+2):continue
            otras=list(bloques)
            if a>1:
                if a not in otras:continue
                otras.remove(a)
            if any(2*m>j+2 for m in otras):continue
            maxA=min(U//2,U-max(0,H-int(G>0))) if a else 0
            maxB=min(V//2,V-max(H,G)) if a!=4 else 0
            if min(maxA,maxB)<0:continue
            if j==1:maxA=maxB=0
            t=e-int(a==0)
            largo=H if a else min(j+2,H)
            for n4 in range(t+1) if largo>=4 else [0]:
                for dobles in range(a*maxA+(4-a)*maxB+1):
                    resto=comb(V,2)-comb(G,2)-dobles-t-5*n4
                    if resto<0 or resto%2:continue
                    n3=resto//2;n2=t-n3-n4
                    if n2<0 or (n3 and largo<3):continue
                    if a and H!=max([s for s,n in ((2,n2),(3,n3),(4,n4)) if n]+[0]):continue
                    # Las parejas sobre A y fuera de A piden una de las dos coberturas.
                    libres=max(0,G*U-(n2+2*n3+3*n4))
                    if libres>dobles or libres>(4-a)*min(maxB,G,U):continue
                    n3+=a*U+(4-a)*V-2*dobles
                    n4final=n4+dobles+len(otras)
                    if j==1 and (n4final or not n3) or j==2 and not n4final:continue
                    yield (j,k,K,e,4-sum(d-1 for d in bloques),n3,*([n4final] if j==2 else []))


def ideal(key,ms):
    j,k,K,e,c,*sec=key;W=k+K;d=W-3
    assert all(sum(m)==d and min(m)>=0 for m in ms)
    nivel=set(ms);h=[]
    while nivel:
        h.append(len(nivel));sig=set()
        for x,y,z in nivel:
            if x:sig.add((x-1,y,z))
            if y:sig.add((x,y-1,z))
            if z:sig.add((x,y,z-1))
        nivel=sig
    assert len(h)==d+1
    for dep,n in enumerate(h):
        faltan=sum(m*comb(s-1-dep,2) for s,m in [(K,1),*enumerate(sec,3)] if s>=dep+3)
        assert n==comb(d-dep+2,2)-faltan
    return sum(h)


def cadenas(key):
    j,k,K,e,c,n3,*cola=key;n4=cola[0] if cola else 0
    @lru_cache(None)
    def f(x,N,M,s,t):
        if not s and not t:return True
        if not x or min(s,t)<0:return False
        libres=K+k-x-2*N-M
        if libres<0:return False
        if s>(K+k-1-2*N-M)*x//2 or t>(K+k-1-2*N-M)*x:return False
        # A cada umbral lo emparejamos con cabezas más altas, excepto el empate k.
        for n in reversed(range(1+min(s//x,libres//2))):
            cap=N+(n if x==k else 0)-M
            for m in reversed(range(1+min(t//x,libres-2*n,cap))):
                if f(x-1,N+n,M+m,s-n*x,t-m*x):return True
        return False
    return f(k,0,0,n3+2*n4,n4)


def main():
    cert={}
    for row in decompress((raiz/'cuatro_ideales_masa_cuatro.dat.gz').read_bytes()).decode().splitlines():
        a,b=row.split('|');key=tuple(map(int,a.split()[1:]));assert key not in cert
        cert[key]=[tuple(map(int,z.split(','))) for z in b.split()]
    candidatos=set()
    for l in (raiz/'cuatro_dobles_grados_bajos.dat').read_text().splitlines():
        j,k,K,e,H=map(int,l.split()[1:])
        if j<=2 and K>6 and k+K-4>9:candidatos.update(opciones(j,k,K,e,H))
    declarados={tuple(map(int,l.split()[1:])) for l in (raiz/'cuatro_perfiles_bajos.dat').read_text().splitlines()}
    assert candidatos==declarados
    M=sum(ideal(key,top) for key,top in cert.items())
    assert set(cert)<=candidatos
    print('perfiles enteros',len(candidatos),'ideales explícitos',len(cert),'monomios',M,flush=True)
    if 'cadenas' in argv:
        done=0
        for key in candidatos-set(cert):
            assert cadenas(key),key
            done+=1
        print('cadenas reconstruidas por umbrales',done)


if __name__=='__main__':main()
