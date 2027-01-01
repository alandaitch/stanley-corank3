"""Lanzador del control de Triples colineales, tramo finito. Python 3 y C++17."""
from pathlib import Path
from subprocess import check_call,check_output
from tempfile import TemporaryDirectory

def aportes():
    m=0
    for a in range(2,15):
        for z in range(a+1):
            for q in range(4):
                for u in range(39):
                    if u+z<1+int(not q) or u+2*z>42:continue
                    l=u+2*z
                    c=max(0,l+q-4)
                    D=max(0,l+q-3) if q!=3 else 0
                    R=int(q!=3 and l+q>=3)
                    assert D-R==(c if q!=3 else 0)-int(l+q==3)
                    assert u*z-int(q==1)-u*int(q==0)<=a*(c-z*int(q==3))
                    assert 12*D<=l*(l-1)+[0,2,5,0][q]*l+5*c-c*c-6*c*int(q==3)
                    assert (u+int(q==1))*c<=c*(c+4) if q!=3 else u*c==c*(c+1-2*z)
                    m+=1
    print('Aportes locales',m)

def pares_alturas():
    for A in range(123):
        for B in range(A+1):
            c=sum((min(2,A-i)+min(2,max(0,B-i)))%2 for i in range(0,A,2))
            assert c==int(A>B)*(A%2+B%2)
    print('Paridades de cuadrados comprobadas hasta altura 122')

def verificar():
    with TemporaryDirectory() as td:
        exe=Path(td)/'ejecutable'
        check_call(['c++','-O3','-std=c++17',str(Path(__file__).with_suffix('.cpp')),'-o',str(exe)])
        r=check_output([str(exe)],text=True)
    filas=[list(map(int,l.split())) for l in r.splitlines()]
    assert [x[0] for x in filas]==list(range(8,43))
    assert filas[-1]==[42,3741772,1539083,69,2202620,8195,16854,10,0,59044,6417873670]
    print('Acumulados hasta s, perfiles, directo, exclusiones, paso 4, perfiles con interpolacion, pares con interpolacion, desplazados, pendientes, patrones ensayados, pares totales')
    print(r,end='')

if __name__=='__main__':
    aportes()
    pares_alturas()
    verificar()
