"""La etiqueta a de la cota por grados debe ser la usada en el costo anidado."""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
from math import comb
from rev_rondas_anidadas import anidada,exportar


def main():
    base=Path(__file__).resolve().parents[1]/'raiz'
    masks={}
    for line in (base/'mascaras_de_grados.dat').read_text().splitlines():
        j,k,K,e,H,m=map(int,line.split())
        assert (j,k,K,e,H) not in masks
        masks[j,k,K,e,H]=m
    reference={tuple(map(int,line.split()[1:])) for line in (base/'rondas_con_grados.log').read_text().splitlines()
               if line.startswith('r ')}
    out=set();n=0
    with TemporaryDirectory() as tmp:
        data=Path(tmp)/'filas'
        exportar(base,data,Path(tmp))
        for line in data.open():
            if line.startswith('J'):continue
            numbers=list(map(int,line.split()))
            key=tuple(numbers[:5]);j,k,K,e,H=key
            m=masks.get(key,0)
            if not m:continue
            if len(numbers)==5:
                out.add(key)
            else:
                a,T,q=numbers[5:8]
                if not m&(1<<a):continue
                n+=1
                target=max(0,e-comb(j,2)+comb(j-q,2))
                if anidada(k,target,T,numbers[8:8+j],numbers[8+j:]):out.add(key)
    assert out==reference,(out-reference,reference-out)
    print('Coincidencia exacta por cinco parámetros;',n,'intentos etiquetados;',len(out),'macrotuplas.')
    print(dict(sorted(Counter(z[0] for z in out).items())))
if __name__=='__main__':main()
