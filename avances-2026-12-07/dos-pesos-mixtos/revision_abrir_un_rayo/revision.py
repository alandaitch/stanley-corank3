"""Traslación simultánea por puntas. Python 3.12 con z3 y aserciones."""
from collections import Counter, defaultdict
from itertools import product
import z3


w = (3,4,3,2,4,2,3)
n = sum(w)
cortes = [sum(w[:i]) for i in range(1,len(w))]
sitios = [(x,y-x,n-y) for x in cortes for y in cortes if x<y]
assert len(sitios)==15


def caja(v):
    return product(*(range(b) for b in v))


G = {a for v in sitios for a in caja(v)}
HG = Counter(map(sum,G))


def proy(v,i):
    return v[:i]+v[i+1:]


def suma(v,i,h):
    return v[:i]+(v[i]+h,)+v[i+1:]


def planteo():
    S = z3.SolverFor("QF_FD")
    variables = {}
    for v in sitios:
        for i in range(3):
            variables[v,i] = z3.Bool("m_%s_%s"%(v,i))
        S.add(z3.Or(*[variables[v,i] for i in range(3)]))
    for h in range(1,n):
        for i in range(3):
            v = (h,n-h)
            v = v[:i]+(0,)+v[i:]
            variables[v,i] = z3.Bool("b_%s_%s"%(v,i))

    por_rayo = defaultdict(list)
    puntas = defaultdict(list)
    for (v,i),x in variables.items():
        for b in caja(proy(v,i)):
            por_rayo[i,b].append((x,v[i]))
    for (i,b),L in por_rayo.items():
        h = sum(proy(u,i)==b for u in G)
        assert max(t for _,t in L)==h
        p = b[:i]+(h,)+b[i:]
        assert p not in G
        y = z3.Bool("r_%s_%s"%(i,b))
        S.add(y==z3.Or(*[x for x,_ in L]))
        S.add(y==z3.Or(*[x for x,t in L if t==h]))
        puntas[p].append(y)

    grados = defaultdict(list)
    for p,Y in puntas.items():
        S.add(z3.AtMost(*Y,1))
        grados[sum(p)].extend(Y)
    return S,variables,grados


def decidir(g,esperado):
    assert sum(g)==n
    S,X,D = planteo()
    R = Counter()
    for l in range(n-1):
        R[l] = l+1-sum(max(0,l+1-n+t) for t in g)
    assert max(D)<=n-2
    for l in range(n-1):
        h = R[l]+HG[l-1]-HG[l]
        assert 0<=h<=len(D[l])
        if D[l]:
            S.add(z3.PbEq([(y,1) for y in D[l]],h))
    r = S.check()
    print("Masas",g,"estado",r)
    assert r==esperado
    if r==z3.sat:
        M = S.model()
        A = [(v,i) for (v,i),x in X.items() if z3.is_true(M.eval(x))]
        for i in range(3):
            print("Eje",i,sorted(v for v,j in A if i==j))
        for f in [1,2,n]:
            J = {x for v,i in A for x in caja(suma(v,i,f))}
            H = Counter({k+f:v for k,v in HG.items()})
            for j in range(f):
                H.update({k+j:v for k,v in R.items()})
            assert Counter(map(sum,J))==H
        print("Series verificadas en pesos",1,2,n)


if __name__=="__main__":
    print("Versión de z3",z3.get_version_string())
    print("Sitios",len(sitios),"monomios",len(G))
    decidir((8,6,4,3),z3.sat)
    decidir((8,4,3,3,3),z3.unsat)
