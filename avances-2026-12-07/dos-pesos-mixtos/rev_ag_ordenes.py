"""Revisión de los tres certificados de AG por dominancia. Solo Python 3.
Ningún humano revisó este texto. Codex, 19 de diciembre de 2026.
Usa además el registro de GIRO_NUEVE para reconstruir la clasificación.
"""
from pathlib import Path
from itertools import permutations
from collections import Counter
base = Path(__file__).parent
todos = frozenset('01235678')
lineas = [frozenset(t) for t in '012 036 048 057 138 147 156 237 246 258 345 678'.split()]
assert len({tuple(sorted((i,j))) for t in lineas for i in t for j in t if i!=j}) == 36

def leer_puntos(s):
    v = s.replace('-','')
    assert len(set(v))==len(v)
    return frozenset(v)

def casos():
    """Escoger cada orden y suprimir los ya equivalentes por la normalización."""
    for p in permutations(sorted(todos)):
        if p[0]=='0' and next(x for x in p if x not in '08')=='1':
            yield ''.join(p)

def prefijos(v):
    s=frozenset()
    a=[]
    for t in v:
        assert t and not (t&s)
        s=s|t
        a.append(s)
    return a

def normalizar(p):
    signos={c:str(7-i) for i,c in enumerate(p)}
    signos['4']='8'
    return tuple(sorted(''.join(sorted(signos[c] for c in t)) for t in lineas))

def validar(registro):
    peso,clase,insercion,*resto=registro.split()
    assert leer_puntos(insercion)==todos and len(resto)==12
    if clase=='mayor':
        assert insercion[0]=='0'
    pares=[]
    libres=todos
    for campo in resto[8:]:
        r,s,q=map(leer_puntos,campo.split(':'))
        assert q==frozenset() and r|{'4'} in lineas and r<=libres
        libres=libres-r
        assert libres==s
        pares.append(r)
    assert not libres
    if clase!='mayor':
        v='26 35' if clase=='intercambio' else '35 26'
        assert pares==list(map(frozenset,(v+' 17 08').split()))
    contraccion=prefijos(pares)[:-1]
    # Inyección por orden de rangos, sin sumar vectores de colas.
    def menor(a,b):
        return len(a)<=len(b) and all(x>=y for x,y in zip(
            sorted(peso.index(c) for c in a),sorted(peso.index(c) for c in b)))
    ant=frozenset()
    pendientes=[]
    for g,p in zip(insercion,resto):
        filas=[] if p=='-' else [leer_puntos(a) for a in p.split('.')]
        pedidos={(r&ant) for r in lineas if g in r and r&ant}
        assert set(filas)==pedidos and len(filas)==len(pedidos)
        cortes=prefijos(filas)[:-1]
        for a,b in pendientes:
            assert any(menor(a,k) and menor(k,b) for k in cortes)
        if cortes:
            assert any(menor(cortes[-1],r) and menor(r,ant) for r in contraccion)
        pendientes=[(a,a|{g}) for a in cortes]
        ant=ant|{g}
    return peso,clase

def main():
    vistos=set()
    ag={normalizar(p):p for p in casos()}
    assert len(ag)==840
    exigen_giro=set()
    for u in (base/'control_giro_nueve.log').read_text().splitlines():
        if u.startswith('giro'):
            t=tuple(sorted(u.split(' /')[0].split()[2:]))
            if len(t)==12:
                assert t in ag
                exigen_giro.add(ag[t])
    assert len(exigen_giro)==35
    for archivo in ['ag_ordenes.txt','ag_ordenes_extra.txt']:
        for u in (base/archivo).read_text().splitlines():
            if u.startswith('#'): continue
            dato=validar(u)
            assert dato not in vistos
            vistos.add(dato)
    assert vistos=={(p,k) for p in ag.values()
                    for k in ('intercambio','mayor','xy' if p in exigen_giro else 'ambas')}
    print('Órdenes distintos', len(ag))
    print('Testigos', len(vistos), sorted(Counter(k for p,k in vistos).items()))
    print('Clasificación coincidente con el recorrido general de GIRO_NUEVE.')
if __name__=='__main__': main()
