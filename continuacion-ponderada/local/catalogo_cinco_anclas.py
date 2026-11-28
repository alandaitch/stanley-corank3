"""Compacta los certificados para cinco anclas efectivas más clases genéricas."""
from collections import defaultdict
from gzip import GzipFile
from pathlib import Path

def main():
    p=Path(__file__).parent;db=defaultdict(set)
    for mode,src in [('S','anclas_activas_5.cert'),('T','cinco_anclas_totales.cert')]:
        for line in (p/src).read_text().splitlines():
            i,s=line.split(' ',1);db[int(i)].add(mode+' '+s)
    for line in (p/'cara_activas_5.cert').read_text().splitlines():
        first,s=line.split('|');i,q,*w=first.split()
        db[int(i)].add('X '+s.strip()+' | '+q+' '+' '.join(w))
    for line in (p/'cinco_anclas_cara.cert').read_text().splitlines():
        _,w,s=line.split('|');i,cs=s.strip().split(' ',1)
        db[int(i)].add('P '+cs+' | '+w.strip())
    geoms=(p/'anclas_activas_5.dat').read_text().splitlines();assert len(geoms)==len(db)
    with (p/'cinco_anclas_prolongables.cert.gz').open('wb') as raw,GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as gz:
        for i,m in enumerate(geoms):
            gz.write((f'G activas {i} {m}\n').encode())
            for s in sorted(db[i]):gz.write((s+'\n').encode())
    from collections import Counter
    print('geometrías',len(geoms),'pilas',dict(Counter(s[0] for group in db.values() for s in group)))
if __name__=='__main__':main()
