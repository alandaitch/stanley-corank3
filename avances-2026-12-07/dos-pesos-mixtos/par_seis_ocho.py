"""PSEX1. Adaptación de la recurrencia usada para revisar VADD1. Python 3.10."""
from collections import Counter


def comparar(c, anchos, bases, cimas, marcas):
    """Las coordenadas del borde izquierdo terminan en x=0."""
    extremo = [0, anchos[1], sum(anchos[1:])]
    inferior = min(bases) - c
    superior = max(cimas) + c
    for x, b, h in zip(extremo, bases, cimas):
        marcas.update((x, y) for y in range(b, inferior - 1, -c))
        marcas.update((x, y) for y in range(h + c, superior + c + 1, c))
    infinito = 20 * sum(anchos)
    encima = {}
    q = [Counter(), Counter(), Counter()]
    for y in range(superior + c, inferior - 1, -1):
        derecha = infinito
        for i in [2, 1, 0]:
            borde = extremo[i]
            for x in range(borde, borde - anchos[i], -1):
                d = 0 if (x, y) in marcas else 1 + min(derecha, encima.get(x, infinito))
                derecha = encima[x] = d
                if y > superior:
                    continue
                assert d <= max(anchos) + c - 2
                if bases[i] < y <= cimas[i]:
                    q[i][d] += 1
                else:
                    fase = bases[i] if y <= bases[i] else cimas[i]
                    assert d == borde - x + (fase-y) % c, (anchos, x, y, d)
    total = q[0] + q[1] + q[2]
    assert all(total[j] == (j+1) * total[0] for j in range(c))
    assert sum(total.values()) == sum(
        a * (h-b) for a, h, b in zip(anchos, cimas, bases))
    return q


def cruces(c, A):
    p, l = c+2, c+4
    for i,(r,H,d,h,tabla) in enumerate([
            (3,c+6,c,3,(2,1,2,2)),
            (3,c+3,c-1,1,(2,0,0,-2)),
            (c-1,3*c-3,c-3,c-1,(3,-3,-5,-2))]):
        m = (l-d+c-1)//c
        assert m == 1 + (i == 2 and c == 6)
        marcas = {(r,c),(p,H),(p+l,h+d)}
        marcas.update((p+d+j*c,h-j*c) for j in range(m))
        if i == 2:
            marcas.add((c,2*c-1))
        izq, centro, der = comparar(c, (A,p,l), (r,0,h-m*c), (c,H,h+d), marcas)
        assert izq == Counter(u+v for u in range(A) for v in range(r,c))
        assert der == Counter(u+v for u in range(l) for w in [d]+m*[c] for v in range(w))
        if i < 2:
            piezas = [(0,3,c),(d,p-3,h),(0,p-3,H-h),(c-1,3,H-c)]
        else:
            piezas = [(0,c-1,c),(c-3,3,c-1),(0,1,c),(1,c-1,c-1),
                      (2,c,c-2),(0,2,2*c-2)]
        assert centro == Counter(z+u+v for z,a,b in piezas for u in range(a) for v in range(b))
        assert max(centro) <= 2*c+2
        V = centro.copy()
        V.update(u+v for u in range(p) for v in range(d))
        V.subtract(u+v for u in range(p) for v in range(r))
        assert all(V[j] == (j+1)*V[0] for j in range(c))
        alt = sum((-1)**j * q for j,q in V.items())
        assert (V[0], V[c]-c*V[0], V[c+1]-c*V[0], alt) == tabla


if __name__ == '__main__':
    for c in [6,8]:
        for A in range(c+2,4*c+3):
            cruces(c,A)
        print('c',c,'anchos',3*c+1,'cruces',3*(3*c+1))
