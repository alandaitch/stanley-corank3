// Barrido de cámaras de seis exteriores. Codex, 7 de diciembre de 2026.
// Ningún humano revisó este texto.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Orden = array<int, 6>;
using Reloj = chrono::steady_clock;
using Fichas = uint32_t;  // Seis bits por fila, sin la última fila vacía.

struct Par {
    int i, j;
};

vector<Par> pares;
vector<Orden> ordenes;
int8_t domina[6][6][64][64];

int cuenta(int bits) {
    return __builtin_popcount(static_cast<unsigned>(bits));
}

// x_5=1. Las brechas x_i-x_{i+1} son no negativas.
// Cuando x_delta - x_t < 1 acota una suma de brechas, el peor
// coeficiente de esa suma puede compensarse con el término constante.
void preparar_dominio() {
    for (int delta = 0; delta < 6; ++delta)
    for (int t = 0; t < 6; ++t)
    for (int izq = 0; izq < 64; ++izq)
    for (int der = 0; der < 64; ++der) {
        int constante = cuenta(izq) - cuenta(der);
        int holgura = constante;
        bool vale = constante >= 0;
        for (int j = 0; vale && j < 5; ++j) {
            int mascara = (2 << j) - 1;
            int coef = cuenta(izq & mascara) - cuenta(der & mascara);
            int margen = delta <= j && j < t ? constante : 0;
            vale = coef >= -margen;
            if (delta <= j && j < t) holgura = min(holgura, constante + coef);
        }
        domina[delta][t][izq][der] = vale ? holgura : -1;
    }
}

struct Columna {
    Fichas fichas = 0;
    int filas = 0;
    int etiqueta = 0;
};

int fila(Fichas f, int s) {
    return s == 5 ? 0 : (f >> (6 * s)) & 63;
}

struct Busqueda {
    Columna columnas[15];
    int n = 0;
    int marcas[1 << 15][16]{};
    int epoca = 0;
    string omega;
    Orden sigma;

    // Devuelve las opciones para el lugar siguiente. Si un núcleo
    // no cabe en la columna actual o la anterior, debe caber en la
    // siguiente. El bit extra permite terminar sin sucesor.
    int opciones(const Columna &u, Fichas prefijo, Fichas ultima, int libres) const {
        int posibles = libres | (1 << n);
        for (int activas = u.filas; activas; activas &= activas - 1) {
            int s = __builtin_ctz(activas);
            int delta = sigma[s+1];
            int t = __builtin_ctz(fila(u.fichas, s));
            auto &tabla = domina[delta][t];
            int a = fila(prefijo, s);
            int b = fila(prefijo, s+1);
            int c = a | (1 << t);
            int z = fila(u.fichas, s+1);
            int fin = b | z | (1 << delta);
            if (tabla[a][b] >= 0 && tabla[fin][c] >= 0) continue;
            int izq = fila(ultima, s+1);
            if (izq && tabla[a][b ^ izq] >= 0 && tabla[b | (1 << delta)][c] >= 1) continue;
            if (tabla[a][b | z] < 1) return 0;
            posibles &= libres;
            int siguientes = posibles;
            while (siguientes) {
                int i = __builtin_ctz(siguientes);
                int der = fila(columnas[i].fichas, s+1);
                if (!der || tabla[fin | der][c] < 0) posibles ^= 1 << i;
                siguientes &= siguientes - 1;
            }
            if (!posibles) return 0;
        }
        return posibles;
    }

    bool completar(int pendientes, Fichas prefijo, int ultima, int opciones_previas) {
        if (!pendientes) return true;
        // Las obligaciones a la derecha se deducen del prefijo y su
        // último lugar. Una obligación a la izquierda ya se satisfizo.
        if (marcas[pendientes][ultima] == epoca) return false;
        marcas[pendientes][ultima] = epoca;
        Fichas previas = ultima == n ? 0 : columnas[ultima].fichas;
        for (int resto = pendientes & opciones_previas; resto; resto &= resto - 1) {
            int i = __builtin_ctz(resto);
            const auto &u = columnas[i];
            int libres = pendientes ^ (1 << i);
            int siguientes = opciones(u, prefijo, previas, libres);
            if (!siguientes) continue;
            if (completar(libres, prefijo | u.fichas, i, siguientes)) {
                omega.push_back('a' + u.etiqueta);
                return true;
            }
        }
        return false;
    }

    bool buscar(const string &patron, const Orden &orden) {
        sigma = orden;
        int pos[6];
        for (int i = 0; i < 6; ++i) pos[sigma[i]] = i;
        n = *max_element(patron.begin(), patron.end()) - 'a' + 1;
        for (int i = 0; i < n; ++i) columnas[i] = {0, 0, i};
        int clave[15];
        fill_n(clave, n, 100);
        for (int i = 0; i < 15; ++i) {
            int a = pos[pares[i].i], b = pos[pares[i].j];
            if (b < a) swap(a, b);
            int l = patron[i] - 'a';
            columnas[l].fichas |= Fichas(1) << (6*a + sigma[b]);
            columnas[l].filas |= 1 << a;
            clave[l] = min(clave[l], 6*b+a);
        }
        // Orden de exploración cercano a las trayectorias de R2.
        sort(columnas, columnas+n, [&](const Columna &a, const Columna &b) {
            return clave[a.etiqueta] > clave[b.etiqueta];
        });
        ++epoca;
        omega.clear();
        if (!completar((1 << n)-1, 0, n, (1 << n)-1)) return false;
        reverse(omega.begin(), omega.end());
        return true;
    }
};

Busqueda motor;
long long visitas = 0, ensayos = 0, cubiertos = 0;
int tope, max_ordenes;
Reloj::time_point inicio;
ofstream bien, mal;
double segundos() {
    return chrono::duration<double>(Reloj::now()-inicio).count();
}

void resolver(const string &patron) {
    ++visitas;
    if ((visitas & 127) == 1 && segundos() >= tope) throw runtime_error("tope de reloj");
    for (int i = 0; i < max_ordenes; ++i) {
        ++ensayos;
        if (!motor.buscar(patron, ordenes[i])) continue;
        bien << patron << ' ';
        for (int v : ordenes[i]) bien << v;
        bien << ' ' << motor.omega << '\n';
        ++cubiertos;
        return;
    }
    mal << patron << '\n';
}

int ocupados[15]{};
void enumerar(string &p, int usados) {
    if (p.size() == pares.size()) return resolver(p);
    auto [a, b] = pares[p.size()];
    int ambos = (1 << a) | (1 << b);
    for (int i = 0; i <= usados; ++i) {
        if (ocupados[i] & ambos) continue;
        ocupados[i] |= ambos;
        p.push_back('a'+i);
        enumerar(p, max(usados,i+1));
        p.pop_back();
        ocupados[i] ^= ambos;
    }
}

int main(int argc, char **argv) {
    if (argc != 4 && argc != 5) {
        cerr << "Uso: barrer prefijo max_ordenes segundos [patrones]\n";
        return 2;
    }
    inicio = Reloj::now();
    max_ordenes = stoi(argv[2]);
    tope = stoi(argv[3]);
    if (max_ordenes < 1 || max_ordenes > 720 || tope <= 0) return 2;
    bien.open(string(argv[1]) + ".ok");
    mal.open(string(argv[1]) + ".pend");
    if (!bien || !mal) return 2;
    preparar_dominio();
    for (int i = 0; i < 6; ++i)
        for (int j = i+1; j < 6; ++j) pares.push_back({i,j});
    Orden o{0,1,2,3,4,5};
    do { ordenes.push_back(o); } while (next_permutation(o.begin(), o.end()));
    stable_sort(ordenes.begin(), ordenes.end(), [](const Orden &a, const Orden &b) {
        return is_sorted(a.begin()+1, a.end()) > is_sorted(b.begin()+1, b.end());
    });
    string p;
    if (argc == 4) enumerar(p,0);
    else {
        ifstream in(argv[4]);
        if (!in) return 2;
        while (in >> p) resolver(p);
    }
    bien.close();
    mal.close();
    if (!bien || !mal) return 2;
    cout << "camaras " << visitas << " cubiertas " << cubiertos
         << " pendientes " << visitas-cubiertos << " ensayos " << ensayos
         << " segundos " << segundos() << '\n';
}
