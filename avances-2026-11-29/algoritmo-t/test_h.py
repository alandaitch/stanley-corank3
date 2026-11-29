import pickle, sys, random
from algT import *
d = pickle.load(open('../../catalog3_10.pkl','rb'))
random.seed(1)
cnt=0
for m in range(4,8):
    for big in d[m]:
        if any(len(L)==m for L in big): continue
        R = completar(m, big)
        for p in range(m):
            for a in (1,2,3):
                if m+a-1>9: continue
                assert h_dual(m,R,p,a)==h_bases_bruto(m,R,p,a),(m,big,p,a)
                cnt+=1
print("h_dual = h_bases_bruto en", cnt, "casos")
# ejemplo D7
R = completar(5,[(0,3,4),(1,2,4)])
print(resolver(5,R,4,1,a_list=range(1,8)))
