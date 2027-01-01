"""Control finito de MARCAS_IMPARES.md. No interviene en la demostración."""

from itertools import product

from rev_estrellas import contacto, cortes, cubre


def palabras(n, diferencia):
    m = 2*n+1
    b, c = m+2*(diferencia > 0), m+2*(diferencia < 0)
    p = ["X"*j+("BS" if j%2 else "C")+"LS"*(n-(j+1)//2)
         for j in range(m)]
    q = ["LS"*(n-(j+1)//2)+("LC" if j%2 else "B")+"X"*j
         for j in range(m)]
    u = ["X"*j+("C" if j%2 else "BS")+"LS"*(n-j//2)
         for j in range(m+1)]
    v = ["X"*j+("B" if j%2 else "CL")+"SL"*(n-j//2)
         for j in range(m+1)]
    izq = "S" if b < c else ""
    der = "L" if b > c else ""
    base = [izq+x+der for x in p]
    if c == 1 and b > c:
        base.append("XB")
    g1 = ["C"+x+der for x in (u if b < c else q)]
    g2 = [izq+"X"*j+"LS"*(n-(j-1)//2)+der for j in range(1,m+1,2)]
    g3 = [izq+x+"B" for x in (v if b > c else p)]
    return b, c, base, g1, g2, g3


def contenido(x, p, r, j):
    assert cortes(x)[-1] == (p+r,p) and x.count("X") == j
    assert x.count("B") < 2 and x.count("C") < 2


def comprobar(n, diferencia):
    b,c,base,g1,g2,g3 = palabras(n,diferencia)
    for k,x in enumerate(base):
        contenido(x,b-1,c,k)
        assert contacto(x)
    for j,x in enumerate(g1):
        assert x.startswith("C")
        contenido(x[1:],b,c-1,j)
    for i,x in enumerate(g2):
        contenido(x,b,c,2*i+1)
    for j,x in enumerate(g3):
        assert x.endswith("B")
        contenido(x[:-1],b-1,c,j)
    cuenta = 0
    for xs,ys,signos in [(base,g1,[1]),(g1,g1,[1,-1]),(g1,g2,[-1 if b<c else 1]),
                         (g1,g3,[-1] if b<c else [1,-1]),(g2,g3,[-1]),
                         (g3,g3,[1,-1])]:
        for x,y,s in product(xs,ys,signos):
            assert cubre(x,y,s), (n,diferencia,x,y,s)
            cuenta += 1
    for i,y in enumerate(g2):
        for x in g2[:i+1]:
            assert cubre(x,y,-1)
            cuenta += 1
    return cuenta


if __name__ == "__main__":
    # Hasta 12 letras inferiores, sin construir matroides.
    casos = [(n,d) for n in range(3) for d in (-1,0,1)]
    print(len(casos), "tamaños y", sum(comprobar(*c) for c in casos), "comparaciones")
