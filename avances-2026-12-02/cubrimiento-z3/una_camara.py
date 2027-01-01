# Corre una sola camara sin tope corto y guarda el certificado.
import sys, json
from cubrir import *
from arena import find_A2
import l5_v2
from l5_v3 import STRUCT
which = sys.argv[1]; ci = int(sys.argv[2]); cam = int(sys.argv[3]); tmax = float(sys.argv[4])
k, big = STRUCT[which]
rl = rlines_from_triples(k, big)
cls = l5_v2.pattern_classes(k, rl)
pat = list(cls[ci])
host, nh = hosts_from_groups(len(rl), pat)
conf = Conf(k, rl, host, nh)
reps = l5_v2.chamber_reps(k, l5_v2.stabilizer(k, rl, pat))
def log(s):
    print(s); sys.stdout.flush()
order = reps[cam]
ok, cons = l5_v2.cover_chamber(conf, order, (find_A, find_C, find_A2), log, tmax, "%s_%d camara %d %s" % (which, ci, cam, order))
if ok is True:
    json.dump({"nombre": "%s_%d" % (which, ci), "k": k, "rectas": [sorted(l) for l in rl], "patron": pat, "orden": list(order),
               "cons": [[repr(d), c] for d, c in cons]}, open("camara_%s_%d_%d.json" % (which, ci, cam), "w"))
log("FIN %s" % ok)
