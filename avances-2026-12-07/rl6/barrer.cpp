#include "motor.h"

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

// Cada línea se decide al llegar a su primer par, y se asigna
// completa a un lugar. Dos líneas del mismo lugar son disjuntas.
int ocupados[15]{};
int mascara_pares[64]{};
void enumerar(string &p, int usados, int faltan, bool larga) {
    if (!faltan) {
        if (larga) resolver(p);
        return;
    }
    int primero = __builtin_ctz(faltan);
    auto [a, b] = pares[primero];
    int extremos = (1 << a) | (1 << b);
    int resto = 63 ^ extremos;
    for (int extra = resto; ; extra = (extra-1) & resto) {
        int vertices = extremos | extra;
        int aristas = mascara_pares[vertices];
        if ((aristas & faltan) == aristas) {
            for (int i = 0; i <= usados; ++i) {
                if (ocupados[i] & vertices) continue;
                ocupados[i] |= vertices;
                for (int bits = aristas; bits; bits &= bits-1)
                    p[__builtin_ctz(bits)] = 'a'+i;
                enumerar(p, max(usados,i+1), faltan ^ aristas, larga || extra);
                ocupados[i] ^= vertices;
            }
        }
        if (!extra) break;
    }
}

void enumerar_gp(string &p, int usados) {
    if (p.size() == pares.size()) return resolver(p);
    auto [a, b] = pares[p.size()];
    int ambos = (1 << a) | (1 << b);
    for (int i = 0; i <= usados; ++i) {
        if (ocupados[i] & ambos) continue;
        ocupados[i] |= ambos;
        p.push_back('a'+i);
        enumerar_gp(p, max(usados,i+1));
        p.pop_back();
        ocupados[i] ^= ambos;
    }
}

int main(int argc, char **argv) {
    if (argc != 4 && argc != 5) {
        cerr << "Uso: barrer prefijo max_ordenes segundos [--ternas|patrones]\n";
        return 2;
    }
    inicio = Reloj::now();
    max_ordenes = stoi(argv[2]);
    tope = stoi(argv[3]);
    if (max_ordenes < 1 || max_ordenes > 720 || tope <= 0) return 2;
    bien.open(string(argv[1]) + ".ok");
    mal.open(string(argv[1]) + ".pend");
    if (!bien || !mal) return 2;
    inicializar();
    string p;
    if (argc == 5 && string(argv[4]) == "--ternas") {
        for (int v = 0; v < 64; ++v) {
            for (int i = 0; i < 15; ++i) {
                auto [a,b] = pares[i];
                int extremos = (1 << a) | (1 << b);
                if ((v & extremos) == extremos) mascara_pares[v] |= 1 << i;
            }
        }
        p.resize(15);
        enumerar(p, 0, (1 << 15)-1, false);
    }
    else if (argc == 4) enumerar_gp(p, 0);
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
