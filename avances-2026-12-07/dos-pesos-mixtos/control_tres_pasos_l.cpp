// Dato del §5 de PAREJAS_TIPO_L.md: tres pasos con dos parejas abajo. Ningún humano revisó este programa.
//
// Ventanas de tipo L con (K1) y (K2), con dos parejas en W_{c-2}.
// W_c tiene las parejas {u,v} y {x,y}. W_{c-1} tiene las parejas {p,h} y {r,s}, con p < h < r < s, y < h.
// Cada pareja {a,b} de W_{c-2}, a < b, tiene b > s y a fuera de [r,s]: sin eso no hay cerradas (Teorema L2).
// El programa junta las disposiciones cerradas C de W_{c-2}. Usa las condiciones necesarias del Teorema L2.
// Después recorre toda disposición D de toda palabra abstracta W_{c-3} con D -> C.
// Pregunta: ¿D tiene otra continuación en W_{c-2} que no es cerrada? Si la tiene, D llega a W_c en tres pasos.
// Usa la definición literal de servir y la misma búsqueda de control_tipo_t.cpp.
//
// Compilar: c++ -O2 -std=c++17 -o control_tres_pasos_l control_tres_pasos_l.cpp
// Uso:      ./control_tres_pasos_l c [m mod res] [e N] [p]
//   m:      recorre solo las ventanas con número res módulo mod.   e N: muestra N excepciones.
//   p:      cuenta solo las ventanas con las parejas de W_{c-2} separadas: las dos letras de una son más livianas
//           que las dos de la otra. Es el caso que TRES_PASOS_TIPO_L.md no prueba. La letra m numera esas ventanas.
//
// Una disposición es una lista de bloques. Un bloque es una máscara de bits. La letra z es el bit z.

#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <set>
#include <unordered_map>
#include <vector>

typedef uint32_t mask;

static inline int pc(mask x) { return __builtin_popcount(x); }

static bool memoria = true;      // la letra s en la línea de órdenes la apaga

// Orden de Gale: para todo umbral, x tiene a lo sumo tantas letras sobre el umbral como y.
static inline bool leq(mask x, mask y) {
    for (int t = 0; (x >> t) != 0; ++t)
        if (pc(x >> t) > pc(y >> t)) return false;
    return true;
}

// Búsqueda en profundidad de las disposiciones E de los bloques bl con D -> E.
// Cada prefijo propio de D pide un servidor entre los prefijos propios de E:
// (i) mismo tamaño y p <= v; (ii) un elemento más y v <= p + g.
struct Busca {
    int nv, nb, g;
    mask viejos[16];
    int tv[16];
    mask bl[16];
    int tam[16];
    int orden[16];
    unsigned char muerta[1 << 12];

    void prepara(const mask* D, int nD, const mask* bloques, int nbl, int letra_nueva) {
        g = letra_nueva;
        nv = 0;
        mask acc = 0;
        for (int i = 0; i + 1 < nD; ++i) {
            acc |= D[i];
            viejos[nv] = acc;
            tv[nv] = pc(acc);
            ++nv;
        }
        nb = nbl;
        for (int j = 0; j < nb; ++j) {
            bl[j] = bloques[j];
            tam[j] = pc(bl[j]);
        }
        std::memset(muerta, 0, (size_t)1 << nb);
    }

    // f recibe cada continuación. Si f devuelve true, la búsqueda termina.
    // Devuelve 0 si la rama no tiene continuación, 1 si tiene y f no cortó, 2 si f cortó.
    //
    // Memoria de ramas muertas. El estado de la búsqueda depende solo del conjunto de bloques puestos:
    // con v fijo, todo prefijo viejo de menos letras que v ya tiene servidor, y el del mismo tamaño
    // lo tiene si y solo si v lo sirve por (i). Entonces una rama sin continuación se marca por su conjunto.
    // La memoria no cambia las continuaciones halladas ni su orden.
    template <class F>
    int rec(mask acc, int s, int q, int puestos, unsigned usados, F& f) {
        if (puestos == nb) return q == nv ? (f(orden) ? 2 : 1) : 0;
        int mejor = 0;
        for (int j = 0; j < nb; ++j) {
            if (usados >> j & 1) continue;
            unsigned u2 = usados | (1u << j);
            if (memoria && muerta[u2]) continue;
            mask v = acc | bl[j];
            int s2 = s + tam[j];
            int q2 = q;
            bool bien = true;
            while (q2 < nv && tv[q2] < s2) {          // solo v, por (ii), puede servirlos todavía
                if (tv[q2] == s2 - 1 && leq(v, viejos[q2] | (1u << g))) ++q2;
                else { bien = false; break; }
            }
            if (!bien) continue;
            if (q2 < nv && tv[q2] == s2 && puestos + 1 < nb && leq(viejos[q2], v)) ++q2;
            orden[puestos] = j;
            int r = rec(v, s2, q2, puestos + 1, u2, f);
            if (r == 2) return 2;
            if (r == 0) muerta[u2] = 1;
            else mejor = 1;
        }
        return mejor;
    }
};

// ---------------------------------------------------------------- ventana

static int c, n, nlet;      // n = c-2: letra nueva de B. nlet = c-2: cantidad de letras de C.
static mask bl2[16], bl1[16], blE[16];
static int nb2, nb1, nbE;
static std::unordered_map<uint64_t, bool> memo;      // continuación B -> ¿viva?

static int arma(mask* bl, int letras, const int (*pares)[2], int np) {
    mask en = 0;
    int nb = 0;
    for (int i = 0; i < np; ++i) {
        bl[nb++] = (1u << pares[i][0]) | (1u << pares[i][1]);
        en |= bl[nb - 1];
    }
    for (int z = 0; z < letras; ++z)
        if (!(en >> z & 1)) bl[nb++] = 1u << z;
    return nb;
}

enum { BUENA = 0, FALLA = 1, SIN = 2 };

// BUENA: hay cadena C -> B -> E. FALLA: hay continuación y ninguna es viva. SIN: no hay continuación.
static int estado(const mask* C, int nC) {
    Busca b1;
    b1.prepara(C, nC, bl1, nb1, c - 2);
    bool hay = false;
    auto f = [&](const int* orden) -> bool {
        hay = true;
        uint64_t clave = 0;
        mask B[16];
        for (int i = 0; i < nb1; ++i) {
            clave = clave << 4 | (uint64_t)orden[i];
            B[i] = bl1[orden[i]];
        }
        auto it = memo.find(clave);
        if (it != memo.end()) return it->second;
        Busca b0;
        b0.prepara(B, nb1, blE, nbE, c - 1);
        auto cualquiera = [](const int*) { return true; };
        bool viva = b0.rec(0, 0, 0, 0, 0, cualquiera) == 2;
        memo.emplace(clave, viva);
        return viva;
    };
    bool buena = b1.rec(0, 0, 0, 0, 0, f) == 2;
    return buena ? BUENA : (hay ? FALLA : SIN);
}

// ---------------------------------------------------------------- cerradas de una ventana

static int W2g[2][2], W0g[2][2];
static int p_, h_, r_, s_;
static long long ventanas = 0, total_ventanas = 0, con_cerradas = 0, n_cerradas = 0, n_pares = 0, n_malas = 0;
static int modulo = 1, resto_m = 0, max_ej = 20;
static bool solo_separadas = false;
static std::set<std::vector<mask>> cerradas;
static int perm[16];
static bool puesto[16];

// Recorre las disposiciones del régimen, de los dos lados, con las dos parejas en lados opuestos:
// cada pareja deja de un mismo lado a las letras de {p,h,r,s} fuera de ella.
// Son condiciones necesarias de una cerrada. Guarda las cerradas.
static void recorre(int puestos) {
    if (puestos == nb2) {
        mask C[16];
        int pos[16];
        for (int i = 0; i < nb2; ++i) {
            C[i] = bl2[perm[i]];
            for (int z = 0; z < 16; ++z) if (C[i] >> z & 1) pos[z] = i;
        }
        int lo = std::min(pos[p_], pos[h_]), hi = std::max(pos[p_], pos[h_]);
        if (!(lo < pos[r_] && pos[r_] < hi && lo < pos[s_] && pos[s_] < hi)) return;
        int lado[2];
        for (int i = 0; i < 2; ++i) {
            int qi = pos[W2g[i][0]];
            bool izq = false, der = false;
            const int cuatro[4] = {p_, h_, r_, s_};
            for (int z : cuatro) {
                if (pos[z] < qi) izq = true;
                if (pos[z] > qi) der = true;
            }
            if (izq && der) return;
            lado[i] = izq ? 1 : 0;
        }
        if (lado[0] == lado[1]) return;
        if (estado(C, nb2) != BUENA) cerradas.insert(std::vector<mask>(C, C + nb2));
        return;
    }
    for (int j = 0; j < nb2; ++j) {
        if (puesto[j]) continue;
        puesto[j] = true; perm[puestos] = j;
        recorre(puestos + 1);
        puesto[j] = false;
    }
}

// ---------------------------------------------------------------- disposiciones D con D -> C

static mask Cp[20];              // prefijo propio de C por tamaño; 0 si no existe
static int NC;                   // letras de C. La letra nueva de D -> C es NC-1.
static mask Dbl[16];
static int nD;
static const std::vector<mask>* Cact;

static void muestra_bl(const char* nm, const mask* X, int nX) {
    std::printf(" %s:", nm);
    for (int i = 0; i < nX; ++i) {
        std::printf(" ");
        if (pc(X[i]) == 2) std::printf("[");
        bool primero = true;
        for (int z = 0; z < 16; ++z)
            if (X[i] >> z & 1) { std::printf(primero ? "%d" : " %d", z); primero = false; }
        if (pc(X[i]) == 2) std::printf("]");
    }
}

// D está completa y D -> C. Busca una continuación de D que no esté en el conjunto de cerradas.
static void con_D() {
    ++n_pares;
    Busca b;
    b.prepara(Dbl, nD, bl2, nb2, NC - 1);
    auto f = [&](const int* orden) -> bool {
        std::vector<mask> Cx(nb2);
        for (int i = 0; i < nb2; ++i) Cx[i] = bl2[orden[i]];
        return cerradas.find(Cx) == cerradas.end();      // corta al hallar una no cerrada
    };
    if (b.rec(0, 0, 0, 0, 0, f) == 2) return;
    ++n_malas;
    if (n_malas <= max_ej) {
        std::printf("EXCEPCION W2: {%d,%d} {%d,%d} W1: {%d,%d},{%d,%d} W0: {%d,%d},{%d,%d}", W2g[0][0], W2g[0][1], W2g[1][0], W2g[1][1], p_, h_, r_, s_, W0g[0][0], W0g[0][1], W0g[1][0], W0g[1][1]);
        muestra_bl("D", Dbl, nD);
        muestra_bl("C", Cact->data(), (int)Cact->size());
        std::printf("\n");
    }
}

// Arma D bloque a bloque: una letra suelta o una pareja cualquiera de letras libres.
// Cada prefijo propio de D pide un servidor entre los prefijos propios de C.
static bool servido(mask v, int k) {
    if (k == NC - 1) return true;                        // D entera: no es prefijo propio
    if (Cp[k] && leq(v, Cp[k])) return true;             // (i)
    return Cp[k + 1] && leq(Cp[k + 1], v | (1u << (NC - 1)));      // (ii)
}
static void arma_D(mask usados, int tam) {
    if (tam == NC - 1) { con_D(); return; }
    mask libres = ((1u << (NC - 1)) - 1) & ~usados;
    for (int z = 0; z < NC - 1; ++z) {
        if (!(libres >> z & 1)) continue;
        mask v = usados | (1u << z);
        if (servido(v, tam + 1)) { Dbl[nD++] = 1u << z; arma_D(v, tam + 1); --nD; }
        for (int w = z + 1; w < NC - 1; ++w) {
            if (!(libres >> w & 1)) continue;
            mask v2 = v | (1u << w);
            if (servido(v2, tam + 2)) { Dbl[nD++] = (1u << z) | (1u << w); arma_D(v2, tam + 2); --nD; }
        }
    }
}

// ---------------------------------------------------------------- ventanas

static void con_W2() {
    for (int i = 0; i < 2; ++i) {
        int a = W2g[i][0], b = W2g[i][1];
        if (b <= s_ || (a >= r_ && a <= s_)) return;
    }
    if (solo_separadas) {
        int b0 = std::max(W2g[0][0], W2g[0][1]), a0 = std::min(W2g[0][0], W2g[0][1]);
        int b1 = std::max(W2g[1][0], W2g[1][1]), a1 = std::min(W2g[1][0], W2g[1][1]);
        if (!(b0 < a1 || b1 < a0)) return;
    }
    ++total_ventanas;
    if ((total_ventanas - 1) % modulo != resto_m) return;
    ++ventanas;
    static int W1[2][2];
    W1[0][0] = p_; W1[0][1] = h_; W1[1][0] = r_; W1[1][1] = s_;
    nb2 = arma(bl2, c - 2, W2g, 2);
    nb1 = arma(bl1, c - 1, W1, 2);
    nbE = arma(blE, c, W0g, 2);
    memo.clear();
    cerradas.clear();
    std::memset(puesto, 0, sizeof puesto);
    recorre(0);
    if (cerradas.empty()) return;
    ++con_cerradas;
    n_cerradas += (long long)cerradas.size();
    NC = c - 2;
    for (const auto& Cv : cerradas) {
        Cact = &Cv;
        std::memset(Cp, 0, sizeof Cp);
        mask acc = 0;
        for (size_t i = 0; i + 1 < Cv.size(); ++i) { acc |= Cv[i]; Cp[pc(acc)] = acc; }
        nD = 0;
        arma_D(0, 0);
    }
}

static void elige_W2(int i, int desde) {
    if (i == 2) { con_W2(); return; }
    for (int a = desde; a < nlet; ++a) {
        if (i == 1 && (W2g[0][0] == a || W2g[0][1] == a)) continue;
        for (int b = a + 1; b < nlet; ++b) {
            if (i == 1 && (W2g[0][0] == b || W2g[0][1] == b)) continue;
            W2g[i][0] = a; W2g[i][1] = b;
            elige_W2(i + 1, a + 1);
        }
    }
}

int main(int argc, char** argv) {
    if (argc < 2) { std::printf("Uso: ./control_tres_pasos_l c [m mod res] [e N]\n"); return 2; }
    c = std::atoi(argv[1]);
    for (int i = 2; i < argc; ++i) {
        if (argv[i][0] == 'm') { modulo = std::atoi(argv[i + 1]); resto_m = std::atoi(argv[i + 2]); i += 2; }
        if (argv[i][0] == 'e') max_ej = std::atoi(argv[++i]);
        if (argv[i][0] == 'p') solo_separadas = true;
    }
    if (c < 11 || c > 14) { std::printf("Pide 11 <= c <= 14.\n"); return 2; }
    n = c - 2; nlet = c - 2;
    for (int u = 0; u < c - 3; ++u) for (int v = u + 1; v < c - 3; ++v) for (int x = v + 1; x < c - 3; ++x) for (int y = x + 1; y < c - 3; ++y) {
        W0g[0][0] = u; W0g[0][1] = v; W0g[1][0] = x; W0g[1][1] = y;
        for (int p = 0; p < nlet; ++p) for (int h = p + 1; h < nlet; ++h) {
            if (h <= y) continue;
            for (int r = h + 1; r < nlet; ++r) for (int s = r + 1; s < nlet; ++s) {
                p_ = p; h_ = h; r_ = r; s_ = s;
                elige_W2(0, 0);
            }
        }
    }
    std::printf("c=%d", c);
    if (solo_separadas) std::printf(" separadas");
    if (modulo > 1) std::printf(" m=%d/%d", resto_m, modulo);
    std::printf(": ventanas %lld de %lld; con cerradas %lld; cerradas %lld; pares (C, D) %lld; excepciones %lld\n", ventanas, total_ventanas, con_cerradas, n_cerradas, n_pares, n_malas);
    std::printf(n_malas ? "HAY EXCEPCIONES\n" : "SIN EXCEPCIONES\n");
    return n_malas ? 1 : 0;
}
