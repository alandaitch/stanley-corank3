// Busqueda exhaustiva de un ideal de orden puro en 3 variables con funcion
// de Hilbert dada. Entrada: r h_0 h_1 ... h_r [limite_nodos]
// Salida: SAT + generadores, o UNSAT (busqueda completa), o LIMITE.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <array>
using namespace std;

static int r, t;
static vector<long long> c;            // c[e] = h_{r-e}
static vector<int> npts;                // npts[e] = |Delta_{r-e}|
static int W;                           // palabras por nivel
struct Gen { int i, j, k; };
static vector<Gen> gens;
static vector<vector<uint64_t>> gmask;  // gmask[g][e*W + w]
static vector<vector<uint64_t>> reach;  // reach[s][e*W + w] = union de mascaras de generadores >= s
static vector<int> tri;                 // maximo de puntos nuevos por generador en profundidad e
static long long nodes = 0, node_limit = -1;
static vector<int> chosen;
static bool found = false;
static vector<vector<uint64_t>> stackcov; // cobertura por nivel de recursion

static inline int idx_pt(int d, int i, int j) { // punto (i,j,d-i-j) en Delta_d
    return i * (d + 1) - i * (i - 1) / 2 + j;
}

static bool rec(int depth, int start) {
    nodes++;
    if (node_limit > 0 && nodes > node_limit) return false;
    const vector<uint64_t>& cov = stackcov[depth];
    if (depth == t) {
        for (int e = 0; e <= r; e++) {
            long long cnt = 0;
            for (int w = 0; w < W; w++) cnt += __builtin_popcountll(cov[e * W + w]);
            if (cnt != c[e]) return false;
        }
        found = true;
        return true;
    }
    int rem = t - depth;
    int G = (int)gens.size();
    for (int g = start; g <= G - rem; g++) {
        // cota por alcanzabilidad: cobertura | reach[g] debe llegar a c[e]
        bool ok = true;
        const vector<uint64_t>& rc = reach[g];
        for (int e = 1; e <= r && ok; e++) {
            long long cnt = 0;
            for (int w = 0; w < W; w++) cnt += __builtin_popcountll(cov[e * W + w] | rc[e * W + w]);
            if (cnt < c[e]) ok = false;
        }
        if (!ok) break; // reach[g] decrece con g: ningun g mayor sirve
        vector<uint64_t>& nc = stackcov[depth + 1];
        const vector<uint64_t>& gm = gmask[g];
        ok = true;
        for (int e = 0; e <= r; e++) {
            long long cnt = 0;
            for (int w = 0; w < W; w++) {
                uint64_t v = cov[e * W + w] | gm[e * W + w];
                nc[e * W + w] = v;
                cnt += __builtin_popcountll(v);
            }
            if (cnt > c[e]) { ok = false; break; }
            if (cnt + (long long)(rem - 1) * tri[e] < c[e]) { ok = false; break; }
        }
        if (!ok) continue;
        chosen[depth] = g;
        if (rec(depth + 1, g + 1)) return true;
        if (node_limit > 0 && nodes > node_limit) return false;
    }
    return false;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "uso: pure3 r h0 ... hr [limite]\n"); return 2; }
    r = atoi(argv[1]);
    vector<long long> h(r + 1);
    for (int i = 0; i <= r; i++) h[i] = atoll(argv[2 + i]);
    if (argc > 3 + r) node_limit = atoll(argv[3 + r]);
    c.resize(r + 1);
    for (int e = 0; e <= r; e++) c[e] = h[r - e];
    t = (int)c[0];
    npts.resize(r + 1);
    int maxn = 0;
    for (int e = 0; e <= r; e++) { int d = r - e; npts[e] = (d + 1) * (d + 2) / 2; if (npts[e] > maxn) maxn = npts[e]; }
    W = (maxn + 63) / 64;
    // chequeos triviales
    for (int e = 0; e <= r; e++) if (c[e] > npts[e]) { printf("UNSAT trivial (h excede monomios)\n"); return 0; }
    // generadores ordenados por i descendente, luego j descendente
    for (int i = r; i >= 0; i--) for (int j = r - i; j >= 0; j--) gens.push_back({i, j, r - i - j});
    int G = (int)gens.size();
    gmask.assign(G, vector<uint64_t>((r + 1) * W, 0));
    for (int g = 0; g < G; g++) {
        int gi = gens[g].i, gj = gens[g].j, gk = gens[g].k;
        for (int e = 0; e <= r; e++) {
            int d = r - e;
            for (int al = 0; al <= gi && al <= e; al++)
                for (int be = 0; be <= gj && al + be <= e; be++) {
                    int ga = e - al - be;
                    if (ga > gk) continue;
                    int p = idx_pt(d, gi - al, gj - be);
                    gmask[g][e * W + p / 64] |= (1ULL << (p % 64));
                }
        }
    }
    reach.assign(G + 1, vector<uint64_t>((r + 1) * W, 0));
    for (int g = G - 1; g >= 0; g--)
        for (size_t q = 0; q < reach[g].size(); q++) reach[g][q] = reach[g + 1][q] | gmask[g][q];
    tri.resize(r + 1);
    for (int e = 0; e <= r; e++) { int v = (e + 1) * (e + 2) / 2; tri[e] = v < npts[e] ? v : npts[e]; }
    chosen.assign(t, -1);
    stackcov.assign(t + 1, vector<uint64_t>((r + 1) * W, 0));
    bool res = rec(0, 0);
    if (res) {
        printf("SAT nodos=%lld generadores:", nodes);
        for (int q = 0; q < t; q++) printf(" (%d,%d,%d)", gens[chosen[q]].i, gens[chosen[q]].j, gens[chosen[q]].k);
        printf("\n");
    } else if (node_limit > 0 && nodes > node_limit) {
        printf("LIMITE nodos=%lld\n", nodes);
    } else {
        printf("UNSAT nodos=%lld\n", nodes);
    }
    return 0;
}
