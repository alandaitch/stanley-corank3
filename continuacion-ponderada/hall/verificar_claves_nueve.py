"""Exige igualdad de conjuntos entre el inventario pendiente y las tablas auditadas."""
from pathlib import Path
from itertools import permutations,combinations
import gzip,sys

root=Path(__file__).resolve().parent
perms=list(permutations(range(9)))
tri={sum(1<<i for i in x):1<<j for j,x in enumerate(combinations(range(9),3))}
def codificar(rows):return sum(tri[r] for r in rows)
def estructura(base,p):
    return codificar([sum(1<<p[i] for i in l) for l in base])
def groups(masks):return [tuple(i for i in range(9) if a>>i&1) for a in masks]
def diccionario(path):
    with gzip.open(path,'rt') as f:
        lines=groups(map(int,next(f).split()))
        for s in f:yield estructura(lines,perms[int(s.partition(' ')[0])])
def regulares():
    for shape in ('3c3','c6c3','c9'):
        p=root/f'nueve_{shape}_compacto.cert.gz'
        with gzip.open(p,'rt') as f:
            for s in f:yield codificar(list(map(int,s.partition(':')[0].split())))
def aislado():
    ls=groups(map(int,(root/'sistemas_triples_9.txt').read_text().splitlines()[158].split()))
    return {estructura(ls,p) for p in perms}
def main():
    cnt=int(sys.argv[1]);ids=([142,145,146,147,148,149,156,157,159] if cnt==9 else [73,99,100,114,115,116,117,118,119,120,121,122])
    tables=set(regulares()) if cnt==9 else aislado()
    prefix='nueve_cruzado' if cnt==9 else 'ocho_internas'
    for i in ids:
        p=root/f'{prefix}_{i}_dic.cert.gz';number=0
        for code in diccionario(p):
            assert code not in tables,(i,code);tables.add(code);number+=1
        print(i,number,'etiquetas',flush=True)
    count=0
    for row in sys.stdin:
        s=row.split();assert s[:2]==['NO',str(cnt)] and len(s)==cnt+2
        code=codificar(list(map(int,s[2:])));tables.remove(code);count+=1
    assert not tables
    print('Igualdad exacta con las',count,'etiquetas residuales.')
if __name__=='__main__':main()
