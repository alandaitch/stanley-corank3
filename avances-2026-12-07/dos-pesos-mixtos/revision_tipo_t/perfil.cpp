// perfil.cpp -- mide el costo por parte de la busqueda (no es parte del control).
#include "nucleo.h"
#include <random>
int main(int argc, char** argv) {
    int c = argc > 1 ? atoi(argv[1]) : 11;
    int reps = argc > 2 ? atoi(argv[2]) : 200000;
    mt19937_64 rng(5);
    // ventana de tipo T apretada con una pareja abajo, al azar
    int n = c - 2, r = c - 3, h = c - 4;
    Palabra WB(c - 1, Parejas{{0, h}, {r, n}}), WE(c, Parejas{{0, 1}, {2, 3}});
    Palabra WC(c - 2, Parejas{{4, 5}});
    Cadena cad; cad.fija(WB, WE);
    vector<vector<int>> ords;
    vector<int> oc(WC.nb); for (int i = 0; i < WC.nb; i++) oc[i] = i;
    for (int it = 0; it < reps; it++) { shuffle(oc.begin(), oc.end(), rng); ords.push_back(oc); }
    u32 DPc[24];
    double t0 = seg(); long s0 = 0;
    for (auto& o : ords) { prefijos(WC, o.data(), DPc); s0 += DPc[3]; }
    double t1 = seg(); long ex = 0;
    for (auto& o : ords) { prefijos(WC, o.data(), DPc); cad.cb.prepara(DPc, WC.m, WB); ex += cad.cb.existe(0, 0); }
    double t2 = seg(); long cl[3] = {0,0,0}; cad.estados = 0;
    for (auto& o : ords) { prefijos(WC, o.data(), DPc); cl[cad.clase(DPc, WC.m)]++; }
    double t3 = seg();
    printf("c=%d reps=%d: prefijos %.3f us; +existe %.3f us; clase entera %.3f us; con continuacion %ld; clases %ld %ld %ld; estados por C %.1f\n",
           c, reps, (t1 - t0) / reps * 1e6, (t2 - t1) / reps * 1e6, (t3 - t2) / reps * 1e6, ex, cl[0], cl[1], cl[2], (double)cad.estados / reps);
    return (int)(s0 & 0);
}
