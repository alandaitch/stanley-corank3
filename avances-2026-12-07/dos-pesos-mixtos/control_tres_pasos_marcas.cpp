// Control de TRES_PASOS_TIPO_L.md. Ningún humano revisó este programa.
//
// Un paso con letras marcadas. Las letras son 0..k-1, por peso. La letra nueva es k-1.
// D recorre toda permutación de las letras 0..k-2: es una disposición sin parejas.
// El destino tiene dos parejas, Q1 y Q2. Las demás letras son sueltas.
// Marcas: p < h < r < s (s es r'). Cada pareja {a, b} tiene los pesos de (a): b > s, y a < r o a > s.
// Letras de más, según la parte: una letra especial libre (más liviana que h), o una letra genérica z.
//
// Una continuación C de D tiene SALIDA si falla alguna de estas condiciones:
//   R  régimen: r y s están entre p y h;
//   S  ninguna pareja separa a las letras p, h, r, s que quedan fuera de ella;
//   M  las dos parejas quedan en lados opuestos;
//   A  (a3): del lado de afuera de una pareja no hay letra especial libre (una sola se admite si a > s);
//   C  (c): ningún bloque entre p y la más lejana de r y s tiene una letra especial libre.
// Clases de D: MUERTA (sin continuación), CON SALIDA (alguna continuación tiene salida),
//              ATRAPADA (tiene continuación y ninguna tiene salida).
//
// Uso: ./control_tres_pasos_marcas parte [amplia] [detalle]
//   detalle: escribe una línea por instancia. Sirve para comparar con control_tres_pasos_marcas.py.
//   parte 1: toda instancia sin letras de más. Pide: con parejas no separadas no hay D muerta;
//            con parejas separadas no hay D atrapada, y una D es muerta si y solo si está en la excepción.
//   parte 2: parejas no separadas, con una letra especial libre. Recorre las instancias con D atrapada
//            en la parte 1 (con «amplia», todas). Pide: ninguna D muerta y ninguna D atrapada.
//   parte 3: parejas separadas, con una letra genérica z de peso entre las dos letras de la pareja pesada.
//            Pide: ninguna D atrapada, y una D es muerta si y solo si está en la excepción.
//   parte 4: parejas separadas, con una letra genérica z de cualquier peso. No pide «ninguna atrapada»: cuenta.
//            Pide: si z es más liviana que la letra pesada b de la pareja pesada, una D es muerta
//            si y solo si está en la excepción.
// Excepción (Lema P, punto 2): toda letra de D con peso entre las dos letras de la pareja pesada
// está estrictamente entre las dos letras de la pareja liviana.
//
// Compilar: c++ -O2 -std=c++17 -o control_tres_pasos_marcas control_tres_pasos_marcas.cpp
// El núcleo (orden de Gale y búsqueda) es el de control_tres_pasos_l.cpp.

#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <set>
#include <string>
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


// ---------------------------------------------------------------- instancias

struct Inst {
    int k;                  // cantidad de letras del destino; la letra nueva es k-1
    int p, h, r, s;         // marcas
    int Q[2][2];            // parejas del destino, con Q[0][1] < Q[1][1]
    int sigma;              // letra especial libre, o -1
    int z;                  // letra genérica de más, o -1
};

static Inst I;
static mask blq[16];
static int nbq;
static bool separadas;      // las dos letras de Q[0] son más livianas que las dos de Q[1]

static void arma_bloques() {
    nbq = 0;
    mask en = 0;
    for (int i = 0; i < 2; ++i) {
        blq[nbq++] = (1u << I.Q[i][0]) | (1u << I.Q[i][1]);
        en |= blq[nbq - 1];
    }
    for (int x = 0; x < I.k; ++x)
        if (!(en >> x & 1)) blq[nbq++] = 1u << x;
}

// ¿La continuación tiene salida? orden[i] es el índice del bloque puesto en el lugar i.
static bool sale(const int* orden) {
    int pos[16];
    for (int i = 0; i < nbq; ++i)
        for (int x = 0; x < I.k; ++x)
            if (blq[orden[i]] >> x & 1) pos[x] = i;
    int lo = std::min(pos[I.p], pos[I.h]), hi = std::max(pos[I.p], pos[I.h]);
    if (!(lo < pos[I.r] && pos[I.r] < hi && lo < pos[I.s] && pos[I.s] < hi)) return true;      // R
    const int marcas[4] = {I.p, I.h, I.r, I.s};
    int lado[2], pq[2];
    for (int i = 0; i < 2; ++i) {
        pq[i] = pos[I.Q[i][0]];
        bool antes = false, despues = false;
        for (int j = 0; j < 4; ++j) {
            int x = marcas[j];
            if (x == I.Q[i][0] || x == I.Q[i][1]) continue;
            if (pos[x] < pq[i]) antes = true; else despues = true;
        }
        if (antes && despues) return true;                                                 // S
        lado[i] = despues ? 0 : 1;          // 0: izquierda, las letras marcadas son posteriores
    }
    if (lado[0] == lado[1]) return true;                                                   // M
    if (I.sigma >= 0) {
        for (int i = 0; i < 2; ++i) {
            bool afuera = lado[i] == 0 ? pos[I.sigma] < pq[i] : pos[I.sigma] > pq[i];
            if (afuera && I.Q[i][0] < I.r) return true;                                    // A
        }
        int dr = std::abs(pos[I.r] - pos[I.p]), ds = std::abs(pos[I.s] - pos[I.p]);
        int rho = dr > ds ? I.r : I.s;
        int l2 = std::min(pos[I.p], pos[rho]), h2 = std::max(pos[I.p], pos[rho]);
        if (l2 < pos[I.sigma] && pos[I.sigma] < h2) return true;                           // C
    }
    return false;
}

enum { MUERTA = 0, CON_SALIDA = 1, ATRAPADA = 2 };

static int clasifica(const std::vector<int>& D) {
    mask Dbl[16];
    int nD = (int)D.size();
    for (int i = 0; i < nD; ++i) Dbl[i] = 1u << D[i];
    static Busca b;
    b.prepara(Dbl, nD, blq, nbq, I.k - 1);
    auto f = [&](const int* orden) -> bool { return sale(orden); };
    int r = b.rec(0, 0, 0, 0, 0, f);
    return r == 2 ? CON_SALIDA : r == 1 ? ATRAPADA : MUERTA;
}

// Excepción del Lema P, con parejas separadas. La pareja liviana es Q[0] y la pesada es Q[1].
static bool excepcion(const std::vector<int>& D) {
    int pos[16];
    for (int i = 0; i < (int)D.size(); ++i) pos[D[i]] = i;
    int lo = std::min(pos[I.Q[0][0]], pos[I.Q[0][1]]), hi = std::max(pos[I.Q[0][0]], pos[I.Q[0][1]]);
    for (int x : D)
        if (x >= I.Q[1][0] && x <= I.Q[1][1] && !(lo < pos[x] && pos[x] < hi)) return false;
    return true;
}

static std::string texto_inst() {
    char buf[240];
    std::snprintf(buf, sizeof buf, "k=%d; p h r s = %d %d %d %d; parejas {%d,%d} {%d,%d}", I.k, I.p, I.h, I.r, I.s,
                  I.Q[0][0], I.Q[0][1], I.Q[1][0], I.Q[1][1]);
    std::string t = buf;
    if (I.sigma >= 0) t += "; especial libre " + std::to_string(I.sigma);
    if (I.z >= 0) t += "; z = " + std::to_string(I.z);
    return t;
}

// Agrega una letra de peso w: las letras de peso w o más suben un lugar.
static Inst con_letra(const Inst& J, int w, bool especial) {
    Inst K = J;
    K.k = J.k + 1;
    auto sube = [&](int x) { return x >= w ? x + 1 : x; };
    K.p = sube(J.p); K.h = sube(J.h); K.r = sube(J.r); K.s = sube(J.s);
    for (int i = 0; i < 2; ++i)
        for (int j = 0; j < 2; ++j) K.Q[i][j] = sube(J.Q[i][j]);
    if (J.sigma >= 0) K.sigma = sube(J.sigma);
    if (J.z >= 0) K.z = sube(J.z);
    if (especial) K.sigma = w; else K.z = w;
    return K;
}

static long long errores = 0;
static void error(const char* que, const std::vector<int>& D) {
    ++errores;
    if (errores <= 20) {
        std::printf("ERROR: %s. %s; D:", que, texto_inst().c_str());
        for (int x : D) std::printf(" %d", x);
        std::printf("\n");
    }
}

struct Cuenta { long long D = 0, muertas = 0, con_salida = 0, atrapadas = 0, en_excepcion = 0; };

// Recorre toda D sin parejas de la instancia I. modo: 0 no separadas, 1 separadas. pide_sin_atrapadas: según la parte.
static Cuenta recorre(bool pide_sin_atrapadas, bool pide_exacta) {
    arma_bloques();
    Cuenta c;
    std::vector<int> D(I.k - 1);
    for (int i = 0; i < I.k - 1; ++i) D[i] = i;
    do {
        ++c.D;
        int cl = clasifica(D);
        if (cl == MUERTA) ++c.muertas; else if (cl == CON_SALIDA) ++c.con_salida; else ++c.atrapadas;
        if (!separadas) {
            if (cl == MUERTA) error("D muerta con parejas no separadas", D);
        } else {
            bool ex = excepcion(D);
            if (ex) ++c.en_excepcion;
            if (!ex && cl == MUERTA) error("D muerta fuera de la excepción", D);
            if (pide_exacta && ex && cl != MUERTA) error("D con continuación dentro de la excepción", D);
        }
        if (pide_sin_atrapadas && cl == ATRAPADA) error("D atrapada", D);
    } while (std::next_permutation(D.begin(), D.end()));
    return c;
}

// Llama a f con cada instancia sin letras de más.
template <class F>
static void instancias(F f) {
    for (int k = 6; k <= 9; ++k)
    for (int p = 0; p < k - 1; ++p) for (int h = p + 1; h < k - 1; ++h)
    for (int r = h + 1; r < k - 1; ++r) for (int s = r + 1; s < k - 1; ++s)
    for (int b1 = s + 1; b1 < k; ++b1) for (int b2 = b1 + 1; b2 < k; ++b2)
    for (int a1 = 0; a1 < b1; ++a1) for (int a2 = 0; a2 < b2; ++a2) {
        if (a1 == a2 || a1 == b2 || a2 == b1) continue;
        if ((a1 >= r && a1 <= s) || (a2 >= r && a2 <= s)) continue;
        mask papeles = (1u << p) | (1u << h) | (1u << r) | (1u << s) | (1u << a1) | (1u << b1) | (1u << a2) | (1u << b2);
        mask de_D = (1u << (k - 1)) - 1;
        if ((papeles & de_D) != de_D) continue;       // toda letra de D tiene un papel
        I.k = k; I.p = p; I.h = h; I.r = r; I.s = s;
        I.Q[0][0] = a1; I.Q[0][1] = b1; I.Q[1][0] = a2; I.Q[1][1] = b2;
        I.sigma = -1; I.z = -1;
        separadas = b1 < a2;
        f();
    }
}

int main(int argc, char** argv) {
    if (argc < 2) { std::printf("Uso: %s parte [amplia]\n", argv[0]); return 2; }
    int parte = std::atoi(argv[1]);
    bool amplia = false, detalle = false;
    for (int i = 2; i < argc; ++i) {
        if (argv[i][0] == 'a') amplia = true;
        if (argv[i][0] == 'd') detalle = true;
    }
    long long ninst[2] = {0, 0}, con_atr[2] = {0, 0};
    Cuenta tot[2];
    auto suma = [&](const Cuenta& c) {
        Cuenta& t = tot[separadas];
        t.D += c.D; t.muertas += c.muertas; t.con_salida += c.con_salida; t.atrapadas += c.atrapadas; t.en_excepcion += c.en_excepcion;
        ++ninst[separadas];
        if (c.atrapadas) ++con_atr[separadas];
        if (detalle)
            std::printf("inst %s | D %lld muertas %lld atrapadas %lld excepcion %lld\n", texto_inst().c_str(), c.D, c.muertas, c.atrapadas, c.en_excepcion);
    };
    if (parte == 1) {
        instancias([&]() {
            Cuenta c = recorre(separadas, separadas);
            suma(c);
            if (c.atrapadas) std::printf("  con D atrapadas: %s; %lld de %lld\n", texto_inst().c_str(), c.atrapadas, c.D);
        });
    } else if (parte == 2) {
        instancias([&]() {
            if (separadas) return;
            Inst J = I;
            if (!amplia) {
                Cuenta c0 = recorre(false, false);
                if (!c0.atrapadas) return;
            }
            for (int w = 0; w <= J.h; ++w) {
                I = con_letra(J, w, true);
                Cuenta c = recorre(true, false);
                suma(c);
            }
            I = J;
        });
    } else if (parte == 3 || parte == 4) {
        instancias([&]() {
            if (!separadas) return;
            Inst J = I;
            for (int w = 0; w <= J.k - 1; ++w) {
                bool entre = w > J.Q[1][0] && w <= J.Q[1][1];
                if (parte == 3 && !entre) continue;
                I = con_letra(J, w, false);
                bool liviana = I.z < I.Q[1][1];
                Cuenta c = recorre(parte == 3, parte == 3 || liviana);
                suma(c);
                if (parte == 4 && c.atrapadas)
                    std::printf("  con D atrapadas: %s; %lld de %lld\n", texto_inst().c_str(), c.atrapadas, c.D);
            }
            I = J;
        });
    } else { std::printf("parte desconocida\n"); return 2; }
    const char* nombre[2] = {"no separadas", "separadas"};
    for (int q = 0; q < 2; ++q) {
        if (!ninst[q]) continue;
        std::printf("parte %d%s, parejas %s: instancias %lld; con D atrapadas %lld; D %lld; muertas %lld; con salida %lld; atrapadas %lld",
                    parte, amplia ? " amplia" : "", nombre[q], ninst[q], con_atr[q], tot[q].D, tot[q].muertas, tot[q].con_salida, tot[q].atrapadas);
        if (q == 1) std::printf("; en la excepción %lld", tot[q].en_excepcion);
        std::printf("\n");
    }
    std::printf(errores ? "HAY ERRORES: %lld\n" : "TODO BIEN\n", errores);
    return errores ? 1 : 0;
}
