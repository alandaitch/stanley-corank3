// cruce10.cpp -- revisor independiente: cruce del programa rapido con fuerza bruta literal en ventanas grandes.
// Para una ventana dada: toda C (o solo las C con la letra c-3 entre p y h, si filtro=1),
// toda B y toda E, con la definicion literal de servir (todo prefijo contra todo prefijo).
// "Viva" se calcula por fuerza bruta la primera vez que una B aparece como continuacion.
// Uso: ./cruce10 c p2 p1 p0 filtro
#include "rev.h"

struct Rec { u32 P[14]; int nP; };
static Pairs parsePairs(const char* s) {
    Pairs P; if (!strcmp(s, "-")) return P;
    const char* q = s;
    while (*q) { int a, b, n = 0; if (sscanf(q, "%d,%d%n", &a, &b, &n) != 2) { fprintf(stderr, "parejas mal escritas\n"); exit(1); } P.push_back({a, b}); q += n; if (*q == ';') q++; }
    return P;
}
static vector<Rec> allPrefixes(const Word& W, vector<vector<int>>* ords = nullptr) {
    vector<Rec> out; vector<int> o(W.nb()); for (int i = 0; i < W.nb(); i++) o[i] = i;
    do {
        Rec R; R.nP = 0; u32 mk = 0; R.P[R.nP++] = 0;
        for (int k = 0; k < W.nb(); k++) { mk |= W.blk[o[k]]; R.P[R.nP++] = mk; }
        out.push_back(R); if (ords) ords->push_back(o);
    } while (next_permutation(o.begin(), o.end()));
    return out;
}
// transicion literal: cada prefijo viejo tiene un servidor entre los prefijos nuevos
static inline bool trans(const Rec& D, const Rec& E, int g) {
    for (int a = 0; a < D.nP; a++) {
        u32 P = D.P[a]; bool ok = false;
        for (int b = 0; b < E.nP && !ok; b++) {
            u32 V = E.P[b];
            if ((pc(V) == pc(P) && gale(P, V)) || (pc(V) == pc(P) + 1 && gale(V, P | (1u << g)))) ok = true;
        }
        if (!ok) return false;
    }
    return true;
}
int main(int argc, char** argv) {
    if (argc < 6) { fprintf(stderr, "cruce10 c p2 p1 p0 filtro\n"); return 1; }
    int c = atoi(argv[1]); Pairs p2 = parsePairs(argv[2]), p1 = parsePairs(argv[3]), p0 = parsePairs(argv[4]); int filtro = atoi(argv[5]);
    Word WC(c - 2, p2), WB(c - 1, p1), WE(c, p0);
    int m = c - 3, n = c - 2, g = c - 1;
    int p = -1, h = -1;
    for (auto& q : p1) if (!(q.first == m && q.second == n)) { p = q.first; h = q.second; }
    vector<vector<int>> ordC;
    vector<Rec> PC = allPrefixes(WC, &ordC), PB = allPrefixes(WB), PE = allPrefixes(WE);
    vector<int8_t> alive(PB.size(), -1);
    Engine eng; Oracle orc; orc.init(WB, WE);
    long nC = 0, dif = 0, cls[3] = {0}, aliveComputed = 0;
    for (size_t ci = 0; ci < PC.size(); ci++) {
        int pos[32]; blockPos(WC, ordC[ci].data(), pos);
        if (filtro && !between(pos, m, p, h)) continue;
        bool cont = false, chain = false;
        for (size_t bi = 0; bi < PB.size() && !chain; bi++) {
            if (!trans(PC[ci], PB[bi], n)) continue;
            cont = true;
            if (alive[bi] < 0) {
                bool al = false;
                for (size_t ei = 0; ei < PE.size() && !al; ei++) if (trans(PB[bi], PE[ei], g)) al = true;
                alive[bi] = al; aliveComputed++;
            }
            if (alive[bi]) chain = true;
        }
        int bruto = chain ? 0 : (cont ? 1 : 2);
        int rapido = classify(WC, ordC[ci].data(), WB, orc, eng);
        nC++; cls[bruto]++;
        if (bruto != rapido) { dif++; if (dif < 10) printf("DIFIERE C=%s bruto=%d rapido=%d\n", dispStr(WC, ordC[ci].data()).c_str(), bruto, rapido); }
    }
    printf("cruce10 c=%d W2=%s W1=%s W0=%s filtro=%d: C=%ld cadena=%ld falla=%ld sincont=%ld | B con 'viva' por fuerza bruta=%ld | diferencias con el programa rapido=%ld | cpu=%.1fs\n", c, pairsStr(p2).c_str(), pairsStr(p1).c_str(), pairsStr(p0).c_str(), filtro, nC, cls[0], cls[1], cls[2], aliveComputed, dif, cpuSec());
    return dif ? 1 : 0;
}
