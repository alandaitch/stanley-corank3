// otros.cpp -- revisor independiente de TIPO_T.md: tipo F (§6), tipo L (§7) y ejemplos.
// Escrito desde el texto de la nota.
//
// Modos:
//   ./otros fp_final c            casos finales de la Proposicion FP (c = 7, 8, 9)
//   ./otros fp_uv                 la excepcion Q = {u,v}, con c = 7
//   ./otros fp_nofinal c a b      tipo F, toda W_{c-2} con a..b parejas
//   ./otros l_final c np [mod res]  tipo L, casos finales con np parejas en W_{c-2}
//   ./otros ej                    los ejemplos del §7 y las tres ternas de palabras de c = 11
//   ./otros publicadas < archivo  lee las fallas publicadas: comprueba cada una y clasifica su ventana
#include "nucleo.h"
#include <iostream>
#include <map>

struct Cuenta { long vent = 0, disp = 0, cadena = 0, falla = 0, sincont = 0; };

template <class F> static void todas(const Palabra& WC, F&& f) {
    vector<int> ord(WC.nb); for (int i = 0; i < WC.nb; i++) ord[i] = i;
    do { f(ord.data()); } while (next_permutation(ord.begin(), ord.end()));
}
static void clasifica(const Palabra& WC, Cadena& cad, Cuenta& k, string* ejFalla = nullptr, string* ejCerrada = nullptr) {
    u32 DPc[24];
    todas(WC, [&](const int* ord) {
        prefijos(WC, ord, DPc);
        int cl = cad.clase(DPc, WC.m);
        k.disp++;
        if (cl == 0) k.cadena++;
        else if (cl == 1) { k.falla++; if (ejFalla && ejFalla->empty()) *ejFalla = dispTxt(WC, ord); }
        else { k.sincont++; if (ejCerrada && ejCerrada->empty()) *ejCerrada = dispTxt(WC, ord); }
    });
}

// Pares (W_{c-1}, W_c) de tipo F: {u,t},{v,n} o {u,n},{v,t}, con u<v<x<y<t.
template <class F> static void paresF(int c, F&& f) {
    int n = c - 2;
    for (int t = 0; t <= c - 3; t++) for (int y = 0; y < t; y++) for (int x = 0; x < y; x++) for (int v = 0; v < x; v++) for (int u = 0; u < v; u++)
        for (int o = 0; o < 2; o++) {
            Palabra WB(c - 1, o ? Parejas{{u, n}, {v, t}} : Parejas{{u, t}, {v, n}}), WE(c, Parejas{{u, v}, {x, y}});
            f(u, v, x, y, t, WB, WE);
        }
}
// Pares (W_{c-1}, W_c) de tipo L: n suelta; {r,r'} mas pesadas que {p,h}; h mas pesada que y.
template <class F> static void paresL(int c, F&& f) {
    for (int r2 = 0; r2 <= c - 3; r2++) for (int r = 0; r < r2; r++) for (int h = 0; h < r; h++) for (int p = 0; p < h; p++)
        for (int y = 0; y < h; y++) for (int x = 0; x < y; x++) for (int v = 0; v < x; v++) for (int u = 0; u < v; u++) {
            Palabra WB(c - 1, Parejas{{p, h}, {r, r2}}), WE(c, Parejas{{u, v}, {x, y}});
            u32 esp = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << p) | (1u << h) | (1u << r) | (1u << r2);
            f(esp, p, h, r, r2, WB, WE);
        }
}

static int fp_final(int c) {
    Cuenta k; Cadena cad; string ej;
    paresF(c, [&](int u, int v, int x, int y, int t, Palabra& WB, Palabra& WE) {
        u32 esp = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << t);
        cad.fija(WB, WE);
        for (int a = 0; a <= c - 3; a++) for (int b = a + 1; b <= c - 3; b++) {
            if (a == u && b == v) continue;                               // Q distinta de {u,v}
            u32 todas_ = (1u << (c - 2)) - 1;
            if ((todas_ & ~esp & ~((1u << a) | (1u << b))) != 0) continue;   // toda letra es especial o de Q
            Palabra WC(c - 2, Parejas{{a, b}});
            k.vent++;
            clasifica(WC, cad, k, &ej, &ej);
        }
    });
    printf("fp_final c=%d: ventanas=%ld disposiciones=%ld con_cadena=%ld fallas=%ld sin_continuacion=%ld   cpu=%.1f s\n", c, k.vent, k.disp, k.cadena, k.falla, k.sincont, seg());
    if (k.cadena != k.disp) { printf("   ERROR: una disposicion sin cadena: %s\n", ej.c_str()); return 1; }
    printf("   TODO BIEN\n"); return 0;
}
static int fp_uv() {
    int c = 7; Cuenta k; Cadena cad;
    paresF(c, [&](int u, int v, int x, int y, int t, Palabra& WB, Palabra& WE) {
        u32 esp = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << t);
        if (esp != (1u << (c - 2)) - 1) return;
        cad.fija(WB, WE);
        Palabra WC(c - 2, Parejas{{u, v}});
        k.vent++;
        clasifica(WC, cad, k);
    });
    printf("fp_uv c=7 con Q={u,v}: ventanas=%ld disposiciones=%ld con_cadena=%ld fallas=%ld sin_continuacion=%ld\n", k.vent, k.disp, k.cadena, k.falla, k.sincont);
    return 0;
}
static int fp_nofinal(int c, int a, int b) {
    Cuenta conQ, soloUV, sinPar; Cadena cad; string ej; long cerrUV = 0, cerrSin = 0;
    paresF(c, [&](int u, int v, int x, int y, int t, Palabra& WB, Palabra& WE) {
        cad.fija(WB, WE);
        vector<Parejas> ms = emparejamientos((1u << (c - 2)) - 1, a, b);
        for (auto& p2 : ms) {
            bool otra = false;
            for (auto& q : p2) if (!(min(q.first, q.second) == u && max(q.first, q.second) == v)) otra = true;
            Palabra WC(c - 2, p2);
            if (otra) { conQ.vent++; clasifica(WC, cad, conQ, &ej, &ej); }
            else if (p2.empty()) { sinPar.vent++; clasifica(WC, cad, sinPar); }
            else { soloUV.vent++; clasifica(WC, cad, soloUV); }
        }
        (void)x; (void)y; (void)t;
    });
    printf("fp_nofinal c=%d parejas=%d..%d\n", c, a, b);
    printf("   con una pareja distinta de {u,v}: ventanas=%ld disposiciones=%ld con_cadena=%ld fallas=%ld sin_continuacion=%ld\n", conQ.vent, conQ.disp, conQ.cadena, conQ.falla, conQ.sincont);
    printf("   con la sola pareja {u,v}:        ventanas=%ld disposiciones=%ld con_cadena=%ld fallas=%ld sin_continuacion=%ld\n", soloUV.vent, soloUV.disp, soloUV.cadena, soloUV.falla, soloUV.sincont);
    printf("   sin parejas:                     ventanas=%ld disposiciones=%ld con_cadena=%ld fallas=%ld sin_continuacion=%ld   cpu=%.1f s\n", sinPar.vent, sinPar.disp, sinPar.cadena, sinPar.falla, sinPar.sincont, seg());
    (void)cerrUV; (void)cerrSin;
    if (conQ.cadena != conQ.disp) { printf("   ERROR: sin cadena con pareja distinta de {u,v}: %s\n", ej.c_str()); return 1; }
    printf("   TODO BIEN\n"); return 0;
}
static int l_final(int c, int np, int mod, int res) {
    Cuenta k; Cadena cad; string ejF, ejC; long idx = 0;
    long sinContEntre = 0;   // sin continuacion y con r y r' entre p y h
    paresL(c, [&](u32 esp, int p, int h, int r, int r2, Palabra& WB, Palabra& WE) {
        if ((idx++ % mod) != res) return;
        u32 todas_ = (1u << (c - 2)) - 1;
        if (pc(todas_ & ~esp) > 2 * np) return;
        bool fijada = false;
        vector<Parejas> ms = emparejamientos(todas_, np, np);
        for (auto& p2 : ms) {
            u32 cub = 0; for (auto& q : p2) cub |= (1u << q.first) | (1u << q.second);
            if (todas_ & ~esp & ~cub) continue;                           // toda letra es especial o de una pareja de W_{c-2}
            if (!fijada) { cad.fija(WB, WE); fijada = true; }
            Palabra WC(c - 2, p2);
            k.vent++;
            u32 DPc[24];
            todas(WC, [&](const int* ord) {
                prefijos(WC, ord, DPc);
                int cl = cad.clase(DPc, WC.m);
                k.disp++;
                if (cl == 0) k.cadena++;
                else if (cl == 1) { k.falla++; if (ejF.empty()) ejF = parejasTxt(p2) + " " + parejasTxt(WB.par) + " " + parejasTxt(WE.par) + " C=" + dispTxt(WC, ord); }
                else {
                    k.sincont++;
                    int pos[20]; for (int i = 0; i < WC.nb; i++) for (u32 m = WC.blk[ord[i]]; m; m &= m - 1) pos[__builtin_ctz(m)] = i;
                    int lo = min(pos[p], pos[h]), hi = max(pos[p], pos[h]);
                    if (lo < pos[r] && pos[r] < hi && lo < pos[r2] && pos[r2] < hi) sinContEntre++;
                    if (ejC.empty()) ejC = parejasTxt(p2) + " " + parejasTxt(WB.par) + " " + parejasTxt(WE.par) + " C=" + dispTxt(WC, ord);
                }
            });
        }
    });
    printf("l_final c=%d parejas_abajo=%d mod=%d res=%d: ventanas=%ld disposiciones=%ld con_cadena=%ld fallas=%ld sin_continuacion=%ld (de ellas con r y r' entre p y h: %ld)   cpu=%.1f s\n",
           c, np, mod, res, k.vent, k.disp, k.cadena, k.falla, k.sincont, sinContEntre, seg());
    if (!ejF.empty()) printf("   ejemplo de falla: %s\n", ejF.c_str());
    if (!ejC.empty()) printf("   ejemplo sin continuacion: %s\n", ejC.c_str());
    return 0;
}

// Disposicion desde un texto: letras separadas por espacios, parejas entre corchetes.
static vector<int> ordenDe(const Palabra& W, const vector<int>& primeras) {
    vector<int> ord; u32 visto = 0;
    for (int l : primeras) { int b = W.bloqueDe[l]; if (!((visto >> b) & 1)) { visto |= 1u << b; ord.push_back(b); } }
    if ((int)ord.size() != W.nb) { fprintf(stderr, "disposicion incompleta\n"); exit(1); }
    return ord;
}
static int claseDe(const Palabra& WC, const vector<int>& letras, const Palabra& WB, const Palabra& WE, long* ncont = nullptr) {
    vector<int> ord = ordenDe(WC, letras);
    DosNiveles dn; return dn.clase(WC, ord.data(), WB, WE, ncont);
}
static bool tieneCont(const Palabra& WC, const vector<int>& letras, const Palabra& WB) {
    vector<int> ord = ordenDe(WC, letras);
    u32 DPc[24]; prefijos(WC, ord.data(), DPc);
    Paso ps; ps.prepara(DPc, WC.m, WB);
    return ps.existe(0, 0);
}
static bool tieneContBruta(const Palabra& WC, const vector<int>& letras, const Palabra& WB) {
    vector<int> ord = ordenDe(WC, letras);
    vector<int> ob(WB.nb); for (int i = 0; i < WB.nb; i++) ob[i] = i;
    do { if (transLit(WC, ord.data(), WB, ob.data())) return true; } while (next_permutation(ob.begin(), ob.end()));
    return false;
}
static int ejemplos() {
    const char* nom[3] = {"con cadena", "falla de dos pasos", "sin continuacion"};
    // 1. Un rasgo mas simple no alcanza: W_7={1,2}, W_8={3,4},{5,7}, W_9={0,1},{2,3}, C = 0 3 5 [1 2] 6 4.
    {
        Palabra WC(7, Parejas{{1, 2}}), WB(8, Parejas{{3, 4}, {5, 7}}), WE(9, Parejas{{0, 1}, {2, 3}});
        vector<int> C{0, 3, 5, 1, 2, 6, 4};
        int cl = claseDe(WC, C, WB, WE);
        printf("ejemplo 1: C = 0 3 5 [1 2] 6 4: %s; continuacion (busqueda)=%d, (fuerza bruta literal)=%d\n", nom[cl], (int)tieneCont(WC, C, WB), (int)tieneContBruta(WC, C, WB));
    }
    // 2. Quitar una letra pesada no conserva "tiene continuacion".
    {
        Palabra WC(5, Parejas{{3, 4}}), WB(6, Parejas{{0, 1}, {2, 5}});
        vector<int> C{0, 3, 4, 2, 1};
        printf("ejemplo 2a: W_5={3,4}, W_6={0,1},{2,5}, C = 0 [3 4] 2 1: continuacion (busqueda)=%d, (fuerza bruta literal)=%d\n", (int)tieneCont(WC, C, WB), (int)tieneContBruta(WC, C, WB));
        Palabra WC2(4, Parejas{}), WB2(5, Parejas{{0, 1}, {2, 4}});
        vector<int> C2{0, 3, 2, 1};
        printf("ejemplo 2b: sin la letra 4: palabra de arriba {0,1},{2,4}, C = 0 3 2 1: continuacion (busqueda)=%d, (fuerza bruta literal)=%d\n", (int)tieneCont(WC2, C2, WB2), (int)tieneContBruta(WC2, C2, WB2));
        // variante: partir la pareja {3,4} en vez de quitar la letra
        Palabra WC3(5, Parejas{});
        vector<int> C3{0, 3, 4, 2, 1}, C4{0, 4, 3, 2, 1};
        printf("ejemplo 2c: con la pareja partida, C = 0 3 4 2 1: continuacion=%d ; C = 0 4 3 2 1: continuacion=%d\n", (int)tieneCont(WC3, C3, WB), (int)tieneCont(WC3, C4, WB));
    }
    // 3. Las tres ternas de palabras de c = 11 con una pareja en W_9 (DOS_PAREJAS_EN_EL_MEDIO §6).
    {
        struct T3 { Parejas w9, w10; long esperado; };
        vector<T3> ts = { {Parejas{{0, 8}}, Parejas{{1, 5}, {6, 7}}, 32}, {Parejas{{0, 8}}, Parejas{{2, 5}, {6, 7}}, 112}, {Parejas{{1, 8}}, Parejas{{1, 5}, {6, 7}}, 80} };
        long total = 0;
        for (auto& t : ts) {
            Palabra WC(9, t.w9), WB(10, t.w10), WE(11, Parejas{{1, 2}, {3, 4}});
            Cadena cad; cad.fija(WB, WE);
            Cuenta k; clasifica(WC, cad, k);
            total += k.falla;
            printf("terna W_9=%s W_10=%s W_11={1,2}{3,4}: disposiciones=%ld con_cadena=%ld fallas=%ld sin_continuacion=%ld (la nota citada dice %ld fallas)\n",
                   parejasTxt(t.w9).c_str(), parejasTxt(t.w10).c_str(), k.disp, k.cadena, k.falla, k.sincont, t.esperado);
        }
        printf("total de fallas en las tres ternas: %ld\n", total);
    }
    return 0;
}

// Lee por la entrada estandar las fallas publicadas (dos_pasos_fallas.txt y dos_pasos_fallas_c10.txt).
// Formato de una linea: [FALLA] c=N m1: parejas | m2: parejas | m3: parejas | C (prefijos): mascaras en hexadecimal
// Comprueba con el nucleo propio que cada linea es una falla de dos pasos, y clasifica la ventana.
static Parejas leeParejas(const string& s) {
    Parejas p; size_t i = s.find(':'); if (i == string::npos) return p;
    for (i++; i + 1 < s.size(); i++) if (isdigit((unsigned char)s[i]) && isdigit((unsigned char)s[i + 1])) { p.push_back({s[i] - '0', s[i + 1] - '0'}); i++; }
    return p;
}
static int publicadas() {
    string linea; long total = 0, fallas = 0, noFalla = 0, malLeida = 0;
    long k1k2 = 0, tT = 0, tL = 0, tF = 0, otro = 0, sinK = 0, conParAbajo = 0, tTconRegimen = 0;
    map<int, long> porC, porCT;
    while (getline(cin, linea)) {
        if (linea.empty()) continue;
        size_t ic = linea.find("c=");
        if (ic == string::npos) { malLeida++; continue; }
        int c = atoi(linea.c_str() + ic + 2);
        vector<string> partes; { size_t a = 0; while (true) { size_t b = linea.find('|', a); partes.push_back(linea.substr(a, b == string::npos ? string::npos : b - a)); if (b == string::npos) break; a = b + 1; } }
        if (partes.size() != 4) { malLeida++; continue; }
        Parejas m1 = leeParejas(partes[0].substr(partes[0].find("m1"))), m2 = leeParejas(partes[1]), m3 = leeParejas(partes[2]);
        vector<u32> pref; { size_t a = partes[3].find(':'); const char* q = partes[3].c_str() + a + 1; char* fin; while (true) { unsigned long v = strtoul(q, &fin, 16); if (fin == q) break; pref.push_back((u32)v); q = fin; } }
        Palabra WC(c - 2, m1), WB(c - 1, m2), WE(c, m3);
        // orden de los bloques de C desde las mascaras de prefijo
        vector<int> ord; u32 ant = 0; bool ok = true;
        for (u32 m : pref) { u32 d = m & ~ant; if (!d || (m & ant) != ant) { ok = false; break; } int b = WC.bloqueDe[__builtin_ctz(d)]; if (WC.blk[b] != d) { ok = false; break; } ord.push_back(b); ant = m; }
        if (!ok || (int)ord.size() != WC.nb || ant != (1u << (c - 2)) - 1) { malLeida++; continue; }
        total++; porC[c]++;
        if (!m1.empty()) conParAbajo++;
        DosNiveles dn; int cl = dn.clase(WC, ord.data(), WB, WE, nullptr);
        if (cl == 1) fallas++; else noFalla++;
        // tipo de la ventana
        int n = c - 2;
        bool K1 = false, K2 = false; int u = -1, v = -1, x = -1, y = -1;
        if (m3.size() == 2) {
            int a0 = min(m3[0].first, m3[0].second), a1 = max(m3[0].first, m3[0].second), b0 = min(m3[1].first, m3[1].second), b1 = max(m3[1].first, m3[1].second);
            if (a0 > b0) { swap(a0, b0); swap(a1, b1); }
            if (a1 < b0 && b1 <= c - 4) { K1 = true; u = a0; v = a1; x = b0; y = b1; }
        }
        if (K1 && m2.size() == 2) { K2 = true; for (auto& q : m2) if (max(q.first, q.second) <= y) K2 = false; }
        if (!(K1 && K2)) { sinK++; continue; }
        k1k2++;
        int idxn = -1, comp = -1;
        for (int t = 0; t < 2; t++) { if (m2[t].first == n) { idxn = t; comp = m2[t].second; } if (m2[t].second == n) { idxn = t; comp = m2[t].first; } }
        int tipo = 3;
        if (idxn >= 0) {
            auto o = m2[1 - idxn]; int o0 = min(o.first, o.second), o1 = max(o.first, o.second);
            if (comp > y && comp > o1) tipo = 0;
            else if ((comp == v && o0 == u && o1 > y) || (comp == u && o0 == v && o1 > y)) tipo = 2;
        } else {
            for (int t = 0; t < 2; t++) { auto A = m2[t], B = m2[1 - t]; if (min(A.first, A.second) > max(B.first, B.second)) tipo = 1; }
        }
        (tipo == 0 ? tT : tipo == 1 ? tL : tipo == 2 ? tF : otro)++;
        if (tipo == 0) porCT[c]++;
    }
    printf("publicadas: lineas leidas=%ld mal leidas=%ld; fallas de dos pasos segun el nucleo propio=%ld; no fallas=%ld; con parejas en W_{c-2}=%ld\n", total, malLeida, fallas, noFalla, conParAbajo);
    for (auto& kv : porC) printf("   c=%d: %ld lineas\n", kv.first, kv.second);
    printf("   con (K1) y (K2): %ld (tipo T=%ld, tipo L=%ld, tipo F=%ld, otro=%ld); sin (K1) o sin (K2): %ld\n", k1k2, tT, tL, tF, otro, sinK);
    (void)tTconRegimen;
    return (noFalla || malLeida || tT) ? 1 : 0;
}

int main(int argc, char** argv) {
    if (argc < 2) return 2;
    string m = argv[1];
    if (m == "fp_final") return fp_final(atoi(argv[2]));
    if (m == "fp_uv") return fp_uv();
    if (m == "fp_nofinal") return fp_nofinal(atoi(argv[2]), atoi(argv[3]), atoi(argv[4]));
    if (m == "l_final") return l_final(atoi(argv[2]), atoi(argv[3]), argc > 5 ? atoi(argv[4]) : 1, argc > 5 ? atoi(argv[5]) : 0);
    if (m == "ej") return ejemplos();
    if (m == "publicadas") return publicadas();
    return 2;
}
