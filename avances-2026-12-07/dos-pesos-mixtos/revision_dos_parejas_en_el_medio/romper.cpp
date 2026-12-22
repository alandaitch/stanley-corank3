// romper.cpp
// Intentos de romper las hipotesis de la nota.
// Uso:
//   romper hecho2 mmax      Hecho 2 sin pedir "z suelta en W_c".
//   romper N m              Proposicion N: muertas con dos parejas, por tipo de pareja.
//   romper L m              Proposicion L: muertas con pareja liviana, por testigos.
//   romper nucleos          Lista las muertas de la base de la Proposicion N.
//   romper Lprima           Base con una pareja liviana y una sola letra pesada.
//   romper sinH mmax        Muertas con (H) y sin (H), con toda palabra y toda cima.
//   romper insertar archivo Inserta una letra generica en cada falla de la lista.
//   romper partir archivo   Hecho 3 y limite (f) en cada falla de la lista.
#include "formas.hpp"
#include <map>
#include <sstream>

static std::vector<uint8_t> buf(1 << MAXB), fin(1 << MAXB), buf2(1 << MAXB);

static inline Mask quitar(Mask X, int z) {
    Mask bajo = X & (bit(z) - 1);
    Mask alto = (X >> (z + 1)) << z;
    return bajo | alto;
}
// Abre un lugar en el rotulo r: las letras mayores o iguales que r suben uno.
static inline Mask subir(Mask X, int r) {
    Mask bajo = X & (bit(r) - 1);
    Mask alto = (X >> r) << (r + 1);
    return bajo | alto;
}
static Palabra subir_pal(const Palabra& W, int r) {
    Palabra R; R.m = W.m + 1;
    for (auto& p : W.par) R.par.push_back({p.first >= r ? p.first + 1 : p.first, p.second >= r ? p.second + 1 : p.second});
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

// ---------- Hecho 2 sin la hipotesis "z suelta en W_c" ----------
static void hecho2(int mmax) {
    printf("== Hecho 2 sin pedir que z sea suelta en W_c ==\n");
    printf("z es suelta en W_{c-1} y esta en una pareja de W_c. Al quitar z, su companera queda suelta.\n");
    printf("m | B muertas con una z asi | B sin z viva\n");
    for (int m = 2; m <= mmax; m++) {
        auto viejas = emparejamientos(m, 0, 99);
        auto nuevas = emparejamientos(m + 1, 1, 99);
        long long casos = 0, malos = 0;
        std::string ejemplo;
        for (auto& pn : nuevas) {
            Palabra N; N.m = m + 1; N.par = pn;
            PalE E; E.prepara(N.bloques(), m);
            for (auto& pv : viejas) {
                Palabra W; W.m = m; W.par = pv;
                cada_disposicion(W, [&](const Mask* D, int nb) {
                    if (es_viva(D, nb, m, E)) return;
                    for (int z = 0; z < m; z++) {
                        if (!W.suelta(z) || N.suelta(z)) continue;
                        casos++;
                        Mask Dm[MAXB]; int k = 0;
                        for (int j = 0; j < nb; j++) if (D[j] != bit(z)) Dm[k++] = quitar(D[j], z);
                        Palabra Nm; Nm.m = m;
                        for (auto& p : pn) {
                            if (p.first == z || p.second == z) continue;
                            Nm.par.push_back({p.first > z ? p.first - 1 : p.first, p.second > z ? p.second - 1 : p.second});
                        }
                        PalE Em; Em.prepara(Nm.bloques(), m - 1);
                        if (es_viva(Dm, k, m - 1, Em)) {
                            malos++;
                            if (ejemplo.empty())
                                ejemplo = "B = " + texto(D, nb) + ", W_c con " + texto_par(pn) + ", z = " + std::to_string(z) +
                                          "; B sin z = " + texto(Dm, k) + ", W_c sin z con " + texto_par(Nm.par);
                        }
                    }
                });
            }
        }
        printf("%d | %lld | %lld\n", m, casos, malos);
        if (!ejemplo.empty()) printf("  ejemplo: %s\n", ejemplo.c_str());
    }
}

// ---------- Proposicion N por tipo de pareja ----------
static void propN(int m) {
    printf("== Muertas con exactamente dos parejas, %d letras en W_{c-1}, y <= c-2 ==\n", m);
    printf("clase: parejas con letra pesada / parejas livianas / parejas con letra de I\n");
    struct Q { long long n = 0, muertas = 0, m1 = 0, m2 = 0, m3 = 0, m4a = 0, m4b = 0, forma = 0, H = 0, muertasH = 0; };
    std::map<std::string, Q> tab;
    long long v_entre = 0, dos = 0, u_en_par = 0, v_en_par = 0, ladov_uv = 0;
    auto viejas = emparejamientos(m, 2, 2);
    for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) for (int x = v + 1; x < m; x++) for (int y = x + 1; y < m; y++) {
        Cima c{u, v, x, y, true};
        Palabra N; N.m = m + 1; N.par = {{u, v}, {x, y}};
        PalE E; E.prepara(N.bloques(), m);
        for (auto& pv : viejas) {
            Palabra W; W.m = m; W.par = pv;
            int pes = 0, liv = 0, conI = 0;
            for (auto& p : pv) {
                if (p.first > y || p.second > y) pes++;
                if (p.first < x && p.second < x) liv++;
                if ((p.first >= x && p.first <= y) || (p.second >= x && p.second <= y)) conI++;
            }
            bool H = hipotesis_H(W, c, m);
            char key[64]; snprintf(key, sizeof key, "%d/%d/%d", pes, liv, conI);
            Q& q = tab[key];
            cada_disposicion(W, [&](const Mask* D, int nb) {
                q.n++; if (H) q.H++;
                if (es_viva(D, nb, m, E)) return;
                q.muertas++; if (H) q.muertasH++;
                Vista w = vista(D, nb, m, c);
                FormaN f = forma_N(w, m);
                if (!f.p1) q.m1++;
                if (!f.p2) q.m2++;
                if (!f.p3) q.m3++;
                if (!f.p4a) q.m4a++;
                if (!f.p4b) q.m4b++;
                if (f.todo()) q.forma++;
                if (pes == 2) {
                    dos++;
                    // pareja del lado de v
                    int ip[2], np = 0;
                    for (int i = 0; i < nb; i++) if (pc(D[i]) == 2) ip[np++] = i;
                    int pu = w.pos[u], px = w.pos[x];
                    int ladov = (pu < px) ? ip[1] : ip[0];
                    Mask entre = 0;
                    for (int z = u + 1; z < v; z++) entre |= bit(z);
                    if (D[ladov] & entre) v_entre++;
                    Mask vx = 0;
                    for (int z = v + 1; z < x; z++) vx |= bit(z);
                    if ((D[ip[0]] | D[ip[1]]) & vx) ladov_uv++;
                    if (pc(D[w.pos[u]]) == 2) u_en_par++;
                    if (pc(D[w.pos[v]]) == 2) v_en_par++;
                }
            });
        }
    }
    printf("clase | disposiciones | muertas | muertas con (H) | fallan el punto 1 | 2 | 3 | 4 (letra de I) | 4 (lado de u) | con la forma completa\n");
    for (auto& kv : tab) {
        const Q& q = kv.second;
        printf("%s | %lld | %lld | %lld | %lld | %lld | %lld | %lld | %lld | %lld\n", kv.first.c_str(), q.n, q.muertas, q.muertasH, q.m1, q.m2, q.m3, q.m4a, q.m4b, q.forma);
    }
    printf("muertas con dos parejas con letra pesada: %lld\n", dos);
    printf("  la pareja del lado de v tiene una letra w con u < w < v: %lld\n", v_entre);
    printf("  alguna pareja tiene una letra w con v < w < x: %lld\n", ladov_uv);
    printf("  u esta en una pareja: %lld; v esta en una pareja: %lld\n", u_en_par, v_en_par);
}

// ---------- Proposicion L por testigos ----------
static void propL(int m) {
    printf("== Muertas con una pareja liviana, %d letras en W_{c-1}, y <= c-2 ==\n", m);
    long long t[2][2] = {{0, 0}, {0, 0}}, total = 0, dospes = 0, unapes = 0;
    std::string ej[2][2];
    auto viejas = emparejamientos(m, 1, 99);
    for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) for (int x = v + 1; x < m; x++) for (int y = x + 1; y < m; y++) {
        Cima c{u, v, x, y, true};
        Palabra N; N.m = m + 1; N.par = {{u, v}, {x, y}};
        PalE E; E.prepara(N.bloques(), m);
        for (auto& pv : viejas) {
            Palabra W; W.m = m; W.par = pv;
            bool liv = false;
            for (auto& p : pv) if (p.first < x && p.second < x) liv = true;
            if (!liv) continue;
            cada_disposicion(W, [&](const Mask* D, int nb) {
                if (es_viva(D, nb, m, E)) return;
                total++;
                Vista w = vista(D, nb, m, c);
                int primero = -1, ultimo = -1;
                for (int i = 0; i < nb; i++) if (D[i] & w.intervalo) { if (primero < 0) primero = i; ultimo = i; }
                bool antes = false, despues = false;
                for (int i = 0; i < primero; i++) if (D[i] & w.pesadas) antes = true;
                for (int i = ultimo + 1; i < nb; i++) if (D[i] & w.pesadas) despues = true;
                t[antes][despues]++;
                if (pc(w.pesadas) >= 2) dospes++;
                if (pc(w.pesadas) >= 1) unapes++;
                if (ej[antes][despues].empty())
                    ej[antes][despues] = "cima {" + std::to_string(u) + "," + std::to_string(v) + "},{" + std::to_string(x) + "," + std::to_string(y) + "}, B = " + texto(D, nb);
            });
        }
    }
    printf("muertas con pareja liviana: %lld; con alguna letra pesada: %lld; con dos letras pesadas o mas: %lld\n", total, unapes, dospes);
    printf("  sin testigo antes ni despues: %lld  %s\n", t[0][0], ej[0][0].c_str());
    printf("  con testigo solo antes: %lld  %s\n", t[1][0], ej[1][0].c_str());
    printf("  con testigo solo despues: %lld  %s\n", t[0][1], ej[0][1].c_str());
    printf("  rodeadas: %lld\n", t[1][1]);
}

// ---------- Las muertas de la base de la Proposicion N ----------
static void nucleos() {
    printf("== Muertas de los nucleos con dos parejas con letra pesada ==\n");
    long long total = 0, vivas_sin4a = 0, vivas_sin4b = 0, vivas_sin4ab = 0, vivas_forma = 0, muertas_sin_forma = 0;
    for (int m = 6; m <= 8; m++) {
        auto viejas = emparejamientos(m, 2, 2);
        for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) for (int x = v + 1; x < m; x++) for (int y = x + 1; y < m; y++) {
            Cima c{u, v, x, y, true};
            Mask cima = bit(u) | bit(v) | bit(x) | bit(y);
            Palabra N; N.m = m + 1; N.par = {{u, v}, {x, y}};
            PalE E; E.prepara(N.bloques(), m);
            for (auto& pv : viejas) {
                Palabra W; W.m = m; W.par = pv;
                if (((bit(m) - 1) & ~W.enpareja()) & ~cima) continue;
                bool ok = true;
                for (auto& p : pv) if (!(p.first > y || p.second > y)) ok = false;
                if (!ok) continue;
                cada_disposicion(W, [&](const Mask* D, int nb) {
                    bool vv = es_viva(D, nb, m, E);
                    Vista w = vista(D, nb, m, c);
                    FormaN f = forma_N(w, m);
                    // En un nucleo, "las parejas son el primer bloque y el ultimo" y "x e y vecinas".
                    bool puntas = pc(D[0]) == 2 && pc(D[nb - 1]) == 2;
                    bool vecinas = pc(D[w.pos[x]]) == 1 && pc(D[w.pos[y]]) == 1 && abs(w.pos[x] - w.pos[y]) == 1;
                    bool base = puntas && vecinas && f.p3;
                    if (vv) {
                        if (base && !f.p4a && f.p4b) vivas_sin4a++;
                        if (base && f.p4a && !f.p4b) vivas_sin4b++;
                        if (base && !f.p4a && !f.p4b) vivas_sin4ab++;
                        if (base && f.p4a && f.p4b) vivas_forma++;
                        return;
                    }
                    total++;
                    if (!(base && f.p4a && f.p4b)) muertas_sin_forma++;
                    printf("%d letras, cima {%d,%d},{%d,%d}: %s\n", m, u, v, x, y, texto(D, nb).c_str());
                });
            }
        }
    }
    printf("total: %lld\n", total);
    printf("muertas sin la forma: %lld; vivas con la forma: %lld\n", muertas_sin_forma, vivas_forma);
    printf("vivas con puntas, x e y vecinas y el punto 3, que fallan solo la primera parte del punto 4: %lld\n", vivas_sin4a);
    printf("vivas con puntas, x e y vecinas y el punto 3, que fallan solo la segunda parte del punto 4: %lld\n", vivas_sin4b);
    printf("vivas con puntas, x e y vecinas y el punto 3, que fallan las dos partes del punto 4: %lld\n", vivas_sin4ab);
}

// ---------- Base de una Proposicion L con una sola letra pesada ----------
// W_{c-1} tiene una sola pareja, liviana. Tiene una sola letra pesada, suelta.
// Las demas letras sueltas son de la cima. Son de 5 a 7 letras.
static void Lprima() {
    printf("== Base con una pareja liviana y una sola letra pesada ==\n");
    printf("letras | casos | disposiciones | muertas\n");
    long long tc = 0, td = 0, tm = 0;
    for (int m = 5; m <= 7; m++) {
        long long casos = 0, disp = 0, muertas = 0;
        int h = m - 1, y = m - 2;
        for (int u = 0; u < y; u++) for (int v = u + 1; v < y; v++) for (int x = v + 1; x < y; x++) {
            Mask cima = bit(u) | bit(v) | bit(x) | bit(y);
            Palabra N; N.m = m + 1; N.par = {{u, v}, {x, y}};
            PalE E; E.prepara(N.bloques(), m);
            for (int a = 0; a < x; a++) for (int b = a + 1; b < x; b++) {
                Palabra W; W.m = m; W.par = {{a, b}};
                // toda letra suelta es de la cima o es h
                Mask sueltas = (bit(m) - 1) & ~W.enpareja();
                if (sueltas & ~(cima | bit(h))) continue;
                casos++;
                cada_disposicion(W, [&](const Mask* D, int nb) {
                    disp++;
                    if (!es_viva(D, nb, m, E)) muertas++;
                });
            }
        }
        printf("%d | %lld | %lld | %lld\n", m, casos, disp, muertas);
        tc += casos; td += disp; tm += muertas;
    }
    printf("total | %lld | %lld | %lld\n", tc, td, tm);
}

// ---------- Disposiciones muertas sin (H) ----------
// Toda palabra W_{c-1} con m letras y toda palabra W_c con dos parejas.
static void sinH(int m) {
    auto viejas = emparejamientos(m, 0, 99);
    long long n[2][2] = {{0, 0}, {0, 0}}, d[2][2] = {{0, 0}, {0, 0}};   // [separadas][con H]
    auto cimas = emparejamientos(m + 1, 2, 2);
    for (auto& pn : cimas) {
        Cima c = cima_de(pn[0], pn[1]);
        Palabra N; N.m = m + 1; N.par = pn;
        PalE E; E.prepara(N.bloques(), m);
        for (auto& pv : viejas) {
            Palabra W; W.m = m; W.par = pv;
            bool H = hipotesis_H(W, c, m);
            cada_disposicion(W, [&](const Mask* D, int nb) {
                n[c.separadas][H]++;
                if (!es_viva(D, nb, m, E)) d[c.separadas][H]++;
            });
        }
    }
    printf("%d | %lld | %lld | %lld | %lld | %lld | %lld | %lld | %lld\n", m, n[1][1], d[1][1], n[1][0], d[1][0], n[0][1], d[0][1], n[0][0], d[0][0]);
    fflush(stdout);
}

// ---------- Lectura de una lista de fallas ----------
static int hexval(char ch) {
    if (ch >= '0' && ch <= '9') return ch - '0';
    if (ch >= 'a' && ch <= 'f') return ch - 'a' + 10;
    return -1;
}
static std::vector<std::pair<int, int>> leer_parejas(const std::string& s) {
    std::vector<std::pair<int, int>> r;
    std::istringstream is(s);
    std::string t;
    while (is >> t) {
        if (t[0] == '#') break;
        r.push_back({hexval(t[0]), hexval(t[1])});
    }
    return r;
}
struct Falla { int c; Palabra W2, W1, W0; std::vector<Mask> C; };
static std::vector<Falla> leer_fallas(const char* archivo) {
    std::vector<Falla> v;
    FILE* f = fopen(archivo, "r");
    if (!f) { fprintf(stderr, "no puedo abrir %s\n", archivo); exit(1); }
    char linea[1024];
    while (fgets(linea, sizeof linea, f)) {
        std::string s(linea);
        size_t pc_ = s.find("c=");
        if (pc_ == std::string::npos) continue;
        Falla F; F.c = atoi(s.c_str() + pc_ + 2);
        size_t p1 = s.find("m1:"), p2 = s.find("| m2:"), p3 = s.find("| m3:"), p4 = s.find("| C (prefijos):");
        F.W2.m = F.c - 2; F.W2.par = leer_parejas(s.substr(p1 + 3, p2 - p1 - 3));
        F.W1.m = F.c - 1; F.W1.par = leer_parejas(s.substr(p2 + 5, p3 - p2 - 5));
        F.W0.m = F.c; F.W0.par = leer_parejas(s.substr(p3 + 5, p4 - p3 - 5));
        std::istringstream is(s.substr(p4 + 15));
        std::string t;
        Mask ant = 0;
        while (is >> t) {
            if (t[0] == '#') break;
            Mask p = (Mask)strtoul(t.c_str(), nullptr, 16);
            F.C.push_back(p & ~ant); ant = p;
        }
        v.push_back(F);
    }
    fclose(f);
    return v;
}

// Estado de C en una ventana: 0 sin continuacion, 1 cerrada con continuacion (falla), 2 con continuacion viva.
static int estado(const std::vector<Mask>& C, int c, const Palabra& W1, const Palabra& W0) {
    Pref pfC; prefijos(C.data(), (int)C.size(), c - 2, pfC);
    std::vector<Mask> b1 = W1.bloques();
    PalE E1; E1.prepara(b1, c - 2);
    PalE E0; E0.prepara(W0.bloques(), c - 1);
    long long nc = 0; bool hay_viva = false;
    continuaciones(pfC, E1, fin.data(), [&](const int* o) {
        nc++;
        Mask B[MAXB];
        for (int k = 0; k < E1.nb; k++) B[k] = b1[o[k]];
        Pref pb; prefijos(B, E1.nb, c - 1, pb);
        if (viva(pb, E0, buf2.data())) { hay_viva = true; return false; }
        return true;
    });
    if (nc == 0) return 0;
    return hay_viva ? 2 : 1;
}

static void insertar(const char* archivo) {
    auto fallas = leer_fallas(archivo);
    std::map<int, long long> n, ins, e0, e1, e2;
    std::map<int, std::string> ej;
    for (auto& F : fallas) {
        int c = F.c;
        n[c]++;
        int nb = (int)F.C.size();
        for (int r = 0; r <= c - 2; r++) {
            Palabra W1 = subir_pal(F.W1, r), W0 = subir_pal(F.W0, r);
            for (int lugar = 0; lugar <= nb; lugar++) {
                std::vector<Mask> Cp;
                for (int j = 0; j <= nb; j++) {
                    if (j == lugar) Cp.push_back(bit(r));
                    if (j < nb) Cp.push_back(subir(F.C[j], r));
                }
                int e = estado(Cp, c + 1, W1, W0);
                ins[c]++;
                if (e == 0) e0[c]++; else if (e == 1) e1[c]++; else {
                    e2[c]++;
                    if (ej[c].empty())
                        ej[c] = "C = " + texto(F.C.data(), nb) + ", W_{c-1} con " + texto_par(F.W1.par) + ", W_c con " + texto_par(F.W0.par) +
                                "; con la letra " + std::to_string(r) + " insertada: C = " + texto(Cp.data(), nb + 1) + ", W_{c-1} con " + texto_par(W1.par) + ", W_c con " + texto_par(W0.par);
                }
            }
        }
    }
    printf("== Insertar una letra generica en una falla ==\n");
    printf("c | fallas | inserciones | dan una falla | dan una C con continuacion viva | dan una C sin continuacion\n");
    for (auto& kv : n) {
        int c = kv.first;
        printf("%d | %lld | %lld | %lld | %lld | %lld\n", c, kv.second, ins[c], e1[c], e2[c], e0[c]);
        if (!ej[c].empty()) printf("  ejemplo: %s\n", ej[c].c_str());
    }
}

static void partir(const char* archivo) {
    auto fallas = leer_fallas(archivo);
    std::map<int, long long> n, h3, h3_viva, h3_falla, h3_sin, f_casos, f_viva, f_falla, f_sin;
    std::map<int, std::string> ej;
    for (auto& F : fallas) {
        int c = F.c;
        n[c]++;
        int nb = (int)F.C.size();
        // Hecho 3: partir cada pareja de C, en los dos ordenes.
        for (int j = 0; j < nb; j++) {
            if (pc(F.C[j]) != 2) continue;
            int a = __builtin_ctz(F.C[j]), b = 31 - __builtin_clz(F.C[j]);
            for (int o = 0; o < 2; o++) {
                std::vector<Mask> Cp;
                for (int t = 0; t < nb; t++) {
                    if (t != j) { Cp.push_back(F.C[t]); continue; }
                    Cp.push_back(bit(o ? b : a));
                    Cp.push_back(bit(o ? a : b));
                }
                int e = estado(Cp, c, F.W1, F.W0);
                h3[c]++;
                if (e == 2) h3_viva[c]++; else if (e == 1) h3_falla[c]++; else h3_sin[c]++;
            }
        }
        // Limite (f): quitar una pareja de W_{c-1}. C sigue con continuacion?
        for (size_t k = 0; k < F.W1.par.size(); k++) {
            Palabra W1p; W1p.m = F.W1.m;
            for (size_t t = 0; t < F.W1.par.size(); t++) if (t != k) W1p.par.push_back(F.W1.par[t]);
            int e = estado(F.C, c, W1p, F.W0);
            f_casos[c]++;
            if (e == 2) {
                f_viva[c]++;
                if (ej[c].empty())
                    ej[c] = "C = " + texto(F.C.data(), nb) + ", W_{c-1} con " + texto_par(F.W1.par) + ", W_c con " + texto_par(F.W0.par) + "; con W_{c-1} con " + texto_par(W1p.par) + " C tiene una continuacion viva";
            } else if (e == 1) f_falla[c]++; else f_sin[c]++;
        }
    }
    printf("== Hecho 3: partir una pareja de C ==\n");
    printf("c | fallas | partidas | con continuacion viva | fallas | sin continuacion\n");
    for (auto& kv : n) { int c = kv.first; printf("%d | %lld | %lld | %lld | %lld | %lld\n", c, kv.second, h3[c], h3_viva[c], h3_falla[c], h3_sin[c]); }
    printf("== Limite (f): partir una pareja de W_{c-1} ==\n");
    printf("c | fallas | casos (falla, pareja partida) | C gana una continuacion viva | C sigue siendo falla | C queda sin continuacion\n");
    for (auto& kv : n) {
        int c = kv.first;
        printf("%d | %lld | %lld | %lld | %lld | %lld\n", c, kv.second, f_casos[c], f_viva[c], f_falla[c], f_sin[c]);
        if (!ej[c].empty()) printf("  ejemplo: %s\n", ej[c].c_str());
    }
}

int main(int argc, char** argv) {
    std::string modo = argc > 1 ? argv[1] : "";
    if (modo == "hecho2") hecho2(argc > 2 ? atoi(argv[2]) : 5);
    else if (modo == "N") propN(argc > 2 ? atoi(argv[2]) : 7);
    else if (modo == "L") propL(argc > 2 ? atoi(argv[2]) : 7);
    else if (modo == "nucleos") nucleos();
    else if (modo == "Lprima") Lprima();
    else if (modo == "sinH") {
        printf("== Disposiciones muertas con (H) y sin (H), con dos parejas en W_c ==\n");
        printf("letras | separadas con (H) | muertas | separadas sin (H) | muertas | no separadas con (H) | muertas | no separadas sin (H) | muertas\n");
        int mmax = argc > 2 ? atoi(argv[2]) : 6;
        for (int m = 3; m <= mmax; m++) sinH(m);
    }
    else if (modo == "insertar" && argc > 2) insertar(argv[2]);
    else if (modo == "partir" && argc > 2) partir(argv[2]);
    else { fprintf(stderr, "uso: romper hecho2|N|L|nucleos|Lprima|sinH|insertar|partir ...\n"); return 1; }
    return 0;
}
