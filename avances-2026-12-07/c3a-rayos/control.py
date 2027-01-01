"""Pruebas de la cadena de anfitriones. Ningún humano revisó este texto."""
from pathlib import Path
import random
import signal
import sys
from itertools import accumulate

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'paredes'))
from control import Geo, verificar


def construir(U, f, D, E, X, Y, rng, libre):
    n = len(U)
    assert n >= 3 and 0 <= f < n and f % 2 == 0
    assert D >= E >= max(U)
    t = list(range(n))
    a = dict(enumerate(U))
    a.update(d=D, e=E, x=X)
    if libre:
        a['v'] = 1
    if Y:
        a['y'] = Y
    largas = [t+['x'], ['d','e','y' if Y else 'x']]
    pares = [(None,i) for i in reversed(range(f,n))]
    pares += [(i,f-1-i) for i in range(f)]
    pares += [(i,None) for i in range(f,n)]
    L = (['v'] if libre else []) + ['h'+str(i) for i in range(len(pares))] + ['x'] + (['y'] if Y else [])
    largas.append(L)
    filas = []
    inicial = True
    for j,(p,q) in enumerate(pares):
        h = L[j+int(libre)]
        if p is not None:
            largas.append([h,'d',p])
        if q is not None:
            largas.append([h,'e',q])
        al,be = (0 if i is None else a[i] for i in (p,q))
        if inicial:
            coste = 1
        elif be == old_al and al == old_be:
            coste = al-old_al
        else:
            coste = min(U[-1],al-old_al+old_be-be)
        old_al,old_be = al,be
        a[h] = max(1,coste) + rng.randrange(2)
        fila = [L[L.index(h)+1:], ['d']+([] if p is None else [p])]
        fila += [[i] for i in t if i not in (p,q)]
        fila += [['e']+([] if q is None else [q])]
        if inicial and libre:
            filas.append(('v',[L[1:]]+[[v] for cl in fila[1:] for v in cl]))
        filas.append((h,fila))
        inicial = False
    resto = [[i] for i in t[:-1]]
    c = [t[-1]]
    if Y > D:
        filas += [('y',[['x'],['d','e']]+resto+[c]),
                  ('d',[['x'],['e']]+resto+[c]),
                  ('e',[['x']]+resto+[c])]
    elif Y:
        filas += [('d',[['x'],['y','e'],c]+resto),
                  ('e',[['x'],['y'],c]+resto),
                  ('y',[['x'],c]+resto)]
    else:
        filas += [('d',[['x','e'],c]+resto),('e',[['x'],c]+resto)]
    return a,largas,filas


def chequear(a, largas, filas):
    g=Geo(a,largas)
    vivo=set(a)
    ant = None
    for h,fila in filas:
        assert not any(vivo <= L for L in g.lines)
        assert g.clases(vivo,h) == set(map(frozenset,fila))
        vivo.remove(h)
        cortes=list(accumulate(sum(a[v] for v in q) for q in fila))[:-1]
        if ant is not None:
            assert all(any(y<=x<=y+a[h] for x in ant) for y in cortes)
        ant = cortes
    assert any(vivo <= L for L in g.lines)


if __name__=='__main__':
    signal.alarm(45)
    rng=random.Random(302)
    num = ideales = monomios = 0
    for n in range(3,13):
        for f in range(0,n,2):
            for opcion in range(3):
                for libre in (False,True):
                    for rep in range(10):
                        U=sorted(rng.randint(1,3 if not rep else 50) for _ in range(n))
                        E=U[-1]+rng.randrange(2 if not rep else 20)
                        D=E+rng.randrange(2 if not rep else 20)
                        X=rng.randint(1,4 if not rep else 80)
                        Y=(0,rng.randint(1,D),D+rng.randint(1,3 if not rep else 40))[opcion]
                        caso=construir(U,f,D,E,X,Y,rng,libre)
                        chequear(*caso)
                        num+=1
                        if not rep and n<=5:
                            monomios+=verificar(*caso,{})
                            ideales+=1
    print('Configuraciones:',num,'ideales:',ideales,'monomios:',monomios)
