// cuentas.cpp -- el Lema de cuentas (TIPO_T.md, §3) como enunciado abstracto, sin ventanas.
// Recorre datos chicos que cumplen las hipotesis y pide una de las salidas (A)..(E).
// Despues quita una hipotesis por vez y cuenta los datos sin ninguna salida.
//
// Uso: ./cuentas exh n U          recorrido completo: n = j-1 letras, letras 0..U-1
//      ./cuentas var n U          lo mismo, quitando una hipotesis por vez
//      ./cuentas azar n U pruebas semilla
#include "cuentas.h"
#include <random>
#include <string>
#include <vector>
using namespace std;

struct Stats { long datos = 0, cumplen = 0, sinSalida = 0; long porSalida[5] = {0}; long soloUna[5] = {0}; string ej; };

static string texto(const DatosCuentas& d) {
    string s = "C_{j-1} =";
    for (int i = 0; i < d.n; i++) { s += " "; if (d.Cini[i]) s += "["; s += to_string(d.Cl[i]); if (i > 0 && d.Cini[i - 1]) s += "]"; }
    s += " [Q] ; Y =";
    for (int i = 0; i < d.n; i++) { s += " "; if (d.Bini[i]) s += "["; s += to_string(d.Bl[i]); if (i > 0 && d.Bini[i - 1]) s += "]"; }
    if (d.Bj) s += " | " + to_string(d.Bextra);
    s += " ; e'=" + to_string(d.e1) + " e=" + to_string(d.e) + " T=" + to_string(d.T);
    return s;
}

static void prueba(const DatosCuentas& d, Stats& st, bool permitirIIenJ = false) {
    st.datos++;
    if (!sirveHastaT(d, permitirIIenJ)) return;
    st.cumplen++;
    int s = salidasCuentas(d);
    if (s <= 0) { if (st.sinSalida < 3) st.ej += "      " + texto(d) + "\n"; st.sinSalida++; return; }
    for (int i = 0; i < 5; i++) if ((s >> i) & 1) { st.porSalida[i]++; if (s == (1 << i)) st.soloUna[i]++; }
}

// variante: 0 = hipotesis completas
//           1 = parejas de C permitidas antes de e'
//           2 = T = max(e,e') (no mayor que las dos)
//           3 = e puede estar en C_{j-1}
//           4 = otras parejas permitidas dentro de Y
//           5 = B tiene tambien un prefijo de j letras, y (ii) vale con s = j-1
static void recorre(int n, int U, int variante, Stats& st) {
    DatosCuentas d; d.n = n; d.Bj = false; d.Bextra = -1;
    vector<int> c(n);
    vector<char> usadoC(U, 0);
    // Parejas de C dentro de C_{j-1}: el bit i dice que una pareja ocupa los indices i e i+1.
    // Con las hipotesis completas: e' suelta y ninguna pareja antes de e'.
    // Variante 1: se permiten parejas antes de e' (e' sigue suelta).
    auto paraCadaTilingC = [&](int I, auto&& f) {
        int nbits = n > 1 ? n - 1 : 0;
        for (int m = 0; m < (1 << nbits); m++) {
            if (m & (m >> 1)) continue;                      // parejas solapadas
            bool ok = true;
            for (int i = 0; i < nbits && ok; i++) if ((m >> i) & 1) {
                if (i == I || i + 1 == I) ok = false;        // e' es suelta
                else if (i < I && variante != 1) ok = false; // pareja anterior a e'
            }
            if (!ok) continue;
            for (int i = 0; i < n; i++) d.Cini[i] = (i < nbits) && ((m >> i) & 1);
            f();
        }
    };
    // Y: letras y parejas
    auto paraCadaY = [&](auto&& f) {
        vector<int> y(n); vector<char> usado(U + 1, 0);
        // caso (a): el bloque {e',e} fuera de Y. caso (b): dentro, en los indices k y k+1.
        auto llena = [&](auto&& self, int pos, const vector<char>& fijo, auto&& g) -> void {
            if (pos == n) { g(); return; }
            if (fijo[pos]) { self(self, pos + 1, fijo, g); return; }
            for (int v = 0; v < U; v++) if (!usado[v] && v != d.e && v != d.e1) { usado[v] = 1; y[pos] = v; self(self, pos + 1, fijo, g); usado[v] = 0; }
        };
        auto conTiling = [&](int kpar) {
            // kpar = indice de la pareja {e',e} o -1. En la variante 4 se agregan otras parejas.
            int maxm = (variante == 4) ? (1 << (n > 0 ? n - 1 : 0)) : 1;
            for (int m = 0; m < maxm; m++) {
                bool ok = true;
                for (int i = 0; i + 1 < n && ok; i++) if ((m >> i) & 1) {
                    if ((m >> (i + 1)) & 1) ok = false;
                    if (kpar >= 0 && (i == kpar || i + 1 == kpar || i == kpar + 1)) ok = false;
                }
                if (!ok) continue;
                for (int i = 0; i < n; i++) d.Bini[i] = ((i + 1 < n) && ((m >> i) & 1)) || (i == kpar);
                for (int i = 0; i < n; i++) d.Bl[i] = y[i];
                f();
            }
        };
        // (a)
        { vector<char> fijo(n, 0); llena(llena, 0, fijo, [&]() { conTiling(-1); }); }
        // (b)
        for (int k = 0; k + 1 < n; k++) for (int o = 0; o < 2; o++) {
            vector<char> fijo(n, 0); fijo[k] = fijo[k + 1] = 1;
            y[k] = o ? d.e : d.e1; y[k + 1] = o ? d.e1 : d.e;
            llena(llena, 0, fijo, [&]() { conTiling(k); });
        }
    };
    auto conC = [&](auto&& self, int pos) -> void {
        if (pos == n) {
            for (int i = 0; i < n; i++) d.Cl[i] = c[i];
            for (int I = 0; I < n; I++) {
                d.e1 = c[I];
                paraCadaTilingC(I, [&]() {
                    for (int e = 0; e < U; e++) {
                        if (e == d.e1) continue;
                        bool enC = usadoC[e];
                        if (enC && variante != 3) continue;
                        if (enC && variante == 3) { /* e en C_{j-1}: permitido */ }
                        d.e = e;
                        int mx = d.e > d.e1 ? d.e : d.e1;
                        d.T = (variante == 2) ? mx : mx + 1;
                        if (variante == 5) {
                            d.Bj = true;
                            paraCadaY([&]() {
                                for (int x = 0; x <= U; x++) {            // letra del lugar j de B; U = letra nueva, mas pesada que todas
                                    bool rep = (x == d.e || x == d.e1);
                                    for (int i = 0; i < n && !rep; i++) if (d.Bl[i] == x) rep = true;
                                    if (rep) continue;
                                    d.Bextra = x; prueba(d, st, true);
                                }
                            });
                            d.Bj = false;
                        } else paraCadaY([&]() { prueba(d, st); });
                    }
                });
            }
            return;
        }
        for (int v = 0; v < U; v++) if (!usadoC[v]) { usadoC[v] = 1; c[pos] = v; self(self, pos + 1); usadoC[v] = 0; }
    };
    conC(conC, 0);
}

static void informe(const char* nombre, const Stats& st) {
    printf("%s: datos=%ld cumplen las hipotesis=%ld sin salida=%ld | salidas A=%ld B=%ld C=%ld D=%ld E=%ld | solo esa salida A=%ld B=%ld C=%ld D=%ld E=%ld\n",
           nombre, st.datos, st.cumplen, st.sinSalida, st.porSalida[0], st.porSalida[1], st.porSalida[2], st.porSalida[3], st.porSalida[4],
           st.soloUna[0], st.soloUna[1], st.soloUna[2], st.soloUna[3], st.soloUna[4]);
    if (st.sinSalida) printf("   ejemplos sin salida:\n%s", st.ej.c_str());
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "uso: ver el encabezado\n"); return 2; }
    string m = argv[1]; int n = atoi(argv[2]), U = atoi(argv[3]);
    if (m == "exh") {
        Stats st; recorre(n, U, 0, st);
        char nb[64]; snprintf(nb, sizeof nb, "exh n=%d U=%d", n, U);
        informe(nb, st);
        if (st.sinSalida) { printf("   ERROR: el lema falla\n"); return 1; }
        printf("   TODO BIEN\n");
        return 0;
    }
    if (m == "var") {
        const char* nombres[6] = {"", "parejas de C antes de e'", "T = max(e,e')", "e dentro de C_{j-1}", "otras parejas dentro de Y", "B con prefijo de j letras y (ii) con s=j-1"};
        for (int v = 1; v <= 5; v++) {
            Stats st; recorre(n, U, v, st);
            char nb[128]; snprintf(nb, sizeof nb, "var n=%d U=%d sin la hipotesis [%s]", n, U, nombres[v]);
            informe(nb, st);
        }
        return 0;
    }
    if (m == "azar") {
        long pruebas = atol(argv[4]); mt19937_64 rng(argc > 5 ? atoll(argv[5]) : 1);
        Stats st;
        DatosCuentas d; d.n = n; d.Bj = false; d.Bextra = -1;
        vector<int> vals(U);
        for (long it = 0; it < pruebas; it++) {
            for (int i = 0; i < U; i++) vals[i] = i;
            shuffle(vals.begin(), vals.end(), rng);
            for (int i = 0; i < n; i++) d.Cl[i] = vals[i];
            int I = (int)(rng() % (unsigned)n);
            d.e1 = d.Cl[I];
            d.e = vals[n + (int)(rng() % (unsigned)(U - n))];
            for (int i = 0; i < n; i++) d.Cini[i] = false;
            for (int i = I + 1; i + 1 < n; i++) if (rng() % 3 == 0) { d.Cini[i] = true; i++; }
            // Y: parte de C_{j-1}, cambia algunas letras por e y por letras de afuera, y mezcla poco
            vector<int> y(d.Cl, d.Cl + n);
            bool dentro = (n >= 2) && (rng() % 4 != 0);
            vector<int> fuera;
            for (int i = n; i < U; i++) if (vals[i] != d.e) fuera.push_back(vals[i]);
            if (dentro) {
                // quita una letra distinta de e' y pone e junto a e'
                vector<int> z;
                int quita; do { quita = (int)(rng() % (unsigned)n); } while (y[quita] == d.e1);
                for (int i = 0; i < n; i++) if (i != quita && y[i] != d.e1) z.push_back(y[i]);
                int cambios = (int)(rng() % 3);
                for (int t = 0; t < cambios && !fuera.empty() && !z.empty(); t++) { int a = (int)(rng() % z.size()); int b = (int)(rng() % fuera.size()); swap(z[a], fuera[b]); }
                for (int t = 0; t < 3 && z.size() > 1; t++) if (rng() % 2) { int a = (int)(rng() % (z.size() - 1)); swap(z[a], z[a + 1]); }
                int k = (int)(rng() % (z.size() + 1));
                for (int i = 0; i < n; i++) d.Bini[i] = false;
                int pos = 0;
                for (int i = 0; i <= (int)z.size(); i++) {
                    if (i == k) { bool o = rng() % 2; d.Bl[pos] = o ? d.e : d.e1; d.Bl[pos + 1] = o ? d.e1 : d.e; d.Bini[pos] = true; pos += 2; }
                    if (i < (int)z.size()) d.Bl[pos++] = z[i];
                }
            } else {
                vector<int> z;
                for (int i = 0; i < n; i++) if (y[i] != d.e1) z.push_back(y[i]);
                if (fuera.empty()) continue;
                { int b = (int)(rng() % fuera.size()); z.push_back(fuera[b]); fuera.erase(fuera.begin() + b); }
                int cambios = (int)(rng() % 3);
                for (int t = 0; t < cambios && !fuera.empty(); t++) { int a = (int)(rng() % z.size()); int b = (int)(rng() % fuera.size()); swap(z[a], fuera[b]); }
                for (int t = 0; t < 4 && z.size() > 1; t++) if (rng() % 2) { int a = (int)(rng() % (z.size() - 1)); swap(z[a], z[a + 1]); }
                for (int i = 0; i < n; i++) { d.Bl[i] = z[i]; d.Bini[i] = false; }
            }
            int mx = d.e > d.e1 ? d.e : d.e1;
            d.T = mx + 1 + (int)(rng() % 3);
            prueba(d, st);
        }
        char nb[96]; snprintf(nb, sizeof nb, "azar n=%d U=%d", n, U);
        informe(nb, st);
        if (st.sinSalida) { printf("   ERROR: el lema falla\n"); return 1; }
        printf("   TODO BIEN\n");
        return 0;
    }
    return 2;
}
