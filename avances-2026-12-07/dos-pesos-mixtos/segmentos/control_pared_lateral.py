"""Control de W1 perpendicular a la pila exterior.

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Uso: python3 control_pared_lateral.py con control_pivotes_nueve.py en la carpeta.
"""
from itertools import accumulate, product
from signal import alarm
from control_pivotes_nueve import rectas, geometria, serie, verificar, tabla


def nucleo(n,w,bases,filas):
    G = set()
    D = sum(bases)
    anterior = [0]*len(bases)
    for r,fila in enumerate(filas):
        assert len(fila)==len(bases) and sum(fila)==r
        assert set(accumulate(u-v for u,v in zip(fila,anterior)))<={0,1}
        anterior = fila
        partes = [base+w*u for base,u in zip(bases,fila) if base+w*u]
        assert len(partes)>=2
        z = (n-1-r)*w
        x = 0
        for p in partes:
            G.update(product(range(x,x+p),range(D+r*w-x-p),range(z,z+w)))
            x += p
    return G


def inserta(G,n,w,D,elegidos):
    for peso,s in reversed(elegidos):
        # Los cortes se miden en z y la altura en y. El espesor se da en x.
        E = set()
        for i in range(s,n+1):
            E.update(product(range(i*w),range(D+(n-i)*w)))
        assert all((z,y) in E for x,y,z in G if x==0)
        G = ({(x+peso,y,z) for x,y,z in G} |
             {(x,y,z) for z,y in E for x in range(peso)})
        D += peso
    return G


def nueve(w,abc,extra,filas):
    pesos,lineas = geometria(w,abc,extra)
    a,b,c = abc
    z,p,t = extra
    bases = [b,0,0,a]+[0]*6+[c]
    G = nucleo(9,w,bases,filas)
    datos = list(zip(pesos[12:],[1]*z+[2]*p+[3]*t))
    G = inserta(G,9,w,sum(bases),datos)
    verificar(G,serie(pesos,lineas))
    print('Nueve exteriores',w,abc,extra,'monomios',len(G))
    return len(G)


def rayo(n,w,s):
    # Dos centros sin rayos no triviales y un tercero con uno de tamaño s.
    # Al borrarlo queda una recta pura que da la primera columna sin base.
    pesos = [w]*n+[6,3,2]
    lineas = rectas(n+3,[(n,n+1,n+2),(*range(s),n+2)])
    filas = [[max(0,r+s-n)] for r in range(n)]
    for i in range(n-s,0,-1):
        for j in range(i,n):
            for r in range(n):
                filas[r].append(int(r==j))
    for fila in filas:
        fila.extend([0,0])
    bases = [0]*(len(filas[0])-2)+[6,3]
    G = nucleo(n,w,bases,filas)
    G = inserta(G,n,w,9,[(2,s)])
    verificar(G,serie(pesos,lineas))
    print('Rayo único',n,w,s,'monomios',len(G))
    return len(G)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Se requiere Python sin -O')
    alarm(20)
    filas = tabla()
    casos = [(1,(7,6,5),(0,0,5)), (2,(8,7,2),(1,6,5)),
             (2,(2,7,4),(2,5,0)), (1,(5,2,7),(2,0,0)),
             (3,(2,1,1),(0,0,3)), (2,(5,3,1),(0,0,0))]
    total = sum(nueve(*caso,filas) for caso in casos)
    otros = [(2,2,2),(5,1,2),(6,3,4),(8,2,5),(10,2,9),(11,1,11)]
    total += sum(rayo(*caso) for caso in otros)
    print('Ideales',len(casos)+len(otros),'monomios',total)
    alarm(0)
