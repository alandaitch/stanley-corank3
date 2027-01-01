// unap.cpp -- revisor independiente: complemento a la Consecuencia 16, punto 2.
// Enunciado que se prueba aca por recorrido directo (no solo en los casos finales):
//   Sea W_c con exactamente dos parejas separadas {u,v},{x,y}, u<v<x<y<=c-3.
//   Si W_{c-1} tiene a lo sumo una pareja, toda disposicion C de W_{c-2} tiene cadena.
// Uso: ./unap c [res mod]   -- toda ventana de ese c, con todo emparejamiento en W_{c-2}.
#include "rev.h"
int main(int argc, char** argv) {
    int c = argc > 1 ? atoi(argv[1]) : 7; int res = argc > 3 ? atoi(argv[2]) : 0, mod = argc > 3 ? atoi(argv[3]) : 1;
    Engine eng; Oracle orc;
    long nwin = 0, nd = 0, cls[3] = {0}, byP1[2][3] = {{0}}; long widx = 0;
    vector<Pairs> M2 = matchings((1u << (c - 2)) - 1, 99);
    vector<Pairs> M1 = matchings((1u << (c - 1)) - 1, 1);       // a lo sumo una pareja
    for (int y = 3; y <= c - 3; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++)
        for (auto& p1 : M1) {
            if (p1.size() > 1) continue;
            long my = widx++; if (my % mod != res) continue;
            Pairs p0 = {{u, v}, {x, y}};
            Word WB(c - 1, p1), WE(c, p0);
            orc.init(WB, WE);
            for (auto& p2 : M2) {
                Word WC(c - 2, p2); nwin++;
                vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
                do {
                    int k = classify(WC, oc.data(), WB, orc, eng);
                    nd++; cls[k]++; byP1[p1.size()][k]++;
                    if (k != 0 && cls[1] + cls[2] < 10) printf("CERRADA c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(p2).c_str(), pairsStr(p1).c_str(), pairsStr(p0).c_str(), dispStr(WC, oc.data()).c_str(), k);
                } while (next_permutation(oc.begin(), oc.end()));
            }
        }
    printf("unap c=%d parte %d/%d: ventanas=%ld disposiciones=%ld cadena=%ld falla=%ld sincont=%ld | W_{c-1} sin parejas: %ld/%ld/%ld | con una pareja: %ld/%ld/%ld | cpu=%.1fs\n", c, res, mod, nwin, nd, cls[0], cls[1], cls[2], byP1[0][0], byP1[0][1], byP1[0][2], byP1[1][0], byP1[1][1], byP1[1][2], cpuSec());
    return (cls[1] + cls[2]) ? 1 : 0;
}
