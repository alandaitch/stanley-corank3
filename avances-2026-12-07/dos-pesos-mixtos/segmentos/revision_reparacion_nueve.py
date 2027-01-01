"""Control independiente del ejemplo de nueve puntos. Ningún humano revisó este texto."""
from collections import Counter
from itertools import accumulate, combinations, permutations, product
from math import comb


def h_rectas(rectas, pesos):
    # f_j del dual cuenta los complementos de conjuntos de rango tres.
    m = sum(pesos.values())
    h = [0]*(m-2)
    incidencias = Counter(p for recta in rectas for p in recta)
    masas = [sum(pesos[p] for p in recta) for recta in rectas]
    for j in range(m-2):
        i = m-j
        f = comb(m,i) - sum(comb(b,i) for b in masas)
        f += sum((g-1)*comb(pesos[p],i) for p,g in incidencias.items())
        for k in range(m-2-j):
            h[j+k] += (-1)**k * comb(m-3-j,k) * f
    return h


def main():
    if not __debug__:
        raise RuntimeError('Ejecutar sin -O')
    q = set(range(1,10))
    t = tuple(range(10,18))
    rayos = ('12 34 56 78', '146 25 38', '135 247', '179', '239', '268', '367', '458')
    w = 9
    a = {p: p-9 for p in t}
    a.update({p: w for p in q})
    rectas = [set(t)]
    for p, texto in zip(t,rayos):
        faltan = q.copy()
        for cadena in texto.split():
            grupo = set(map(int,cadena))
            assert grupo <= faltan
            faltan -= grupo
            rectas.append({p}|grupo)
        rectas.extend({p,x} for x in faltan)
    rectas.extend(set(map(int,s)) for s in ('18','49','57','59','69','89'))
    pares = Counter(par for recta in rectas for par in combinations(sorted(recta),2))
    assert pares == Counter(combinations(sorted(a),2))
    print(len(pares), 'pares cubiertos una vez')
    columnas = ['00001112','00121221','00001122','01111000']
    columnas += ['0'*(j-1)+'1'+'0'*(8-j) for j in [6,1,2,3,4,8]]
    columnas += ['00001122']
    bases = [a[11],0,0,a[10]] + [0]*6 + [a[12]]
    assert len(bases)==len(columnas) and all(len(c)==8 for c in columnas)
    filas = [[0]*len(bases)] + [list(map(int,u)) for u in zip(*columnas)]
    for r in range(1,9):
        assert sum(filas[r])==r
        saltos = list(accumulate(x-y for x,y in zip(filas[r],filas[r-1])))
        assert set(saltos)<={0,1}
        print('r', r, 'prefijos', ''.join(map(str,saltos)))
    interior = [([b+w*x for b,x in zip(bases,fila) if b+w*x], w) for fila in filas[::-1]]
    reales = []
    vivos = q | set(t[:3])
    for p in sorted(q):
        vivos.remove(p)
        reales.extend(sum(a[x] for x in recta & vivos) for recta in rectas if p in recta and recta & vivos)
    assert sorted(reales)==sorted(x for fila,_ in interior for x in fila)
    print(len(reales),'partes positivas conservadas')
    for orden in permutations(t[3:]):
        exterior = []
        vivos = q | set(t)
        for p in orden:
            vivos.remove(p)
            masa = sum(a[x] for x in vivos-q)
            partes = [3*w]+[w]*6+[masa]
            clases = [sum(a[x] for x in recta & vivos) for recta in rectas if p in recta and recta & vivos]
            assert sorted(partes)==sorted(clases)
            exterior.append((partes,a[p]))
        pisos = exterior + interior
        for (primero,_), (segundo,alto) in zip(pisos,pisos[1:]):
            assert sum(primero)-sum(segundo)==alto
            cortes = list(accumulate(primero[:-1]))
            assert all(any(b<=c<=b+alto for c in cortes) for b in accumulate(segundo[:-1]))
    print('120 órdenes verificados')
    ideal = set()
    z = 0
    for partes,alto in pisos:
        x = 0
        for c in partes[:-1]:
            ideal.update(product(range(x,x+c),range(sum(partes)-x-c),range(z,z+alto)))
            x += c
        z += alto
    m = sum(a.values())
    for x,y,z in ideal:
        assert not x or (x-1,y,z) in ideal
        assert not y or (x,y-1,z) in ideal
        assert not z or (x,y,z-1) in ideal
        assert x+y+z<=m-3
        assert x+y+z==m-3 or (x+1,y,z) in ideal or (x,y+1,z) in ideal or (x,y,z+1) in ideal
    hist = Counter(map(sum,ideal))
    assert dict(hist)==dict(enumerate(h_rectas(rectas,a)))
    print('Último orden',tuple(a[p] for p in orden),len(ideal),'monomios, grado',max(hist),'con',hist[m-3],'maximales. Cierre, pureza y serie OK.')


if __name__ == '__main__':
    main()
