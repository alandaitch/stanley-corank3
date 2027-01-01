// bases.cpp
// Bases de las Proposiciones L, M y N, rehechas desde el texto de la nota.
// W_{c-1} tiene m letras. La letra nueva es g = m. La cima tiene y <= m-1.
// Uso: bases L | M [mmin mmax] | N
#include "formas.hpp"

static std::vector<uint8_t> buf(1 << MAXB);

// Palabra W_c: m+1 letras, las dos parejas de la cima.
static PalE palabra_cima(int m, const Cima& c) {
    Palabra N; N.m = m + 1;
    N.par = {{c.u, c.v}, {c.x, c.y}};
    PalE E; E.prepara(N.bloques(), m);
    return E;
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

static void base_L() {
    printf("== Base de la Proposicion L ==\n");
    printf("letras | casos | disposiciones | rodeadas | rodeadas muertas\n");
    long long tc = 0, tr = 0, tm = 0;
    for (int m = 6; m <= 8; m++) {
        long long casos = 0, disp = 0, rod = 0, muertas = 0;
        int y = m - 3;   // exactamente dos letras pesadas: m-2 y m-1
        for (int u = 0; u < y; u++) for (int v = u + 1; v < y; v++) for (int x = v + 1; x < y; x++) {
            Cima c{u, v, x, y, true};
            for (int a = 0; a < x; a++) for (int b = a + 1; b < x; b++) {
                Mask todas = bit(a) | bit(b) | bit(u) | bit(v) | bit(x) | bit(y) | bit(m - 2) | bit(m - 1);
                if (todas != (bit(m) - 1)) continue;
                casos++;
                Palabra W; W.m = m; W.par = {{a, b}};
                PalE E = palabra_cima(m, c);
                cada_disposicion(W, [&](const Mask* D, int nb) {
                    disp++;
                    Vista w = vista(D, nb, m, c);
                    if (!rodeada(w)) return;
                    rod++;
                    Pref pf; prefijos(D, nb, m, pf);
                    if (!viva(pf, E, buf.data())) {
                        muertas++;
                        if (muertas <= 5) printf("  MUERTA: cima {%d,%d},{%d,%d} B = %s\n", u, v, x, y, texto(D, nb).c_str());
                    }
                });
            }
        }
        printf("%d | %lld | %lld | %lld | %lld\n", m, casos, disp, rod, muertas);
        tc += casos; tr += rod; tm += muertas;
    }
    printf("total | %lld casos | %lld rodeadas | %lld muertas\n", tc, tr, tm);
}

static void base_M(int mmin, int mmax) {
    printf("== Base de la Proposicion M ==\n");
    printf("letras | nucleos | disposiciones | muertas\n");
    long long tn = 0, td = 0, tm = 0;
    for (int m = mmin; m <= mmax; m++) {
        long long nuc = 0, disp = 0, muertas = 0;
        auto emps = emparejamientos(m, 3, 3);
        for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) for (int x = v + 1; x < m; x++) for (int y = x + 1; y < m; y++) {
            Cima c{u, v, x, y, true};
            Mask cima = bit(u) | bit(v) | bit(x) | bit(y);
            PalE E = palabra_cima(m, c);
            for (auto& pv : emps) {
                Palabra W; W.m = m; W.par = pv;
                Mask sueltas = (bit(m) - 1) & ~W.enpareja();
                if (sueltas & ~cima) continue;   // toda letra suelta es de la cima
                nuc++;
                cada_disposicion(W, [&](const Mask* D, int nb) {
                    disp++;
                    Pref pf; prefijos(D, nb, m, pf);
                    if (!viva(pf, E, buf.data())) {
                        muertas++;
                        if (muertas <= 5) printf("  MUERTA: cima {%d,%d},{%d,%d} B = %s\n", u, v, x, y, texto(D, nb).c_str());
                    }
                });
            }
        }
        printf("%d | %lld | %lld | %lld\n", m, nuc, disp, muertas);
        fflush(stdout);
        tn += nuc; td += disp; tm += muertas;
    }
    printf("total | %lld nucleos | %lld disposiciones | %lld muertas\n", tn, td, tm);
}

static void base_N() {
    printf("== Base de la Proposicion N, parte (i): nucleos ==\n");
    printf("letras | nucleos | disposiciones | muertas | muertas sin la forma | vivas con la forma\n");
    long long tn = 0, td = 0, tm = 0, tsf = 0, tvf = 0;
    long long falla_punto[5] = {0, 0, 0, 0, 0};   // muertas que fallan cada punto
    for (int m = 6; m <= 8; m++) {
        long long nuc = 0, disp = 0, muertas = 0, sinforma = 0, vivaforma = 0;
        auto emps = emparejamientos(m, 2, 2);
        for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) for (int x = v + 1; x < m; x++) for (int y = x + 1; y < m; y++) {
            Cima c{u, v, x, y, true};
            Mask cima = bit(u) | bit(v) | bit(x) | bit(y);
            PalE E = palabra_cima(m, c);
            for (auto& pv : emps) {
                Palabra W; W.m = m; W.par = pv;
                bool ok = true;
                for (auto& p : pv) if (!(p.first > y || p.second > y)) ok = false;   // cada pareja con letra pesada
                if (!ok) continue;
                Mask sueltas = (bit(m) - 1) & ~W.enpareja();
                if (sueltas & ~cima) continue;
                nuc++;
                cada_disposicion(W, [&](const Mask* D, int nb) {
                    disp++;
                    Pref pf; prefijos(D, nb, m, pf);
                    bool v_ = viva(pf, E, buf.data());
                    Vista w = vista(D, nb, m, c);
                    FormaN f = forma_N(w, m);
                    // forma del nucleo, como la dice la prueba: parejas primera y ultima,
                    // x e y sueltas y vecinas, puntos 3 y 4.
                    bool puntas = pc(D[0]) == 2 && pc(D[nb - 1]) == 2;
                    int px = w.pos[x], py = w.pos[y];
                    bool vecinas = pc(D[px]) == 1 && pc(D[py]) == 1 && abs(px - py) == 1;
                    bool forma_nucleo = puntas && vecinas && f.p3 && f.p4a && f.p4b;
                    if (forma_nucleo != f.todo()) { printf("  AVISO: las dos escrituras de la forma difieren\n"); }
                    if (!v_) {
                        muertas++;
                        if (!f.todo()) { sinforma++; printf("  MUERTA SIN FORMA: cima {%d,%d},{%d,%d} B = %s\n", u, v, x, y, texto(D, nb).c_str()); }
                        if (!f.p1) falla_punto[0]++;
                        if (!f.p2) falla_punto[1]++;
                        if (!f.p3) falla_punto[2]++;
                        if (!f.p4a) falla_punto[3]++;
                        if (!f.p4b) falla_punto[4]++;
                    } else if (f.todo()) {
                        vivaforma++;
                        printf("  VIVA CON FORMA: cima {%d,%d},{%d,%d} B = %s\n", u, v, x, y, texto(D, nb).c_str());
                    }
                });
            }
        }
        printf("%d | %lld | %lld | %lld | %lld | %lld\n", m, nuc, disp, muertas, sinforma, vivaforma);
        tn += nuc; td += disp; tm += muertas; tsf += sinforma; tvf += vivaforma;
    }
    printf("total | %lld nucleos | %lld disposiciones | %lld muertas | %lld sin forma | %lld vivas con forma\n", tn, td, tm, tsf, tvf);

    printf("== Base de la Proposicion N, parte (ii): a lo sumo una letra suelta mas, con u < z < y ==\n");
    printf("letras | casos | de ellos nucleos | disposiciones | con una suelta de u a y fuera de las puntas | de esas, muertas\n");
    long long tc = 0, tf = 0, tfm = 0, tnuc = 0;
    for (int m = 6; m <= 9; m++) {
        long long casos = 0, nucs = 0, disp = 0, fuera = 0, fmuertas = 0;
        auto emps = emparejamientos(m, 2, 2);
        for (int u = 0; u < m; u++) for (int v = u + 1; v < m; v++) for (int x = v + 1; x < m; x++) for (int y = x + 1; y < m; y++) {
            Cima c{u, v, x, y, true};
            Mask cima = bit(u) | bit(v) | bit(x) | bit(y);
            PalE E = palabra_cima(m, c);
            for (auto& pv : emps) {
                Palabra W; W.m = m; W.par = pv;
                bool ok = true;
                for (auto& p : pv) if (!(p.first > y || p.second > y)) ok = false;
                if (!ok) continue;
                Mask sueltas = (bit(m) - 1) & ~W.enpareja();
                Mask extra = sueltas & ~cima;
                if (pc(extra) > 1) continue;
                if (pc(extra) == 1) {
                    int z = __builtin_ctz(extra);
                    if (!(u < z && z < y)) continue;
                } else nucs++;
                casos++;
                cada_disposicion(W, [&](const Mask* D, int nb) {
                    disp++;
                    Vista w = vista(D, nb, m, c);
                    FormaN f = forma_N(w, m);
                    if (f.p1) return;
                    fuera++;
                    Pref pf; prefijos(D, nb, m, pf);
                    if (!viva(pf, E, buf.data())) {
                        fmuertas++;
                        if (fmuertas <= 5) printf("  MUERTA FUERA DE LAS PUNTAS: cima {%d,%d},{%d,%d} B = %s\n", u, v, x, y, texto(D, nb).c_str());
                    }
                });
            }
        }
        printf("%d | %lld | %lld | %lld | %lld | %lld\n", m, casos, nucs, disp, fuera, fmuertas);
        tc += casos; tf += fuera; tfm += fmuertas; tnuc += nucs;
    }
    printf("total | %lld casos (%lld nucleos y %lld con una letra mas) | %lld fuera de las puntas | %lld muertas\n", tc, tnuc, tc - tnuc, tf, tfm);
}

int main(int argc, char** argv) {
    std::string modo = argc > 1 ? argv[1] : "L";
    if (modo == "L") base_L();
    else if (modo == "M") base_M(argc > 2 ? atoi(argv[2]) : 6, argc > 3 ? atoi(argv[3]) : 10);
    else if (modo == "N") base_N();
    return 0;
}
