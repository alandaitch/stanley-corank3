"""Audita la fase nueva mediante costos acumulados por ronda cronológica inversa."""
from collections import defaultdict
from itertools import accumulate
from math import comb
from pathlib import Path
import subprocess
import sys
import tempfile


def exportar(base, path, directory):
    """Instrumenta exclusivamente la fase previa, publicada y auditada por separado."""
    source = (base/'prefijo_y_pares.cpp').read_text()
    mark = 'if(T>=0&&e<=T+C(J)-C(J-qmax))return true;'
    assert source.count(mark) == 1
    out = """
    if(T>=0 && e<=T+C(J)-C(J-qmax)){
      cout<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<H<<" "<<a<<" "<<T<<" "<<qmax;
      for(int i=1;i<=J;i++)cout<<" "<<D[i];
      for(int i=1;i<=J;i++)cout<<" "<<cum[i];
      cout<<"\\n";
    }
    """
    source = source.replace(mark, out).replace('if(H<2)return true;', 'if(H<2){cout<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<H<<"\\n";return false;}')
    cpp, exe = directory/'export.cpp', directory/'export'
    cpp.write_text(source)
    subprocess.run(['g++','-O2',str(cpp),'-o',str(exe)],check=True)
    with path.open('w') as f:
        subprocess.run([str(exe),str(base/'tres_dobles_alturas.dat')],check=True,stdout=f)


def anidada(k, target, maximum, gaps, prefix):
    upper = [0]
    aggregate = 0
    for j in range(1,len(gaps)+1):
        increasing = [0]*(maximum+2)
        for u in upper[1:]:
            if u+1<=maximum:increasing[u+1] += 1
        step = list(accumulate(increasing))
        rows = [0]+list(accumulate(2+step[t] for t in range(1,maximum+1)))
        # cost[x] es la mayor necesidad de holgura sobre todos los intervalos.
        contradiction = [False]*(maximum+1)
        credit = 0
        for m in reversed(range(1,j+1)):
            credit += gaps[m-1]
            allowed = min(prefix[j-1],credit) if m==1 else credit
            low = upper[m-1]+1
            paid = 0
            for t in range(low,maximum):
                paid += max(1, rows[t]-m)
                x = t+1
                difference = (j-m+1)*max(0,target-x)
                if paid+difference>allowed:
                    contradiction[x] = True
        cap = max(x for x,impossible in enumerate(contradiction) if not impossible)
        upper.append(cap)
        aggregate += cap
        if (j+2)*target>k+aggregate:
            return False
    return upper[-1]>=target


def main():
    base=Path(__file__).resolve().parents[1]/'raiz'
    with tempfile.TemporaryDirectory() as dirname:
        directory=Path(dirname)
        data=directory/'previos.txt'
        exportar(base,data,directory)
        passed=defaultdict(set)
        attempts=0
        for line in data.open():
            if line.startswith('J'):
                continue
            row=list(map(int,line.split()))
            j,k,K,e,H=row[:5]
            if len(row)==5:
                passed[j].add((k,K,e,H));continue
            a,T,q = row[5:8]
            assert len(row)==8+2*j
            demand = max(0,e-comb(j,2)+comb(j-q,2))
            attempts += 1
            if anidada(k,demand,T,row[8:8+j],row[8+j:]):
                passed[j].add((k,K,e,H))
        print('Entradas de la fase anidada',attempts)
        for j in range(1,17):
            rows=passed[j]
            print(j,len({key[:3] for key in rows}),len(rows),max((k+K-6 for k,K,e,H in rows),default=0))
        assert max(j for j,v in passed.items() if v)==12
        assert max(k+K-6 for v in passed.values() for k,K,e,H in v)==124


if __name__=='__main__':
    main()
