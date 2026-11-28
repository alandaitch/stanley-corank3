"""Reconstruye los histogramas de cuatro dobles y certifica los generadores almacenados."""
from gzip import open as gzopen
from argparse import ArgumentParser
from pathlib import Path
from subprocess import run,Popen,PIPE
from sys import executable
from tempfile import TemporaryDirectory
from verificar_histogramas_cortos import verify
HERE=Path(__file__).resolve().parent
def compile_(name,where):
    dest=where/name
    run(['c++','-O3','-std=c++17',str(HERE/(name+'.cpp')),'-o',str(dest)],check=True)
    return dest
def main():
    p=ArgumentParser();p.add_argument('--desde-rangos',action='store_true');opt=p.parse_args()
    with TemporaryDirectory() as directory:
        tmp=Path(directory);tabla=HERE/'cuatro_dobles_grados_bajos.dat'
        if opt.desde_rangos:
            first=compile_('cuatro_dobles_parametros',tmp);second=compile_('cuatro_dobles_con_grados',tmp)
            with (tmp/'todos').open('w') as f:run([first,'datos'],stdout=f,check=True)
            with Popen([second,tmp/'todos','registro'],stdout=PIPE,text=True) as proc:
                selected=[l for l in proc.stdout if l.startswith('r ') and int(l.split()[1])<=6]
            assert proc.returncode==0 and ''.join(selected)==tabla.read_text()
        five=compile_('cuatro_segunda_masa_cinco',tmp);chains=compile_('cobrar_cuatro_perfiles',tmp)
        for J,gen,bank,log,apices,count in [
            (2,[executable,HERE/'cuatro_segunda_masa_cuatro.py',tabla],'cuatro_perfiles_bajos','cuatro_perfiles_bajos','cuatro_ideales_masa_cuatro',109),
            (3,[five,tabla],'cuatro_perfiles_cinco','cuatro_perfiles_cinco','cuatro_ideales_cinco',3093)]:
            data=run(gen,capture_output=True,check=True).stdout
            assert data==(HERE/(bank+'.dat')).read_bytes()
            src=tmp/'perfiles';src.write_bytes(data)
            res=run([chains,src],capture_output=True,check=True)
            assert res.stderr==(HERE/(log+'.log')).read_bytes()
            missing=tmp/'pendientes';missing.write_bytes(res.stdout)
            assert len(res.stdout.splitlines())==count
            with gzopen(HERE/(apices+'.dat.gz'),'rb') as f:
                ideals=tmp/'ideales';ideals.write_bytes(f.read())
            verify(J,missing,ideals)
if __name__=='__main__':main()
