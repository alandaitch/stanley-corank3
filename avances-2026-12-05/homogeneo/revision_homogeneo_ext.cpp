// Revisión propia: extensiones de representantes de K-1 puntos a K puntos.
// Para cada patrón extendido busca (sigma, omega) con (E1) por la definición,
// sin y con cada primer punto obligado. Compilar con -DK=7 (o 6 para el control cruzado).
// Uso: ./ext reps_{K-1}.txt hilos
#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <string>
#include <thread>
#include <atomic>
#include <mutex>
#include <algorithm>
#include <unordered_set>
#include <cstdint>
#include <cstdio>
using namespace std;
#ifndef K
#define K 7
#endif
static const int NP = K * (K - 1) / 2;
static int PA[NP], PB[NP], PID[K][K];

struct Pat { int m; int place[NP]; };

static vector<vector<int>> SIGMAS_ALL;            // todas las permutaciones, orden mezclado
static vector<vector<int>> SIGMAS_FIRST[K];       // por primer punto

struct Solver {
    int m; uint16_t S[NP]; int cnt[K + 2]; uint32_t full; unordered_set<uint32_t> failed; int order[NP]; int depth;
    bool dfs(uint32_t mask) {
        if (mask == full) return true;
        if (failed.count(mask)) return false;
        for (int u = 0; u < m; u++) {
            if ((mask >> u) & 1) continue;
            for (int s = 1; s < K; s++) if ((S[u] >> s) & 1) cnt[s]++;
            bool ok = true;
            for (int s = 1; s < K; s++) { int d = cnt[s] - cnt[s + 1]; if (d < 0 || d > 1) { ok = false; break; } }
            if (ok) {
                order[depth++] = u;
                if (dfs(mask | (1u << u))) return true;
                depth--;
            }
            for (int s = 1; s < K; s++) if ((S[u] >> s) & 1) cnt[s]--;
        }
        failed.insert(mask);
        return false;
    }
    bool run(const Pat& p, const int* sigma) {
        int pos[K]; for (int i = 0; i < K; i++) pos[sigma[i]] = i;
        m = p.m; for (int u = 0; u < m; u++) S[u] = 0;
        for (int e = 0; e < NP; e++) { int s = min(pos[PA[e]], pos[PB[e]]) + 1; S[p.place[e]] |= (1 << s); }
        for (int s = 0; s < K + 2; s++) cnt[s] = 0;
        full = (m == 32) ? 0xffffffffu : ((1u << m) - 1); failed.clear(); depth = 0;
        return dfs(0);
    }
};

// control por la definición: conjuntos T_s y restas de cardinales sobre segmentos iniciales
static bool check_def(const Pat& p, const int* sigma, const int* order) {
    int pos[K]; for (int i = 0; i < K; i++) pos[sigma[i]] = i;
    uint32_t T[K + 2]; for (int s = 0; s < K + 2; s++) T[s] = 0;
    for (int e = 0; e < NP; e++) {
        int s = min(pos[PA[e]], pos[PB[e]]) + 1;
        if ((T[s] >> p.place[e]) & 1) return false;
        T[s] |= 1u << p.place[e];
    }
    for (int s = 1; s <= K; s++) if (__builtin_popcount(T[s]) != K - s) return false;
    uint32_t P = 0;
    for (int j = 0; j <= p.m; j++) {
        if (j > 0) P |= 1u << order[j - 1];
        for (int s = 1; s < K; s++) {
            int d = __builtin_popcount(T[s] & P) - __builtin_popcount(T[s + 1] & P);
            if (d < 0 || d > 1) return false;
        }
    }
    if (P != ((1u << p.m) - 1)) return false;
    return true;
}

struct Stats {
    long long ext = 0, libre_sin = 0, verif_fallas = 0, tries_sum = 0, tries_max = 0, ftries_sum = 0, ftries_max = 0;
    long long first_sin[K]; long long casos_first = 0;
    Stats() { for (int i = 0; i < K; i++) first_sin[i] = 0; }
};
static mutex MX;
static vector<string> EJEMPLOS;
static vector<string> FALLAS;

struct Rep { vector<vector<pair<int,int>>> blocks; };

static void test_pattern(const Pat& p, Solver& sv, Stats& st, bool verbose_fail) {
    st.ext++;
    // libre
    long long t = 0; bool found = false;
    for (auto& sg : SIGMAS_ALL) {
        t++;
        if (sv.run(p, sg.data())) {
            found = true;
            if (!check_def(p, sg.data(), sv.order)) st.verif_fallas++;
            break;
        }
    }
    st.tries_sum += t; st.tries_max = max(st.tries_max, t);
    if (!found) { st.libre_sin++; }
    for (int v = 0; v < K; v++) {
        long long t2 = 0; bool f2 = false;
        for (auto& sg : SIGMAS_FIRST[v]) {
            t2++;
            if (sv.run(p, sg.data())) {
                f2 = true;
                if (sg[0] != v || !check_def(p, sg.data(), sv.order)) st.verif_fallas++;
                break;
            }
        }
        st.casos_first++;
        st.ftries_sum += t2; st.ftries_max = max(st.ftries_max, t2);
        if (!f2) {
            st.first_sin[v]++;
            lock_guard<mutex> g(MX);
            {
                ostringstream o; o << v << "|";
                for (int u = 0; u < p.m; u++) { if (u) o << ";"; bool f = true; for (int e = 0; e < NP; e++) if (p.place[e] == u) { if (!f) o << ","; f = false; o << PA[e] << PB[e]; } }
                FALLAS.push_back(o.str());
            }
            if (EJEMPLOS.size() < 10) {
                ostringstream o; o << "sin orden, primer punto " << v << ": ";
                for (int u = 0; u < p.m; u++) { o << "{"; bool f = true; for (int e = 0; e < NP; e++) if (p.place[e] == u) { if (!f) o << " "; f = false; o << PA[e] << PB[e]; } o << "} "; }
                EJEMPLOS.push_back(o.str());
            }
        }
    }
}

static void extend_rep(const Rep& r, Solver& sv, Stats& st) {
    int nb = r.blocks.size();
    vector<uint32_t> vm(nb, 0);
    Pat base; base.m = nb;
    for (int j = 0; j < nb; j++) for (auto& pr : r.blocks[j]) { vm[j] |= (1u << pr.first) | (1u << pr.second); base.place[PID[pr.first][pr.second]] = j; }
    int assign[K];
    // recursión sobre i = 0..K-2
    struct Rec {
        const vector<uint32_t>& vm; int nb; Pat base; Solver& sv; Stats& st; int assign[K];
        void go(int i, uint32_t used) {
            if (i == K - 1) {
                Pat p = base; int extra = 0;
                for (int ii = 0; ii < K - 1; ii++) {
                    int e = PID[ii][K - 1];
                    if (assign[ii] == -1) p.place[e] = nb + (extra++); else p.place[e] = assign[ii];
                }
                p.m = nb + extra;
                test_pattern(p, sv, st, false);
                return;
            }
            assign[i] = -1; go(i + 1, used);
            for (int j = 0; j < nb; j++) {
                if (!((used >> j) & 1) && !((vm[j] >> i) & 1)) { assign[i] = j; go(i + 1, used | (1u << j)); }
            }
        }
    } rec{vm, nb, base, sv, st, {0}};
    (void)assign;
    rec.go(0, 0);
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "uso: ext reps.txt hilos\n"); return 1; }
    int e = 0;
    for (int a = 0; a < K; a++) for (int b = a + 1; b < K; b++) { PA[e] = a; PB[e] = b; PID[a][b] = PID[b][a] = e; e++; }
    // permutaciones mezcladas con semilla fija
    {
        vector<int> p(K); for (int i = 0; i < K; i++) p[i] = i;
        do { SIGMAS_ALL.push_back(p); } while (next_permutation(p.begin(), p.end()));
        uint64_t x = 88172645463325252ULL;
        for (size_t i = SIGMAS_ALL.size() - 1; i > 0; i--) { x ^= x << 13; x ^= x >> 7; x ^= x << 17; size_t j = x % (i + 1); swap(SIGMAS_ALL[i], SIGMAS_ALL[j]); }
        for (auto& s : SIGMAS_ALL) SIGMAS_FIRST[s[0]].push_back(s);
    }
    vector<Rep> reps;
    { ifstream f(argv[1]); string line; while (getline(f, line)) { if (line.empty()) continue; Rep r; stringstream ss(line); string blk; while (getline(ss, blk, ';')) { vector<pair<int,int>> b; stringstream bs(blk); string pr; while (getline(bs, pr, ',')) b.push_back({pr[0]-'0', pr[1]-'0'}); r.blocks.push_back(b); } reps.push_back(r); } }
    int nt = atoi(argv[2]);
    printf("K=%d representantes=%zu hilos=%d permutaciones=%zu\n", K, reps.size(), nt, SIGMAS_ALL.size()); fflush(stdout);
    atomic<int> next(0); Stats tot; mutex mx2; atomic<int> done(0);
    auto work = [&]() {
        Solver* sv = new Solver(); Stats st;
        while (true) {
            int i = next++; if (i >= (int)reps.size()) break;
            extend_rep(reps[i], *sv, st);
            int d = ++done; if (d % 25 == 0) { printf("  representantes hechos: %d de %zu\n", d, reps.size()); fflush(stdout); }
        }
        lock_guard<mutex> g(mx2);
        tot.ext += st.ext; tot.libre_sin += st.libre_sin; tot.verif_fallas += st.verif_fallas; tot.tries_sum += st.tries_sum;
        tot.tries_max = max(tot.tries_max, st.tries_max); tot.ftries_sum += st.ftries_sum; tot.ftries_max = max(tot.ftries_max, st.ftries_max);
        tot.casos_first += st.casos_first; for (int v = 0; v < K; v++) tot.first_sin[v] += st.first_sin[v];
        delete sv;
    };
    vector<thread> th; for (int i = 0; i < nt; i++) th.emplace_back(work); for (auto& t : th) t.join();
    printf("K=%d extensiones probadas=%lld\n", K, tot.ext);
    printf("  sin primer punto obligado: sin orden=%lld; intentos de sigma promedio=%.3f maximo=%lld\n", tot.libre_sin, (double)tot.tries_sum / tot.ext, tot.tries_max);
    long long s = 0; for (int v = 0; v < K; v++) s += tot.first_sin[v];
    printf("  con primer punto obligado: casos=%lld sin orden=%lld (por punto:", tot.casos_first, s);
    for (int v = 0; v < K; v++) printf(" %lld", tot.first_sin[v]);
    printf("); intentos promedio=%.3f maximo=%lld\n", (double)tot.ftries_sum / tot.casos_first, tot.ftries_max);
    printf("  fallas del control por definicion sobre los ordenes hallados=%lld\n", tot.verif_fallas);
    for (auto& s2 : EJEMPLOS) printf("  EJEMPLO %s\n", s2.c_str());
    if (argc > 3) { ofstream o(argv[3]); for (auto& f : FALLAS) o << f << "\n"; }
    return 0;
}
