// Segundo motor de D' (informe, seccion 2), en C++. Revisor adversario del Teorema A.
// Recorre todos los datos (K, k, m_L) con area <= AMAX, (F1) y (F3).
// Para cada dato con (2) corre D' y verifica las cadenas: niveles sin saltos, (E1), (E2), filas suficientes y (E3).
// Clasifica por (1) y por la cota de vida del Lema 3.
// Uso: ./dprima_exh AMAX [PARTE TOTAL]   (PARTE y TOTAL reparten los pares (K,k) entre procesos)
// Compilar: g++ -O2 -std=c++17 -o dprima_exh dprima_exh.cpp
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
typedef long long ll;

static int K, k, n, mmax;
static ll A;
static int cnt[512];
static ll tot = 0, con2 = 0, con12 = 0, conmin = 0, falla12 = 0, fallamin = 0, fallaotra = 0, rondas = 0;
static ll fuera_fp = 0, igual2 = 0;
static unsigned long long digest = 0, hloc = 0;

static inline ll c2(ll x) { return x * (x - 1) / 2; }

// Devuelve 0 si D' termina bien con cadenas validas. 1 = falta f_p. 2 = salida sin fila. 3 = cadenas invalidas.
static int corre(int J, const vector<ll>& R) {
    static vector<int> libres;
    libres.clear();
    for (int i = 0; i < K; i++) libres.push_back(k);
    for (int L = k - 1; L >= 1; L--) libres.push_back(L);
    vector<ll> nu(R);
    vector<int> cuenta(k + 2, 0);       // para (E3): filas pedidas por etiqueta
    hloc = 0;
    int p = J;
    bool mal = false;
    while (true) {
        bool alguna = false;
        for (int i = 1; i <= J; i++) if (nu[i] > 0) { alguna = true; break; }
        if (!alguna) break;
        rondas++;
        if ((int)libres.size() <= p) return 1;
        int fp = libres[p];
        int q = 0;
        // ofertas u_i = min(k, fp + p - i)
        while (q < p) {
            int u = min(k, fp + p - (q + 1));
            if (nu[q + 1] >= u) q++; else break;
        }
        ll previa = -1;                  // etiqueta anterior de la cadena
        int nivel_esperado = 1;
        if (q > 0) {
            for (int i = 1; i <= q; i++) {
                int u = min(k, fp + p - i);
                if (u > libres[i] || (i == 1 && u > libres[0])) mal = true;   // fila insuficiente
                if (previa >= 0 && !(previa > u || (previa == k && u == k))) mal = true;
                previa = u;
                nu[i] -= u;
                cuenta[u] += (i == 1) ? 2 : 1;
                hloc = hloc * 1000003ULL + (unsigned long long)u;
            }
            nivel_esperado = q + 1;
            libres.erase(libres.begin(), libres.begin() + q + 1);
        }
        for (int i = q + 1; i <= p; i++) {
            ll v = nu[i];
            if (v == 0) continue;
            if (i != nivel_esperado) mal = true;                 // salto de nivel en la cadena
            nivel_esperado = i + 1;
            if (previa >= 0 && !(previa > v)) mal = true;        // v < k siempre aca
            previa = v;
            for (int rep = 0; rep < (i == 1 ? 2 : 1); rep++) {
                // menor fila libre >= v: la lista es decreciente
                int lo = 0, hi = (int)libres.size();
                while (lo < hi) { int mid = (lo + hi) / 2; if (libres[mid] >= v) lo = mid + 1; else hi = mid; }
                if (lo == 0) return 2;
                libres.erase(libres.begin() + lo - 1);
            }
            cuenta[v] += (i == 1) ? 2 : 1;
            hloc = hloc * 1000003ULL + (unsigned long long)v;
            nu[i] = 0;
        }
        hloc = hloc * 1000003ULL + 7ULL;
        p = q;
    }
    // (E3) por conteo
    ll acc = 0;
    for (int s = k; s >= 1; s--) { acc += cuenta[s]; if (acc > n - s) mal = true; }
    return mal ? 3 : 0;
}

static void procesa(int nbig, ll resto) {
    int J = 0;
    for (int m = mmax; m >= 2; m--) if (cnt[m]) { J = m - 1; break; }
    tot++;
    vector<ll> beta(J + 2, 0), R(J + 2, 0);
    for (int i = J; i >= 1; i--) beta[i] = beta[i + 1] + cnt[i + 1];
    for (int i = J; i >= 1; i--) R[i] = R[i + 1] + beta[i];
    ll b = nbig + resto;
    ll umbral = k / 2 + c2(J) + J;
    bool h2 = b >= umbral;
    bool h1 = true, hmin = true;
    for (int i = 1; i <= J; i++) if (R[i] - k > c2(beta[i]) - (ll)i * beta[i]) { h1 = false; break; }
    for (int i = 2; i <= J; i++) {
        ll c = 0;
        while (k + (c + 1) + (ll)(i + 1) * c2(c + 1) <= R[i]) c++;
        if (c >= beta[i - 1]) { hmin = false; break; }
    }
    if (h1 && !hmin) { printf("CONTRA: (1) no implica la cota de vida K=%d k=%d\n", K, k); }
    if (!h2) {
        // fuera de (2): solo cuenta las fallas por falta de f_p
        int r0 = corre(J, R);
        if (r0 == 1) fuera_fp++;
        digest += (r0 == 0) ? hloc : 1000ULL + r0;
        return;
    }
    con2++;
    if (h1) { con12++; if (b == umbral) igual2++; }
    if (hmin) conmin++;
    int r = corre(J, R);
    digest += (r == 0) ? hloc : 1000ULL + r;
    if (r != 0) {
        if (h1) falla12++;
        if (hmin) fallamin++;
        if (!h1 && !hmin) fallaotra++;
        if (h1 || hmin) {
            printf("CONTRA: D' falla (%d) con K=%d k=%d rectas:", r, K, k);
            for (int m = mmax; m >= 2; m--) for (int t = 0; t < cnt[m]; t++) printf(" %d", m);
            printf("\n");
        }
    }
}

static void rec(int m, ll resto, int nbig) {
    if (m < 2) { if (nbig) procesa(nbig, resto); return; }
    ll t = (ll)m * (m + 1) / 2;
    for (int c = 0; c * t <= resto; c++) {
        cnt[m] = c;
        rec(m - 1, resto - c * t, nbig + c);
    }
    cnt[m] = 0;
}

int main(int argc, char** argv) {
    int amax = atoi(argv[1]);
    int parte = argc > 3 ? atoi(argv[2]) : 0, total = argc > 3 ? atoi(argv[3]) : 1;
    int idx = 0;
    for (k = 2; k < amax; k++)
        for (K = 3; K < amax; K++) {
            A = (ll)K * k + c2(k);
            if (A > amax) continue;
            if ((idx++) % total != parte) continue;
            n = K + k;
            mmax = min(K - 1, k);
            rec(mmax, A, 0);
        }
    printf("area <= %d parte %d/%d | datos con (F1),(F3): %lld | con (2): %lld | con (1) y (2): %lld (igualdad en (2): %lld) | con cota de vida y (2): %lld\n",
           amax, parte, total, tot, con2, con12, igual2, conmin);
    printf("fallas con (1) y (2): %lld | fallas con cota de vida y (2): %lld | fallas con (2) sola: %lld | sin (2), falta f_p: %lld | rondas: %lld | huella: %llu\n",
           falla12, fallamin, fallaotra, fuera_fp, rondas, digest);
    return 0;
}
