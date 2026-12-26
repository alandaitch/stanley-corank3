// prueba_tipos.cpp -- el nucleo contra la fuerza bruta literal, en ventanas de los tipos T, L y F.
// La fuerza bruta recorre toda B y toda E con la definicion literal de transicion (transLit).
// Compara: la clase (cadena, falla, sin continuacion) y la cantidad de continuaciones.
// Uso: ./prueba_tipos c pruebas semilla [tope de segundos]
#include "nucleo.h"
#include <random>

static mt19937_64 rng;

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "uso: ./prueba_tipos c pruebas semilla [tope]\n"); return 2; }
    int c = atoi(argv[1]); long pruebas = atol(argv[2]); rng.seed(strtoull(argv[3], nullptr, 10));
    double tope = argc > 4 ? atof(argv[4]) : 60.0;
    int n = c - 2, L = c - 2;
    // todos los pares (W_{c-1}, W_c) de cada tipo, con (K1) y (K2)
    struct Par { Parejas b, e; int tipo; int p, h, r; };
    vector<Par> pares;
    for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++) {
        // tipo T: {p,h},{r,n}, y < h < r <= c-3, p < h
        for (int r = y + 2; r <= c - 3; r++) for (int h = y + 1; h < r; h++) for (int p = 0; p < h; p++)
            pares.push_back({Parejas{{p, h}, {r, n}}, Parejas{{u, v}, {x, y}}, 0, p, h, r});
        // tipo L: {p,h},{r,r'}, n suelta, r y r' mas pesadas que p y h, h > y
        for (int r2 = 0; r2 <= c - 3; r2++) for (int r = 0; r < r2; r++) for (int h = y + 1; h < r; h++) for (int p = 0; p < h; p++)
            pares.push_back({Parejas{{p, h}, {r, r2}}, Parejas{{u, v}, {x, y}}, 1, p, h, r});
        // tipo F: {u,t},{v,n} o {u,n},{v,t}, t > y
        for (int t = y + 1; t <= c - 3; t++) {
            pares.push_back({Parejas{{u, t}, {v, n}}, Parejas{{u, v}, {x, y}}, 2, -1, -1, -1});
            pares.push_back({Parejas{{u, n}, {v, t}}, Parejas{{u, v}, {x, y}}, 2, -1, -1, -1});
        }
    }
    long porTipo[3] = {0}, clases[3][3] = {{0}}, hechas = 0, contTot = 0;
    for (long it = 0; it < pruebas && seg() < tope; it++) {
        int tipo = (int)(rng() % 3);
        vector<int> cand; for (int i = 0; i < (int)pares.size(); i++) if (pares[i].tipo == tipo) cand.push_back(i);
        if (cand.empty()) continue;
        const Par& pr = pares[cand[rng() % cand.size()]];
        Palabra WB(c - 1, pr.b), WE(c, pr.e);
        // W_{c-2}: 0 a 2 parejas al azar
        vector<int> l(L); for (int i = 0; i < L; i++) l[i] = i;
        shuffle(l.begin(), l.end(), rng);
        int np = (int)(rng() % 3);
        Parejas p2; for (int i = 0; i < np; i++) p2.push_back({l[2 * i], l[2 * i + 1]});
        Palabra WC(c - 2, p2);
        vector<int> oc(WC.nb); for (int i = 0; i < WC.nb; i++) oc[i] = i;
        // la mitad de las veces, en los tipos T y L, con r entre p y h
        bool quiere = (tipo != 2) && (rng() % 2 == 0);
        for (int intento = 0; intento < 200; intento++) {
            shuffle(oc.begin(), oc.end(), rng);
            if (!quiere) break;
            int pos[20]; for (int i = 0; i < WC.nb; i++) for (u32 m = WC.blk[oc[i]]; m; m &= m - 1) pos[__builtin_ctz(m)] = i;
            int lo = min(pos[pr.p], pos[pr.h]), hi = max(pos[pr.p], pos[pr.h]);
            if (lo < pos[pr.r] && pos[pr.r] < hi) break;
        }
        // fuerza bruta literal: clase y cantidad de continuaciones
        vector<int> ob(WB.nb), oe(WE.nb);
        for (int i = 0; i < WB.nb; i++) ob[i] = i;
        long nc = 0; bool viva = false;
        do {
            if (!transLit(WC, oc.data(), WB, ob.data())) continue;
            nc++;
            if (viva) continue;
            for (int i = 0; i < WE.nb; i++) oe[i] = i;
            do { if (transLit(WB, ob.data(), WE, oe.data())) { viva = true; break; } } while (next_permutation(oe.begin(), oe.end()));
        } while (next_permutation(ob.begin(), ob.end()));
        int bruta = viva ? 0 : (nc ? 1 : 2);
        // nucleo
        u32 DPc[24]; prefijos(WC, oc.data(), DPc);
        Cadena cad; cad.fija(WB, WE);
        int j = cad.clase(DPc, WC.m);
        Paso ps; ps.prepara(DPc, WC.m, WB);
        long nc2 = 0; int ord[20];
        if (ps.existe(0, 0)) ps.recorre(0, 0, 0, ord, [&](const int*) { nc2++; return false; });
        if (j != bruta || nc != nc2) {
            printf("ERROR c=%d tipo=%d: bruta=%d nucleo=%d continuaciones bruta=%ld nucleo=%ld  W=%s %s %s C=%s\n", c, tipo, bruta, j, nc, nc2,
                   parejasTxt(WC.par).c_str(), parejasTxt(WB.par).c_str(), parejasTxt(WE.par).c_str(), dispTxt(WC, oc.data()).c_str());
            return 1;
        }
        porTipo[tipo]++; clases[tipo][bruta]++; hechas++; contTot += nc;
    }
    const char* nom[3] = {"T", "L", "F"};
    printf("prueba_tipos c=%d: %ld pruebas contra fuerza bruta literal; continuaciones contadas: %ld. Coinciden clase y cantidad de continuaciones.   cpu=%.1f s\n", c, hechas, contTot, seg());
    for (int t = 0; t < 3; t++) printf("   tipo %s: %ld pruebas: con cadena %ld, falla %ld, sin continuacion %ld\n", nom[t], porTipo[t], clases[t][0], clases[t][1], clases[t][2]);
    printf("   TODO BIEN\n");
    return 0;
}
