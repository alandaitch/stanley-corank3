// Busqueda exhaustiva de un ideal de orden puro en k variables con funcion de
// Hilbert dada. Uso: purek k r h_0 ... h_r [limite_nodos]
// Salida: SAT + generadores, UNSAT (busqueda completa) o LIMITE.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;

static int K, r, t;
static vector<long long> c;                 // c[e] = h_{r-e}
static vector<int> npts;                    // puntos por nivel
static vector<int> off;                     // offset de palabras por nivel
static int TW;                              // total de palabras
static vector<vector<int>> gens;            // exponentes de cada generador
static vector<vector<uint64_t>> gmask, reach;
static vector<long long> tri;
static long long nodes = 0, node_limit = -1;
static vector<int> chosen;
static vector<vector<uint64_t>> stackcov;
static vector<map<vector<int>, int>> index_of; // por grado d

static void enum_monos(int d, int k, vector<int>& cur, vector<vector<int>>& out) {
    if ((int)cur.size() == k - 1) { cur.push_back(d); out.push_back(cur); cur.pop_back(); return; }
    for (int v = d; v >= 0; v--) { cur.push_back(v); enum_monos(d - v, k, cur, out); cur.pop_back(); }
}

static inline long long count_level(const vector<uint64_t>& v, int e) {
    long long cnt = 0;
    int w0 = off[e], w1 = off[e + 1];
    for (int w = w0; w < w1; w++) cnt += __builtin_popcountll(v[w]);
    return cnt;
}

static bool rec(int depth, int start) {
    nodes++;
    if (node_limit > 0 && nodes > node_limit) return false;
    const vector<uint64_t>& cov = stackcov[depth];
    if (depth == t) {
        for (int e = 0; e <= r; e++) if (count_level(cov, e) != c[e]) return false;
        return true;
    }
    int rem = t - depth;
    int G = (int)gens.size();
    for (int g = start; g <= G - rem; g++) {
        const vector<uint64_t>& rc = reach[g];
        bool ok = true;
        for (int e = 1; e <= r && ok; e++) {
            long long cnt = 0;
            for (int w = off[e]; w < off[e + 1]; w++) cnt += __builtin_popcountll(cov[w] | rc[w]);
            if (cnt < c[e]) ok = false;
        }
        if (!ok) break;
        vector<uint64_t>& nc = stackcov[depth + 1];
        const vector<uint64_t>& gm = gmask[g];
        ok = true;
        for (int e = 0; e <= r; e++) {
            long long cnt = 0;
            for (int w = off[e]; w < off[e + 1]; w++) { uint64_t v = cov[w] | gm[w]; nc[w] = v; cnt += __builtin_popcountll(v); }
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

static void down(const vector<int>& g, int pos, int e, vector<int>& cur, int d, vector<uint64_t>& mask, int lvl) {
    if (pos == K - 1) {
        if (e > g[pos]) return;
        cur[pos] = g[pos] - e;
        int p = index_of[d][cur];
        mask[off[lvl] + p / 64] |= (1ULL << (p % 64));
        return;
    }
    for (int al = 0; al <= g[pos] && al <= e; al++) { cur[pos] = g[pos] - al; down(g, pos + 1, e - al, cur, d, mask, lvl); }
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "uso: purek k r h0 ... hr [limite]\n"); return 2; }
    K = atoi(argv[1]); r = atoi(argv[2]);
    vector<long long> h(r + 1);
    for (int i = 0; i <= r; i++) h[i] = atoll(argv[3 + i]);
    if (argc > 4 + r) node_limit = atoll(argv[4 + r]);
    c.resize(r + 1);
    for (int e = 0; e <= r; e++) c[e] = h[r - e];
    t = (int)c[0];
    index_of.resize(r + 1);
    npts.resize(r + 1); off.resize(r + 2);
    vector<vector<vector<int>>> monos(r + 1);
    for (int d = 0; d <= r; d++) {
        vector<int> cur; enum_monos(d, K, cur, monos[d]);
        for (size_t q = 0; q < monos[d].size(); q++) index_of[d][monos[d][q]] = (int)q;
    }
    off[0] = 0;
    for (int e = 0; e <= r; e++) { npts[e] = (int)monos[r - e].size(); off[e + 1] = off[e] + (npts[e] + 63) / 64; }
    TW = off[r + 1];
    for (int e = 0; e <= r; e++) if (c[e] > npts[e]) { printf("UNSAT trivial\n"); return 0; }
    gens = monos[r];
    int G = (int)gens.size();
    gmask.assign(G, vector<uint64_t>(TW, 0));
    for (int g = 0; g < G; g++) for (int e = 0; e <= r; e++) { vector<int> cur(K, 0); down(gens[g], 0, e, cur, r - e, gmask[g], e); }
    reach.assign(G + 1, vector<uint64_t>(TW, 0));
    for (int g = G - 1; g >= 0; g--) for (int q = 0; q < TW; q++) reach[g][q] = reach[g + 1][q] | gmask[g][q];
    tri.resize(r + 1);
    for (int e = 0; e <= r; e++) { long long v = 1; for (int q = 1; q < K; q++) v = v * (e + q) / q; tri[e] = v < npts[e] ? v : npts[e]; }
    chosen.assign(t, -1);
    stackcov.assign(t + 1, vector<uint64_t>(TW, 0));
    bool res = rec(0, 0);
    if (res) {
        printf("SAT nodos=%lld generadores:", nodes);
        for (int q = 0; q < t; q++) { printf(" ("); for (int z = 0; z < K; z++) printf(z ? ",%d" : "%d", gens[chosen[q]][z]); printf(")"); }
        printf("\n");
    } else if (node_limit > 0 && nodes > node_limit) printf("LIMITE nodos=%lld\n", nodes);
    else printf("UNSAT nodos=%lld\n", nodes);
    return 0;
}
