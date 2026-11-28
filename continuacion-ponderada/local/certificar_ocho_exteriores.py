"""Exporta los testigos distintos. El auditor no necesita esta rutina de búsqueda."""
from collections import Counter
from functools import cache
from pathlib import Path
from gzip import GzipFile
import io,json
from exteriores_en_dos_listas import search,cut_wall,store_ideal,profiles,data,hilbert
from sembrar_partes_y_listas import candidates,solve
from permutar_alturas import go
k=8;one=(1,)*k
@cache
def direct(inventory,types):
    paths=search(k,inventory,types)
    if paths is None:return None
    heads=[z[0] if z else one for z in paths];H=hilbert(k,inventory)
    for m,A in cut_wall(k,heads[0],0).items():
        for n,B in cut_wall(k,heads[1],1).items():
            alive=store_ideal(k,H,m&n)
            if alive:
                G=tuple(tuple(1+v for v in row) for i,row in enumerate(data(k)[-1]) if alive>>i&1)
                return dict(a=heads[0],b=heads[1],A=A,B=B,generators=G)
    raise AssertionError((inventory,types))
def main():
    path=Path(__file__).with_name('ocho_exteriores_testigos.jsonl.gz');stats=Counter();total=0;forms=set()
    with path.open('wb') as raw,GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as compressed,io.TextIOWrapper(compressed,encoding='utf-8') as result:
        for inv in profiles(k):
            inv=tuple(sorted(inv,reverse=True));Q=tuple(l for l in inv if l>2)
            for S in candidates(k,inv):
                total+=1;types=tuple(p for p,m in S)
                item=direct(inv,types)
                if item:kind='sin centros'
                else:
                    ans=solve(k,inv,S,3)
                    if ans:
                        original,h1,h2,meta=ans
                        primary,(order,A,B,rows)=meta
                        kind='alturas monótonas'
                    else:
                        ans=go(k,inv,S,3);assert ans,(Q,S)
                        original,primary,meta=ans
                        order,A,B,rows=meta
                        # Las últimas dos listas ya se certificaron; recuperamos sus cabezas.
                        from exteriores_en_dos_listas import cuts
                        from sembrar_partes_y_listas import splits_of_types
                        rest=tuple(p for p,m in S if m>original.count(p))
                        h1,h2=next((x or one,y or one) for x,y in splits_of_types(rest)
                                   if A in cuts(x or one) and B in cuts(y or one))
                        kind='alturas permutadas'
                    cast=tuple(original[i] for i in order)
                    item=dict(a=h1 or one,b=h2 or one,A=A,B=B,cast=cast,primary=primary,rows=rows)
                stats[kind]+=1;string=json.dumps(dict(Q=Q,**item),separators=(',',':'))
                if string not in forms:forms.add(string);print(string,file=result)
    print('Inventarios enteros',total,'testigos distintos',len(forms),'por vía',dict(stats))
if __name__=='__main__':main()
