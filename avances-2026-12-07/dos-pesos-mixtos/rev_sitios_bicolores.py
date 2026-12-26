"""Control independiente del §5 de Sitios de dos colores.
19 de diciembre de 2026. Codex (OpenAI), IA.
Ningún humano revisó este texto. No hay prueba general.
Ejecutar con aserciones habilitadas.
"""
def opciones(b,c,m,k):
    p,q=b-m,c-m
    if min(p,q)==0: destinos=['B'*p+'C'*q]
    elif p==1: destinos=['B'+'C'*q, 'X'+'C'*(q-1)]
    else: destinos=['C'+'B'*p,'X'+'B'*(p-1)]
    r=m-k-int(p==0)
    for destino in destinos:
        if r<0:
            assert q==1 and p>=2 and k==m+1
            yield 'X'*k+'B'*(p-2),'BC'*m,destino
            continue
        izq='BBCC'*(r//2)
        origen=izq+'X'*k
        sitios='BC'*m
        if p in [0,1]:
            z=q+1-p
            if r%2==0: origen+='C'*z
            elif k and z%2==0: origen=izq+'BC'+'X'*k+'C'*z
            else: origen+='B'+'C'*(z+1)
        elif r%2==0: origen+='C'*q+'B'*(p-1)
        else:
            sitios=sitios[:-2]+'CB'
            origen+='C'*(q+1)+'B'*p
        yield origen,sitios,destino

def cierres(s):
    if not s:
        yield ''
        return
    for t in cierres(s[1:]): yield s[0]+t
    if s.startswith(('BB','CC')):
        for t in cierres(s[2:]):yield ('L' if s[0]=='B' else 'S')+t

def inventario(s):
    a=s.count('X')
    return s.count('B')+2*s.count('L')+a,s.count('C')+2*s.count('S')+a
def cortes(s):
    for i in range(len(s)+1): yield inventario(s[:i])
def ventana(x,y):
    return all(any(k-i in (0,1) and k+l-i-j in (0,1) for k,l in cortes(y)) for i,j in cortes(x))
cuenta=testeos=0
for b in range(1,12):
  for c in range(1,13-b):
    for m in range(1,min(b,c)+1):
      if min(b,c)-m>1: continue
      for k in range(min(b-1,c)+1):
        for x,s,y in opciones(b,c,m,k):
            assert inventario(x)==(b-1,c) and x.count('X')==k and inventario(s+y)==(b,c),(x,s,y)
            assert any(v.count('B')<=1 and v.count('C')<=1 and (not k or 'C' not in v or 'CX' in v or 'XC' in v) for v in cierres(x)),x
            cuenta+=1
            for z in cierres(y):
                assert ventana(x,s+z),(x,s,z)
                testeos+=1
print(cuenta,testeos)
