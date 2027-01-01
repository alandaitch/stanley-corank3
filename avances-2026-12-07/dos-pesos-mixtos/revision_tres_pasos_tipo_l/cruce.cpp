// cruce.cpp -- cruza el nucleo con la fuerza bruta literal.
// Uso: cruce a N      entero: destino de 3 a N letras, toda palabra y toda D
//      cruce r n k s  muestra: destino de n letras, k casos, semilla s
// Compara: el conjunto de continuaciones (Paso::todas contra el recorrido
// literal de toda disposicion), existe(), transicion() y Atras.
#include "nucleo.h"
#include "literal.h"
#include <random>
#include <set>

static LDisp a_literal(const Mask* blk, int nb) {
    LDisp D;
    for (int i = 0; i < nb; i++) {
        LBloque b; for (Mask x = blk[i]; x; x &= x - 1) b.push_back(__builtin_ctz(x));
        D.push_back(b);
    }
    return D;
}

static void emparejamientos(int n, int desde, std::vector<std::pair<int, int>>& cur, std::vector<int>& libre,
                            std::vector<std::vector<std::pair<int, int>>>& out) {
    int i = desde; while (i < n && !libre[i]) i++;
    if (i >= n) { out.push_back(cur); return; }
    libre[i] = 0;
    emparejamientos(n, i + 1, cur, libre, out);  // i suelta
    for (int j = i + 1; j < n; j++) if (libre[j]) {
        libre[j] = 0; cur.push_back({i, j});
        emparejamientos(n, i + 1, cur, libre, out);
        cur.pop_back(); libre[j] = 1;
    }
    libre[i] = 1;
}

static long nComp = 0, nDif = 0, nCont = 0, nAtras = 0;

// Compara un caso: D (bloques) contra la palabra destino W.
static void compara(const Mask* blk, int nb, const Mask* pre, int m, const Word& W, Paso& paso) {
    LDisp DL = a_literal(blk, nb);
    LDisp bloquesW = a_literal(W.blk, W.nb);
    std::set<std::vector<int>> lit;
    lit_toda(bloquesW, [&](const LDisp& E) {
        if (lit_transicion(DL, E)) {
            std::vector<int> key; for (auto& b : E) { key.push_back(-1); for (int x : b) key.push_back(x); }
            lit.insert(key);
        }
    });
    paso.prepara(pre, m, &W);
    bool ex = paso.existe();
    std::set<std::vector<int>> mio;
    paso.todas([&](const int* seq, int d) {
        std::vector<int> key;
        Mask eb[MAXL], epre[MAXL + 2];
        for (int i = 0; i < d; i++) { eb[i] = W.blk[seq[i]]; key.push_back(-1); for (Mask x = eb[i]; x; x &= x - 1) key.push_back(__builtin_ctz(x)); }
        prefijos(eb, d, m + 1, epre);
        if (!transicion(pre, m, epre)) nDif++;
        mio.insert(key);
        return false;
    });
    nComp++; nCont += (long)lit.size();
    if (mio != lit || ex != !lit.empty()) {
        nDif++;
        if (nDif < 5) { fprintf(stderr, "DIFERENCIA: D="); imprime_disp(stderr, blk, nb); fprintf(stderr, " literal=%zu nucleo=%zu\n", lit.size(), mio.size()); }
    }
}

// Compara Atras: toda D con D -> C, para C fija.
static void compara_atras(const Mask* cblk, int cnb, int m) {
    Mask cpre[MAXL + 2]; prefijos(cblk, cnb, m + 1, cpre);
    LDisp CL = a_literal(cblk, cnb);
    long lit = 0, mio = 0, dir = 0;
    TodaD td;
    td.corre(m, true, [&](const Mask* blk, int nb, const Mask* pre) {
        if (lit_transicion(a_literal(blk, nb), CL)) lit++;
        if (transicion(pre, m, cpre)) dir++;
    });
    Atras at;
    at.corre(cpre, m, true, [&](const Mask*, int, const Mask*) { mio++; });
    nAtras++;
    if (lit != mio || lit != dir) { nDif++; fprintf(stderr, "DIFERENCIA Atras: literal=%ld atras=%ld directa=%ld\n", lit, mio, dir); }
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "uso: cruce a N | cruce r n k semilla\n"); return 2; }
    Paso paso;
    if (argv[1][0] == 'a') {
        int N = atoi(argv[2]);
        for (int n = 3; n <= N; n++) {
            int m = n - 1;
            std::vector<std::vector<std::pair<int, int>>> ws; std::vector<std::pair<int, int>> cur; std::vector<int> libre(n, 1);
            emparejamientos(n, 0, cur, libre, ws);
            long antes = nComp;
            for (auto& ps : ws) {
                Word W = make_word(n, ps);
                TodaD td;
                td.corre(m, true, [&](const Mask* blk, int nb, const Mask* pre) { compara(blk, nb, pre, m, W, paso); });
                // Atras: toda C de esta palabra
                if (n <= 6) toda_disposicion(W, [&](const Mask* blk, int nb, const Mask*, const int*) { compara_atras(blk, nb, m); });
            }
            printf("destino de %d letras: %zu palabras, %ld casos (D, palabra)\n", n, ws.size(), nComp - antes);
        }
    } else {
        int n = atoi(argv[2]); long k = atol(argv[3]); unsigned s = (unsigned)atoi(argv[4]);
        std::mt19937 rng(s);
        int m = n - 1;
        for (long it = 0; it < k; it++) {
            // destino: de 2 a 4 parejas al azar
            std::vector<int> perm(n); for (int i = 0; i < n; i++) perm[i] = i;
            std::shuffle(perm.begin(), perm.end(), rng);
            int np = 2 + (int)(rng() % 3); if (2 * np > n) np = n / 2;
            std::vector<std::pair<int, int>> ps; for (int i = 0; i < np; i++) ps.push_back({perm[2 * i], perm[2 * i + 1]});
            Word W = make_word(n, ps);
            // D: emparejamiento al azar y orden al azar
            std::vector<int> pd(m); for (int i = 0; i < m; i++) pd[i] = i;
            std::shuffle(pd.begin(), pd.end(), rng);
            int nq = (int)(rng() % 4); if (2 * nq > m) nq = m / 2;
            std::vector<Mask> bl;
            for (int i = 0; i < nq; i++) bl.push_back((1u << pd[2 * i]) | (1u << pd[2 * i + 1]));
            for (int i = 2 * nq; i < m; i++) bl.push_back(1u << pd[i]);
            std::shuffle(bl.begin(), bl.end(), rng);
            Mask blk[MAXL], pre[MAXL + 2]; int nb = (int)bl.size();
            for (int i = 0; i < nb; i++) blk[i] = bl[i];
            prefijos(blk, nb, m, pre);
            compara(blk, nb, pre, m, W, paso);
            if (it % 8 == 0 && m <= 7) {
                // Atras con una C al azar de W
                std::vector<int> idx(W.nb); for (int i = 0; i < W.nb; i++) idx[i] = i;
                std::shuffle(idx.begin(), idx.end(), rng);
                Mask cb[MAXL]; for (int i = 0; i < W.nb; i++) cb[i] = W.blk[idx[i]];
                compara_atras(cb, W.nb, m);
            }
        }
        printf("muestra: destino de %d letras, %ld casos, semilla %u\n", n, k, s);
    }
    printf("casos comparados: %ld\ncontinuaciones literales: %ld\ncomparaciones de Atras: %ld\ndiferencias: %ld\n", nComp, nCont, nAtras, nDif);
    printf(nDif == 0 ? "SIN DIFERENCIAS\n" : "HAY DIFERENCIAS\n");
    return nDif != 0;
}
