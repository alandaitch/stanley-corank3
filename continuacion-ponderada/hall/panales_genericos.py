"""Generadores prohibidos en panales y erosión exacta de sus sombras."""
from collections import Counter
from itertools import combinations
from math import comb, gcd
from random import Random


def lineas(pts):
    dic = {}
    for i,j in combinations(range(len(pts)),2):
        x,y = pts[i]; u,v = pts[j]
        a,b,c = v-y,x-u,u*y-v*x
        d = gcd(gcd(a,b),c)*(1 if (a,b)>(0,0) else -1)
        llave = a//d,b//d,c//d
        dic.setdefault(llave,set()).update((i,j))
    assert len(dic)>1
    return list(dic.values())


def construir_panal(r, f, m):
    L = m*((r-4*f*m+f-1)//((f+1)*m))
    assert L>=m
    g = set()
    for j in range(f):
        x,y = -j*m,2*j*m
        for dx,dy,t in ((1,0,L),(0,1,m),(-1,1,m),(-1,0,L),(0,-1,m),(1,-1,m)):
            g.update((x+dx*i,y+dy*i) for i in range(t))
            x+=dx*t; y+=dy*t
    v = (f+1)*L+4*f*m-f+1
    assert len(g)==v
    g.update((0,-i) for i in range(1,r-v+1))
    assert len(g)==r
    return g


def verificar(pts,ws,r,solo_prueba=False):
    geom=lineas(pts)
    n=sum(ws); d=n+r-3
    largos=Counter(sum(ws[i] for i in g) for g in geom)
    grados=Counter(p for g in geom for p in g)
    K=max(largos)
    # Las muestras geométricas usan la constante suficiente probada.
    m=8*(K+1)
    paso=d+2
    prohibidos=Counter()
    centros=[]
    ysig=0
    for p,a in enumerate(ws):
        if a==1:continue
        g=construir_panal(r,grados[p],m)
        xmin=min(x for x,y in g); ymin=min(y for x,y in g)
        ymax=max(y for x,y in g)
        D=d-a+2
        conjunto={(x-xmin)*paso+(y-ymin+ysig) for x,y in g}
        assert all(x//paso + x%paso<=D for x in conjunto)
        centros.append((a+1,conjunto))
        ysig+=ymax-ymin+4*K+1
        prohibidos[a+1]+=r
        prohibidos[a]-=r+grados[p]-1
    for s,cuenta in largos.items():
        prohibidos[s]+=cuenta
        if s<=2:continue
        for i in range(cuenta):
            assert ysig<=d-s+3
            centros.append((s,{ysig})); ysig+=4*K+1
    if solo_prueba:return
    anteriores=None
    total=0
    for j in range(K-1):
        borrados=set()
        for s,gen in centros:
            t=s-3-j
            if t<0:continue
            desplaz=[x*paso+y for x in range(t+1) for y in range(t-x+1)]
            for off in desplaz:
                borrados.update(g+off for g in gen)
        esperado=sum(v*comb(s-1-j,2) for s,v in prohibidos.items() if s>=j+3)
        assert len(borrados)==esperado
        if anteriores is not None:
            eros={z for z in anteriores if z+1 in anteriores and z+paso in anteriores}
            assert eros==borrados
        total+=len(borrados)
        anteriores=borrados
    assert not anteriores
    return total


def main():
    rng=Random(1918674); st=Counter()
    for rep in range(45):
        p=rng.randrange(3,9)
        pts=rng.sample([(i,j) for i in range(5) for j in range(4)],p)
        if len(pts)>2 and all((pts[1][1]-pts[0][1])*(x-pts[0][0])==
                    (y-pts[0][1])*(pts[1][0]-pts[0][0]) for x,y in pts):continue
        ws=[rng.choice([1,1,2,2,3,4,5]) for _ in pts]
        if max(ws)==1:ws[0]=2
        if rep%9==0:ws=[5]*p
        geom=lineas(pts)
        K=max(sum(ws[i] for i in l) for l in geom)
        if rep%9==8:ws=[2]*p;K=max(sum(ws[i] for i in l) for l in geom)
        m=8*(K+1)
        grados=[sum(i in l for l in geom) for i in range(p)]
        r=10*m*max(grados)+9
        while True:
            try:verificar(pts,ws,r,True);break
            except AssertionError:r=int(r*1.25)+5
        total=verificar(pts,ws,r)
        st['espacios racionales']+=1
        st['puntos de peso dos']+=ws.count(2)
        st['sólo peso cinco']+=int(set(ws)=={5})
        st['con huecos de multiplicidad']+=set(range(2,max(ws)+1)).issubset(ws)==False
        st['monomios prohibidos verificados']+=total
        st['máxima ampliación']=max(st['máxima ampliación'],r)
    print(dict(st))


if __name__=='__main__':main()
