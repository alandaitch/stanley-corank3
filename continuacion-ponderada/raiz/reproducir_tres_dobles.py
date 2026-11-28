"""Reproduce los dos barridos sobre tres puntos dobles con archivos temporales."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

BASE=Path(__file__).resolve().parent
with TemporaryDirectory() as temp:
    carpeta=Path(temp)
    original=carpeta/'original'
    revisor=carpeta/'revisor'
    for src,out in [(BASE/'sonda_tres_dobles.cpp',original),
                    (BASE.parent/'hall'/'rev_tres_clases_dobles.cpp',revisor)]:
        run(['c++','-O3','-std=c++17',str(src),'-o',str(out)],check=True)
    datos=carpeta/'parametros'
    with datos.open('w') as f:
        run([str(original),'estados'],stdout=f,check=True)
    run([sys.executable,str(BASE/'pares_duales.py'),str(datos),str(carpeta/'alturas')],check=True)
    run([str(revisor),'completo'],check=True)

    if (carpeta/'alturas').read_bytes() != (BASE/'tres_dobles_alturas.dat').read_bytes():
        raise ValueError('La enumeración de alturas difiere del archivo auditado')
    for nombre in ['prefijo_y_pares','rondas_anidadas']:
        exe=carpeta/nombre
        run(['c++','-O3','-std=c++17',str(BASE/(nombre+'.cpp')),'-o',str(exe)],check=True)
        result=run([str(exe),str(carpeta/'alturas')],check=True,capture_output=True,text=True)
        if result.stdout != (BASE/(nombre+'.log')).read_text():
            raise ValueError('Falló la reproducción de '+nombre)
        print(result.stdout)
    run([sys.executable,str(BASE.parent/'hall/rev_prefijos_tres_dobles.py'),str(carpeta/'alturas')],check=True)
    run([sys.executable,str(BASE.parent/'geometry/rev_rondas_anidadas.py')],check=True)

    registros=carpeta/'registros_por_grados'
    with registros.open('w') as salida:
        run([str(carpeta/'rondas_anidadas'),str(carpeta/'alturas'),'registros'],stdout=salida,check=True)
    externo=BASE.parent/'geometry'
    exe=carpeta/'revision_grados'
    run(['c++','-O3','-std=c++17',str(externo/'rev_grados_tres.cpp'),'-o',str(exe)],check=True)
    for comando,registro in (([sys.executable,str(BASE/'grados_sin_dobles.py'),str(registros)],BASE/'grados_sin_dobles.log'),
                             ([str(exe),str(registros)],externo/'rev_grados_tres.log')):
        resultado=run(comando,check=True,capture_output=True,text=True)
        if resultado.stdout!=registro.read_text():
            raise ValueError('Diferencia de grados en tres rectas: '+registro.name)
