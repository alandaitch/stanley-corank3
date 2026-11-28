"""Lee los diagramas explícitos, verifica cortes y transfiere sólo sus firmas al revisor."""
from collections import Counter
import json
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def main():
    here = Path(__file__).resolve().parent
    diagram = json.loads((here.parent / 'hall/parches_quince_franjas.json').read_text())
    packet = [str(len(diagram))]
    for profile, cuts in diagram:
        actual = Counter()
        for row in cuts:
            assert sorted(set(row)) == row and row[-1] == 15
            actual.update(b - a for a,b in zip([0] + row, row))
        assert actual == Counter({i+1:n for i,n in enumerate(profile) if n})
        assert set(cuts[0]) & {7,8}
        for high,low in zip(cuts, cuts[1:]):
            assert all(c in low or c+1 in low for c in high)
        packet.append(' '.join(map(str,profile)))
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'comprobar'
        run(['c++','-std=c++17','-O2',str(here/'rev_impares_atomos.cpp'),'-o',str(exe)],check=True)
        run([str(exe)],input='\n'.join(packet),text=True,check=True)

if __name__=='__main__':
    main()
