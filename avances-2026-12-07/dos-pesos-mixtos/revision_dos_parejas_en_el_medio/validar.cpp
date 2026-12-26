// validar.cpp
// Compara la busqueda del motor con la definicion literal.
// Recorre toda disposicion D de toda palabra vieja de m letras
// y toda palabra nueva de m+1 letras, con todo emparejamiento.
// Uso: validar mmax_literal mmax_rapido
#include "motor.hpp"

int main(int argc, char** argv) {
    int mlit = argc > 1 ? atoi(argv[1]) : 5;
    int mrap = argc > 2 ? atoi(argv[2]) : 6;
    std::vector<uint8_t> buf(1 << MAXB), fin(1 << MAXB);
    printf("m | pares (D, palabra nueva) | vivos | continuaciones | diferencias con la definicion literal\n");
    for (int m = 1; m <= mrap; m++) {
        auto viejas = emparejamientos(m, 0, 99);
        auto nuevas = emparejamientos(m + 1, 0, 99);
        long long pares = 0, vivos = 0, conts = 0, difs = 0, lit = 0;
        for (auto& pv : viejas) {
            Palabra W; W.m = m; W.par = pv;
            std::vector<Mask> bl = W.bloques();
            int nb = (int)bl.size();
            std::vector<int> perm(nb);
            for (int i = 0; i < nb; i++) perm[i] = i;
            do {
                Mask D[MAXB];
                for (int i = 0; i < nb; i++) D[i] = bl[perm[i]];
                Pref pf; prefijos(D, nb, m, pf);
                for (auto& pn : nuevas) {
                    Palabra N; N.m = m + 1; N.par = pn;
                    std::vector<Mask> be = N.bloques();
                    PalE E; E.prepara(be, m);
                    bool v = viva(pf, E, buf.data());
                    long long nc = 0;
                    continuaciones(pf, E, fin.data(), [&](const int*) { nc++; return true; });
                    pares++; vivos += v; conts += nc;
                    if ((nc > 0) != v) difs++;
                    if (m <= mlit) {
                        // fuerza bruta literal: toda permutacion de los bloques de E
                        int ne = E.nb;
                        std::vector<int> pe(ne);
                        for (int i = 0; i < ne; i++) pe[i] = i;
                        long long nl = 0;
                        do {
                            Mask Eo[MAXB];
                            for (int i = 0; i < ne; i++) Eo[i] = be[pe[i]];
                            if (transicion(D, nb, Eo, ne, m)) nl++;
                        } while (std::next_permutation(pe.begin(), pe.end()));
                        lit++;
                        if (nl != nc) difs++;
                    }
                }
            } while (std::next_permutation(perm.begin(), perm.end()));
        }
        printf("%d | %lld | %lld | %lld | %lld (literal en %lld pares)\n", m, pares, vivos, conts, difs, lit);
        fflush(stdout);
    }
    return 0;
}
