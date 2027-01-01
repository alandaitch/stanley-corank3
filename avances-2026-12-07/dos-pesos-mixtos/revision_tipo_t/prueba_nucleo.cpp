// prueba_nucleo.cpp -- cruza la busqueda conjunta (simple y afinada) con la fuerza bruta literal y con dos niveles.
// Uso: ./prueba_nucleo [semilla]
#include "nucleo.h"
#include <random>

static mt19937_64 rng;
static Parejas emparejaAzar(int m, int maxPar) {
    vector<int> l(m); for (int i = 0; i < m; i++) l[i] = i;
    shuffle(l.begin(), l.end(), rng);
    int k = (int)(rng() % (unsigned)(maxPar + 1));
    Parejas P;
    for (int i = 0; i + 1 < m && (int)P.size() < k; i += 2) P.push_back({min(l[i], l[i + 1]), max(l[i], l[i + 1])});
    return P;
}

int main(int argc, char** argv) {
    rng.seed(argc > 1 ? atoll(argv[1]) : 20261222);
    // 0. Gale rapido contra Gale literal.
    long ng = 0;
    for (int it = 0; it < 2000000; it++) {
        u32 X = (u32)(rng() & 0x3FFF), Y = (u32)(rng() & 0x3FFF);
        if (gale(X, Y) != galeLit(X, Y)) { printf("ERROR gale %x %x\n", X, Y); return 1; }
        ng++;
    }
    printf("gale rapido = gale literal en %ld pares\n", ng);

    // 1. Cadena y DosNiveles contra fuerza bruta literal, c de 5 a 7.
    long cnt[3][3] = {{0}};
    for (int c = 5; c <= 7; c++) {
        int pruebas = (c == 5 ? 20000 : c == 6 ? 12000 : 2500);
        long clases[3] = {0, 0, 0};
        double t0 = seg();
        for (int it = 0; it < pruebas; it++) {
            Palabra WC(c - 2, emparejaAzar(c - 2, 2)), WB(c - 1, emparejaAzar(c - 1, 3)), WE(c, emparejaAzar(c, 3));
            vector<int> oc(WC.nb); for (int i = 0; i < WC.nb; i++) oc[i] = i;
            shuffle(oc.begin(), oc.end(), rng);
            int bruta = claseBruta(WC, oc.data(), WB, WE);
            u32 DPc[24]; prefijos(WC, oc.data(), DPc);
            Cadena cad; cad.fija(WB, WE);
            int j = cad.clase(DPc, WC.m);
            CadenaSimple cs; cs.fija(WB, WE);
            int js = cs.clase(DPc, WC.m);
            DosNiveles dn; int d = dn.clase(WC, oc.data(), WB, WE);
            if (j != bruta || d != bruta || js != bruta) {
                printf("ERROR c=%d: bruta=%d conjunta=%d dosniveles=%d  W=%s %s %s C=%s\n", c, bruta, j, d,
                       parejasTxt(WC.par).c_str(), parejasTxt(WB.par).c_str(), parejasTxt(WE.par).c_str(), dispTxt(WC, oc.data()).c_str());
                return 1;
            }
            clases[bruta]++;
        }
        printf("c=%d: %d pruebas al azar contra fuerza bruta literal: con cadena %ld, falla %ld, sin continuacion %ld. Coinciden. (%.1f s)\n",
               c, pruebas, clases[0], clases[1], clases[2], seg() - t0);
        (void)cnt;
    }
    // 2. Cadena contra DosNiveles, c de 8 a 12, con dos parejas en W_{c-1} y en W_c.
    for (int c = 8; c <= 12; c++) {
        int pruebas = (c <= 10 ? 30000 : 6000);
        long clases[3] = {0, 0, 0};
        double t0 = seg();
        for (int it = 0; it < pruebas; it++) {
            Parejas pb, pe;
            do { pb = emparejaAzar(c - 1, 2); } while (pb.size() != 2);
            do { pe = emparejaAzar(c, 2); } while (pe.size() != 2);
            Palabra WC(c - 2, emparejaAzar(c - 2, 3)), WB(c - 1, pb), WE(c, pe);
            vector<int> oc(WC.nb); for (int i = 0; i < WC.nb; i++) oc[i] = i;
            shuffle(oc.begin(), oc.end(), rng);
            u32 DPc[24]; prefijos(WC, oc.data(), DPc);
            Cadena cad; cad.fija(WB, WE);
            int j = cad.clase(DPc, WC.m);
            CadenaSimple cs; cs.fija(WB, WE);
            int js = cs.clase(DPc, WC.m);
            DosNiveles dn; int d = dn.clase(WC, oc.data(), WB, WE);
            if (j != d || js != d) {
                printf("ERROR c=%d: conjunta=%d dosniveles=%d  W=%s %s %s C=%s\n", c, j, d,
                       parejasTxt(WC.par).c_str(), parejasTxt(WB.par).c_str(), parejasTxt(WE.par).c_str(), dispTxt(WC, oc.data()).c_str());
                return 1;
            }
            clases[j]++;
        }
        printf("c=%d: %d pruebas al azar, conjunta contra dos niveles: con cadena %ld, falla %ld, sin continuacion %ld. Coinciden. (%.1f s)\n",
               c, pruebas, clases[0], clases[1], clases[2], seg() - t0);
    }
    printf("TODO BIEN\n");
    return 0;
}
