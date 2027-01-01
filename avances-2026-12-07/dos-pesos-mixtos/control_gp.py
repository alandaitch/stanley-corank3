"""Reproduce la prueba de GP con cuotas de AA y AB.
7 de diciembre de 2026. Codex. Ningún humano revisó este código.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
from signal import alarm
import sys

raiz = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(raiz / 'virtual-extension'))
sys.path.insert(0, str(raiz / 'h-salto'))
from tabla import tabla, verificar
from control_arco import controlar, exigir
from control_subsistema import alturas
from control import completar, pieza


def distribuir(n,m,H,V):
    p = (n-1)//2
    u = n-2*p
    indices = range(len(H))
    s = [max(0,t-2*(p-h)) for h,t in zip(H,V)]
    if max(H)>p or sum(s)>m*u:
        return None
    falta = max(0, sum(V)-2*p*m-sum(s))
    for i in indices:
        paso = min(falta, min(u,V[i])-s[i])
        falta -= paso
        s[i] += paso
    exigir(falta==0,'reserva')
    r = [t-k for t,k in zip(V,s)]
    vert = [set() for _ in range(n)]
    hor = [set() for _ in range(p)]
    for inicio,tam,lotes,orden in [(0,2*p,r,sorted(indices,key=lambda i:r[i]%2)), (2*p,u,s,indices)]:
        actual = 0
        for i in orden:
            for _ in range(lotes[i]):
                vert[inicio+actual%tam].add(i)
                actual += 1
    for i in indices:
        libres = [j for j in range(p) if i not in vert[2*j] | vert[2*j+1]]
        for j in libres[:H[i]]:
            hor[j].add(i)
        exigir(sum(i in f for f in hor)==H[i] and sum(i in f for f in vert)==V[i], 'cuotas')
    exigir(max(map(len,vert))<=m,'capacidad')
    return hor,vert


def nucleo(g,B,m,C,marcas,libres):
    # X es la primera fila, las demás de BB terminan en la fila vacía.
    N = len(g)
    sin_host = m*(m-1)//2-sum(C)
    X = set(marcas) | set(range(N,N+m-len(marcas)))
    cargas = C+[0]*(m-len(marcas))+[1]*sin_host
    orden,filas,_ = tabla(cargas,X)
    verificar(cargas,X,orden,filas)
    Z = g+[0]*(len(cargas)-N)
    fijas = [g[i] for i in libres]
    nuc = set()
    for paso,f in enumerate(filas+[[0]*len(orden)]):
        partes = fijas+[Z[i]+B*v for i,v in zip(orden,f) if i not in libres]
        altos = alturas(partes)
        if paso==0:
            entrada = altos
        else:
            nuc.update((x,y,z) for x in range((paso-1)*B,paso*B)
                       for z,h in enumerate(altos) for y in range(h))
    exigir(all(y<entrada[z] for x,y,z in nuc),'cara')
    return entrada,nuc


def probar(n,m,k,azar,tot):
    A,B = azar.choice([(4,2),(3,2),(5,1),(4,3)])
    L = list(range(k))
    Q = set(range(k,k+n))
    O = set(range(k+n,k+n+m))
    pares = list(combinations(sorted(Q|O),2))
    azar.shuffle(pares)
    H,V,C = [0]*k,[0]*k,[0]*k
    ocupados = [set() for _ in L]
    bloques = [L]
    for x,y in pares:
        if azar.randrange(6)==0:
            continue
        indices = [j for j in L[:-1] if not ocupados[j].intersection([x,y])]
        if not indices:
            continue
        i = azar.choice(indices)
        ocupados[i].update([x,y])
        bloques.append((i,x,y))
        (H if y in Q else C if x in O else V)[i] += 1
    asig = distribuir(n,m,H,V)
    if asig is None:
        tot['fuera_del_criterio'] += 1
        return
    hor,vert = asig
    g = [azar.randint(1,A-B+1 if V[i] else A+1) for i in L]
    g[-1] = A+3
    libres = {k-1}
    N = set(L)|Q|O
    rectas = completar(sorted(N),bloques)
    entrada,gt = nucleo(g,B,m,C,vert[-1],libres)
    pesos = dict(enumerate(g)) | dict.fromkeys(O,B)
    controlar(gt,pesos,rectas)
    D,W = sum(pesos.values()),n*A
    I = {(x+W,y,z) for x,y,z in gt}
    I.update((x,y,z+D) for x,y,z in pieza(Q,rectas,A))
    for j in range(n):
        sufijo = sorted(hor[j//2]) if j//2<len(hor) else []
        if j==n-1:
            f = entrada
        else:
            pref = [g[i]+B*int(i in vert[j]) for i in L if i not in libres and i not in sufijo]
            pref.extend([B]*(m-len(vert[j])))
            azar.shuffle(pref)
            f = alturas([g[-1]]+pref+[g[i] for i in sufijo])
        desde = D-sum(g[i] for i in sufijo)
        exigir(len(f)==D,'ancho')
        for z,h in enumerate(f):
            alto = (n-j-1)*A+h-(A if j%2==0 and z>=desde else 0)
            exigir(alto>=0,'altura')
            I.update((x,y,z) for x in range(j*A,(j+1)*A) for y in range(alto))
    controlar(I,pesos | dict.fromkeys(Q,A),rectas)
    tot['ideales'] += 1
    tot['monomios'] += len(I)
    tot['tres_tipos_mismo_host'] += int(any(H[i]*V[i]*C[i] for i in L))
    tot['mas_mixtos_que_ordinarios'] += int(sum(t>0 for t in V)>m)
    tot['con_H_y_V'] += int(bool(sum(H)*sum(V)))


def main():
    alarm(75)
    tot = Counter()
    azar = Random(7122026)
    for n in range(1,10):
        for m in range(1,7):
            for rep in range(4):
                probar(n,m,azar.randint(3,9),azar,tot)
    print(dict(tot))


if __name__=='__main__':
    main()
