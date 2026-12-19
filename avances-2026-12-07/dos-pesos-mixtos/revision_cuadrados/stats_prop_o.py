# Resumen de la Proposición O: z3, ILP y DFS.
import json, collections, os
z = [json.loads(l) for l in open('prop_o.jsonl')]
print('z3 registros', len(z), dict(collections.Counter(r['res'] for r in z)))
print('z3 por modo', dict(collections.Counter((r['borders'], r['purity'], r['res']) for r in z)))
print('z3 instancias (n,m,C,V3) distintas', len({(r['n'], r['m'], r['C'], r['V3']) for r in z}))
print('z3 max n*m decidido', max(r['n'] * r['m'] for r in z if r['res'] == 'unsat'))
print('z3 pesos', sorted({(r['w'], r['a']) for r in z}))
unk = sorted({(r['n'], r['m'], r['C'], r['V3'], r['w'], r['a']) for r in z if r['res'] not in ('unsat', 'imposible')})
print('z3 sin decidir', len(unk), unk)
if os.path.exists('prop_o_ilp.jsonl'):
    I = [json.loads(l) for l in open('prop_o_ilp.jsonl')]
    print('ILP', dict(collections.Counter((r['tag'], r['res']) for r in I)))
    b = [r for r in I if r['tag'] == 'barrido']
    if b:
        print('ILP barrido max n*m decidido', max(r['n'] * r['m'] for r in b if r['res'] == 'infactible'),
              'instancias distintas', len({(r['n'], r['m'], r['C'], r['V3']) for r in b}))
    print('ILP factibles', [r for r in I if r['res'] == 'factible'])
