"""Control local de las bandas. Ejecutar con Python 3 y aserciones activas."""
from collections import Counter
from itertools import product

A = '00000 00111 11222 22210 21021 21002'.split()
B = '101000 212111 210222 021210 121021 221002'.split()
D = '100 011 110 101'.split()
S = ('1010210 2121101 1021012 2110110 1021101 2121012 '
     '1010110 2121101 1010212 2121210 1010101 2121212').split()

def verificar(rows):
    above = []
    width = len(rows[0])
    for row in rows:
        assert len(row) == width
        data = list(map(int,row))
        for x in reversed(range(width)):
            if data[x]:
                assert data[x] == 1+min(data[x+1:x+2]+above[x:x+1]+[9])
        above = data
    c = Counter(''.join(rows))
    return c['2'],c['1'],c['3']

def pegar(k,rows,fondo='012'):
    return [fondo[i%len(fondo)]*(k-len(r))+r for i,r in enumerate(rows)]

def bandas(k):
    base = pegar(k,['']*6)
    dom = pegar(k,['']*4,'01')
    opts = {'a':pegar(k,A), 'b':pegar(k,B), 'c':pegar(k,['10']*3+['']*3)}
    samples = []
    for name,(dc,dj) in zip(['ba','bcaa','bbcaa','a'],[(1,0),(-1,0),(0,1),(0,-1)]):
        rows = sum([opts[i] for i in name],[])
        n = len(name)
        assert verificar(rows) == (2*k*n+dc,2*k*n+dj,0)
        samples.append(rows)
    for rows,dj in [(pegar(k,D,'01'),1), (dom[:3]+['0'+'1'*(k-1)],-1)]:
        assert verificar(rows) == (0,2*k+dj,0)
        samples.append(rows)
    squares = [(k%2)*S[i]+('10' if i%2==0 else '21')*((k-7*(k%2))//2)
               for i in range(12)]
    assert verificar(squares) == (3*k,6*k,0)
    assert verificar(squares+squares) == (6*k,12*k,0)
    single = pegar(k,['0','1','2'],'0')
    square = pegar(k,['10','21'],'0')
    bar = pegar(k,['10','21','32'],'0')
    assert verificar(bar) == (2,2,1)
    return [*samples,dom,base,bar,single,square,['0'*k],dom+squares]

def pruebas():
    n = cells = 0
    for k in range(6,43):
        options = bandas(k)
        for p,q in product(options,repeat=2):
            v,w = verificar(p),verificar(q)
            assert verificar(p+q) == tuple(a+b for a,b in zip(v,w))
            n += 1
            cells += (len(p)+len(q))*k
    print('Pares de bandas',n,'celdas',cells)
    # Perfiles artificiales en la frontera numerica de las estimaciones.
    n = 0
    for k in list(range(6,501))+[10**a for a in [4,8,16,32,55]]:
        w = 10**12*k**4
        h = k*w//2
        d = 5*10**6*k**3
        assert k*(k+1)//2+3*k*10**6*k**2+6*k+1 <= d
        assert h//16 > 200*k*d
        assert 6*10**6*k**2+5*k < h//4
        assert 24*k**2+100*k < d
        assert h//32 > d+2*k**3+15*k**2+4*k+2
        n += 1
    print('Valores de K para las cotas',n)

if __name__ == '__main__':
    pruebas()
