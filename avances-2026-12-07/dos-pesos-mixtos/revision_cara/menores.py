"""Auditoría independiente hasta v=17. Ningún humano revisó este texto.
Uso: python3 menores.py caras_17.txt
"""
from math import comb
from collections import Counter
from itertools import product
import sys, signal
signal.alarm(15)
if not __debug__: raise SystemExit('Se requieren comprobaciones activas')

def choose(n):
    return n*(n-1)//2

def profiles(v):
    # Multiplicidad de cada largo, con una recta máxima distinguida.
    for K in range(3,v):
        def go(s,pairs,outside,others):
            if s<3:
                yield (K,*others)
                return
            cap=min(pairs//choose(s),outside//choose(s-1))
            for r in range(cap+1):
                yield from go(s-1,pairs-r*choose(s),outside-r*choose(s-1),
                              others+(s,)*r)
        yield from go(min(K,v+1-K),choose(v)-choose(K),choose(v-K),())
    yield ()

def target(v,A):
    d=v-3
    # Independientes del dual. El complemento no genera si cabe en una sola recta.
    f=[comb(v,j)-sum(comb(s,v-j) for s in A) for j in range(d+1)]
    return [sum((-1)**(r-j)*comb(d-j,r-j)*f[j] for j in range(r+1)) for r in range(d+1)]

def check(v,A,bits):
    d=v-3
    top={(x,d-x,0) for x in range(d+1)}
    # Las posiciones de la máscara avanzan por bloques de largo d-x.
    assert 0<bits<2**choose(d+1)
    for x in range(d):
        off=choose(d+1)-choose(d-x+1)
        top.update((x,y,d-x-y) for y in range(d-x) if bits&(1<<(off+y)))
    I=set()
    for x,y,z in top:
        I.update(product(range(x+1),range(y+1),range(z+1)))
    hist=[0]*(d+1)
    for x,y,z in I:
        assert not x or (x-1,y,z) in I
        assert not y or (x,y-1,z) in I
        assert not z or (x,y,z-1) in I
        maximal=not ((x+1,y,z) in I or (x,y+1,z) in I or (x,y,z+1) in I)
        assert maximal==((x,y,z) in top)
        hist[x+y+z]+=1
    assert hist==target(v,A), (v,A)
    return len(I)

cert={}
for line in open(sys.argv[1]):
    *data,b=line.split()
    key=tuple(map(int,data))
    assert key not in cert
    cert[key]=int(b,16)
print('v perfiles verificados monomios')
n=ok=mass=0
for v in range(4,18):
    seen=set()
    count=size=0
    for A in profiles(v):
        assert A not in seen
        seen.add(A)
        if len(A)<2:continue
        deficit=sum(choose(s)-1 for s in A)
        if choose(v)-deficit >= v+(v-A[0]-1)//2+choose(A[1]-1):continue
        size+=check(v,A,cert.pop((v,*A)))
        count+=1
    n+=len(seen)
    ok+=count
    mass+=size
    print(v,len(seen),count,size)
assert not cert
print('Total',n,ok,mass)
