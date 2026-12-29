"""Enumeración de tipos de tramos, signos y huecos."""
from itertools import combinations, product
from collections import Counter


def recorrer():
    perfiles=0
    for m in range(1,11):
        for pos in combinations(range(2*m),m):
            h=Counter((i in pos, i%2==0) for i in range(2*m))
            assert h[True,True]==h[False,False]
            assert h[True,False]==h[False,True]
            perfiles+=1
    print('Perfiles de tramos',perfiles)


def test_signos():
    n=0
    for m in range(1,9):
        for esquinas in combinations(range(2*m),m):
            signos=Counter()
            cambios=Counter()
            for i in range(2*m):
                if i in esquinas:
                    signos[1 if i%2 else -1]+=1
                else:
                    cambios[-1 if i%2 else 1]+=1
            assert signos==cambios
            n+=1
    print('Lecturas de paridades',n)


def test_huecos():
    ensayos=0
    for a,b,p,I,t in product(range(2,8), range(8,14), range(10,16), range(9,17), range(1,4)):
        J=p+I-a-b
        if min(I,J)<=t:
            continue
        # Los índices 0,1,2 son las tres filas de la sustitución.
        medidas=I-t,2*t,J-t
        huecos=Counter()
        for masa,pasos,meta in (
            (p+I+t,(1,0),p),
            (p+I-t,(0,),p),
            (a+2*J,(2,2,1),a),
            (b+2*J,(2,1,2),b),
        ):
            for i in pasos:
                masa-=medidas[i]
                huecos[i,masa]+=1
            assert masa==meta
        esperado=Counter((i,g) for i,L in enumerate(
            [(p,p),(a,J+b-t,p+I-t),(a+2*t,J+b+t,b,J+a+t)]) for g in L)
        assert huecos==esperado
        ensayos+=1
    print('Parejas de tramos',ensayos)


if __name__=='__main__':
    recorrer()
    test_signos()
    test_huecos()
