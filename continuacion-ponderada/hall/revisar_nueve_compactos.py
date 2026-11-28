"""Revisa las tres tablas compactas por flujo, sin guardar sus expansiones."""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

def main():
    source=Path(__file__).resolve().parent
    with TemporaryDirectory() as td:
        expand=Path(td)/'expandir'; checker=Path(td)/'verificador'
        subprocess.run(['c++','-std=c++17','-O3',str(source/'expandir_regulares_9.cpp'),'-o',expand],check=True)
        subprocess.run(['c++','-std=c++17','-O3',str(source.parent/'geometry/rev_nueve_regulares.cpp'),'-lz','-o',checker],check=True)
        with subprocess.Popen([checker,'-'],stdin=subprocess.PIPE) as audit:
            try:
                for group in ('3c3','c6c3','c9'):
                    f=source/('nueve_'+group+'_compacto.cert.gz')
                    with subprocess.Popen(['gzip','-dc',f],stdout=subprocess.PIPE) as decoded:
                        subprocess.run([expand],stdin=decoded.stdout,stdout=audit.stdin,check=True)
                        assert decoded.wait()==0
            finally:audit.stdin.close()
            if audit.wait():raise RuntimeError('Falló la verificación de los sistemas regulares.')
if __name__=='__main__':main()
