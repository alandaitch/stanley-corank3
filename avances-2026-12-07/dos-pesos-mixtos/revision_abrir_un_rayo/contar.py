"""Enumeración completa por exclusión sucesiva, también en el orden alternativo."""
import revision as r


def contar(w,g,objetivo):
    r.cortes = [sum(w[:i]) for i in range(1,len(w))]
    r.sitios = [(x,y-x,r.n-y) for x in r.cortes for y in r.cortes if x<y]
    r.G = {a for v in r.sitios for a in r.caja(v)}
    r.HG = r.Counter(map(sum,r.G))
    S,X,D = r.planteo()
    for l in range(r.n-1):
        h = l+1-sum(max(0,l+1-r.n+t) for t in g)+r.HG[l-1]-r.HG[l]
        assert 0<=h<=len(D[l])
        if D[l]:
            S.add(r.z3.PbEq([(y,1) for y in D[l]],h))
    c = 0
    sistemas = set()
    while True:
        estado = S.check()
        if estado==r.z3.unsat:
            break
        assert estado==r.z3.sat
        M = S.model()
        A = [(v,i) for (v,i),x in X.items() if r.z3.is_true(M.eval(x))]
        E = tuple(frozenset(b for v,j in A if i==j for b in r.caja(r.proy(v,i))) for i in range(3))
        sistemas.add(E)
        S.add(r.z3.Or(*[x!=M.eval(x,model_completion=True) for x in X.values()]))
        c += 1
    print(w,g,"elecciones",c,"ternas",len(sistemas),"final",estado)
    assert c==len(sistemas)==objetivo


if __name__=="__main__":
    contar(r.w,(8,6,4,3),3)
    contar(r.w,(8,4,3,3,3),0)
    contar(tuple(r.w[j] for j in (1,4,3,5,0,2,6)),(8,4,3,3,3),35)
