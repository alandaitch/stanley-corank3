"""Comprueba certificados y resuelve las dos segundas masas pendientes para tres dobles."""
from argparse import ArgumentParser
from gzip import open as gzopen
from pathlib import Path
from subprocess import run,PIPE
from sys import executable
from tempfile import TemporaryDirectory
BASE=Path(__file__).resolve().parent
LOCAL=BASE.parent/'local'
def calc(tool,src,limit,log):
    out=run([str(tool),str(src),str(limit)],capture_output=True,check=True)
    assert out.stderr==(BASE/log).read_bytes(),log
    print(log,out.stderr.decode().splitlines()[-1],flush=True)
    return out.stdout
def main():
    p=ArgumentParser();p.add_argument('--proyectar',action='store_true');opt=p.parse_args()
    with TemporaryDirectory() as wd:
        tmp=Path(wd);boxes=BASE/'cajas_amplias_7.dat'
        table=run([executable,str(BASE/'cajas_sobre_primer_momento.py'),str(BASE/'rondas_con_grados.log'),'7'],capture_output=True,check=True)
        assert table.stdout==boxes.read_bytes()
        with gzopen(BASE/'resguardos_subdivision_7.dat.gz','rb') as inp:fractions=inp.read()
        for cmd in ([executable,str(LOCAL/'rev_resguardos_cadenas.py'),str(BASE/'resguardos_subdivision_7.dat.gz')],
                    [executable,str(LOCAL/'rev_cajas_primer_momento.py')]):run(cmd,check=True)
        c=tmp/'testigo'
        run(['c++','-std=c++17','-O3',str(BASE/'subdivision_con_anticipos.cpp'),'-o',str(c)],check=True)
        assert calc(c,boxes,500000,'subdivision_7_completa.log')==fractions
        eight=BASE/'cajas_cronologicas_8.dat'
        if opt.proyectar:
            raw=tmp/'cajas'
            with raw.open('w') as f:
                run([executable,str(BASE/'cajas_con_cronologia.py'),str(BASE/'acoplamiento_seguro_8.log'),'8'],stdout=f,check=True)
            assert raw.read_bytes()==eight.read_bytes()
        run(['c++','-std=c++17','-O3',str(BASE/'subdividir_demandas.cpp'),'-o',str(c)],check=True)
        assert calc(c,eight,5000000,'subdivision_8_completa.log')==b''
if __name__=='__main__':main()
