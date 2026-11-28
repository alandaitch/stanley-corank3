"""Combina las pilas extensibles y los últimos certificados por cambio de eje."""
from collections import defaultdict
from gzip import GzipFile
from pathlib import Path
def main():
    r=Path(__file__).parent
    with (r/'recta_nueve_prolongable.cert.gz').open('wb') as raw,GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as ar:
        def em(t):ar.write((t+'\n').encode('ascii'))
        for cat in ('uniformes','no_uniformes'):
            db=defaultdict(set)
            for mode,file in [('S','pila'),('T','prolongables')]+([('T','prolongables_siete')] if cat=='no_uniformes' else []):
                for s in (r/f'{cat}_{file}.cert').read_text().splitlines():
                    i,p=s.split(' ',1);db[int(i)].add(mode+' '+p)
            if cat=='no_uniformes':
                for s in (r/'cara_generica_total.cert').read_text().splitlines():
                    _,w,v=s.split('|');i,p=v.strip().split(' ',1)
                    db[int(i)].add('P '+p+' | '+w.strip())
            for i,g in enumerate((r/f'incidencias_cinco_{cat}.dat').read_text().splitlines()):
                em(f'G {cat} {i} {g}');assert db[i]
                for s in sorted(db[i]):em(s)
            print(cat,sum(map(len,db.values())),sum(s.startswith('P ') for d in db.values() for s in d))
if __name__=='__main__':main()
