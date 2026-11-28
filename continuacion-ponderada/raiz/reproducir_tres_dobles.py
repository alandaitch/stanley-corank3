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
