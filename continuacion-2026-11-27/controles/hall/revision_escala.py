"""Escala uniforme: compara dos h-vectores por conteo directo de clausuras."""
from collections import Counter
from itertools import product
from random import Random
from control_incidencias import arreglo, plano
from revision_ponderada import cuenta_h


def complemento(n, bloques):
    largos = {frozenset(x) for x in bloques if len(x)>2}
    for a in range(n):
        for b in range(a+1,n):
            ab=frozenset((a,b))
            if not any(ab<=t for t in largos):
                yield ab
    yield from largos


def main():
    # Acepta pesos desiguales de partida y escala cada clase por el mismo factor.
    rng=Random(89563)
    cuentas=Counter()
    espacios=[(7,plano(2)),(13,plano(3)),(31,plano(5))]
    espacios.extend(arreglo([k]*4) for k in range(3,7))
    for n,bloques in espacios:
        lineas=list(complemento(n,bloques))
        for a in ([1]*n,[rng.randint(1,3) for _ in range(n)]):
            h=cuenta_h(a,lineas)
            for t in (2,3,4):
                escalado=cuenta_h([u*t for u in a],lineas)
                cubos=Counter(sum(x) for x in product(range(t),repeat=3))
                obtenido=[0]*len(escalado)
                for i,f in enumerate(h):
                    for e,m in cubos.items():
                        obtenido[t*i+e]+=f*m
                assert obtenido==escalado
                cuentas['pares']+=1
                cuentas['coeficientes']+=len(escalado)
    print(dict(cuentas))

if __name__=='__main__':
    main()
