// Busca pilas numéricas con pocas inclusiones que dependan del peso.
// Ningún humano revisó este texto.
#include "motor.h"

namespace {
using Peso = int64_t;

struct Candidatos : Busqueda {
    Peso masas[64]{};
    Peso base[15]{};
    int lista[15]{};
    Fichas prefijo[16]{};
    unsigned fallos[15]{};
    Peso largo[6][15]{};
    int limite = 0;

    void cargar_pesos(const Peso *a) {
        for (int i = 1; i < 64; ++i)
            masas[i] = masas[i & (i-1)] + a[__builtin_ctz(i)];
        for (int i = 0; i < n; ++i) base[i] = a[i+6];
    }

    // El lugar j ya tiene ambos vecinos definidos, si existen.
    unsigned pendientes(int j) const {
        auto &u = columnas[lista[j]];
        unsigned faltan = 0;
        for (int filas = u.filas; filas; filas &= filas-1) {
            int s = __builtin_ctz(filas);
            int t = fila(u.fichas, s);
            int delta = sigma[s+1];
            auto &tabla = domina[delta][t];
            int a = fila(prefijo[j], s);
            int c = a | t;
            bool cubierto = false;
            for (int v = max(0, j-1); v <= min(n-1, j+1); ++v) {
                int b = fila(prefijo[v], s+1);
                int fin = fila(prefijo[v+1], s+1) | (1 << delta);
                if (tabla[a][b] >= max(0,v-j) && tabla[fin][c] >= max(0,j-v)) {
                    cubierto = true;
                    break;
                }
            }
            if (!cubierto) faltan |= 1 << s;
        }
        return faltan;
    }

    bool numerico() const {
        for (int j = 0; j < n; ++j)
        for (int f = fallos[j]; f; f &= f-1) {
            int s = __builtin_ctz(f);
            Peso izq = 0;
            for (int i = 0; i < j; ++i) izq += largo[s][lista[i]];
            Peso der = izq + largo[s][lista[j]] - masas[1 << sigma[s+1]];
            if (der <= izq) continue;
            Peso x = 0;
            for (int i = 0; i < n-1; ++i) {
                x += largo[s+1][lista[i]];
                if (x >= der) break;
                if (x > izq) return false;
            }
        }
        return true;
    }

    bool prolongar(int k, int libres, int costo) {
        if (k == n) {
            fallos[n-1] = pendientes(n-1);
            return costo + cuenta(fallos[n-1]) <= limite && numerico();
        }
        for (int bits = libres; bits; bits &= bits-1) {
            int i = __builtin_ctz(bits);
            if (k == n-1 && columnas[i].etiqueta < columnas[lista[0]].etiqueta) continue;
            lista[k] = i;
            prefijo[k+1] = prefijo[k] | columnas[i].fichas;
            int nuevo = costo;
            if (k) {
                fallos[k-1] = pendientes(k-1);
                nuevo += cuenta(fallos[k-1]);
            }
            if (nuevo <= limite && prolongar(k+1, libres ^ (1 << i), nuevo)) return true;
        }
        return false;
    }

    bool proponer(const string &patron, const Peso *a, int *salida) {
        n = *max_element(patron.begin(), patron.end()) - 'a' + 1;
        cargar_pesos(a);
        for (auto [cota, cantidad] : {pair{1, 120}, {2, 120}, {3, 180}, {15,720}}) {
            limite = cota;
            for (int z = 0; z < cantidad; ++z) {
                cargar(patron, ordenes[z]);
                for (int i = 0; i < n; ++i)
                    for (int s = 0; s < 6; ++s)
                        largo[s][i] = base[columnas[i].etiqueta] + masas[fila(columnas[i].fichas,s)];
                if (!prolongar(0, (1 << n)-1, 0)) continue;
                for (int i = 0; i < 6; ++i) salida[i] = sigma[i];
                for (int j = 0; j < n; ++j) {
                    salida[6+j] = columnas[lista[j]].etiqueta;
                    salida[6+n+j] = fallos[j];
                }
                return true;
            }
        }
        return false;
    }
};

Candidatos buscador;
}

extern "C" int proponer(const char *patron, const int64_t *pesos, int *salida) {
    if (pares.empty()) inicializar();
    return buscador.proponer(patron, pesos, salida);
}
