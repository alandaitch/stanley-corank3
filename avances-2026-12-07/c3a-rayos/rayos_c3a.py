"""Órdenes candidatos para G1 en patrones completos c3a.
Ningún humano revisó este código. El buscador debe verificar cada orden.
"""


def ordenes(g, a):
    T = set(g.R[:3])
    if len(g.R) != 5 or not any(T <= l for l in g.lines):
        return []
    d,e = sorted(g.R[3:], key=lambda r:(-a[r],r))
    X = next((u for u in g.L if any(T|{u} <= l for l in g.lines)),None)
    Y = next((u for u in g.L if any({d,e,u} <= l for l in g.lines)),None)
    if X is None or Y is None:
        return []
    res = []
    for p,q in ((d,e),(e,d)):
        def vecino(u,r):
            return next((a[t] for t in sorted(T)
                         if any({u,r,t} <= l for l in g.lines)),0)
        vecinos = {u:(vecino(u,p),vecino(u,q)) for u in g.L if u not in (X,Y)}
        for regla in (lambda x,y:(x,-y),lambda x,y:(-y,x)):
            prefijo = sorted(vecinos,key=lambda u:(regla(*vecinos[u]),a[u],u))
            colas = [[p,q]] if X == Y else [[p,q,Y],[Y,p,q]]
            if X != Y and a[Y]>a[p]:
                colas.reverse()
            for cola in colas:
                orden = tuple(prefijo+cola)
                if orden not in res and orden[0] in g.L:
                    res.append(orden)
    return res
