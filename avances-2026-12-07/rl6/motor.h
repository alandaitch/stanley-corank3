#pragma once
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
int8_t domina[6][64][64][64];

// x_5=1. Las variables libres son las cinco brechas no negativas.
// Bajo x_delta - a(T) <= 1, minimizamos a(A) - a(B). Una cota
// inferior se obtiene sumando lambda*(x_delta-a(T)-1), lambda >= 0.
// Elegimos el lambda mínimo que cubre coeficientes negativos de
// brechas allí donde la restricción tiene coeficiente positivo.
int cuenta(int bits) {
    return __builtin_popcount(static_cast<unsigned>(bits));
}

void preparar_dominio() {
    for (int delta = 0; delta < 6; ++delta)
    for (int t = 1; t < 64; ++t)
    for (int izq = 0; izq < 64; ++izq)
    for (int der = 0; der < 64; ++der) {
        int lambda = 0;
        int holgura = cuenta(izq) - cuenta(der);
        for (int j = 0; j < 5; ++j) {
            int mascara = (2 << j) - 1;
            int coef = cuenta(izq & mascara) - cuenta(der & mascara);
            int g = int(delta <= j) - cuenta(t & mascara);
            if (g == 1) lambda = max(lambda, -coef);
            else if (coef + lambda * g < 0) {
                holgura = -1;
                break;
            }
        }
        domina[delta][t][izq][der] = holgura - lambda * cuenta(t);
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
            int t = fila(u.fichas, s);
            auto &tabla = domina[delta][t];
            int a = fila(prefijo, s);
            int b = fila(prefijo, s+1);
            int c = a | t;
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

    void cargar(const string &patron, const Orden &orden) {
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
    }

    bool buscar(const string &patron, const Orden &orden) {
        cargar(patron, orden);
        ++epoca;
        omega.clear();
        if (!completar((1 << n)-1, 0, n, (1 << n)-1)) return false;
        reverse(omega.begin(), omega.end());
        return true;
    }
};


void inicializar() {
    preparar_dominio();
    for (int i = 0; i < 6; ++i)
        for (int j = i+1; j < 6; ++j) pares.push_back({i,j});
    Orden o{0,1,2,3,4,5};
    do { ordenes.push_back(o); } while (next_permutation(o.begin(), o.end()));
    stable_sort(ordenes.begin(), ordenes.end(), [](const Orden &a, const Orden &b) {
        return is_sorted(a.begin()+1, a.end()) > is_sorted(b.begin()+1, b.end());
    });
}
