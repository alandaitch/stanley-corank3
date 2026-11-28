"""Emite un test exacto de intersecciones de cajas para una simplificación fija.

Dependencia opcional de la prueba experimental: z3-solver.
La demostración de decidibilidad no depende de Z3.
"""
from itertools import combinations
from collections import Counter
import z3

def completo(m,grandes):
    lines=[frozenset(L) for L in grandes]
    for pair in combinations(range(m),2):
        if not any(set(pair)<=L for L in lines): lines.append(frozenset(pair))
    return lines

def menor(seq):
    v=seq[0]
    for b in seq[1:]:
        v=z3.If(v<=b,v,b)
    return v

def expresiones(w,lines,X):
    # Términos de la diferencia de numeradores como (coeficiente, exponente).
    n=sum(w)
    t=1-len(w)+sum(len(L)-1 for L in lines)
    assert len(X)==t
    ret=[(-1,0),(t,n)]
    for L in lines: ret.append((1,n-sum(w[p] for p in L)))
    for p,ap in enumerate(w):
        ret.append((1-sum(p in L for L in lines),n-ap))
    for h in range(1,t+1):
        for sub in combinations(range(t),h):
            v=[menor([X[i][e] for i in sub]) for e in range(3)]
            for d in range(4):
                for mask in combinations(range(3),d):
                    ret.append(((-1)**(h+d+1),sum(v[c] for c in mask)))
    return ret

def mismo(ret):
    # Agrupa expresiones literalmente idénticas y comprueba sólo exponentes presentes.
    term={}
    af=Counter()
    for c,e in ret:
        if not z3.is_expr(e): e=z3.IntVal(e)
        x=z3.simplify(e); clave=x.sexpr()
        term[clave]=x; af[clave]+=c
    activos=[(c,term[key]) for key,c in af.items() if c]
    return z3.And(*(z3.Sum([z3.If(x==y,c,0) for c,x in activos])==0 for _,y in activos))

def run():
    print('Z3',z3.get_version_string())
    L=completo(4,[{0,1,2}])
    a,b,c,d=z3.Ints('a b c d')
    w=[a,b,c,d]
    # Control positivo universal con dos cajas gruesas, sin sustituir pesos.
    X=[[b+c,a,d],[c,a+b,d]]
    f=mismo(expresiones(w,L,X))
    solver=z3.Solver(); solver.add(*(p>0 for p in w),z3.Not(f))
    ans=solver.check(); print('contraejemplo a la plantilla universal de dos cajas:',ans)
    assert ans==z3.unsat
    # El mismo verificador recibe sólo los pesos: debe encontrar dimensiones.
    W=[2,5,7,3]
    Y=[[z3.Int(f'x_{i}_{j}') for j in range(3)] for i in range(2)]
    solver=z3.Solver(); solver.add(*[v>=0 for fila in Y for v in fila])
    solver.add(*(sum(fila)==sum(W) for fila in Y))
    solver.add(mismo(expresiones(W,L,Y)))
    ans=solver.check(); assert ans==z3.sat
    model=solver.model(); dims=[[model[v].as_long() for v in fila] for fila in Y]
    print('pesos',W,'anchuras halladas',dims)
    # Ninguna caja vacía produce el tipo dos.
    solver.add(Y[0][0]==0)
    ans=solver.check(); print('testigo con primera caja vacia:',ans)
    assert ans==z3.unsat
if __name__=='__main__':run()
