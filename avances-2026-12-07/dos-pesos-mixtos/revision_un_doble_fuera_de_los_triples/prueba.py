"""Control independiente de Un doble fuera de los triples. Python 3 y C++17."""
from collections import Counter
from pathlib import Path
from subprocess import run,check_output
from tempfile import TemporaryDirectory

def piezas():
    cuenta=0
    for bloque in (('100',)+('210',)*5,
                   ('00000000','00111110','11222221','22210210','21021210','21002210')):
        m=len(bloque[0])
        for w in range(m,65):
            for cortar in range(1+int(w>m)):
                filas=tuple(str(y%3)*(w-m)+f for y,f in enumerate(bloque))
                edad={(x,y):int(a) for y,f in enumerate(filas) for x,a in enumerate(f)
                      if not (cortar and x==0 and y<3)}
                for (x,y),v in edad.items():
                    succ=[edad.get(t,-1) for t in ((x+1,y),(x,y-1))]
                    if v==1: assert 0 in succ
                    if v==2: assert min(succ)==1
                T,J,D=[Counter(edad.values())[t] for t in range(3)]
                assert (D,J-D,T-D)==(2*w-1-cortar,int(m==3),2+int(m!=3))
                cuenta+=1
    print('Variantes de piezas controladas',cuenta)

def cotas():
    # Cotas para 3F y 12D antes de sumar, incluyendo las multiplicidades de x.
    cantidad=0
    for q in range(4):
        for z in (0,1):
            for m in range(1+int(not q),300):
                l=m+z
                c=max(0,l+q-4)
                u=m-z
                D=max(0,l+q-3) if q<3 else 0
                y=D-int(q<3 and l+q>=3)
                A=[min(2,l-1),min(2,l),1,0][q]
                F=[l,l+1,l,0][q]
                assert F==2*A+y
                assert 3*F >= l*(l-1)+2*l*int(q in (1,2))-c*c-4*c+2*c*int(q==2)+3*c*int(q==3)
                assert 12*D <= l*(l-1)+[0,2,5,0][q]*l-c*c+[5,5,4,-1][q]*c
                if q==3: assert c-z==m-1
                if m>=2:
                    X=max(u,29)
                    val=X*(c+A-z)-u*[0,1,2,0][q]
                    assert 3*val>=X*(2*(m-1)-int(m==3 and z and q==0))
                    assert val>=X*(m-4)
                cantidad+=1
    print('Aportes locales controlados',cantidad)
    for s in range(31,101):
        for k in range(3,min(22,s-4)+1):
            K=s-1-k
            if k<6:
                bound=K*k-k*(k-1)//2-k-4
                assert bound>=2*s+(14 if k>3 else k+6)
            else:
                assert 2*K*k-4*k-12>=3*(2*s+max(14,k+6 if k<=14 else 0))
    print('Extremos uniformes controlados')

def intervalos():
    with TemporaryDirectory() as temp:
        binario=Path(temp)/'perfil'
        run(['c++','-std=c++17','-O3',str(Path(__file__).with_suffix('.cpp')),'-o',str(binario)],check=True)
        salida=check_output([str(binario)],text=True)
        ultimo=list(map(int,salida.splitlines()[-1].split()))
        assert ultimo==[30,4776251,4445281,330970,47899002,1351911341,146,0,57,1500]
        print('Acumulado hasta s, perfiles, por (5), resto, intervalos, enteros D, sin piezas, pendientes, perfiles §5.3, etiquetas')
        print(salida,end='')

if __name__=='__main__':
    piezas()
    cotas()
    intervalos()
