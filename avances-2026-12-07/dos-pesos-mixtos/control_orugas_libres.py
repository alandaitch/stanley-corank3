"""Comparaciones simbólicas de marcas libres, con cualquier razón de pesos.
Codex (OpenAI), 19 de diciembre de 2026. Ningún humano revisó este texto.
No hay prueba general. Ejecutar con aserciones habilitadas.
"""
from collections import Counter

cuenta = Counter()
grupos = dict(B='B',C='C',L='BB',S='CC',X='BC')


def abrir(x):
    return x.replace('L','BB').replace('S','CC')


def cortes(x):
    t = z = 0
    lista = [(t,z)]
    for letra in x:
        t += len(grupos[letra])
        z += grupos[letra].count('B')-grupos[letra].count('C')
        lista.append((t,z))
    return lista


def verificar(x,b,c,j,patron=None):
    assert x.count('X')==j and cortes(x)[-1]==(b+c,b-c),(x,b,c,j)
    if patron is not None:
        assert all(patron[m]==z for m,z in cortes(abrir(x))), (x,patron)


def comparar(caso,x,y,s):
    for m,z in cortes(x):
        assert any((i==m and w-z in (0,2*s)) or
                   (i==m+s and abs(w-z)==1)
                   for i,w in cortes(y)), (caso,x,y,s,m,z)
    cuenta[caso] += 1


def tabla(n,lado):
    b = 2*n+1+2*(lado=='B')
    c = 2*n+1+2*(lado=='C')
    if lado=='C':
        f = [0]+[-1,-2,-3,-2]*(n+1)
        k = [0]+[-1,0,-1,-2]*(n+1)
        k[1] = 1
    else:
        f = [0]+[-1,0,1,0]*(n+(lado=='B'))+([-1,0] if lado=='=' else [])
        k = [0]+[1,0,1,2]*(n+(lado=='B'))+([1,0] if lado=='=' else [])
        f[-1] = b-c
    bajas = []
    altas = []
    for j in range(2*n+1):
        w = 'X'*j
        h = n-(j+1)//2
        u = 'LS'*h
        e = 'B' if j%2==0 else 'LC'
        d = 'C' if j%2==0 else 'BS'
        if lado=='=':
            a = 'C'+u+e+w
            z = w+d+u+'B'
            t = 'B'+w+d+u
            v = 'BC'+'LS'*(h-1)+'LC'+w+'C' if j%2==0 else 'X'+u+'LC'+w[1:]+'C'
        elif lado=='C':
            a = 'CS'+u+e+w
            z = 'S'+w+d+u+'B'
            t = 'BS'+w+d+u
            if j%2:
                v = 'X'+'SL'*(h+1)+'C'+w[1:]+'C'
            else:
                v = ('BCS'+'LS'*(h-1)+'LC' if h else 'BCC')+w+'C'
        else:
            a = 'C'+u+e+w+'L'
            z = w+('B' if j%2 else 'CL')+'SL'*(n-j//2)+'B'
            t = 'B'+w+d+u+'L'
            v = None
        for x in (a,z):
            verificar(x,b,c,j,f)
            assert x[-1] in 'BLX'
            bajas.append(x)
        verificar(t,b,c,j,k)
        altas.append(t)
        if v and c-j>=2:
            verificar(v,b,c,j,k)
            assert v[0] in 'BLX' and v.count('C')>=2
            altas.append(v)
    if lado!='=':
        j = 2*n+1
        w = 'X'*j
        a,t = ('CC'+w,'XC'+w[1:]+'C') if lado=='C' else (w+'BB','B'+w+'B')
        verificar(a,b,c,j,f)
        verificar(t,b,c,j,k)
        bajas.append(a)
        altas.append(t)
    for x in bajas+altas:
        for y in bajas+altas:
            if x in bajas or y in altas:
                comparar(lado,abrir(x),y,1)
            if x in altas or y in bajas:
                comparar(lado,abrir(x),y,-1)
    return bajas


def hoja(n,j,t):
    d = n+1-(j+1)//2-t
    if j%2:
        return 'B'+'X'*(j-1)+'BSB'*d+'X'+'SL'*t+'B'
    if not d:
        return 'CL'+'X'*j+'SL'*(t-1)+'B'
    if not t:
        return 'B'+'X'*j+'BSB'*(d-1)+'BCB'
    return 'B'+'X'*j+'BSB'*(d-1)+'BSCL'+'SL'*(t-1)+'B'


def bisagra(n,j,t):
    h = n-j//2
    if not t:
        if j%2:
            return 'B'+'X'*(j-1)+'BSB'*h+'XB'
        return 'B'+'X'*j+'BSB'*h+'BCB'
    if j%2:
        return 'B'+'X'*(j-1)+'BSB'*(h-1)+'XSLB'
    return 'XLC'+'X'*(j-2)+'BSB'*h+'XB'


def control_cambios(n,bajas):
    b,c = 2*n+3,2*n+1
    entradas = [abrir(w) for w in bajas]
    salidas = [w[::-1] for w in bajas[:4*n+2:2]]
    for j in range(c+1):
        for t in range(n+2-(j+1)//2):
            if t<=int(j>0):
                z = bisagra(n,j,t)
                verificar(z,b,c,j)
                for o in entradas:
                    comparar('CO entrada',o,z,1)
                for w in salidas[:2*n]:
                    comparar('CO salida',z.replace('S','CC'),w,1)
            x = hoja(n,j,t)
            verificar(x,b,c,j)
            assert x.count('L')==t
            for o in entradas:
                comparar('D entrada',o,x,1)
            d = n+1-(j+1)//2-t
            a = j//2+d-(j%2==0 and d>0)
            for k in range(2*n):
                h = n-(k+1)//2
                if not k%2:
                    y = 'B'+'X'*k+'LS'*h+'LC'
                elif x[0]=='C':
                    y = 'XLC'+'X'*(k-1)+'LS'*h+'LC'
                else:
                    y = 'LC'+'X'*k+'LS'*h+'LC'
                verificar(y,b,c,k)
                comparar('Y no especial',x.replace('S','CC'),y,1)
                for w in salidas:
                    comparar('Y salida',abrir(y),w,1)
                if a>=k//2:
                    if k%2:
                        y = 'BB'+'X'*k+'C'+'LS'*h+'LC'
                    else:
                        y = 'BLC'+'X'*k+'C'+'LS'*(h-1)+'LC'
                    verificar(y,b,c,k,[0]+[1,2,3,2]*(n+1))
                    comparar('Y especial',x.replace('S','CC'),y,1)


for n in (0,1,2):
    for lado in '=CB':
        palabras = tabla(n,lado)
        if lado=='B':
            control_cambios(n,palabras)
print(dict(cuenta))
print(sum(cuenta.values()),'comparaciones')
