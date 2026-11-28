// Reconstrucción explícita del ideal de cada tipo de pila del certificado.
// Para cada tipo toma el primer representante que lo usa (orden lexicográfico).
// Prueba dos vectores de pesos del cono de ese orden:
//   interior: a(orden[i]) = m - i (estricto);  borde: todos los pesos 1.
// Para cada vector arma Γ en una grilla, y comprueba:
//   cierre por divisores, pureza (maximales de grado n-3) y cuenta por grado.
// La cuenta se compara con h, calculado desde la definición de Tutte:
//   T_N(1,x) = sum sobre A generador de (x-1)^(|A|-3),
//   agrupado por soporte: (x-1)^(-3) * sum_S prod_(p en S) (x^(a_p) - 1).
// h_N(y) = y^(n-3) T_N(1,1/y).
// Uso: ./gamma m prefijo_cert partes [vpartes vparte]
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <string>
#include <vector>
using namespace std;
// Ancho del índice de tipo. Por defecto 16 bits; -DIDX32 usa 32 bits.
#ifdef IDX32
typedef uint32_t IDXT;
#else
typedef uint16_t IDXT;
#endif
static const IDXT SIN_TIPO = (IDXT)-1;
typedef long long ll;
static int m;

static vector<ll> hDefinicion(const vector<int> &todas, const vector<int> &a) {
    int n = 0;
    for (int x : a) n += x;
    vector<ll> S(n + 1, 0);  // sum_S prod (x^a - 1), en potencias de x
    for (int X = 1; X < (1 << m); X++) {
        if (__builtin_popcount(X) < 3) continue;
        bool col = false;
        for (int H : todas) if ((X & ~H) == 0) col = true;
        if (col) continue;
        vector<ll> P(1, 1);
        for (int p = 0; p < m; p++)
            if (X >> p & 1) {
                vector<ll> Q(P.size() + a[p], 0);
                for (size_t i = 0; i < P.size(); i++) { Q[i + a[p]] += P[i]; Q[i] -= P[i]; }
                P = Q;
            }
        for (size_t i = 0; i < P.size(); i++) S[i] += P[i];
    }
    // dividir tres veces por (x - 1)
    for (int r = 0; r < 3; r++) {
        int d = S.size() - 1;
        vector<ll> q(d, 0);
        ll acc = 0;
        for (int i = d; i >= 1; i--) { acc = S[i] + acc; q[i - 1] = acc; }
        if (S[0] + acc != 0) { fprintf(stderr, "division no exacta\n"); exit(1); }
        S = q;
    }
    // S = T(1,x), grado n-3. h_i = coeficiente de x^(n-3-i).
    vector<ll> h(n - 2, 0);
    for (int i = 0; i <= n - 3; i++) h[i] = (n - 3 - i < (int)S.size()) ? S[n - 3 - i] : 0;
    return h;
}

struct Etapa { int j; vector<int> cl; };

static string controlGamma(const vector<Etapa> &T, const vector<int> &a, const vector<ll> &h) {
    int n = 0;
    for (int x : a) n += x;
    int D = n + 1;
    vector<char> G((size_t)D * D * D, 0);
    auto at = [&](int u, int v, int z) -> char & { return G[((size_t)u * D + v) * D + z]; };
    int c = 0;
    for (auto &e : T) {
        vector<int> w;
        for (int X : e.cl) { int s = 0; for (int p = 0; p < m; p++) if (X >> p & 1) s += a[p]; w.push_back(s); }
        int W = 0;
        for (int x : w) W += x;
        int l = 0;
        for (size_t i = 0; i + 1 < w.size(); i++) {
            l += w[i];
            for (int u = 0; u < W - l; u++)
                for (int v = 0; v < l; v++)
                    for (int z = c; z < c + a[e.j]; z++) at(u, v, z) = 1;
        }
        c += a[e.j];
    }
    vector<ll> cuenta(n - 2, 0);
    for (int u = 0; u < D; u++)
        for (int v = 0; v < D; v++)
            for (int z = 0; z < D; z++) {
                if (!at(u, v, z)) continue;
                if (u + v + z > n - 3) return "grado excedido";
                cuenta[u + v + z]++;
                if ((u && !at(u - 1, v, z)) || (v && !at(u, v - 1, z)) || (z && !at(u, v, z - 1))) return "no es ideal";
                bool maximal = !(u + 1 < D && at(u + 1, v, z)) && !(v + 1 < D && at(u, v + 1, z)) && !(z + 1 < D && at(u, v, z + 1));
                if (maximal && u + v + z != n - 3) return "no es puro";
            }
    if (cuenta != h) return "h distinto";
    return "";
}

static ll codigo(const vector<int> &s) {
    ll r = 0;
    for (int i = 0; i < m; i++) {
        int c = 0;
        for (int k = i + 1; k < m; k++) if (s[k] < s[i]) c++;
        r = r * (m - i) + c;
    }
    return r;
}

int main(int argc, char **argv) {
    m = atoi(argv[1]);
    string pref = argv[2];
    int partes = atoi(argv[3]);
    int vpartes = argc > 4 ? atoi(argv[4]) : 1, vparte = argc > 5 ? atoi(argv[5]) : 0;
    map<int, vector<vector<Etapa>>> tipos;
    map<int, vector<IDXT>> usos;
    for (int p = 0; p < partes; p++) {
        string base = partes == 1 ? pref : pref + "_p" + to_string(p);
        FILE *ft = fopen((base + ".tipos").c_str(), "r");
        FILE *fi = fopen((base + ".idx").c_str(), "rb");
        char w[32];
        int id;
        size_t aut, nt;
        ll reps;
        while (fscanf(ft, "%31s %d %*s %zu %*s %lld %*s %zu", w, &id, &aut, &reps, &nt) == 5) {
            vector<vector<Etapa>> L(nt);
            for (auto &T : L) {
                int ns;
                fscanf(ft, "%d", &ns);
                T.resize(ns);
                for (auto &e : T) {
                    int d;
                    fscanf(ft, "%d %d", &e.j, &d);
                    e.cl.resize(d);
                    for (auto &x : e.cl) fscanf(ft, "%d", &x);
                }
            }
            tipos[id] = L;
        }
        uint32_t hdr[2];
        while (fread(hdr, 4, 2, fi) == 2) {
            vector<IDXT> u(hdr[1]);
            fread(u.data(), sizeof(IDXT), hdr[1], fi);
            usos[hdr[0]] = u;
        }
        fclose(ft);
        fclose(fi);
    }
    char nom[64];
    snprintf(nom, sizeof nom, "catalogo_%d.txt", m);
    FILE *f = fopen(nom, "r");
    ll a_, k;
    int idx = -1;
    ll ok = 0, mal = 0, sinUso = 0;
    ll F = 1;
    for (int i = 2; i <= m; i++) F *= i;
    while (fscanf(f, "%lld %lld", &a_, &k) == 2) {
        vector<int> larg(k);
        for (auto &x : larg) fscanf(f, "%d", &x);
        if (k == 1 && larg[0] == (1 << m) - 1) continue;
        idx++;
        if (!tipos.count(idx) || idx % vpartes != vparte) continue;
        vector<int> todas = larg;
        for (int x = 0; x < m; x++)
            for (int y = x + 1; y < m; y++) {
                bool c = false;
                for (int H : larg) if ((H >> x & 1) && (H >> y & 1)) c = true;
                if (!c) todas.push_back(1 << x | 1 << y);
            }
        vector<char> esR(1 << m, 0);
        for (int H : todas) esR[H] = 1;
        vector<vector<int>> aut;
        vector<int> s(m);
        for (int i = 0; i < m; i++) s[i] = i;
        do {
            bool e = true;
            for (int H : larg) {
                int G = 0;
                for (int p = 0; p < m; p++) if (H >> p & 1) G |= 1 << s[p];
                if (!esR[G]) { e = false; break; }
            }
            if (e) aut.push_back(s);
        } while (next_permutation(s.begin(), s.end()));
        auto &TL = tipos[idx];
        auto &U = usos[idx];
        vector<char> visto(TL.size(), 0), marca(F, 0);
        vector<int> uno(m, 1);
        vector<ll> hUno = hDefinicion(todas, uno);
        size_t pos = 0;
        for (int i = 0; i < m; i++) s[i] = i;
        do {
            ll c = codigo(s);
            if (marca[c]) continue;
            for (auto &g : aut) {
                vector<int> t(m);
                for (int i = 0; i < m; i++) t[i] = g[s[i]];
                marca[codigo(t)] = 1;
            }
            IDXT t = U[pos++];
            if (t >= TL.size() || visto[t]) continue;
            visto[t] = 1;
            vector<int> a(m);
            for (int i = 0; i < m; i++) a[s[i]] = m - i;
            vector<ll> h = hDefinicion(todas, a);
            string e1 = controlGamma(TL[t], a, h);
            string e2 = controlGamma(TL[t], uno, hUno);
            if (e1.empty() && e2.empty()) ok++;
            else { mal++; printf("FALLA espacio %d tipo %d: %s / %s\n", idx, t, e1.c_str(), e2.c_str()); }
        } while (next_permutation(s.begin(), s.end()));
        for (size_t t = 0; t < TL.size(); t++) if (!visto[t]) sinUso++;
    }
    printf("m %d parte %d/%d tipos_reconstruidos %lld fallas %lld tipos_sin_uso %lld\n", m, vparte, vpartes, ok, mal, sinUso);
    return 0;
}
