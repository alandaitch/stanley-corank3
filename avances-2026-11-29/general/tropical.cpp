// Pilas tropicales con orden prescrito. Busqueda con retroceso.
//
// Entrada (stdin):
//   m nb
//   nb rectas grandes: tamano y puntos
//   largo de la palabra y la palabra (puntos; los tres primeros forman una base)
// Argumentos: limite de nodos, semilla, modo.
//   modo 0 = firmas monotonas, con preferencia por el tipo guardado;
//   modo 1 = un solo eje; modo 2 = pila tipada (al repetir un punto se repite su firma).
// Salida: "si", "no" o "?" y la cantidad de nodos. Con "si" imprime los maximos finales.
//
// Paso: se agrega un elemento al punto p.
//   Cada maximo sube una unidad en su sector. La firma debe ser monotona.
//   Si p es nuevo, se agregan caras nuevas de grado maximo sobre la recta tropical.
//   El resultado debe tener la funcion de Hilbert de la matroide ampliada.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <set>
#include <string>
#include <vector>
using namespace std;

typedef array<int, 3> Mon;
int m;
unsigned lineof[32][32];
vector<int> palabra;
long long nodos = 0, limite = 100000;
int modo = 0;
mt19937 rng(1);
set<string> muertos;
bool recortado = false; // alguna cota corto la busqueda: un "no" pasa a "?"

// vector h de la geometria con pesos dados (puntos de peso positivo)
vector<long long> hvec(const vector<int>& pes) {
    int n = 0;
    vector<int> pts;
    for (int i = 0; i < m; i++) if (pes[i] > 0) { pts.push_back(i); n += pes[i]; }
    unsigned presentes = 0;
    for (int p : pts) presentes |= 1u << p;
    set<unsigned> rectas;
    for (size_t i = 0; i < pts.size(); i++)
        for (size_t j = i + 1; j < pts.size(); j++)
            rectas.insert(lineof[pts[i]][pts[j]] & presentes);
    vector<long long> num(n + 1, 0);
    num[0] = 1;
    long long D = -1;
    for (unsigned L : rectas) {
        int w = 0;
        for (int p : pts) if (L >> p & 1) w += pes[p];
        num[n - w] -= 1;
        D += 1;
    }
    for (int p : pts) {
        int dp = 0;
        for (unsigned L : rectas) if (L >> p & 1) dp++;
        num[n - pes[p]] += dp - 1;
        D -= dp - 1;
    }
    num[n] += D;
    for (int r = 0; r < 3; r++) {
        long long acc = 0;
        for (int i = 0; i <= n; i++) { acc += num[i]; num[i] = acc; }
    }
    vector<long long> h(num.begin(), num.begin() + (n - 2));
    return h;
}

struct Rejilla {
    int d;                 // grado maximo
    vector<int> cub;       // cobertura por celda
    vector<long long> cnt; // celdas cubiertas por grado
    void init(int d_) { d = d_; cub.assign((d + 1) * (d + 1) * (d + 1), 0); cnt.assign(d + 1, 0); }
    inline int id(int x, int y, int z) const { return (x * (d + 1) + y) * (d + 1) + z; }
    void sumar(const Mon& t, int s) {
        for (int x = 0; x <= t[0]; x++)
            for (int y = 0; y <= t[1]; y++)
                for (int z = 0; z <= t[2]; z++) {
                    int& c = cub[id(x, y, z)];
                    if (s > 0) { if (c == 0) cnt[x + y + z]++; c++; }
                    else { c--; if (c == 0) cnt[x + y + z]--; }
                }
    }
    bool excede(const vector<long long>& h) const {
        for (int i = 0; i <= d; i++) if (cnt[i] > h[i]) return true;
        return false;
    }
    bool igual(const vector<long long>& h) const {
        for (int i = 0; i <= d; i++) if (cnt[i] != h[i]) return false;
        return true;
    }
    bool tiene(const Mon& t) const { return cub[id(t[0], t[1], t[2])] > 0; }
};

// Conteo por grado de la clausura de T, sin rejilla. Costo O(d*d + k*d).
// Para cada altura z, largo[y] = max de x_t + 1 entre las caras con y_t >= y, z_t >= z.
void conteo_rapido(const vector<Mon>& T, int d, vector<long long>& cnt) {
    cnt.assign(d + 2, 0);
    vector<vector<int>> porz(d + 1);
    for (int u = 0; u < (int)T.size(); u++) porz[T[u][2]].push_back(u);
    vector<int> largo(d + 2, 0);
    vector<long long> dif(d + 3, 0);
    for (int z = d; z >= 0; z--) {
        for (int u : porz[z]) {
            int lx = T[u][0] + 1;
            for (int y = T[u][1]; y >= 0 && largo[y] < lx; y--) largo[y] = lx;
        }
        for (int y = 0; y <= d - z && largo[y] > 0; y++) {
            dif[y + z] += 1;
            dif[y + z + largo[y]] -= 1;
        }
    }
    long long acc = 0;
    for (int i = 0; i <= d; i++) { acc += dif[i]; cnt[i] = acc; }
}

string clave(int paso, vector<Mon> T) {
    sort(T.begin(), T.end());
    string s = to_string(paso) + ":";
    for (auto& t : T) { s += to_string(t[0]) + "," + to_string(t[1]) + "," + to_string(t[2]) + ";"; }
    return s;
}

// firmas monotonas de T (o los tres ejes en modo 1)
void firmas_de(const vector<Mon>& T, vector<vector<int>>& firmas) {
    int k = T.size();
    if (modo == 1) {
        for (int i = 0; i < 3; i++) firmas.push_back(vector<int>(k, i));
        return;
    }
    vector<array<vector<int>, 3>> cono(k);
    for (int u = 0; u < k; u++)
        for (int v = 0; v < k; v++) {
            if (u == v) continue;
            for (int i = 0; i < 3; i++) {
                bool ok = T[v][i] >= T[u][i];
                for (int j = 0; j < 3 && ok; j++) if (j != i && T[v][j] > T[u][j]) ok = false;
                if (ok) cono[u][i].push_back(v);
            }
        }
    vector<int> f(k, -1), pila(k, -1);
    int u = 0;
    while (u >= 0) {
        if (u == k) { firmas.push_back(f); u--; continue; }
        int i = ++pila[u];
        if (i >= 3) { pila[u] = -1; f[u] = -1; u--; continue; }
        bool ok = true;
        for (int v : cono[u][i]) if (v < u && f[v] != i) { ok = false; break; }
        for (int v = 0; v < u && ok; v++) {
            if (f[v] != i) {
                const vector<int>& cv = cono[v][f[v]];
                if (find(cv.begin(), cv.end(), u) != cv.end()) ok = false;
            }
        }
        if (ok) { f[u] = i; u++; }
    }
}

static void caras_nuevas(int i0, int faltan, vector<Mon>& cand, vector<Mon>& eleg, Rejilla& R,
                         const vector<long long>& h, vector<Mon>& T1, set<string>& vistos,
                         vector<vector<Mon>>& out, long long& tope, size_t maxout) {
    if (tope <= 0 || out.size() >= maxout) { recortado = true; return; }
    int d = R.d;
    if (faltan == 0) {
        if (R.igual(h)) {
            vector<Mon> T2 = T1;
            T2.insert(T2.end(), eleg.begin(), eleg.end());
            string c = clave(0, T2);
            if (vistos.insert(c).second) out.push_back(T2);
        }
        return;
    }
    // cota: cada cara nueva agrega a lo sumo C(j+2,2) monomios de grado d-j
    for (int j = 0; j <= d && j <= 6; j++) {
        long long falta = h[d - j] - R.cnt[d - j];
        if (falta > (long long)faltan * ((j + 2) * (j + 1) / 2)) return;
    }
    int nc = cand.size();
    for (int i = i0; i + faltan <= nc; i++) {
        tope--;
        if (tope <= 0) { recortado = true; return; }
        R.sumar(cand[i], 1);
        if (!R.excede(h)) {
            eleg.push_back(cand[i]);
            caras_nuevas(i + 1, faltan - 1, cand, eleg, R, h, T1, vistos, out, tope, maxout);
            eleg.pop_back();
        }
        R.sumar(cand[i], -1);
        if (out.size() >= maxout) { recortado = true; return; }
    }
}

// opciones de un paso para una firma dada
void opciones_firma(const vector<Mon>& T, const vector<int>& fr, const vector<long long>& h,
                    set<string>& vistos, vector<vector<Mon>>& out, size_t maxout) {
    int k = T.size();
    int d = h.size() - 1;
    int nuevas = (int)h[d] - k;
    vector<Mon> T1(k);
    for (int u = 0; u < k; u++) {
        T1[u] = T[u];
        T1[u][fr[u]]++;
    }
    vector<long long> cr;
    conteo_rapido(T1, d, cr);
    bool exc = false, igual = true;
    for (int i = 0; i <= d; i++) {
        if (cr[i] > h[i]) exc = true;
        if (cr[i] != h[i]) igual = false;
    }
    if (exc) return;
    if (nuevas == 0) {
        if (igual) {
            string c = clave(0, T1);
            if (vistos.insert(c).second) out.push_back(T1);
        }
        return;
    }
    Rejilla R;
    R.init(d);
    for (int u = 0; u < k; u++) R.sumar(T1[u], 1);
    vector<Mon> cand;
    for (int x = 0; x <= d; x++)
        for (int y = 0; x + y <= d; y++) {
            Mon t = {x, y, d - x - y};
            if (R.tiene(t)) continue;
            bool enrecta = true;
            for (int u = 0; u < k && enrecta; u++) {
                int i = fr[u];
                if (t[i] >= 1 && t[i] - 1 >= T[u][i]) {
                    bool dentro = true;
                    for (int j = 0; j < 3; j++) if (j != i && t[j] > T[u][j]) dentro = false;
                    if (dentro) enrecta = false;
                }
            }
            if (enrecta) cand.push_back(t);
        }
    shuffle(cand.begin(), cand.end(), rng);
    vector<Mon> eleg;
    long long tope = 300000;
    caras_nuevas(0, nuevas, cand, eleg, R, h, T1, vistos, out, tope, maxout);
}

vector<Mon> solucion;
typedef vector<vector<signed char>> Colores; // Colores[u][p] = sector de la cara u para el punto p, o -1

// Preferencia por tipos: al repetir un punto, cada cara vuelve a subir por el sector que ya uso.
// modo 0: primero las firmas compatibles con el tipo, despues las demas.
// modo 2: solo las firmas compatibles con el tipo (pila tropical tipada).
bool rec(vector<int>& pes, const vector<Mon>& T, const Colores& C, int i) {
    nodos++;
    if (nodos > limite) return false;
    if (i == (int)palabra.size()) { solucion = T; return true; }
    string c = clave(i, T);
    if (modo != 2 && muertos.count(c)) return false;
    int p = palabra[i];
    pes[p]++;
    vector<long long> h = hvec(pes);
    vector<vector<int>> firmas;
    firmas_de(T, firmas);
    shuffle(firmas.begin(), firmas.end(), rng);
    int k = T.size();
    // particion estable: primero las compatibles con los colores guardados
    vector<vector<int>> comp, resto;
    for (auto& fr : firmas) {
        bool ok = true;
        for (int u = 0; u < k && ok; u++) if (C[u][p] >= 0 && C[u][p] != fr[u]) ok = false;
        (ok ? comp : resto).push_back(fr);
    }
    vector<vector<int>> ordenadas = comp;
    if (modo != 2) ordenadas.insert(ordenadas.end(), resto.begin(), resto.end());
    set<string> vistos;
    for (auto& fr : ordenadas) {
        vector<vector<Mon>> ops;
        opciones_firma(T, fr, h, vistos, ops, 8);
        for (auto& T2 : ops) {
            Colores C2(T2.size(), vector<signed char>(m, -1));
            for (int u = 0; u < k; u++) { C2[u] = C[u]; C2[u][p] = (signed char)fr[u]; }
            if (rec(pes, T2, C2, i + 1)) { pes[p]--; return true; }
            if (nodos > limite) { pes[p]--; return false; }
        }
    }
    pes[p]--;
    if (modo != 2) muertos.insert(c);
    return false;
}

int main(int argc, char** argv) {
    if (argc > 1) limite = atoll(argv[1]);
    if (argc > 2) rng.seed(atoi(argv[2]));
    if (argc > 3) modo = atoi(argv[3]);
    int nb;
    if (scanf("%d %d", &m, &nb) != 2) return 1;
    memset(lineof, 0, sizeof(lineof));
    for (int i = 0; i < nb; i++) {
        int k;
        scanf("%d", &k);
        vector<int> v(k);
        unsigned msk = 0;
        for (auto& x : v) { scanf("%d", &x); msk |= 1u << x; }
        for (int a : v) for (int b : v) if (a != b) lineof[a][b] = msk;
    }
    for (int a = 0; a < m; a++)
        for (int b = 0; b < m; b++)
            if (a != b && !lineof[a][b]) lineof[a][b] = (1u << a) | (1u << b);
    int n;
    scanf("%d", &n);
    palabra.resize(n);
    for (auto& x : palabra) scanf("%d", &x);
    vector<int> pes(m, 0);
    for (int i = 0; i < 3; i++) pes[palabra[i]]++;
    vector<Mon> T = {{0, 0, 0}};
    Colores C0(1, vector<signed char>(m, -1));
    bool ok = rec(pes, T, C0, 3);
    if (ok) {
        printf("si %lld\n", nodos);
        for (auto& t : solucion) printf("%d %d %d\n", t[0], t[1], t[2]);
    } else if (nodos > limite || recortado) printf("? %lld\n", nodos);
    else printf("no %lld\n", nodos);
    return 0;
}
