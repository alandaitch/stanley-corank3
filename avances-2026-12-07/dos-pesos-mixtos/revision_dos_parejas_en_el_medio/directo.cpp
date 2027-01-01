// directo.cpp
// Comprobaciones sin reduccion, hechos 1 y 2, y limites del 7.
// W_{c-1} tiene m letras. La letra nueva es g = m.
// Uso:
//   directo hechos mmax        Hechos 1 y 2 en toda B muerta, con toda palabra W_c.
//   directo props m            Proposiciones L, M y N sin reduccion, con m letras.
//   directo limites            Limites (a), (b), (c) y (d).
#include "formas.hpp"
#include <map>

static std::vector<uint8_t> buf(1 << MAXB);

static inline Mask quitar(Mask X, int z) {
    Mask bajo = X & (bit(z) - 1);
    Mask alto = (X >> (z + 1)) << z;
    return bajo | alto;
}

static Palabra quitar_pal(const Palabra& W, int z) {
    Palabra R; R.m = W.m - 1;
    for (auto& p : W.par) {
        int a = p.first, b = p.second;
        R.par.push_back({a > z ? a - 1 : a, b > z ? b - 1 : b});
    }
    return R;
}

template <class F>
static void cada_disposicion(const Palabra& W, F f) {
    std::vector<Mask> bl = W.bloques();
    int nb = (int)bl.size();
    std::vector<int> perm(nb);
    for (int i = 0; i < nb; i++) perm[i] = i;
    Mask D[MAXB];
    do {
        for (int i = 0; i < nb; i++) D[i] = bl[perm[i]];
        f((const Mask*)D, nb);
    } while (std::next_permutation(perm.begin(), perm.end()));
}

static bool es_viva(const Mask* D, int nb, int m, const PalE& E) {
    Pref pf; prefijos(D, nb, m, pf);
    return viva(pf, E, buf.data());
}

// ---------------- Hechos 1 y 2 ----------------
static void hechos(int mmax) {
    printf("== Hechos 1 y 2: toda B muerta, toda palabra W_c ==\n");
    printf("m | pares (B, W_c) | B muertas | partidas (hecho 1) | partidas vivas | quitadas (hecho 2) | quitadas vivas | vivas con B sin z muerta\n");
    for (int m = 2; m <= mmax; m++) {
        auto viejas = emparejamientos(m, 0, 99);
        auto nuevas = emparejamientos(m + 1, 0, 99);
        std::vector<PalE> EN(nuevas.size());
        std::vector<Palabra> PN(nuevas.size());
        for (size_t i = 0; i < nuevas.size(); i++) {
            PN[i].m = m + 1; PN[i].par = nuevas[i];
            EN[i].prepara(PN[i].bloques(), m);
        }
        long long pares = 0, muertas = 0, part = 0, part_vivas = 0, quit = 0, quit_vivas = 0, alreves = 0;
        for (auto& pv : viejas) {
            Palabra W; W.m = m; W.par = pv;
            cada_disposicion(W, [&](const Mask* D, int nb) {
                Pref pf; prefijos(D, nb, m, pf);
                for (size_t i = 0; i < nuevas.size(); i++) {
                    pares++;
                    bool v = viva(pf, EN[i], buf.data());
                    // Hecho 2 y su direccion falsa: quitar una letra suelta en las dos palabras.
                    for (int z = 0; z < m; z++) {
                        if (!W.suelta(z) || !PN[i].suelta(z)) continue;
                        Mask Dm[MAXB]; int k = 0;
                        for (int j = 0; j < nb; j++) if (D[j] != bit(z)) Dm[k++] = quitar(D[j], z);
                        Palabra Nm = quitar_pal(PN[i], z);
                        PalE Em; Em.prepara(Nm.bloques(), m - 1);
                        bool vm = es_viva(Dm, k, m - 1, Em);
                        if (!v) { quit++; if (vm) quit_vivas++; }
                        else if (!vm) alreves++;
                    }
                    if (v) continue;
                    muertas++;
                    // Hecho 1: partir cada pareja, en los dos ordenes.
                    for (int j = 0; j < nb; j++) {
                        if (pc(D[j]) != 2) continue;
                        int a = __builtin_ctz(D[j]), b = 31 - __builtin_clz(D[j]);
                        for (int o = 0; o < 2; o++) {
                            Mask Dp[MAXB]; int k = 0;
                            for (int t = 0; t < nb; t++) {
                                if (t != j) { Dp[k++] = D[t]; continue; }
                                Dp[k++] = bit(o ? b : a);
                                Dp[k++] = bit(o ? a : b);
                            }
                            part++;
                            if (es_viva(Dp, k, m, EN[i])) part_vivas++;
                        }
                    }
                }
            });
        }
        printf("%d | %lld | %lld | %lld | %lld | %lld | %lld | %lld\n", m, pares, muertas, part, part_vivas, quit, quit_vivas, alreves);
        fflush(stdout);
    }
}

// ---------------- Proposiciones sin reduccion ----------------
static void props(int m) {
    printf("== Proposiciones L, M y N sin reduccion, con %d letras en W_{c-1} ==\n", m);
    auto viejas = emparejamientos(m, 0, 99);
    long long M_n = 0, M_muertas = 0, L_n = 0, L_muertas = 0, L_dos = 0;
    long long N1_n = 0, N1_muertas = 0, Nr_n = 0, Nr_muertas = 0, Nr_sinforma = 0, Nr_forma_vivas = 0, Nr_forma = 0;
    long long rodeadas = 0, rodeadas_muertas = 0;
    for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) for (int x = v + 1; x < m; x++) for (int y = x + 1; y < m; y++) {
        Cima c{u, v, x, y, true};
        Palabra N; N.m = m + 1; N.par = {{u, v}, {x, y}};
        PalE E; E.prepara(N.bloques(), m);
        for (auto& pv : viejas) {
            Palabra W; W.m = m; W.par = pv;
            int np = (int)pv.size();
            int livianas = 0, pesadas = 0;
            for (auto& p : pv) {
                if (p.first < x && p.second < x) livianas++;
                if (p.first > y || p.second > y) pesadas++;
            }
            cada_disposicion(W, [&](const Mask* D, int nb) {
                Vista w = vista(D, nb, m, c);
                bool rod = rodeada(w);
                bool enM = np >= 3;
                bool enL = rod && livianas > 0;
                bool enN = np == 2 && pesadas == 2;
                if (!enM && !enL && !enN && !rod) return;
                bool vv = es_viva(D, nb, m, E);
                if (rod) { rodeadas++; if (!vv) rodeadas_muertas++; }
                if (enM) { M_n++; if (!vv) M_muertas++; }
                if (enL) { L_n++; if (np <= 2) L_dos++; if (!vv) L_muertas++; }
                if (enN) {
                    FormaN f = forma_N(w, m);
                    if (!f.p1) { N1_n++; if (!vv) N1_muertas++; }
                    else {
                        Nr_n++;
                        if (!vv) { Nr_muertas++; if (!f.todo()) Nr_sinforma++; }
                        if (f.todo()) { Nr_forma++; if (vv) Nr_forma_vivas++; }
                    }
                }
            });
        }
    }
    printf("Proposicion M (tres parejas o mas, y <= c-2): %lld disposiciones, %lld muertas\n", M_n, M_muertas);
    printf("Proposicion L (rodeada con pareja liviana): %lld disposiciones, %lld muertas\n", L_n, L_muertas);
    printf("  de ellas, con a lo sumo dos parejas en W_{c-1}: %lld\n", L_dos);
    printf("Proposicion N, punto 1 (una suelta de u a y fuera de las puntas): %lld disposiciones, %lld muertas\n", N1_n, N1_muertas);
    printf("Proposicion N, las otras con dos parejas con letra pesada: %lld disposiciones, %lld muertas, %lld muertas sin la forma\n", Nr_n, Nr_muertas, Nr_sinforma);
    printf("  con la forma completa: %lld; de ellas vivas: %lld\n", Nr_forma, Nr_forma_vivas);
    printf("dato: disposiciones rodeadas: %lld; muertas: %lld\n", rodeadas, rodeadas_muertas);
}

// ---------------- Limites ----------------
static std::vector<Mask> leer(const char* s) {
    std::vector<Mask> out;
    const char* p = s;
    while (*p) {
        if (*p == ' ') { p++; continue; }
        if (*p == '[') {
            p++;
            Mask b = 0;
            while (*p != ']') {
                if (*p == ' ') { p++; continue; }
                int z = (int)strtol(p, (char**)&p, 10);
                b |= bit(z);
            }
            p++;
            out.push_back(b);
        } else {
            int z = (int)strtol(p, (char**)&p, 10);
            out.push_back(bit(z));
        }
    }
    return out;
}

static bool viva_txt(const char* s, int m, int u, int v, int x, int y) {
    std::vector<Mask> B = leer(s);
    Palabra N; N.m = m + 1; N.par = {{u, v}, {x, y}};
    PalE E; E.prepara(N.bloques(), m);
    return es_viva(B.data(), (int)B.size(), m, E);
}

static void limites() {
    printf("== Limite (a): ejemplos con dos parejas con letra pesada, cima {0,1},{2,3} ==\n");
    printf("[0 4] 2 3 [1 5]: %s\n", viva_txt("[0 4] 2 3 [1 5]", 6, 0, 1, 2, 3) ? "viva" : "muerta");
    printf("[1 4] 2 3 0 [5 6]: %s\n", viva_txt("[1 4] 2 3 0 [5 6]", 7, 0, 1, 2, 3) ? "viva" : "muerta");
    printf("[4 5] 0 2 3 1 [6 7]: %s\n", viva_txt("[4 5] 0 2 3 1 [6 7]", 8, 0, 1, 2, 3) ? "viva" : "muerta");

    printf("== Limite (b): disposiciones muertas con una pareja liviana ==\n");
    printf("ejemplo: cima {2,3},{4,5}, B = 2 [0 1] 4 3: %s\n", viva_txt("2 [0 1] 4 3", 5, 2, 3, 4, 5) ? "viva" : "muerta");
    printf("m | caso | pares (B muerta con pareja liviana, cima) | con (H) | rodeadas | pares (B muerta con pareja liviana), B distintas\n");
    long long acum[2][2] = {{0, 0}, {0, 0}};
    long long acum_B = 0, acum_B_L = 0, acum_BH = 0, acum_una = 0;
    for (int m = 4; m <= 8; m++) {
        auto viejas = emparejamientos(m, 1, 99);
        long long n[2][2] = {{0, 0}, {0, 0}}, rod = 0, una = 0;   // [caso G][con H]
        long long nB = 0, nBL = 0, nBH = 0;
        for (auto& pv : viejas) {
            Palabra W; W.m = m; W.par = pv;
            cada_disposicion(W, [&](const Mask* D, int nb) {
                bool alguna = false, algunaL = false, algunaH = false;
                for (int u = 0; u <= m; u++) for (int v = u + 1; v <= m; v++) for (int x = v + 1; x <= m; x++) for (int y = x + 1; y <= m; y++) {
                    int liv = 0;
                    for (auto& p : pv) if (p.first < x && p.second < x) liv++;
                    if (!liv) continue;
                    Cima c{u, v, x, y, true};
                    Palabra N; N.m = m + 1; N.par = {{u, v}, {x, y}};
                    PalE E; E.prepara(N.bloques(), m);
                    if (es_viva(D, nb, m, E)) continue;
                    bool H = hipotesis_H(W, c, m);
                    int G = (y == m) ? 1 : 0;
                    n[G][0]++;
                    if (liv == 1) una++;
                    if (H) n[G][1]++;
                    alguna = true;
                    if (!G) algunaL = true;
                    if (H) algunaH = true;
                    if (!G) { Vista w = vista(D, nb, m, c); if (rodeada(w)) rod++; }
                }
                if (alguna) nB++;
                if (algunaL) nBL++;
                if (algunaH) nBH++;
            });
        }
        for (int G = 0; G < 2; G++) for (int h = 0; h < 2; h++) acum[G][h] += n[G][h];
        acum_B += nB; acum_B_L += nBL; acum_BH += nBH; acum_una += una;
        printf("%d | y<=c-2 | %lld | %lld | %lld\n", m, n[0][0], n[0][1], rod);
        printf("%d | y=c-1  | %lld | %lld | 0\n", m, n[1][0], n[1][1]);
        printf("%d | todos  | %lld | %lld | %lld | B distintas: %lld; con alguna cima de y<=c-2: %lld; con alguna cima con (H): %lld\n", m, n[0][0] + n[1][0], n[0][1] + n[1][1], rod, nB, nBL, nBH);
        printf("  acumulado hasta %d letras: pares %lld (y<=c-2: %lld; y=c-1: %lld); con (H) %lld (y<=c-2: %lld; y=c-1: %lld); B distintas %lld, %lld, %lld\n",
               m, acum[0][0] + acum[1][0], acum[0][0], acum[1][0], acum[0][1] + acum[1][1], acum[0][1], acum[1][1], acum_B, acum_B_L, acum_BH);
        printf("  pares con exactamente una pareja liviana: %lld; acumulado: %lld\n", una, acum_una);
        fflush(stdout);
    }

    printf("== Limite (c): nucleos con tres parejas e y = c-1 ==\n");
    printf("ejemplo: cima {0,7},{8,9}, B = 0 8 [1 2] [3 4] [5 6] 7: %s\n", viva_txt("0 8 [1 2] [3 4] [5 6] 7", 9, 0, 7, 8, 9) ? "viva" : "muerta");
    printf("m | nucleos | con (H) | disposiciones | muertas | muertas con (H) | muertas con las tres parejas livianas | muertas con x = m-1\n");
    for (int m = 6; m <= 9; m++) {
        auto emps = emparejamientos(m, 3, 3);
        long long nuc = 0, nucH = 0, disp = 0, muertas = 0, muertasH = 0, tresliv = 0, xtop = 0;
        int y = m;
        for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) for (int x = v + 1; x < m; x++) {
            Cima c{u, v, x, y, true};
            Mask cima = bit(u) | bit(v) | bit(x);
            Palabra N; N.m = m + 1; N.par = {{u, v}, {x, y}};
            PalE E; E.prepara(N.bloques(), m);
            for (auto& pv : emps) {
                Palabra W; W.m = m; W.par = pv;
                Mask sueltas = (bit(m) - 1) & ~W.enpareja();
                if (sueltas & ~cima) continue;
                bool H = hipotesis_H(W, c, m);
                nuc++; if (H) nucH++;
                int liv = 0;
                for (auto& p : pv) if (p.first < x && p.second < x) liv++;
                cada_disposicion(W, [&](const Mask* D, int nb) {
                    disp++;
                    if (es_viva(D, nb, m, E)) return;
                    muertas++;
                    if (H) muertasH++;
                    if (liv == 3) tresliv++;
                    if (x == m - 1) xtop++;
                });
            }
        }
        printf("%d | %lld | %lld | %lld | %lld | %lld | %lld | %lld\n", m, nuc, nucH, disp, muertas, muertasH, tresliv, xtop);
    }

    printf("== Limite (d): insertar una letra suelta en [0 4] 2 3 [1 5], cima {0,1},{2,3} ==\n");
    {
        std::vector<Mask> B = leer("[0 4] 2 3 [1 5]");
        int nvivas = 0, total = 0;
        for (int r = 0; r <= 6; r++) {          // rango de la letra nueva: queda con el rotulo r
            for (int lugar = 0; lugar <= 4; lugar++) {
                std::vector<Mask> Bp;
                auto sube = [&](Mask b) {
                    Mask bajo = b & (bit(r) - 1);
                    Mask alto = (b >> r) << (r + 1);
                    return bajo | alto;
                };
                for (int j = 0; j <= 4; j++) {
                    if (j == lugar) Bp.push_back(bit(r));
                    if (j < 4) Bp.push_back(sube(B[j]));
                }
                int cu = 0 >= r ? 1 : 0, cv = 1 >= r ? 2 : 1, cx = 2 >= r ? 3 : 2, cy = 3 >= r ? 4 : 3;
                Palabra N; N.m = 8; N.par = {{cu, cv}, {cx, cy}};
                PalE E; E.prepara(N.bloques(), 7);
                bool vv = es_viva(Bp.data(), (int)Bp.size(), 7, E);
                total++;
                if (vv) nvivas++;
                printf("  rango %d, lugar %d: %s con la cima {%d,%d},{%d,%d}: %s\n", r, lugar, texto(Bp.data(), (int)Bp.size()).c_str(), cu, cv, cx, cy, vv ? "viva" : "muerta");
            }
        }
        printf("inserciones: %d; vivas: %d; muertas: %d\n", total, nvivas, total - nvivas);
    }
}

int main(int argc, char** argv) {
    std::string modo = argc > 1 ? argv[1] : "limites";
    if (modo == "hechos") hechos(argc > 2 ? atoi(argv[2]) : 6);
    else if (modo == "props") props(argc > 2 ? atoi(argv[2]) : 8);
    else if (modo == "limites") limites();
    return 0;
}
