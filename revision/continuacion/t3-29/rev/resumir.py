import sys,json
for line in sys.stdin:
  f,j=line.split(' ',1);d=json.loads(j);sa=d.pop('sin_A',[]);print(f,{k:v for k,v in d.items() if k!='fallas_det'},'det',d['fallas_det'][:2],'sinA',len(sa), sa[:3]);sys.stdout.flush()
