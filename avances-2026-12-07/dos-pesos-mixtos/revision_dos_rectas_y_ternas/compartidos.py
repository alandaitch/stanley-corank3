"""Reconstruir las tablas con bloque compartido a partir del control saldos.cpp."""
from collections import Counter
from subprocess import check_output

cuenta = Counter()


def verificar(n, lineas, uv, cadenas, parejas, b):
    a = 1-b
    u,v = uv[a],uv[b]
    fin = u+v+1
    fila = [2,0,0]
    cambios = {s: [] for s in range(1,n)}
    libres = {}
    principal = {}
    for e, pagos in cadenas:
        pos = len(fila)
        libres[pos] = list(range(pos+1, pos+1+len(pagos)))
        principal[pos] = e
        fila.extend([1+len(pagos)] + [0]*len(pagos))
        for t in pagos:
            cambios[t].append(pos)
    assert len(fila) <= n
    fila += [1]*(n-len(fila))
    filas = [fila]
    for t in range(1,n):
        sig = fila.copy()
        if t == u:
            sig[:2] = [1,1]
        if t == u+1:
            sig[:2] = [0,2]
        if t == fin:
            sig[:2] = [0,1]
            if cambios[t]:
                sig[2] = 1
        if not cambios[t] and t != fin:
            i = sig.index(1, 3 if t < fin else 1)
            sig[i] = 0
        for pos in cambios[t]:
            sig[pos] -= 1
            if pos != cambios[t][-1]:
                sig[libres[pos].pop()] = 1
        filas.append(sig)
        fila = sig
    assert any(not any(c) for c in list(zip(*filas))[3:])
    for marcadas in range(parejas+1):
        unos = [lineas[0]+parejas-marcadas, lineas[1]+marcadas]
        extra = unos[1] - sum(principal.values()) - a - 2*b
        assert extra >= 0
        columnas = []
        for j, col in enumerate(zip(*filas)):
            if not any(col):
                continue
            if j == 0:
                columnas.append((a, col))
                continue
            if j == 1:
                color = b
                pos = list(range(fin,fin+col[fin:].count(1)))
                obligado = True
            else:
                color = principal.get(j, 0)
                pos = [i for i, val in enumerate(col) if val == 1]
                obligado = j in principal
            assert pos
            adicionales = min(extra, len(pos)-obligado)
            extra -= adicionales
            m = adicionales+int(obligado and color)
            p = m if color else len(pos)-m
            if p == 0 or p == len(pos):
                columnas.append((color if p else 1-color,col))
                continue
            t = pos[p]
            antes = (color, col[:t]+(0,)*(n-t))
            despues = (1-color, (0,)*t+col[t:])
            perdida = sum(filas[t-1][:j])-sum(filas[t][:j])
            columnas.extend([despues,antes] if perdida else [antes,despues])
        assert extra == 0
        sumas = [0]*n
        for e, v in columnas:
            sumas = [x+y for x,y in zip(sumas,v)]
            assert 1 in v and all(x-y in (0,1) for x,y in zip(sumas,sumas[1:]))
        assert sumas == list(range(n-1,-1,-1))
        for c in (0,1):
            cs = [v for e,v in columnas if e == c]
            assert len(cs) <= min(n-1, unos[c])
            assert sum(v.count(1) for v in cs) == unos[c]
            for i in range(1,n):
                esperado = sum(p[i-1] for e,p in cadenas if e==c and len(p)>=i)
                if i == 1:
                    esperado += uv[c]
                assert sum(x>i for v in cs for x in v) == esperado
        cuenta['tablas'] += 1


for texto in check_output(['./saldos','listar'],text=True).splitlines():
    if not texto.startswith('X '):
        continue
    n, a, b, pareja, u, v, *resto = map(int,texto.split()[1:])
    cadenas = []
    while resto:
        e,h = resto[:2]
        cadenas.append((e, resto[2:2+h]))
        resto = resto[2+h:]
    cuenta['compartidos'] += 1
    for ultimo in (0,1):
        if sum(e==ultimo for e,p in cadenas)+2 <= (a,b)[ultimo]:
            verificar(n,(a,b),(u,v),cadenas,pareja,ultimo)
            cuenta['órdenes'] += 1
print(dict(cuenta))
