"""Exceso impar en sistemas de cuadrados cíclicos.
7 de diciembre de 2026. Codex. Ningún humano revisó este código.
"""
from itertools import combinations, product
from signal import alarm

from control import pieza, completar, controlar, exigir
from control_arco import cadenas
from control_subsistema import alturas


def sistema(r):
    m = 4*r+1
    opciones = []
    for h in range(1,2*r+1):
        for i,j in combinations(range(1,m),2):
            delta = {i,j,(i-h)%m,(j-h)%m}
            if 0 not in delta and len(delta)==4:
                opciones.append((h,i,j,delta))

    def completar_giros(restan, q, t):
        if not restan:
            return []
        clave = min(restan)
        for h,i,j,delta in opciones:
            b = min(j-i,m-j+i)
            if clave in delta and delta<=restan and h not in q and b not in t:
                siguiente = completar_giros(restan-delta, q|{h}, t|{b})
                if siguiente is not None:
                    return [(h,i,j)]+siguiente
        return None

    giros = completar_giros(set(range(1,m)),set(),set())
    exigir(giros is not None,'giros',r)
    bloques = []
    for h,i,j in giros:
        for x in range(m):
            bloques.append((x,(x+h)%m,m+(x+i)%m,m+(x+j)%m))
    for inicio in (0,m):
        for terna in combinations(range(inicio,inicio+m),3):
            if all(len(set(f).intersection(terna))<2 for f in bloques):
                bloques.append(terna)
    return m,completar(range(2*m),bloques),giros


def unidad(T,rectas,r):
    m = len(T)
    ls = [len(f&T) for f in rectas if len(f&T)>=2]
    k,C = cadenas(m,ls)
    fila = [(i,len(c)+1) for i,c in enumerate(C)]
    fila.extend([(None,1)]*(m-1-sum(b for _,b in fila)))
    G = set()
    for s in range(1,k+1):
        exigir(sum(b for _,b in fila)==m-s, 'piso')
        if s<=2*r+1:
            exigir(fila[-1][1]==1,'unidad',m,s)
        G.update((x,y,s-1) for y,h in enumerate(alturas([b for _,b in fila])) for x in range(h))
        if s==k:
            break
        perdidas = [i for i,b in fila if i is not None and s in C[i]]
        if not perdidas:
            fila.remove((None,1))
            continue
        nueva = []
        for i,b in fila:
            if i not in perdidas:
                nueva.append((i,b))
            else:
                nueva.append((i if b>2 else None,b-1))
                if i!=perdidas[-1]:
                    nueva.append((None,1))
        fila = nueva
    exigir(all((0,m-3-i,i) in G for i in range(1,2*r+1)), 'contactos')
    controlar(G,dict.fromkeys(T,1),rectas)
    return G


def prueba(r):
    m,rectas,giros = sistema(r)
    T,Q = set(range(m,2*m)),set(range(m))
    U = unidad(T,rectas,r)
    total = 0
    for w,a in [(2,1),(3,2),(5,1)]:
        W,A = m*w,m*a
        G = {(x,y,z+A) for x,y,z in pieza(Q,rectas,w)}
        G.update((W+x*a+i,y*a+j,z*a+k) for x,y,z in U for i,j,k in product(range(a),repeat=3))
        for j,i in product(range(m),repeat=2):
            perdida = 0
            if j:
                alta = i%2 or (j>=m-2 and 0<i<=2*r)
                perdida = (w if j%2 else 0)+(a if alta else 0)
            h = (m-j-1)*w+(m-i-1)*a-perdida
            G.update((x,y,z) for x in range(j*w,(j+1)*w) for z in range(i*a,(i+1)*a) for y in range(h))
        controlar(G,dict.fromkeys(T,a)|dict.fromkeys(Q,w),rectas)
        total += len(G)
    print(m,r,giros,sum(len(f&T)==3 for f in rectas),total,flush=True)


if __name__=='__main__':
    alarm(35)
    for r in (1,2,3):
        prueba(r)
