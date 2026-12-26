"""Revisión aritmética y de paridades. Sin bibliotecas externas."""
from itertools import product
from math import isqrt


def aritmetica():
    margen14=[]
    cuenta14=0
    cuenta16=0
    testigo16=None
    for J in range(6,256):
        E=(J+1)**2+1
        for a in range(1,J-1):
            for g,F in enumerate(((J+2)**2+1,(J+2)*(J+1)+1,E)):
                U=3*J-a-g
                # El término sin dividir es -9l²+(6U-22)l más una constante.
                l=max(1,min(a,(6*U-22+9)//18))
                V=U-2*l
                T=2+isqrt(a*F-1)
                W=l*V+l*(l-1)//2
                margen=F-W-T-(7*V+5*(J-l))//6
                assert margen>=0
                margen14.append((margen,J,a,g,l))
                cuenta14+=a
            if a<2: continue
            for s,u in product({max(a+1,5),J},{max(a+2,6),J}):
                for t in [None,*sorted({a,J})]:
                    z=a if t is None else t
                    sigma=s*z+u*(s+z)
                    G=sigma-a*(z+u)-2*(s-a)-3
                    if t is None:
                        # Rehacer la cuenta de pares y excesos con K=J+2.
                        K=J+2
                        pares=K*(s+1+u)+(s+1)*u
                        F=pares-(s+1-3)-(2*u+1-3)-2*K
                        assert F==K*(s+u-1)+s*u-s-u+4
                        neto=2*E+3*F
                    else:
                        K=J+2
                        pares=K*(s+t+u)+(s+1)*(t+u-1)+t*(u-1)
                        F=pares-(s+1-6)-(2*t+1-1)-(3*u-6)-2*K
                        assert F==J*(s+t+u-2)+sigma+6
                        neto=3*E+2*F
                    base=3*(neto-5*(G+12))
                    assert base>=0
                    dif=base**2-1600*a*E
                    assert dif>=0,(J,a,s,t,u,dif)
                    if testigo16 is None or dif<testigo16[0]:
                        testigo16=(dif,J,a,s,t,u)
                    cuenta16+=1
    print('14 por máximos',len(margen14),'casos',cuenta14,'mínimo',min(margen14))
    print('16 extremos',cuenta16,'mínimo cuadrado',testigo16)


def transiciones(x,y,R):
    c=R.bit_count()
    if not c:
        if x:yield x-1,y
        if y:yield x,y-1
        if not x+y:yield 0,0
    elif c==1:
        yield x,y
        if x%2 and y%2:
            if R==1:yield x+1,y-1
            if R==4:yield x-1,y+1
    elif c==2:
        yield (x+1,y) if R&1 else (x,y+1)
    else:
        yield x+1,y+1


def paridad(tope):
    # Tras cada palabra se guarda el coste mínimo para cada (A,B) alcanzable.
    # A costes relativos iguales, el peor caso es el de mayor coste base.
    actual={((0,0,0),):0}
    for i in range(1,tope+1):
        sig={}
        for v,base in actual.items():
            for R in range(8):
                nuevos={}
                delta=-7*R.bit_count()-5*bool(R&2)
                for x,y,valor in v:
                    for a,b in transiciones(x,y,R):
                        costo=valor+delta+6*(a%2+b%2)
                        if (a,b) not in nuevos or costo<nuevos[a,b]:
                            nuevos[a,b]=costo
                mejor=min(nuevos.values())
                vector=tuple(sorted((a,b,c-mejor) for (a,b),c in nuevos.items()))
                assert base+mejor<=0
                if vector not in sig or base+mejor>sig[vector]:
                    sig[vector]=base+mejor
        actual=sig
        if i%2==0:
            print('pasos',i,'vectores',len(actual),flush=True)


if __name__=='__main__':
    assert __debug__
    aritmetica()
    paridad(10)


def cortes(partes):
    return set(accumulate(partes))-{sum(partes)}


def ventanas():
    pruebas=mov=0
    for x,y in product(range(4),repeat=2):
        for a,n,b,z in product(range(3),range(3),range(2),range(3)):
            marcas=int(a==2)+2*int(n==2)+4*int(z==2)
            anterior=[4]+[1]*x+[4]+[1]*y+[4,4]
            perdidas=[a]+[0]*x+[n]+[0]*y+[b,z]
            if not any(perdidas) and not x+y: continue
            cortes_viejos=cortes(anterior)
            internos={j for j in cortes_viejos if j-1 in cortes_viejos and j+1 in cortes_viejos}
            posibles=set()
            for piv,tam in enumerate(anterior):
                if not perdidas[piv] and tam!=1:continue
                siguiente=[]
                for i,(v,f) in enumerate(zip(anterior,perdidas)):
                    if i==piv:
                        if v>1:siguiente.append(v-1)
                    elif not f:
                        siguiente.append(v)
                    else:
                        siguiente.extend([v-1,1] if i<piv else [1,v-1])
                opc=[siguiente]
                if marcas==4 and not n and x%2 and y%2 and piv==len(anterior)-1:
                    desplazada=siguiente[:]
                    idx=x+1
                    if a:idx+=1
                    assert desplazada[idx-1:idx+1]==[1,4]
                    desplazada[idx-1:idx+1]=[4,1]
                    opc.append(desplazada)
                    mov+=1
                for w in opc:
                    assert sum(w)+1==sum(anterior)
                    assert w[0]==4-bool(a) and w[-1]==4-bool(z)
                    for j in cortes(w):
                        apoyos={j,j+1}&cortes_viejos
                        assert apoyos-internos or len(apoyos)==2
                    p=[i for i,v in enumerate(w) if v>=2]
                    a1,b1=p[1]-1,p[2]-p[1]-1
                    for i in range(a1+1):
                        for j in range(b1+1):posibles.add((i,j))
            assert set(transiciones(x,y,marcas))<=posibles
            pruebas+=1
    print('ventanas',pruebas,'desplazamientos',mov)


if __name__=='__main__':
    from itertools import accumulate
    ventanas()
