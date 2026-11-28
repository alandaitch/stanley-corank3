"""Parches horizontales de ancho quince, verificados término por término."""
from pathlib import Path
from collections import Counter
import sys,json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'local/solver'))
import z3


def buscar(b):
    w=15;h=sum(j*n for j,n in enumerate(b,1))//w
    solver=z3.Solver();solver.set(timeout=55000)
    C=[[z3.BoolVal(True)]+[z3.Bool(f'c{y}_{i}') for i in range(1,w)]+[z3.BoolVal(True)] for y in range(h)]
    solver.add(z3.Or(C[0][7],C[0][8]))
    for y in range(h-1):
        for i in range(1,w):
            solver.add(z3.Implies(C[y][i],z3.Or(C[y+1][i],C[y+1][i+1])))
    seg=[[] for _ in range(8)]
    for y in range(h):
        for x in range(w):
            solver.add(z3.Or(C[y][x+1:min(w,x+7)+1]))
            for j in range(1,min(7,w-x)+1):
                v=z3.Bool(f's{y}_{x}_{j}');seg[j].append((v,1))
                solver.add(v==z3.And(C[y][x],C[y][x+j],*(z3.Not(C[y][k]) for k in range(x+1,x+j))))
    for j in range(1,8):solver.add(z3.PbEq(seg[j],b[j-1]))
    ans=solver.check()
    if ans!=z3.sat:return str(ans)
    model=solver.model()
    return [[i for i in range(1,w+1) if z3.is_true(model.eval(row[i]))] for row in C]


def check(data):
    for b,rows in data:
        assert 7 in rows[0] or 8 in rows[0]
        assert all(row[-1]==15 and sorted(set(row))==row for row in rows)
        assert all(all(c in v or c+1 in v for c in u) for u,v in zip(rows,rows[1:]))
        f=Counter(v-u for row in rows for u,v in zip([0]+row,row))
        assert f==Counter(dict(enumerate(b,1)))


def main():
    path=ROOT/'parches_quince_franjas.json'
    values=[list(map(int,line.split()[1:8])) for line in (ROOT/'reparto_impar_15.log').read_text().splitlines() if line.startswith('Fallo ')]
    if 'revisar' in sys.argv:
        data=json.loads(path.read_text());check(data)
        assert sorted(tuple(b) for b,v in data)==sorted(map(tuple,values))
        print('Diez parches aprobados;',sum(len(v) for b,v in data),'filas.');return
    data=json.loads(path.read_text()) if path.exists() else []
    for b in values:
        if any(v==b for v,_ in data):continue
        rows=buscar(b);print(b,rows if isinstance(rows,str) else len(rows),flush=True)
        if isinstance(rows,list):data.append([b,rows]);check(data);path.write_text(json.dumps(data))
if __name__=='__main__':main()
