# Revision: recuento propio sobre certs_liviano_gp.jsonl.gz (afirmaciones de la seccion 2 del informe sobre el paquete).
import gzip, json, collections
camaras = collections.Counter()
constr = collections.Counter()
forma = collections.Counter()
primero = collections.Counter()
hay_lib_ok = 0
with gzip.open('certs_liviano_gp.jsonl.gz', 'rt') as f:
    for line in f:
        d = json.loads(line)
        dd = d['datos']
        if isinstance(dd, str):
            dd = json.loads(dd)
        k = dd['k']
        camaras[k] += 1
        orden = [int(c) for c in dd['orden']]
        for c in dd['construcciones']:
            constr[k] += 1
            sig = [int(x[1:]) for x in c['sigma']]
            resto = [x for x in orden if x != sig[0]]
            if sig[1:] == resto:
                forma[k] += 1
                primero[orden.index(sig[0])] += 1
print('camaras por k', dict(camaras), 'total', sum(camaras.values()))
print('construcciones por k', dict(constr), 'total', sum(constr.values()))
print('sigma con forma "primero libre, resto en el orden de la camara":', dict(forma), 'total', sum(forma.values()),
      '(%.1f%%)' % (100.0 * sum(forma.values()) / sum(constr.values())))
print('primer punto (0 = el mas pesado):', dict(sorted(primero.items())))
