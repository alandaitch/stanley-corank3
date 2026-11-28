"""Tramos con frecuencias prescritas mediante un árbol equilibrado de alturas."""
from fractions import Fraction as Fr
from itertools import accumulate,combinations
from math import comb


class Arbol:
    def __init__(self, masas, lo, hi):
        self.lo=lo
        self.hi=hi
        self.uso=0
        self.peso=sum(masas[lo:hi+1])
        if lo<hi:
            m=(lo+hi)//2
            self.izq=Arbol(masas,lo,m)
            self.der=Arbol(masas,m+1,hi)
            self.frac=self.izq.peso/self.peso if self.peso else Fr(0)
            self.resto=0

    def pedir(self):
        self.uso+=1
        if self.lo==self.hi:return self.lo
        self.resto+=self.frac.numerator
        if self.resto>=self.frac.denominator:
            self.resto-=self.frac.denominator
            return self.izq.pedir()
        return self.der.pedir()


def palabra(cap,F):
    J=len(F)-1;A=1+J.bit_length();B=sum(cap);M=max(cap);S=2*M*A
    b=F[0]-F[1]
    assert sum(F)==B and b>=2*S*(J+1)
    alpha=[None]+[Fr(x+S,B-S*(J+1)) for x in F[1:]]
    alpha[0]=1-sum(alpha[1:])
    rat=[Fr(1)]+[v/alpha[0] for v in alpha[1:]]+[Fr(0)]
    assert all(u>=v for u,v in zip(rat,rat[1:]))
    tree=Arbol([u-v for u,v in zip(rat,rat[1:])],0,J)
    seq=[]
    while len(seq)<len(cap):
        seq.extend(range(tree.pedir()+1))
    seq=seq[:len(cap)];n=[0]*(J+1);actual=[0]*(J+1)
    for i,(val,label) in enumerate(zip(cap,seq)):
        actual[label]+=val;n[label]+=1
        if i==0:assert label==0
        else:assert label in (0,seq[i-1]+1)
        for j in range(1,J+1):
            assert abs(n[j]-(i+1)*alpha[j])<=A*(1+(J+1)*alpha[j])
    assert all(actual[j]>=F[j] for j in range(1,J+1))
    return min(actual[j]-F[j] for j in range(1,J+1))


def diseno(s,q,n_pendientes):
    assert q>n_pendientes and all(q%a for a in range(2,int(q**0.5)+1))
    # s columnas de q puntos en AG(2,q). Se conservan sólo ciertas pendientes.
    # Cada recta restante de esa restricción se reemplaza por todas sus parejas.
    V=s*q
    lines=[tuple(x*q+(a*x+d)%q for x in range(s)) for a in range(n_pendientes) for d in range(q)]
    used=set()
    for line in lines:
        assert len({v//q for v in line})==s
        for pair in combinations(line,2):
            assert pair not in used
            used.add(pair)
    total=q*q*comb(s,2);ord2=total-len(used)
    sizes=[0]*(s+1);sizes[2]=ord2;sizes[s]+=len(lines)
    F=[sum(sizes[l]*(l-1-j) for l in range(j+2,s+1)) for j in range(s-1)]
    f=[V-1-j-s*max(0,q-j-1) for j in range(V-1)]
    margin=palabra(f,F)
    print('grupos',s,'tamaño',q,'rectas largas',len(lines),'rectas ordinarias',ord2,
          'holgura mínima de capacidad',margin)

if __name__=='__main__':
    for s,q in ((5,61),(7,97),(9,127),(11,173),(13,193)):
        diseno(s,q,s+1)
