"""Reproduce los barridos de tres dobles y verifica los generadores publicados."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory
from verificar_histogramas_cortos import verify

BASE=Path(__file__).resolve().parent
GEO=BASE.parent/'geometry'

def compile_(name,temp):
    exe=temp/name
    run(['c++','-std=c++17','-O3',str(BASE/(name+'.cpp')),'-o',str(exe)],check=True)
    return exe

def same(a,b):
    if a.read_bytes()!=b.read_bytes():raise ValueError('Diferencia con '+b.name)

def calculate(tool,args,out,log):
    with out.open('w') as f:
        result=run([str(tool),*[str(arg) for arg in args]],stdout=f,capture_output=False,
                   stderr=-1,text=True,check=True)
    if result.stderr!=log.read_text():raise ValueError('Diferencia del conteo '+log.name)

def main():
    ap=ArgumentParser();ap.add_argument('--tablas',action='store_true');ap.add_argument('--solo',type=int,choices=(4,5,6))
    opt=ap.parse_args()
    with TemporaryDirectory() as directory:
        tmp=Path(directory);states=BASE/'rondas_con_grados.log'
        if opt.tablas:
            nested=compile_('rondas_anidadas',tmp); filt=compile_('rondas_con_grados',tmp)
            initial=tmp/'inicial';masks=tmp/'mascaras';checked=tmp/'tuplas'
            with initial.open('w') as f:run([str(nested),str(BASE/'tres_dobles_alturas.dat'),'individual'],stdout=f,check=True)
            with masks.open('w') as f:run([executable,str(BASE/'grados_sin_dobles.py'),str(initial),'--mascaras'],stdout=f,check=True)
            same(masks,BASE/'mascaras_de_grados.dat')
            with checked.open('w') as f:run([str(filt),str(masks)],stdout=f,check=True)
            same(checked,states)
            run([executable,str(GEO/'rev_rondas_con_mascaras.py')],check=True)
        plain=compile_('histogramas_por_area',tmp)
        bound=compile_('area_con_incidencias',tmp)
        chains=compile_('cadenas_anticipadas',tmp)
        for j in ([opt.solo] if opt.solo else (4,5,6)):
            original=tmp/f'area{j}';first=tmp/f'primer{j}';second=tmp/f'final{j}'
            source='area_fisica' if j==6 else 'histogramas_por_area'
            calculate(bound if j==6 else plain,[states,j,2000000],original,BASE/f'{source}_{j}.log')
            calculate(chains,[original,1],first,BASE/f'anticipadas_{j}.log')
            calculate(chains,[first,2],second,BASE/f'anticipadas_{j}_2.log')
            same(second,BASE/f'anticipadas_{j}_2.dat')
            verify(j,second,BASE/f'ideales_directos_bruto_{j}.dat')

if __name__=='__main__':main()
