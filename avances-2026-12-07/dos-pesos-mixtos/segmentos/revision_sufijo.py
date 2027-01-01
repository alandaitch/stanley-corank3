"""Control pequeño del tramo binario. Ningún humano revisó este texto."""
from itertools import product, accumulate


def requisitos(filas):
    return tuple(sum(x) for x in zip(*filas))


def main():
    totales = [0,0]
    for n in range(2, 7):
        for m in range(1, 4):
            for pareja in product(((0,0),(0,1),(1,0),(1,1)), repeat=n-1):
                S, U = zip(*pareja)
                d = [0, *accumulate(u-s for s,u in pareja)]
                if min(d) < 0 or max(d) > m:
                    continue
                posibles = [[a for a in product((0,1), repeat=m) if sum(a)==r] for r in d]
                margenes, buenos = set(), set()
                for filas in product(*posibles):
                    totales[0] += 1
                    f = requisitos(filas)
                    margenes.add(f)
                    if all(y-x+S[j] in (0,1) for j,(u,v) in enumerate(zip(filas,filas[1:]))
                           for x,y in zip(accumulate(u),accumulate(v))):
                        buenos.add(f)
                if margenes != buenos:
                    raise ValueError((n,m,pareja,margenes-buenos))
                totales[1] += len(margenes)
    print('Matrices',totales[0],'márgenes ordenados con S y U fijos',totales[1])


if __name__ == '__main__':
    main()
