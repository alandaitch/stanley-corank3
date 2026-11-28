"""Combina los recorridos parciales. La salida comprimida es reproducible."""
from collections import defaultdict
from gzip import GzipFile
from pathlib import Path

def main():
    path=Path(__file__).parent
    with (path/'recta_nueve.cert.gz').open('wb') as raw,GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as arc:
        def emit(s):
            arc.write((s+'\n').encode('ascii'))
        for kind in ['uniformes','no_uniformes']:
            groups=(path/f'incidencias_cinco_{kind}.dat').read_text().splitlines()
            witnesses=defaultdict(set)
            for stage in ['pila','semilla','totales']+(['siete'] if kind=='no_uniformes' else []):
                for s in (path/f'{kind}_{stage}.cert').read_text().splitlines():
                    idx,w=s.split(' ',1)
                    witnesses[int(idx)].add(('S' if stage in {'pila','semilla'} else 'T')+' '+w)
            assert len(witnesses)==len(groups)
            for idx,g in enumerate(groups):
                emit(f'G {kind} {idx} {g}')
                for w in sorted(witnesses[idx]):emit(w)
            print(kind,len(groups),sum(map(len,witnesses.values())))
if __name__=='__main__':main()
