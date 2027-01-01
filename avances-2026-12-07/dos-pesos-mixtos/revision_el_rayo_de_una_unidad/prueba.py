"""Control de la columna de masa uno con los dos tipos de esquina."""
from collections import Counter
from itertools import product

def esquinas():
    n=0
    for a,rows in [(1,['2432','1321','0432','321','210']),
                   (2,['22432','11321','00432','321','432','321','210'])]:
        d={(x,y):int(z) for y,row in enumerate(rows)
           for x,z in enumerate(row,3-len(row))}
        assert Counter(d.values())==Counter(i+j for i in range(3) for j in range(3) for _ in range(a+1))
        assert all(d[0,y]>=2 for y in range(3,len(rows)))
        assert all(d[x,0]>0 for x in range(-a,3))
        # Valor libre de la última posición a la derecha y bordes superiores.
        for sup in product(range(6),repeat=a+2):
            right=[1,0]*(a+1)+[sup[-1]]
            ext={(3,y):v for y,v in enumerate(right)}
            ext.update({(-a+i,3):sup[i] for i in range(a)})
            ext[0,len(rows)]=sup[a]+1
            for x,y in sorted(d,reverse=True):
                val=0 if not d[x,y] else 1+min(ext.get((x+1,y),7),ext.get((x,y+1),7))
                assert val==d[x,y]
                ext[x,y]=val
            n+=1
    print('Entornos de esquinas',n)

def pedidos(l,i=0):
    yield ()
    for j in range(i,l-1):
        for w in pedidos(l,j+2):
            yield (j,)+w

def sueltas():
    n=0
    for l in range(2,27,2):
        for ped in pedidos(l):
            occ={q for x in ped for q in [x,x+1]}
            assert len(occ)==len(ped)*2
            singles=0
            for j in range(l):
                if j not in occ:
                    if j+1<l and j+1 not in occ:
                        occ.update([j,j+1])
                    else:
                        singles+=1
            assert singles%2==0 and singles<=len(ped)+(len(ped)%2)
            n+=1
    print('Listas de peticiones',n)

def margen():
    n=0
    for G in range(86,601):
        for a in range(28,(G-1)//3+1):
            assert 2*(2*G-3*a-4)>=2*(G-4)
            assert 11*a*(G-4)>=280*G
            n+=1
    print('Márgenes para compensar',n)
    for v in range(2,202,2):
        for b in range(2,v+1,2):
            if b>=4:
                assert 2*b+(b-1)*(v-b)>=2*v
            elif v>=4:
                c=3 if v<=6 else 5
                assert (v*v//2+2*c-1)//(2*c)*2>=v
    print('Cotas de sueltas hasta 200 unitarios fuera del rayo')

if __name__=='__main__':
    esquinas()
    sueltas()
    margen()
