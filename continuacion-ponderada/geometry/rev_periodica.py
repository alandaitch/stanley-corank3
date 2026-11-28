"""Control alternativo para el criterio periódico de diagonales."""
from math import comb
from random import Random


def suma_progre(primero,periodo,k):
    if primero>=k:return 0,0
    q=(k-1-primero)//periodo+1
    return q,q*primero+periodo*q*(q-1)//2


def probar(m,variacion):
    n=4*m*comb(m,2);k=4*n*n+1+variacion;K=2*m+11;W=k+K
    # L tiene K puntos. Los k restantes forman dos filas y eventualmente un sobrante.
    # El centro p agrupa por columnas de dos, y deja unitarios todos los puntos de L.
    # Tomamos en cada fila numerosos bloques disjuntos de m posiciones consecutivas.
    # Cada bloque forma una recta transversal de tamaño m. Los restantes pares son ordinarios.
    # Se obtienen particiones genuinas sin construir sus O(k²) rectas ordinarias.
    pares=k//2
    b=m*(m-1)//2
    rectas=(k//2//m)+((k-k//2)//m)
    B=k*(K+k-1)-k*(k-1)//2-pares
    assert B>=b*rectas
    F=[0]+[rectas*(m-1-j) for j in range(1,m-1)]
    nums=[0]+[(n*x+B-1)//B+1 for x in F[1:]]
    palabra=[]
    for i in range(nums[1]):
        palabra.append(0)
        for j in range(1,m-1):
            if i<nums[j]:palabra.append(j)
    assert len(palabra)<=n
    palabra+=[0]*(n-len(palabra))
    total=[0]*(m-1)
    for r,c in enumerate(palabra):
        q,I=suma_progre(r,n,k)
        total[c]+=q*(W-1)-I-(pares if r==0 else 0)
    assert sum(total)==B
    assert all(total[j]>=F[j] for j in range(1,m-1))
    return k


def abel(rng):
    # Perfiles enteros cóncavos arbitrarios, incluso de un solo vértice dominante.
    for k in range(2,110):
        slopes=sorted(rng.choices(range(-23,24),k=k-1),reverse=True)
        f=[0]
        for s in slopes:f.append(f[-1]+s)
        v=min(f)-1;f=[x-v for x in f]
        B=sum(f);M=max(f)
        assert 2*B>=M*(k-1)
        for n in (2,5,9,16):
            iw=[rng.randrange(2) for _ in range(n)]
            nt=sum(iw)
            y=sum(f[i]*iw[i%n] for i in range(k))
            assert abs(n*y-nt*B)<=2*n*n*M


if __name__=='__main__':
    abel(Random(5348))
    a=[probar(m,v) for m in range(3,12) for v in (0,1,457)]
    print('sistemas matroidales implicitos',len(a),'k mínimo',min(a),'k máximo',max(a),
          'perfiles adicionales',108)
