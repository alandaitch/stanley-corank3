// Busqueda exhaustiva de una falla de la conclusion del Lema 3 en D'. Revisor adversario.
// No pide la identidad de area, ni (1), ni (2). Solo (F3): J <= min(K-2, k-1).
// Recorre k <= KMAX, K = J+2..J+2+DK y todos los multiconjuntos de hasta LMAX rectas con m_L en [2, min(K-1,k)].
// En cada inicio de ronda mira si un nivel activo i >= 2 con nu_i > 0 cumple nu_(i-1) <= nu_i.
// Uso: ./lema3_exh KMAX LMAX DK
// Compilar: g++ -O2 -std=c++17 -o lema3_exh lema3_exh.cpp
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
typedef long long ll;

static int K, k, mmax, LMAX;
static int cnt[64];
static ll tot = 0, fallas = 0, cortes = 0, min_dif = 1000000, con_c = 0, fallas_con_1 = 0;

static inline ll c2(ll x) { return x * (x - 1) / 2; }

static void corre() {
    int J = 0;
    for (int m = mmax; m >= 2; m--) if (cnt[m]) { J = m - 1; break; }
    if (J < 2 || J > K - 2 || J > k - 1) return;
    tot++;
    vector<ll> beta(J + 2, 0), nu(J + 2, 0);
    for (int i = J; i >= 1; i--) beta[i] = beta[i + 1] + cnt[i + 1];
    for (int i = J; i >= 1; i--) nu[i] = nu[i + 1] + beta[i];
    bool h1 = true;
    for (int i = 1; i <= J; i++) if (nu[i] - k > c2(beta[i]) - (ll)i * beta[i]) { h1 = false; break; }
    static vector<int> libres;
    libres.clear();
    for (int i = 0; i < K; i++) libres.push_back(k);
    for (int L = k - 1; L >= 1; L--) libres.push_back(L);
    int p = J;
    vector<int> cc(J + 2, 0);
    while (true) {
        bool alguna = false;
        for (int i = 1; i <= J; i++) if (nu[i] > 0) { alguna = true; break; }
        if (!alguna) break;
        for (int i = 2; i <= p; i++) if (nu[i] > 0) {
            ll d = nu[i - 1] - nu[i];
            if (cc[i] > 0) { con_c++; if (d < min_dif) min_dif = d; }
            if (d <= 0) {
                fallas++;
                if (h1) fallas_con_1++;
                if (fallas <= 5) {
                    printf("FALLA: K=%d k=%d nivel=%d rectas:", K, k, i);
                    for (int m = mmax; m >= 2; m--) for (int t = 0; t < cnt[m]; t++) printf(" %d", m);
                    printf(" | (1) vale: %d\n", (int)h1);
                }
                return;
            }
        }
        if ((int)libres.size() <= p) { cortes++; return; }
        int fp = libres[p];
        int q = 0;
        while (q < p) {
            int u = min(k, fp + p - (q + 1));
            if (nu[q + 1] >= u) q++; else break;
        }
        if (q > 0) {
            for (int i = 1; i <= q; i++) {
                int u = min(k, fp + p - i);
                if (i >= 2 && u < k) cc[i]++;
                nu[i] -= u;
            }
            libres.erase(libres.begin(), libres.begin() + q + 1);
        }
        for (int i = q + 1; i <= p; i++) {
            ll v = nu[i];
            if (v == 0) continue;
            for (int rep = 0; rep < (i == 1 ? 2 : 1); rep++) {
                int lo = 0, hi = (int)libres.size();
                while (lo < hi) { int mid = (lo + hi) / 2; if (libres[mid] >= v) lo = mid + 1; else hi = mid; }
                if (lo == 0) { cortes++; return; }
                libres.erase(libres.begin() + lo - 1);
            }
            nu[i] = 0;
        }
        p = q;
    }
}

static void rec(int m, int quedan) {
    if (m < 2) { corre(); return; }
    for (int c = 0; c <= quedan; c++) {
        cnt[m] = c;
        rec(m - 1, quedan - c);
    }
    cnt[m] = 0;
}

int main(int argc, char** argv) {
    int kmax = atoi(argv[1]);
    LMAX = atoi(argv[2]);
    int dk = atoi(argv[3]);
    for (k = 3; k <= kmax; k++)
        for (int M = 3; M <= k; M++)          // M = mayor m permitido = J + 1 como tope
            for (K = M + 1; K <= M + 1 + dk; K++) {
                mmax = M;
                // fuerza al menos una recta con m = M para no repetir datos
                for (int c = 1; c <= LMAX; c++) {
                    cnt[M] = c;
                    rec(M - 1, LMAX - c);
                }
                cnt[M] = 0;
            }
    printf("k <= %d, hasta %d rectas, K <= J+2+%d | datos: %lld | fallas de la conclusion del Lema 3: %lld (con (1): %lld) | cortes por falta de filas: %lld\n",
           kmax, LMAX, dk, tot, fallas, fallas_con_1, cortes);
    printf("inicios de ronda con c >= 1 y nu_i > 0: %lld | menor diferencia nu_(i-1) - nu_i ahi: %lld\n", con_c, min_dif);
    return 0;
}
