"""Control local de las palabras de Orugas de dos tramos.
Codex (OpenAI), 19 de diciembre de 2026. Ningún humano revisó este texto.
No hay prueba general. Ejecutar con aserciones habilitadas.
"""
from collections import Counter
from itertools import product

conteo = Counter()
peso = {'B':(1,1), 'C':(1,-1), 'L':(2,2), 'S':(2,-2), 'X':(2,0)}


def abiertos(x):
    return x.replace('L','BB').replace('S','CC')


def cortes(x):
    if not isinstance(x,str):
        return x
    m = z = 0
    datos = [(0,0)]
    for letra in x:
        a,b = peso[letra]
        m += a
        z += b
        datos.append((m,z))
    return datos


def ventana(sec,x,y,s):
    for m,z in cortes(x):
        assert any((i==m and w-z in (0,2*s)) or
                   (i==m+s and s*(w-z) in (-3,-1,1))
                   for i,w in cortes(y)), (sec,x,y,s,m,z)
    conteo[sec] += 1


def datos(n,j,x):
    assert cortes(x)[-1]==(4*n+1,-1) and x.count('X')==j, (n,j,x)


def P(n,a):
    ds = [(0,0),(4*n+1,-1)]
    for k in range(n):
        vals = ((-1,1),(),(-1,1),(0,)) if k<a else ((-1,),(-2,),(-1,),(-2,0))
        ds.extend((4*k+i,z) for i,v in enumerate(vals,1) for z in v)
    return ds


def R(n,t,final=False):
    ds = [(0,0),(4*n+1,-1)]
    for k in range(n):
        if k==0:
            ds.append((1,1))
            if t==1 and not final:
                ds.append((3,1))
        if k==0 or k>=t:
            ds.append((4*k+1,-1))
        ds.extend(((4*k+2,0 if k<t else -2),(4*k+3,-1),(4*k+4,0)))
    return ds


def Z(n,a,j):
    return 'B'+'SL'*a+'S'+'SL'*(n-1-j//2-a)+'X'*j


def q(n,j,marca):
    h = n-1-j//2
    if marca=='C':
        return 'C'+'X'*j+('CL' if j%2==0 else 'B')+'SL'*h+'C'
    return 'BSB'+('SL'*h+'C' if j%2==0 else 'SL'*(h-1)+'SB')+'X'*j


def A(n,j):
    return 'X'*j+('CB' if j%2 else '')+'SL'*(n-(j+1)//2)+'C'


def control_CC(n,a,j):
    h = n-1-j//2
    if j!=2*n:
        x = q(n,j,'C')
        datos(n,j,x)
        assert set(cortes(abiertos(x)))<=set(P(n,0))
        for l in range(2*n+1):
            ventana('CC tras hojas',abiertos(A(n,l)),x,-1)
    if j==0 or j==2*n:
        x = 'X'*j+'C' if j else 'CCL'+'SL'*h+'C'
        ventana('CC simple',P(n,a),x,1)
        return
    x = ('X'*j+'SL'*h+'CCLC' if j%2==0 else 'X'*(j-1)+'BCX'+'SL'*h+'C')
    datos(n,j,x)
    ventana('CC invertido',P(n,a),x,1)
    assert set(cortes(x[::-1].replace('S','CC')))<=set(P(n,h+1-j%2))
    if h==0 and j%2:
        return
    d = 2+j%2
    s = (j+d)//2
    for ts in product(range(1,s+1),repeat=d):
        if sum(ts)!=s or (0<a<s and a not in {sum(ts[:i]) for i in range(1,d)}):
            continue
        x = ''
        for i,t in enumerate(ts):
            primero,ultimo = 'BC' if sum(ts[:i])<a else 'CB'
            x += primero+'X'*(2*t-1)+ultimo
        x += 'SL'*(n-s)+'C'
        datos(n,j,x)
        ventana('CC tramos',P(n,a),x,1)
        assert set(cortes(abiertos(x)))<=set(P(n,min(a,s)))
    if j%2:
        s = (j+1)//2
        u = min(a,s-1)
        v = s-u-1
        x = 'B'+'X'*(2*u)+'S'+'X'*(2*v)+'B'+('BXC' if a>s else 'CXB')+'SL'*(n-s-1)+'C'
        datos(n,j,x)
        ventana('CC dos sueltas',P(n,a),x,1)
        assert set(cortes(x.replace('L','BB')))<=set(P(n,u+1+(a>s)))


def puentes(n,j,a):
    h = n-1-j//2
    u = min(a,j//2)
    fin = '' if j==2*n-1 else 'CL'+'SL'*(h-1)+'C' if j%2 else 'B'+'SL'*h+'C'
    x = 'B'+'X'*(2*u)+'S'+'X'*(j-2*u)+fin
    yield x,False
    if j==2*n-1:
        return
    for d in range(h):
        ini = 'BCX'+'BCBC'*d if j%2 else 'BCBC'*(d+1)
        yield ini+'CCL'*(h-d-1)+'CC'+'X'*(j-j%2)+'LC',True
    if j==0:
        yield 'BCBC'*n+'C',True
    else:
        yield 'BCBC'*h+('' if j%2 else 'BCX')+'CC'+'X'*(j-1+j%2)+'B',True


def control_B(n):
    regulares = [q(n,j,'B') for j in range(2*n-1)]
    regulares += ['BCX'+'SL'*(n-1-j//2)+'C'+'X'*(j-1) for j in range(1,2*n,2)]
    for t in range(n+1):
        for x in regulares:
            ventana('B regular',R(n,t),x,-1)
            assert set(cortes(abiertos(x)))<=set(R(n,1,True))
        for j in range(1,2*n,2):
            a = min(n-1-j//2,max(0,t-1))
            ventana('Z entrada',R(n,t),Z(n,a,j),-1)
        for j in range(2*n):
            for x,inv in puentes(n,j,0):
                ventana('BC desde R',R(n,t),x,-1)
    for l in range(1,2*n,2):
        for a in range(n-l//2):
            o = Z(n,a,l)
            for j in range(1,l+1,2):
                ventana('Z entre hojas',o,Z(n,a,j),-1)
            for j in range(2*n-1):
                h = n-1-j//2
                x = 'BSB'+'X'*(j-j%2)+('SL'*(h-1)+'SBX' if j%2 else 'SL'*h+'C')
                datos(n,j,x)
                ventana('BB desde Z',o,x,-1)
                assert set(cortes(abiertos(x)))<=set(R(n,1+j//2))
            for j in range(2*n):
                for x,inv in puentes(n,j,a):
                    datos(n,j,x)
                    if inv:
                        y = x[::-1]
                        sig = -1 if all((m-1,0) in cortes(x) for m,z in cortes(o) if z==1 and m%4==1) else 1
                    else:
                        z,w = x.split('S',1)
                        y = z+'S'+abiertos(w)
                        sig = 1
                    ventana('BC desde Z',o,x,sig)
                    assert any(set(cortes(y))<=set(P(n,b))for b in range(n+1)),(n,j,x,y)


def raices_A(n):
    for j in range(2*n+1):
        h = n-1-j//2
        if j%2==0:
            yield A(n,j),j//2
            if j!=2*n:
                yield 'X'*j+'SL'*h+'SBBC',j//2
        else:
            yield 'X'*(j-1)+'BCX'+'SL'*h+'C',(j+1)//2
            yield 'X'*(j-1)+'SL'*h+'SBX',(j-1)//2
    yield 'BCBC'+'CCBB'*(n-1)+'C',1
    yield 'BCX'+'CCBB'*(n-1)+'C',1


def control_enlaces(n):
    for x,u in raices_A(n):
        for t in range(n+1):
            ventana('enlace R',R(n,t,True),x,1 if t<=u else -1)
        for l in range(1,2*n,2):
            for a in range(n-l//2):
                ventana('enlace Z',Z(n,a,l),x,-1)
    for k in range(2*n):
        o = abiertos('SL'*(n-1-k//2)+'S'+('' if k%2 else 'BC')+'X'*k)
        assert cortes(o)[-1]==(4*n,-2)
        for x,u in raices_A(n):
            ventana('entrada A',o,x,1)
        for j in range(2*n):
            ventana('entrada q',o,q(n,j,'C'),1)
            if j%2==0:
                ventana('entrada S',o,next(puentes(n,j,0))[0],1)


for n in (1,2):
    for a in range(n+1):
        for j in range(2*n+1):
            control_CC(n,a,j)
            ventana('C desde P',P(n,a),A(n,j),1)
            if j!=2*n:
                alternativas = [A(n,j)] if j%2 else ['X'*j+'SL'*(n-1-j//2)+'SBBC']
                if j==0:
                    alternativas += ['BCBC'+'CCBB'*(n-1)+'C']
                for x in alternativas:
                    t = (j+1)//2 if x[0]!='B' else 1
                    assert set(cortes(abiertos(x)))<=set(R(n,t))
                    ventana('CB desde P',P(n,a),x,1)
                    for l in range(2*n+1):
                        ventana('CB desde hoja',abiertos(A(n,l)),x,1 if (l+1)//2<=t else -1)
            for l in range(j,2*n+1):
                ventana('C entre hojas',abiertos(A(n,j)),A(n,l),1)
    control_B(n)
    control_enlaces(n)
print(dict(conteo))
print(sum(conteo.values()),'comparaciones')
