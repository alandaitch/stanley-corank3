"""Ventanas de la eliminación del cambio excepcional.
Codex (OpenAI), 19 de diciembre de 2026. Ningún humano revisó este texto.
No hay prueba general. Ejecutar con aserciones habilitadas.
"""
from collections import Counter
from control_orugas_cb_tramos import A, P, R, Z, abiertos, cortes, datos, puentes, q, raices_A

cuenta = Counter()


def prueba(grupo,x,y,s):
    for l,z in cortes(x):
        assert any((m==l and s*(u-z) in (0,2,4)) or
                   (m==l+s and s*(u-z) in (-3,-1,1))
                   for m,u in cortes(y)),(grupo,x,y,s,l,z)
    cuenta[grupo] += 1


for n in (1,2):
    p = 2*n
    D = 'BCC'+'X'*(p-1)
    V = 'LS'+'SL'*(n-1)+'C'
    Y = 'C'+'SL'*n
    U = 'B'+'X'*(p-1)+'CC'
    assert set(cortes(U))<=set(P(n,n))
    for t in range(n+1):
        prueba('D desde R',R(n,t),D,-1)
    for j in range(1,p,2):
        for a in range(n-j//2):
            prueba('desde Z',Z(n,a,j),U,1)
    prueba('V',D,V,1)
    prueba('Y',D,Y,-1)
    prueba('V repetida',abiertos(V),V,1)
    prueba('V a ordinaria','BBS'+'CCBB'*(n-1)+'C',A(n,0),-1)
    for j in range(p+1):
        if j:
            prueba('primera positiva',D,A(n,j),1)
        for l in range(j+1):
            prueba('bajada entre hojas',abiertos(A(n,j)),A(n,l),-1)
        x = q(n,j,'C') if j<p else 'C'+'X'*p
        prueba('CC único',D,x,-1)
        prueba('CC o continuación',abiertos(q(n,0,'C')),x,-1)
        if j==p:
            prueba('saturado',Y[::-1],A(n,j),-1)
            continue
        h = n-1-j//2
        pref = 'X'+'C'+'X'*(j-1) if j%2 else 'BS'+'X'*j
        x = pref+'B'+'SL'*h+'C'
        datos(n,j,x)
        prueba('CB único',D,x,1)
        prueba('CB tras V',abiertos(V),x,-1)
        assert set(cortes(abiertos(x)))<=set(R(n,1))
        if j==0:
            assert set(cortes(x[:2]+abiertos(x[2:])))<=set(P(n,1))
        if h:
            x = 'SL'+q(n,j,'C')[:-3]+'C'
            datos(n,j,x)
            prueba('CC tras V',V,x,-1)
            assert set(cortes(abiertos(x)))<=set(P(n,0))
        else:
            if j==p-1:
                xs = ['X'*(j-1)+'BCXC']
            else:
                xs = ['X'*j+'CCLC','CBBC'+'X'*j+'C']
            for x in xs:
                datos(n,j,x)
                prueba('CC tras Y',Y[::-1],x,-1)
                assert any(set(cortes(x[::-1]))<=set(P(n,e))for e in range(n+1))
        for x,inv in puentes(n,j,0):
            prueba('enlace con cambio',Y if inv else V,x,-1)
    for x,u in raices_A(n):
        prueba('enlace con A',Y[::-1],x,-1)
print(dict(cuenta))
print(sum(cuenta.values()),'comparaciones adicionales')
