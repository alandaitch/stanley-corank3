"""Reproduce mediante enteros la cobertura de masa doce en tres puntos dobles."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import run,PIPE
from sys import executable
from tempfile import TemporaryDirectory
BASE=Path(__file__).resolve().parent

def text_output(args,path):
    with path.open('w') as out:run(args,stdout=out,check=True)
def same(x,y):assert x.read_bytes()==y.read_bytes(),(x,y)
def main():
    p=ArgumentParser();p.add_argument('--proyecciones',action='store_true');args=p.parse_args()
    with TemporaryDirectory() as wd:
        tmp=Path(wd);lo=BASE/'proyeccion_10_baja.dat';hi=BASE/'proyeccion_10_alta.dat'
        if args.proyecciones:
            for j in (8,9,10):
                a=tmp/f'cronologia{j}';b=tmp/f'configuraciones{j}'
                text_output([executable,str(BASE/'cronologia_tres_lapices.py'),str(BASE/'rondas_con_grados.log'),str(j)],a)
                same(a,BASE/f'cronologia_y_grados_{j}.log')
                text_output([executable,str(BASE/'cronologia_acoplada.py'),str(a),str(j),'--iter','1','--segunda'],b)
                same(b,BASE/f'acoplamiento_seguro_{j}.log')
                if j==9:
                    proj=tmp/'nueve'
                    text_output([executable,str(BASE/'proyectar_histogramas.py'),str(b),'9'],proj)
                    same(proj,BASE/'proyeccion_9.dat')
            for form,option,expected in [('baja',['--maxv','86'],lo),('alta',['--minv','87'],hi)]:
                file=tmp/form
                text_output([executable,str(BASE/'proyectar_histogramas.py'),str(b),'10',*option],file);same(file,expected)
        for name,file,budget,ref in [('cobro_desde_arriba',hi,'200000','arriba_10_alta'),
                                     ('subdividir_demandas',lo,'2000000','cobertura_r10_baja')]:
            solver=tmp/name
            run(['c++','-O3','-std=c++17',str(BASE/(name+'.cpp')),'-o',str(solver)],check=True)
            ret=run([str(solver),str(file),budget],stdout=PIPE,stderr=PIPE,check=True)
            assert ret.stdout==b'' and ret.stderr==(BASE/(ref+'.log')).read_bytes(),name
            print(ref,ret.stderr.decode().splitlines()[-1])
        table=BASE/'proyeccion_9.dat'
        reference=table.read_text().splitlines()
        for ref,allowed in [('cobertura_r9','200000'),('cobertura_r9_segunda','5000000')]:
            out=run([str(solver),str(table),allowed],capture_output=True,check=True)
            assert out.stdout==b'' and out.stderr==(BASE/(ref+'.log')).read_bytes()
            pending=[reference[int(l.split()[0])-1] for l in out.stderr.decode().splitlines()
                     if l[:1].isdigit() and l.endswith('completo 0')]
            print(ref,out.stderr.decode().splitlines()[-1])
            table=tmp/'pendientes';table.write_text(''.join(row+'\n' for row in pending))
            reference=pending
        assert not reference
        runner=tmp/'interfaz';local=BASE.parent/'local'
        run(['c++','-O3','-std=c++17',str(local/'rev_subdividir_interfaz.cpp'),'-o',str(runner)],check=True)
        run([executable,str(local/'rev_subdividir_demandas.py'),str(runner)],check=True)
if __name__=='__main__':main()
