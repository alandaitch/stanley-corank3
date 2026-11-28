// Genera los espacios lineales de 1 a MMAX puntos, salvo isomorfismo.
// Método: agregar un punto a cada espacio de m-1 puntos.
// Las rectas por el punto nuevo extienden rectas viejas disjuntas.
// Forma canónica: mínimo lexicográfico de las rectas largas ordenadas.
// Salida: catalogo_<m>.txt con "aut k mascaras..." por espacio.
// Uso: ./generar MMAX
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <map>
#include <set>
#include <vector>
using namespace std;
typedef vector<int> VI;

static int popc(int x) { return __builtin_popcount(x); }

// Todas las rectas (tamaño >= 2) a partir de las rectas largas.
static VI todas(int m, const VI &largas) {
    VI L = largas;
    for (int a = 0; a < m; a++)
        for (int b = a + 1; b < m; b++) {
            bool cub = false;
            for (int H : largas) if ((H >> a & 1) && (H >> b & 1)) cub = true;
            if (!cub) L.push_back((1 << a) | (1 << b));
        }
    return L;
}

// Refinamiento de colores por rectas.
static VI colores(int m, const VI &L) {
    VI col(m, 0);
    {
        vector<VI> sig(m);
        for (int p = 0; p < m; p++) {
            for (int H : L) if (H >> p & 1) sig[p].push_back(popc(H));
            sort(sig[p].begin(), sig[p].end());
        }
        vector<VI> u = sig;
        sort(u.begin(), u.end());
        u.erase(unique(u.begin(), u.end()), u.end());
        for (int p = 0; p < m; p++) col[p] = lower_bound(u.begin(), u.end(), sig[p]) - u.begin();
    }
    int nc = *max_element(col.begin(), col.end()) + 1;
    while (true) {
        vector<vector<VI>> sig(m);
        for (int p = 0; p < m; p++) {
            vector<VI> s;
            s.push_back(VI{col[p]});
            for (int H : L)
                if (H >> p & 1) {
                    VI c;
                    for (int q = 0; q < m; q++) if (q != p && (H >> q & 1)) c.push_back(col[q]);
                    sort(c.begin(), c.end());
                    s.push_back(c);
                }
            sort(s.begin() + 1, s.end());
            sig[p] = s;
        }
        vector<vector<VI>> u = sig;
        sort(u.begin(), u.end());
        u.erase(unique(u.begin(), u.end()), u.end());
        VI nw(m);
        for (int p = 0; p < m; p++) nw[p] = lower_bound(u.begin(), u.end(), sig[p]) - u.begin();
        int nn = (int)u.size();
        col = nw;
        if (nn == nc) break;
        nc = nn;
    }
    return col;
}

struct Canon {
    int m;
    VI largas;
    vector<VI> celdas;  // puntos de cada celda, en orden de color
    VI perm;            // perm[p] = etiqueta nueva
    VI mejor;
    long long aut;
    void eval() {
        VI v;
        for (int H : largas) {
            int G = 0;
            for (int p = 0; p < m; p++) if (H >> p & 1) G |= 1 << perm[p];
            v.push_back(G);
        }
        sort(v.begin(), v.end());
        if (v < mejor) { mejor = v; aut = 1; }
        else if (v == mejor) aut++;
    }
    void rec(int c, int base) {
        if (c == (int)celdas.size()) { eval(); return; }
        VI pts = celdas[c];
        sort(pts.begin(), pts.end());
        do {
            for (size_t i = 0; i < pts.size(); i++) perm[pts[i]] = base + i;
            rec(c + 1, base + pts.size());
        } while (next_permutation(pts.begin(), pts.end()));
    }
};

static pair<VI, long long> canonica(int m, const VI &largas) {
    VI L = todas(m, largas);
    VI col = colores(m, L);
    int nc = *max_element(col.begin(), col.end()) + 1;
    Canon C;
    C.m = m;
    C.largas = largas;
    C.celdas.assign(nc, VI());
    for (int p = 0; p < m; p++) C.celdas[col[p]].push_back(p);
    C.perm.assign(m, 0);
    C.aut = 0;
    if (largas.empty()) {
        // sin rectas largas: el grupo es simétrico
        long long f = 1;
        for (int i = 2; i <= m; i++) f *= i;
        return {VI(), f};
    }
    C.mejor = VI(largas.size(), 1 << 30);
    C.rec(0, 0);
    return {C.mejor, C.aut};
}

int main(int argc, char **argv) {
    if (argc > 1 && string(argv[1]) == "canon") {
        // Lee "m k mascaras..." por línea. Escribe la forma canónica.
        int m, k;
        while (scanf("%d %d", &m, &k) == 2) {
            VI larg(k);
            for (int i = 0; i < k; i++) scanf("%d", &larg[i]);
            auto cf = canonica(m, larg);
            printf("%d %lld %zu", m, cf.second, cf.first.size());
            for (int H : cf.first) printf(" %d", H);
            printf("\n");
        }
        return 0;
    }
    int MMAX = atoi(argv[1]);
    // m = 2: una recta {0,1}, sin rectas largas.
    vector<VI> prev = {VI()};
    vector<long long> prevaut = {2};
    for (int m = 3; m <= MMAX; m++) {
        map<VI, long long> nuevo;
        for (size_t s = 0; s < prev.size(); s++) {
            int mv = m - 1;
            VI L = todas(mv, prev[s]);
            // conjuntos de rectas disjuntas dos a dos
            struct R {
                static void go(int i, int uni, const VI &L, VI &sel, const VI &viejas, int mv, map<VI, long long> &out) {
                    if (i == (int)L.size()) {
                        int p = mv;
                        VI larg;
                        // rectas largas viejas, extendidas si están elegidas
                        set<int> ss(sel.begin(), sel.end());
                        for (int H : viejas) larg.push_back(ss.count(H) ? (H | (1 << p)) : H);
                        for (int H : sel) if (popc(H) == 2) larg.push_back(H | (1 << p));
                        sort(larg.begin(), larg.end());
                        auto cf = canonica(mv + 1, larg);
                        out[cf.first] = cf.second;
                        return;
                    }
                    go(i + 1, uni, L, sel, viejas, mv, out);
                    if (!(L[i] & uni)) {
                        sel.push_back(L[i]);
                        go(i + 1, uni | L[i], L, sel, viejas, mv, out);
                        sel.pop_back();
                    }
                }
            };
            VI sel;
            R::go(0, 0, L, sel, prev[s], mv, nuevo);
        }
        // salida
        char nom[64];
        sprintf(nom, "catalogo_%d.txt", m);
        FILE *f = fopen(nom, "w");
        long long fact = 1;
        for (int i = 2; i <= m; i++) fact *= i;
        long long etiq = 0, etiq3 = 0;
        long long rango3 = 0;
        prev.clear();
        prevaut.clear();
        for (auto &kv : nuevo) {
            if (fact % kv.second) { fprintf(stderr, "aut no divide\n"); return 1; }
            etiq += fact / kv.second;
            bool trivial = (kv.first.size() == 1 && kv.first[0] == (1 << m) - 1);
            if (!trivial) { rango3++; etiq3 += fact / kv.second; }
            fprintf(f, "%lld %zu", kv.second, kv.first.size());
            for (int H : kv.first) fprintf(f, " %d", H);
            fprintf(f, "\n");
            prev.push_back(kv.first);
            prevaut.push_back(kv.second);
        }
        fclose(f);
        printf("m %d espacios %zu rango3 %lld etiquetados %lld etiquetados_rango3 %lld\n", m, nuevo.size(), rango3, etiq, etiq3);
        fflush(stdout);
    }
    return 0;
}
