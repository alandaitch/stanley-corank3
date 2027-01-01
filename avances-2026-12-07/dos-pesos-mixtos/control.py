"""Cuadrícula de dos pesos. Control de ideales completos en espacios reales.
7 de diciembre de 2026. Codex, a pedido de Alan Daitch.
Ningún humano revisó este código.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from signal import alarm
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "h-salto"))
from control_arco import ag, base, binario, controlar, exigir, pg


def asignar(n, m, h, v, c, w, a):
    """Primero las piezas cuadradas, luego horizontales, luego verticales."""
    p = n // 2
    cuadrados = [min(m // 2, max(0, c - j * (m // 2))) for j in range(p)]
    libres = [m - 2 * k for k in cuadrados]
    horizontales = [0] * p
    pendientes = h
    for j in range(p):
        if pendientes and libres[j]:
            horizontales[j] += 1
            pendientes -= 1
    for j in range(p):
        extra = min(pendientes, libres[j] - horizontales[j])
        horizontales[j] += extra
        pendientes -= extra
    exigir(pendientes == 0 and sum(cuadrados) == c, 'horizontales', n,m,h,v,c)
    d = [[0] * m for _ in range(n)]
    opciones = []
    for j, cantidad in enumerate(horizontales):
        x = 2*j
        for i in range(libres[j], m, 2):
            d[x][i], d[x+1][i], d[x][i+1] = w+a, a, w
        filas = libres[j] - cantidad
        for i in range(filas, libres[j]):
            d[x][i] = w
        opciones.extend((x,i) for i in range(0, filas-1, 2))
        opciones.extend((x+1,i) for i in range(0, filas-1+int(cantidad>0), 2))
    if n%2:
        opciones.extend((n-1,i) for i in range(0, m-1, 2))
    exigir(len(opciones) >= v, 'verticales', n,m,h,v,c)
    for x,i in opciones[:v]:
        d[x][i] = a
    return d


def pieza(puntos, rectas, peso):
    largos = [len(F & puntos) for F in rectas if len(F & puntos) >= 2]
    if not largos or max(largos) == len(puntos):
        return set()
    simple = base(len(puntos), largos, 2, 1)
    return {(x*peso+i, y*peso+j, z*peso+k) for x,y,z in simple
            for i,j,k in product(range(peso), repeat=3)}


def comprobar(P, rectas, Q, w, a, tot):
    T = set(P) - Q
    n,m = len(Q), len(T)
    tipos = Counter((len(F&Q),len(F&T)) for F in rectas if F&Q and F&T)
    if any(max(t) > 2 for t in tipos):
        return
    h,v,c = tipos[2,1], tipos[1,2], tipos[2,2]
    if c > (n//2)*(m//2):
        return
    d = asignar(n,m,h,v,c,w,a)
    W,A = n*w,m*a
    G = {(x,y,z+A) for x,y,z in pieza(Q,rectas,w)}
    G.update((x+W,y,z) for x,y,z in pieza(T,rectas,a))
    for x in range(W):
        for z in range(A):
            j,i = x//w,z//a
            altura = W-(j+1)*w+A-(i+1)*a-d[j][i]
            exigir(altura >= 0, 'altura')
            G.update((x,y,z) for y in range(altura))
    controlar(G, dict.fromkeys(Q,w) | dict.fromkeys(T,a), rectas)
    for x,y,z in G:
        exigir(y < (A-(z//a+1)*a+W if z<A else W-((z-A)//w+1)*w), 'cara zy')
        exigir(y < (W-(x//w+1)*w+A if x<W else A-((x-W)//a+1)*a), 'cara xy')
    tot['ideales'] += 1
    tot['monomios'] += len(G)
    tot['con_cuadrados'] += int(c>0)
    tot['con_H_y_V'] += int(h*v>0)
    tot['saturados'] += int(2*h+2*v+4*c == n*m)
    tot['con_recta_monocroma_larga'] += int(any(len(F)>3 and (F<=T or F<=Q) for F in rectas))


def completar(puntos, bloques):
    rectas = [frozenset(f) for f in bloques]
    for p,q in combinations(puntos,2):
        cantidad = sum(p in f and q in f for f in rectas)
        exigir(cantidad<=1,'par repetido',p,q)
        if not cantidad:
            rectas.append(frozenset([p,q]))
    return rectas


def main():
    alarm(75)
    tot = Counter()
    for P,rectas,_ in (binario(3),ag(3,2)):
        for k in range(1,len(P)):
            for s in combinations(P,k):
                comprobar(P,rectas,set(s),3,1,tot)
    for P,rectas,_ in (pg(3),ag(4,2),binario(4)):
        for k in range(1,len(P)):
            for w,a in [(2,2),(4,3),(5,1)]:
                comprobar(P,rectas,set(P[:k]),w,a,tot)
    for n,m in [(5,6),(6,5),(6,7),(5,5),(7,9),(3,4),(4,4)]:
        P=list(range(n+m))
        Q=set(range(n))
        for i in range(12):
            # Hiperaristas largas monocromas y mixtas de tamaño tres o cuatro.
            usados=set()
            bloques=[]
            for k in [4,3]:
                for f in sorted(combinations(P,k), key=lambda f: (sum((v+i)**3 for v in f)%103, f)):
                    pares=set(combinations(f,2))
                    if pares & usados or (k==4 and len(Q.intersection(f)) in (1,3)):
                        continue
                    if (sum(f)+i)%4 == 0:
                        continue
                    usados.update(pares)
                    bloques.append(f)
            rectas = completar(P,bloques)
            comprobar(P,rectas,Q,4,1,tot)
            comprobar(P,rectas,set(P)-Q,3,2,tot)
    cuentas=0
    for n,m in product(range(1,14),repeat=2):
        for c in range((n//2)*(m//2)+1):
            for h in range(m*(n//2)-2*c+1):
                v=min(n*(m//2)-2*c, n*m//2-2*c-h)
                d=asignar(n,m,h,v,c,7,2)
                conteo=Counter(valor for columna in d for valor in columna)
                exigir((conteo[7],conteo[2],conteo[9])==(h+c,v+c,c), 'cantidades')
                for j,i in product(range(n),range(m)):
                    valor=d[j][i]
                    der=7+d[j+1][i] if j+1<n else None
                    abajo=2+d[j][i+1] if i+1<m else None
                    exigir(all(valor<=b for b in [der,abajo] if b is not None), 'cierre')
                    exigir(not valor or valor in (der,abajo), 'salida')
                cuentas+=1
    print(dict(tot), 'tableros de capacidad', cuentas)


if __name__ == '__main__':
    main()
