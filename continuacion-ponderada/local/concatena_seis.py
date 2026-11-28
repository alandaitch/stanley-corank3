"""Combina los cuatro ensayos certificados. La prueba ilimitada debe cubrir cada cámara."""
from sonda_concatena import run
from sonda_insertar_maximo import scan
if __name__=='__main__':
    C3=run('sale',3)
    I2=scan(2)
    C2=run('sale',2)
    I3=scan()
    assert not C3 and not I2
    fail=sum((bits&I3.get(g,0)).bit_count() for g,bits in C2.items())
    assert not fail
    print('Fallas comunes entre separación en w2 e inserción hasta w3:',fail)
