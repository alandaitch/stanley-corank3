// Busqueda COMPLETA de pilas de recta fija (revision independiente).
// Entrada (texto): por caso: id k np nplaces / a[0..np-1] / k filas de np enteros (lugar de la recta (sigma_i, q), -1 si q = i).
// Los puntos 0..k-1 son los de R; k..np-1 son los de L. Los lugares 0..nplaces-1 son los puntos de L y los lugares virtuales.
// Para cada orden sigma de R y cada orden omega de los lugares prueba el Lema 4 con la forma "nucleos" (poda exacta).
// Salida: "id FOUND nodos sigma... | omega..." o "id NONE nodos".
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
typedef long long ll;
static int k, np, npl;
static vector<ll> a;
static vector<vector<int>> placeOf;
static ll nodes, maxnodes = 4000000000LL;
struct S {
    int m; vector<vector<ll>> W; vector<ll> M, delta; vector<int> cls, used, order, ids;
    vector<vector<ll>> pre, clo, chi;
    bool dfs(int j) {
        if (j == m) return true;
        for (int idx = 0; idx < m; idx++) {
            if (used[idx]) continue;
            bool skip = false;
            for (int q = 0; q < idx; q++) if (!used[q] && cls[q] == cls[idx]) { skip = true; break; }
            if (skip) continue;
            if (++nodes > maxnodes) return false;
            for (int s = 0; s < k; s++) pre[s][j + 1] = pre[s][j] + W[s][idx];
            bool ok = true;
            for (int s = 0; s + 1 < k && ok; s++) {
                ll lo = pre[s][j] + 1, hi = pre[s][j] + W[s][idx] - delta[s] - 1; clo[s][j] = lo; chi[s][j] = hi;
                if (lo <= hi) for (int i = 0; i <= j + 1; i++) { ll c = pre[s + 1][i]; if (c > 0 && c < M[s + 1] && c >= lo && c <= hi) { ok = false; break; } }
                if (!ok) break;
                ll c = pre[s + 1][j + 1];
                if (c > 0 && c < M[s + 1]) for (int i = 0; i < j; i++) if (clo[s][i] <= c && c <= chi[s][i]) { ok = false; break; }
            }
            if (!ok) continue;
            used[idx] = 1; order[j] = idx;
            if (dfs(j + 1)) return true;
            used[idx] = 0;
            if (nodes > maxnodes) return false;
        }
        return false;
    }
};
int main(int argc, char** argv) {
    if (argc > 1) maxnodes = atoll(argv[1]);
    int id;
    while (scanf("%d %d %d %d", &id, &k, &np, &npl) == 4) {
        a.assign(np, 0); for (int i = 0; i < np; i++) scanf("%lld", &a[i]);
        placeOf.assign(k, vector<int>(np)); for (int i = 0; i < k; i++) for (int q = 0; q < np; q++) scanf("%d", &placeOf[i][q]);
        vector<int> sg(k); for (int i = 0; i < k; i++) sg[i] = i;
        vector<vector<int>> perms; do perms.push_back(sg); while (next_permutation(sg.begin(), sg.end()));
        vector<vector<int>> A, B;
        for (auto& p : perms) { bool dec = true; for (int i = 1; i + 1 < k; i++) if (a[p[i]] < a[p[i + 1]]) dec = false; (dec ? A : B).push_back(p); }
        A.insert(A.end(), B.begin(), B.end());
        nodes = 0; bool found = false, trunc = false; vector<int> fs, fo;
        for (auto& p : A) {
            vector<int> pos(k); for (int i = 0; i < k; i++) pos[p[i]] = i;
            vector<vector<ll>> Wf(k, vector<ll>(npl, 0));
            for (int s = 0; s < k; s++) for (int q = 0; q < np; q++) {
                if (q == p[s]) continue; if (q < k && pos[q] <= s) continue;
                int pl = placeOf[p[s]][q]; if (pl < 0) { fprintf(stderr, "lugar -1\n"); return 1; } Wf[s][pl] += a[q];
            }
            S st; vector<int> keep; for (int pl = 0; pl < npl; pl++) { bool nz = false; for (int s = 0; s < k; s++) if (Wf[s][pl]) nz = true; if (nz) keep.push_back(pl); }
            st.m = keep.size(); st.ids = keep; st.W.assign(k, vector<ll>(st.m));
            for (int s = 0; s < k; s++) for (int i = 0; i < st.m; i++) st.W[s][i] = Wf[s][keep[i]];
            st.M.assign(k, 0); for (int s = 0; s < k; s++) for (int i = 0; i < st.m; i++) st.M[s] += st.W[s][i];
            st.delta.assign(k, 0); for (int s = 0; s + 1 < k; s++) { st.delta[s] = a[p[s + 1]]; if (st.M[s + 1] != st.M[s] - st.delta[s]) { fprintf(stderr, "masa incoherente\n"); return 1; } }
            st.cls.assign(st.m, 0);
            for (int i = 0; i < st.m; i++) { st.cls[i] = i; for (int q = 0; q < i; q++) { bool eq = true; for (int s = 0; s < k; s++) if (st.W[s][i] != st.W[s][q]) { eq = false; break; } if (eq) { st.cls[i] = st.cls[q]; break; } } }
            st.used.assign(st.m, 0); st.order.assign(st.m, 0);
            st.pre.assign(k, vector<ll>(st.m + 2, 0)); st.clo.assign(k, vector<ll>(st.m + 2, 0)); st.chi.assign(k, vector<ll>(st.m + 2, 0));
            if (st.dfs(0)) {
                found = true; fs = p; for (int i = 0; i < st.m; i++) fo.push_back(st.ids[st.order[i]]);
                vector<char> in(npl, 0); for (int x : fo) in[x] = 1; for (int pl = 0; pl < npl; pl++) if (!in[pl]) fo.push_back(pl);
                break;
            }
            if (nodes > maxnodes) { trunc = true; break; }
        }
        if (found) { printf("%d FOUND %lld", id, nodes); for (int x : fs) printf(" %d", x); printf(" |"); for (int x : fo) printf(" %d", x); printf("\n"); }
        else if (trunc) printf("%d TRUNC %lld\n", id, nodes);
        else printf("%d NONE %lld\n", id, nodes);
        fflush(stdout);
    }
    return 0;
}
