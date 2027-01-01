"""Control independiente de la corrección de PIQ1."""
from itertools import combinations_with_replacement


def prueba():
    if not __debug__:
        raise ValueError("Se requieren aserciones")
    cuentas = incluidas = contra = 0
    for n in range(3,9):
        W = 2*n-1
        for p in combinations_with_replacement(range(13), n-1):
            b = p[::-1]+(0,)
            if sum(x%2 and not y%2 for x,y in zip(b,b[1:]))>2:
                continue
            inicios = [None]+[i for i in range(n-4)
                             if all(z>=9 and z%2 for z in b[i:i+4])]
            for inicio in inicios:
                e = [9 if inicio is not None and inicio<=i<inicio+4 else 0
                     for i in range(n)]
                candidatas = [i for i in range(n)
                              if not e[i] and b[i]%2 and b[i]>=3]
                m = 1+sum(x!=y for x,y in zip(e,e[1:]))
                idx = [i for i in range(n-1) if e[i]==e[i+1]]
                for beta in range(len(candidatas)+1):
                    r = [int(i in candidatas[:beta]) for i in range(n)]
                    a = [x-y-3*z for x,y,z in zip(b,e,r)]
                    assert a[-1]==0 and min(a)>=0
                    perdidas = T = 0
                    for i in idx:
                        d = min(a[i],a[i+1]+2)
                        z = int(r[i]>r[i+1])
                        contra += d<a[i+1]-z
                        assert d>=a[i+1]-3*z
                        perdidas += z
                        T += d//4
                    assert perdidas<=2
                    assert 8*T>=2*sum(a)-2*b[0]*m-3*W-3
                    cuentas+=1
                    incluidas+=inicio is not None
    print("Perfiles y cantidades de rectángulos",cuentas)
    print("Con pieza",incluidas)
    print("Violaciones locales de la estimación anterior",contra)


prueba()
