"""Control de las dos selecciones y el período alternativo de PTNA1."""
from itertools import combinations, combinations_with_replacement
from control_pulsos_de_ternas import periodo

def elegir(p):
    e = len(p)
    a,b = p[0],p[-1]
    if p[-2] <= 3 or b <= 5 or a == b or sum(x%3!=0 for x in p)<=2:
        return 0
    K = sum(p)
    def retener(evitar):
        opciones = []
        J = [i for i in range(e) if i not in evitar and p[i]%3]
        for d in (0,1,2):
            for T in combinations(J,d):
                w = K-sum(p[i] for i in T)
                if not w%3:
                    opciones.append((w,T))
        w,T = max(opciones)
        return w,[i for i in range(e) if i not in T]
    if a <= 2:
        W,I = retener([e-1])
        Z,J = retener([0])
        assert 0 in J and e-1 in I and W%3 == Z%3 == 0
        s = 0 if W == K else 3
        if a == 2 and (W-s)%2:
            s += 3
        assert (W-s)%a == 0 and W-s >= (b+1 if a == 1 else b+2)
        return a
    i = next((i for i,t in enumerate(p) if t%3 == 0),0)
    W,I = retener([i,e-1])
    l = p[i]
    M = W//3
    assert i in I and e-1 in I and W == 3*M
    assert M >= max(5,b//3+1)
    assert l%3 == 0 or M>l and (l%3 == 1 or l<b)
    return 3+l%3

def ancho(l):
    m = l+1
    t = 3*(l-1)
    f = [{0,l-2,2*l-1}]
    for i in range(m-1):
        f.append({((i+1)*(l-3)+z)%t for z in (0,l)})
    q = periodo(l+1,t,f)
    for j,x in enumerate(q):
        def r(y):
            return max(0,min(j+1,3,y,y+2-j))
        assert x == 2*r(l-2)+r(l+1)+(m-1)*(3*r(l)-r(3))

if __name__ == '__main__':
    C = [0]*6
    for n in range(6,10):
        for p in combinations_with_replacement(range(1,13),n):
            C[elegir(p)] += 1
    print('Casos previos',C[0])
    print('Mínimos uno y dos',C[1:3])
    print('Ramas por residuo',C[3:])
    print('Total',sum(C))
    for l in range(5,151,3):
        ancho(l)
    print('Períodos con resto dos',len(range(5,151,3)))
