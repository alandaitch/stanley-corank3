// GHI exhaustivo: todo grafo con k vertices y todo coloreo propio de sus aristas (particion de las aristas en
// emparejamientos; las aristas ausentes no existen). Pregunta: hay orden sigma de los vertices y orden omega de los
// colores tales que para todo s < k y todo segmento inicial P de omega, |T_s ∩ P| - |T_{s+1} ∩ P| esta en {0, 1}?
// T_s = colores de las aristas (v_s, v_t) con t > s.
// Decide cada caso con el proceso de particulas de RESULTADO.md §3 (Proposicion P vale igual: el estado final no se pide).
// Cada omega hallado se controla ademas con la definicion (E1).
// Uso: ./prueba_HI2_ghi K [SEGUNDOS_TOPE]
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <ctime>
#include <cstring>
#include <cstdint>
using namespace std;
int K, NE; int EA[64], EB[64];
int col[64];            // color de cada arista, -1 ausente
int ncol;
vector<int> blk_mask;   // vertices usados por cada color
long long total = 0, sinorden = 0, conaristas = 0;
vector<int> perms;      // permutaciones planas
int nperm;
time_t t0; long long tope;
// datos por sigma
int stg[64][8]; int nst[64];
int srcm[64], dstm[64];
vector<uint8_t> vis;
int ordenc[64]; int m_;
bool dfs(int fired, int e, int depth) {
    if (fired == (1 << m_) - 1) return true;
    if (vis[fired]) return false;
    vis[fired] = 1;
    for (int i = 0; i < m_; i++) {
        if (fired >> i & 1) continue;
        if ((e & srcm[i]) == srcm[i] && !(e & dstm[i])) {
            ordenc[depth] = i;
            if (dfs(fired | (1 << i), (e & ~srcm[i]) | dstm[i], depth + 1)) return true;
        }
    }
    return false;
}
bool controlE1(int m, const int* om) {
    int cnt[16]; memset(cnt, 0, sizeof cnt);
    for (int j = 0; j < m; j++) {
        int c = om[j];
        for (int x = 0; x < nst[c]; x++) cnt[stg[c][x]]++;
        for (int s = 1; s < K; s++) { int d = cnt[s] - cnt[s + 1]; if (d != 0 && d != 1) return false; }
    }
    return true;
}
bool decide() {
    // devuelve true si hay (sigma, omega)
    int pos[16];
    for (int p = 0; p < nperm; p++) {
        const int* sg = &perms[p * K];
        for (int i = 0; i < K; i++) pos[sg[i]] = i + 1;
        for (int c = 0; c < ncol; c++) nst[c] = 0;
        int d[16]; memset(d, 0, sizeof d);
        for (int e = 0; e < NE; e++) if (col[e] >= 0) {
            int s = min(pos[EA[e]], pos[EB[e]]); int c = col[e];
            stg[c][nst[c]++] = s; d[s]++;
        }
        bool okd = true;
        for (int s = 1; s < K; s++) { int x = d[s] - d[s + 1]; if (x != 0 && x != 1) { okd = false; break; } }
        if (!okd) continue;
        for (int c = 0; c < ncol; c++) {
            sort(stg[c], stg[c] + nst[c]);
            int src = 0, dst = 0, i = 0, n = nst[c];
            while (i < n) { int j = i; while (j + 1 < n && stg[c][j + 1] == stg[c][j] + 1) j++;
                if (stg[c][i] >= 2) src |= 1 << (stg[c][i] - 1);
                dst |= 1 << stg[c][j]; i = j + 1; }
            srcm[c] = src; dstm[c] = dst;
        }
        m_ = ncol; vis.assign(1 << m_, 0);
        if (dfs(0, 0, 0)) {
            if (!controlE1(m_, ordenc)) { printf("ERROR de control E1\n"); exit(1); }
            return true;
        }
    }
    return false;
}
void imprimir() {
    printf("SIN ORDEN: ");
    for (int c = 0; c < ncol; c++) { printf("{"); for (int e = 0; e < NE; e++) if (col[e] == c) printf("%d%d ", EA[e], EB[e]); printf("} "); }
    printf("\n"); fflush(stdout);
}
bool cortado = false;
void rec(int e) {
    if (cortado) return;
    if (e == NE) {
        total++;
        // sin vertices aislados (un vertice aislado va al final y no cambia nada)
        int usados = 0; for (int c = 0; c < ncol; c++) usados |= blk_mask[c];
        if (usados != (1 << K) - 1) return;
        conaristas++;
        if (!decide()) { sinorden++; if (sinorden <= 20) imprimir(); }
        if ((conaristas & 0xFFFF) == 0 && time(0) - t0 > tope) cortado = true;
        return;
    }
    int m = (1 << EA[e]) | (1 << EB[e]);
    col[e] = -1; rec(e + 1);
    for (int c = 0; c < ncol; c++) if (!(blk_mask[c] & m)) { blk_mask[c] |= m; col[e] = c; rec(e + 1); blk_mask[c] ^= m; }
    blk_mask.push_back(m); col[e] = ncol; ncol++; rec(e + 1); ncol--; blk_mask.pop_back();
    col[e] = -1;
}
int main(int argc, char** argv) {
    K = atoi(argv[1]); tope = argc > 2 ? atoll(argv[2]) : 1000000; t0 = time(0);
    NE = 0; for (int a = 0; a < K; a++) for (int b = a + 1; b < K; b++) { EA[NE] = a; EB[NE] = b; NE++; }
    vector<int> p(K); for (int i = 0; i < K; i++) p[i] = i;
    do { for (int x : p) perms.push_back(x); } while (next_permutation(p.begin(), p.end()));
    nperm = perms.size() / K;
    ncol = 0; rec(0);
    printf("GHI k = %d: coloreos de grafos etiquetados %lld; sin vertices aislados %lld; sin (sigma, omega) %lld; %s (%ld s)\n",
           K, total, conaristas, sinorden, cortado ? "CORTADO POR TOPE" : "completo", (long)(time(0) - t0));
}
