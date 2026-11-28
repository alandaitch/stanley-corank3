"""Revisor por distancias explícitas, sin buscador ni bibliotecas externas."""
import ast
import json
from collections import Counter
from itertools import combinations,combinations_with_replacement
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def tipos(k):
    return {v for j in range(1,k+1) for v in combinations_with_replacement(range(1,5),j) if sum(v)==k}


def tipo(cortes):
    assert list(cortes)==sorted(set(cortes))
    return tuple(sorted(b-a for a,b in zip([0]+list(cortes),cortes)))


def medidas(placa):
    k=placa[0][-1]
    assert all(col[-1]==k for col in placa)
    sitios=[(i,j-1) for i,col in enumerate(placa) for j in col]
    return [[min(xx-x+yy-y for xx,yy in sitios if xx>=x and yy>=y) for y in range(k)] for x in range(len(placa))]


def control(k,P,con_bloque=None):
    izquierda,derecha,bloque=con_bloque if con_bloque else (P,[],[])
    assert len({tipo(c) for c in izquierda+derecha})==len(izquierda+derecha)
    opciones=0
    for lado in [izquierda,derecha]:
        for a,b in combinations(lado,2):
            assert medidas([a,b])==[medidas([a])[0],medidas([b])[0]]
            opciones+=1
    if bloque:
        ideal=medidas(bloque)
        esperado=Counter(i for p in [(3,3,3),(1,4,4)] for j in p for i in range(j))
        assert Counter(x for v in ideal for x in v)==esperado
        for l in izquierda:
            assert medidas([l]+bloque)==medidas([l])+ideal
        for r in derecha:
            assert medidas(bloque+[r])==ideal+medidas([r])
    return opciones


if __name__=='__main__':
    n=0
    for linea in (ROOT/'placas_ordenes_verticales.log').read_text().splitlines():
        k,res,s=linea.split(' ',2);k=int(k)
        if res!='sat':continue
        l=ast.literal_eval(s);assert {tipo(c) for c in l}==tipos(k)
        n+=control(k,l)
    for llave,caso in json.loads((ROOT/'placa_nueve.json').read_text()).items():
        izq,der,puente=map(caso.get,('izquierda','derecha','puente'))
        esperados=tipos(9) if puente else tipos(9)-{ast.literal_eval(llave)}
        assert {tipo(c) for c in izq+der}==esperados
        n+=control(9,izq+der,(izq,der,puente) if puente else None)
    print('Compatibilidades de pares ordinarios',n,'tres tablas para altura nueve')
