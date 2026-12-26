// Revisión independiente de TRES_PASOS_DOS_PAREJAS.md. Programa propio del revisor.
// No usa ni lee el control del autor. Solo biblioteca estándar de C++.
//
// Compilar:  c++ -O2 -std=c++17 -o cadenas cadenas.cpp
// Uso:       ./cadenas tmin tmax kmin kmax cmin cmax casos listas salida [filtro] [parte total]
//   tmin tmax  cantidad de parejas de W_{c-1}
//   kmin kmax  cantidad de parejas de W_c
//   cmin cmax  rango de c
//   casos      irr   = solo casos irreducibles;  todos = todos los casos
//   listas     u0    = busca cadena solo desde U_0
//              alguna = prueba U_0 y después U_1, U_2, ... hasta hallar una cadena
//              todas = prueba cada U_j; además dice si U_j tiene alguna continuación B
//              perms = en lugar de las listas universales, prueba TODAS las disposiciones C
//                      de W_{c-2} (las (c-2)! listas). Cuenta las C vivas (con alguna
//                      continuación B) y las C sin cadena C -> B -> E. Solo da cuentas.
//   salida     cadenas = una línea por caso con la cadena hallada
//              tabla   = una línea por caso, sin la cadena
//              resumen = solo las cuentas
//   filtro     todo (por omisión) o compat (solo pares de palabras compatibles)
//   parte total  reparte los casos entre procesos: toma los W_{c-1} con índice = parte (mod total)
//
// Un caso es (c, W_{c-1}, W_c). W_{c-2} no tiene parejas. U_j es la lista 0..c-4 creciente
// con la letra c-3 en el lugar j. El caso tiene cadena desde U_j si hay B y E con U_j -> B -> E.
//
// Línea de caso:  c;P1;P2;compat;jbits;bbits;j;B;E
//   jbits: un carácter por lista: 1 = tiene cadena, 0 = no tiene, ? = no se probó
//   bbits: igual, para «U_j tiene alguna continuación B» (solo con listas = todas)
//   j, B, E: la cadena hallada (j = -1 si no hay)
// Las líneas que empiezan con # son las cuentas.
//
// Cada cadena hallada se revisa acá con la definición literal (conjuntos y umbrales),
// con un código separado del de la búsqueda. El programa verificar.py la revisa otra vez.

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <utility>
#include <map>

typedef uint32_t M;
typedef std::vector<std::pair<int,int>> Emp;
static const M NO = 0xFFFFFFFFu;

static inline int pc(M x){ return __builtin_popcount(x); }

// X ⪯ Y con máscaras. Alcanza con los umbrales que son letras de X.
static inline bool gale(M X, M Y){
    M u = X;
    while(u){
        int t = __builtin_ctz(u);
        if(pc(X >> t) > pc(Y >> t)) return false;
        u &= u - 1;
    }
    return true;
}

// ---------- definición literal, con vectores (solo para revisar) ----------

static bool gale_lit(const std::vector<int>& X, const std::vector<int>& Y){
    int tope = 0;
    for(int x : X) tope = std::max(tope, x + 1);
    for(int y : Y) tope = std::max(tope, y + 1);
    for(int t = 0; t <= tope; t++){
        int a = 0, b = 0;
        for(int x : X) if(x >= t) a++;
        for(int y : Y) if(y >= t) b++;
        if(a > b) return false;
    }
    return true;
}

static bool sirve_lit(const std::vector<int>& V, const std::vector<int>& P, int g){
    if(V.size() == P.size() && gale_lit(P, V)) return true;
    if(V.size() == P.size() + 1){
        std::vector<int> Pg = P; Pg.push_back(g);
        if(gale_lit(V, Pg)) return true;
    }
    return false;
}

typedef std::vector<std::vector<int>> Disp;

static std::vector<std::vector<int>> prefijos_lit(const Disp& D){
    std::vector<std::vector<int>> out;
    std::vector<int> acc;
    out.push_back(acc);
    for(auto& b : D){ for(int x : b) acc.push_back(x); out.push_back(acc); }
    return out;
}

static bool transicion_lit(const Disp& D, const Disp& E, int g){
    auto pd = prefijos_lit(D), pe = prefijos_lit(E);
    for(auto& P : pd){
        bool ok = false;
        for(auto& V : pe) if(sirve_lit(V, P, g)){ ok = true; break; }
        if(!ok) return false;
    }
    return true;
}

// ---------- palabras ----------

static void emps_rec(int n, int kmin, int kmax, int ini, M usados, Emp& act, std::vector<Emp>& out){
    if((int)act.size() >= kmin) out.push_back(act);
    if((int)act.size() == kmax) return;
    for(int x = ini; x < n; x++){
        if(usados >> x & 1) continue;
        for(int y = x + 1; y < n; y++){
            if(usados >> y & 1) continue;
            act.push_back({x, y});
            emps_rec(n, kmin, kmax, x + 1, usados | 1u << x | 1u << y, act, out);
            act.pop_back();
        }
    }
}

static std::vector<Emp> emps(int n, int kmin, int kmax){
    std::vector<Emp> out; Emp act;
    emps_rec(n, kmin, kmax, 0, 0, act, out);
    return out;
}

struct Palabra {
    int n; Emp parejas; std::vector<M> bl; M cub;
};

static Palabra hacer(int n, const Emp& e){
    Palabra w; w.n = n; w.parejas = e; w.cub = 0;
    for(auto& p : e){ M m = 1u << p.first | 1u << p.second; w.bl.push_back(m); w.cub |= m; }
    for(int x = 0; x < n; x++) if(!(w.cub >> x & 1)) w.bl.push_back(1u << x);
    return w;
}

static bool compatible(int c, const Emp& e1, const Emp& e2){
    for(auto& p : e1){
        M t1 = 1u << p.first | 1u << p.second | 1u << (c - 1);
        for(auto& q : e2){
            M t2 = 1u << q.first | 1u << q.second;   // el punto c no está en t1
            if(pc(t1 & t2) > 1) return false;
        }
    }
    return true;
}

static std::vector<int> lista_u(int c, int j){
    std::vector<int> l;
    for(int x = 0; x <= c - 4; x++) l.push_back(x);
    l.insert(l.begin() + j, c - 3);
    return l;
}

// ---------- búsqueda de un paso: ¿D tiene continuación en W? ----------
// pre[s] = prefijo de D con s letras, o NO. D tiene m letras; W tiene m+1; g = m.

static bool tiene_cont(const M* pre, int m, const Palabra& W){
    int nE = (int)W.bl.size();
    M g = 1u << m;
    std::vector<M> LE(1u << nE, 0);
    for(unsigned s = 1; s < (1u << nE); s++){ int i = __builtin_ctz(s); LE[s] = LE[s & (s - 1)] | W.bl[i]; }
    std::vector<char> vis(1u << nE, 0);
    std::vector<unsigned> pila; pila.push_back(0); vis[0] = 1;
    unsigned full = (1u << nE) - 1;
    while(!pila.empty()){
        unsigned mE = pila.back(); pila.pop_back();
        if(mE == full) return true;
        M V = LE[mE]; int e = pc(V);
        for(int i = 0; i < nE; i++){
            if(mE >> i & 1) continue;
            M V2 = V | W.bl[i]; int e2 = pc(V2);
            if(e2 == e + 1){
                if(pre[e] != NO && !gale(pre[e], V) && !gale(V2, pre[e] | g)) continue;
            } else {
                if(pre[e] != NO && !gale(pre[e], V)) continue;
                if(pre[e + 1] != NO && !gale(V2, pre[e + 1] | g)) continue;
            }
            unsigned m2 = mE | 1u << i;
            if(!vis[m2]){ vis[m2] = 1; pila.push_back(m2); }
        }
    }
    return false;
}

// ---------- búsqueda de dos pasos: U -> B -> E ----------
// Estado: (bloques usados de B, bloques usados de E, servido).
// Invariante: todo prefijo de B anterior al último ya tiene servidor en la cadena de E.
// «servido» dice si el último prefijo de B ya lo tiene.
// Si está servido, avanza B. Si no, avanza E.

struct Buscador {
    int c = 0, nB = 0, nE = 0;
    M bB[20], bE[20], up[24];
    M g1 = 0, g2 = 0;
    std::vector<M> LB, LE;
    std::vector<uint64_t> vis;
    std::vector<uint32_t> tocados;
    std::vector<int> pB, pE;
    unsigned fullB = 0;
    long long nodos = 0;

    bool visto(uint64_t idx){
        uint64_t w = idx >> 6, b = 1ull << (idx & 63);
        if(vis[w] & b) return true;
        if(vis[w] == 0) tocados.push_back((uint32_t)w);
        vis[w] |= b;
        return false;
    }

    bool dfs(unsigned mB, unsigned mE, int servido){
        if(mB == fullB && servido) return true;
        uint64_t idx = ((((uint64_t)mB << nE) | mE) << 1) | (uint64_t)servido;
        if(visto(idx)) return false;
        nodos++;
        M Mm = LB[mB], V = LE[mE];
        int b = pc(Mm), e = pc(V);
        if(servido){
            for(int i = 0; i < nB; i++){
                if(mB >> i & 1) continue;
                M M2 = Mm | bB[i]; int b2 = pc(M2);
                if(b2 == b + 1){
                    if(!(gale(up[b], Mm) || gale(M2, up[b] | g1))) continue;
                } else {
                    if(!(gale(up[b], Mm) && gale(M2, up[b + 1] | g1))) continue;
                }
                int s2 = 0;
                if(e == b2) s2 = gale(M2, V) ? 1 : 0;
                pB.push_back(i);
                if(dfs(mB | 1u << i, mE, s2)) return true;
                pB.pop_back();
            }
            return false;
        } else {
            for(int i = 0; i < nE; i++){
                if(mE >> i & 1) continue;
                M V2 = V | bE[i]; int e2 = pc(V2);
                if(e2 > b + 1) continue;
                int s2;
                if(e2 < b) s2 = 0;
                else if(e2 == b) s2 = gale(Mm, V2) ? 1 : 0;
                else { if(!gale(V2, Mm | g2)) continue; s2 = 1; }
                pE.push_back(i);
                if(dfs(mB, mE | 1u << i, s2)) return true;
                pE.pop_back();
            }
            return false;
        }
    }

    // W1 = W_{c-1}, W2 = W_c, U = lista de c-2 letras. Devuelve true si hay cadena.
    bool buscar(const Palabra& W1, const Palabra& W2, const std::vector<int>& U, Disp* outB, Disp* outE){
        c = W2.n;
        // orden de los bloques: por la posición en U de su primera letra
        int pos[32];
        for(int x = 0; x < 32; x++) pos[x] = 100 + x;
        for(size_t i = 0; i < U.size(); i++) pos[U[i]] = (int)i;
        auto clave = [&](M m){ int k = 1000; M u = m; while(u){ int x = __builtin_ctz(u); k = std::min(k, pos[x]); u &= u - 1; } return k; };
        std::vector<M> b1 = W1.bl, b2 = W2.bl;
        std::stable_sort(b1.begin(), b1.end(), [&](M a, M b){ return clave(a) < clave(b); });
        std::stable_sort(b2.begin(), b2.end(), [&](M a, M b){ return clave(a) < clave(b); });
        nB = (int)b1.size(); nE = (int)b2.size();
        for(int i = 0; i < nB; i++) bB[i] = b1[i];
        for(int i = 0; i < nE; i++) bE[i] = b2[i];
        g1 = 1u << (c - 2); g2 = 1u << (c - 1);
        up[0] = 0;
        for(size_t i = 0; i < U.size(); i++) up[i + 1] = up[i] | 1u << U[i];
        LB.assign(1u << nB, 0); LE.assign(1u << nE, 0);
        for(unsigned s = 1; s < (1u << nB); s++){ int i = __builtin_ctz(s); LB[s] = LB[s & (s - 1)] | bB[i]; }
        for(unsigned s = 1; s < (1u << nE); s++){ int i = __builtin_ctz(s); LE[s] = LE[s & (s - 1)] | bE[i]; }
        size_t palabras = ((size_t)1 << (nB + nE + 1)) / 64 + 1;
        if(vis.size() < palabras) vis.assign(palabras, 0);
        for(uint32_t w : tocados) vis[w] = 0;
        tocados.clear();
        fullB = (1u << nB) - 1;
        pB.clear(); pE.clear();
        bool ok = dfs(0, 0, 1);
        if(ok && outB && outE){
            outB->clear(); outE->clear();
            auto letras = [](M m){ std::vector<int> v; for(int x = 0; x < 32; x++) if(m >> x & 1) v.push_back(x); return v; };
            for(int i : pB) outB->push_back(letras(bB[i]));
            unsigned usados = 0;
            for(int i : pE){ outE->push_back(letras(bE[i])); usados |= 1u << i; }
            for(int i = 0; i < nE; i++) if(!(usados >> i & 1)) outE->push_back(letras(bE[i]));
        }
        return ok;
    }
};

static std::string texto_emp(const Emp& e){
    std::string s;
    for(size_t i = 0; i < e.size(); i++){
        if(i) s += ",";
        s += std::to_string(e[i].first) + "-" + std::to_string(e[i].second);
    }
    return s;
}

static std::string texto_disp(const Disp& d){
    std::string s;
    for(size_t i = 0; i < d.size(); i++){
        if(i) s += " ";
        for(size_t k = 0; k < d[i].size(); k++){ if(k) s += "-"; s += std::to_string(d[i][k]); }
    }
    return s;
}

struct Cuenta { long long casos = 0, sinU0 = 0, sinNinguna = 0, compat = 0, sinU0c = 0, sinNingunac = 0, sinB = 0, sinBc = 0; };
struct CuentaP { long long casos = 0, listas = 0, vivas = 0, sin = 0, sin_vivas = 0, casos_con_falla = 0; };

int main(int argc, char** argv){
    if(argc < 10){
        fprintf(stderr, "uso: %s tmin tmax kmin kmax cmin cmax casos listas salida [filtro] [parte total]\n", argv[0]);
        return 2;
    }
    int tmin = atoi(argv[1]), tmax = atoi(argv[2]), kmin = atoi(argv[3]), kmax = atoi(argv[4]);
    int cmin = atoi(argv[5]), cmax = atoi(argv[6]);
    std::string casos = argv[7], listas = argv[8], salida = argv[9];
    std::string filtro = argc > 10 ? argv[10] : "todo";
    int parte = argc > 12 ? atoi(argv[11]) : 0, total = argc > 12 ? atoi(argv[12]) : 1;
    bool solo_irr = casos == "irr";
    Buscador bus;
    long long gran_total = 0, gran_sinU0 = 0, gran_sinNinguna = 0, gran_nodos = 0;
    for(int c = cmin; c <= cmax; c++){
        if(c < 3) continue;
        std::vector<Emp> E1 = emps(c - 1, tmin, tmax), E2 = emps(c, kmin, kmax);
        std::map<std::pair<int,int>, Cuenta> porTK;
        std::map<std::vector<int>, CuentaP> porTKC;   // clave: t, k, compatible
        Cuenta tot;
        long long todos_los_casos = 0;
        int nl = c - 2;   // cantidad de listas universales
        std::vector<std::vector<int>> Us;
        for(int j = 0; j < nl; j++) Us.push_back(lista_u(c, j));
        std::vector<Palabra> P2;
        for(auto& e2 : E2) P2.push_back(hacer(c, e2));
        for(size_t i1 = 0; i1 < E1.size(); i1++){
            if((int)(i1 % total) != parte) continue;
            Palabra W1 = hacer(c - 1, E1[i1]);
            // continuaciones B de cada lista (solo con listas = todas)
            std::string bbits(nl, '?');
            if(listas == "todas"){
                for(int j = 0; j < nl; j++){
                    M pre[24];
                    pre[0] = 0;
                    for(int s = 0; s < c - 2; s++) pre[s + 1] = pre[s] | 1u << Us[j][s];
                    bbits[j] = tiene_cont(pre, c - 2, W1) ? '1' : '0';
                }
            }
            for(size_t i2 = 0; i2 < E2.size(); i2++){
                const Palabra& W2 = P2[i2];
                todos_los_casos++;
                M baja = (c >= 4) ? ((1u << (c - 3)) - 1) : 0;
                bool irr = ((W1.cub | W2.cub) & baja) == baja;
                if(solo_irr && !irr) continue;
                bool comp = compatible(c, E1[i1], E2[i2]);
                if(filtro == "compat" && !comp) continue;
                if(listas == "perms"){
                    std::vector<int> C;
                    for(int x = 0; x <= c - 3; x++) C.push_back(x);
                    CuentaP& q = porTKC[{(int)E1[i1].size(), (int)E2[i2].size(), comp ? 1 : 0}];
                    q.casos++;
                    bool alguna_falla = false;
                    do {
                        M pre[24];
                        pre[0] = 0;
                        for(int s = 0; s < c - 2; s++) pre[s + 1] = pre[s] | 1u << C[s];
                        bool vivaC = tiene_cont(pre, c - 2, W1);
                        Disp B2, E2d;
                        bool ok = bus.buscar(W1, W2, C, &B2, &E2d);
                        if(ok){
                            Disp Cd; for(int x : C) Cd.push_back({x});
                            if(!transicion_lit(Cd, B2, c - 2) || !transicion_lit(B2, E2d, c - 1)){
                                fprintf(stderr, "ERROR: cadena que no pasa la definición literal, c=%d\n", c);
                                return 1;
                            }
                            if(!vivaC){ fprintf(stderr, "ERROR: cadena desde una lista sin continuación\n"); return 1; }
                        }
                        q.listas++;
                        if(vivaC) q.vivas++;
                        if(!ok){ q.sin++; if(vivaC){ q.sin_vivas++; alguna_falla = true; } }
                    } while(std::next_permutation(C.begin(), C.end()));
                    if(alguna_falla) q.casos_con_falla++;
                    continue;
                }
                std::string jbits(nl, '?');
                int jh = -1; Disp B, E;
                for(int j = 0; j < nl; j++){
                    if(listas == "u0" && j > 0) break;
                    if(listas == "alguna" && jh >= 0) break;
                    Disp B2, E2d;
                    bool ok = bus.buscar(W1, W2, Us[j], &B2, &E2d);
                    jbits[j] = ok ? '1' : '0';
                    if(ok){
                        // revisión literal de la cadena hallada
                        Disp Ud; for(int x : Us[j]) Ud.push_back({x});
                        if(!transicion_lit(Ud, B2, c - 2) || !transicion_lit(B2, E2d, c - 1)){
                            fprintf(stderr, "ERROR: cadena que no pasa la definición literal, c=%d\n", c);
                            return 1;
                        }
                        if((int)B2.size() != (int)W1.bl.size() || (int)E2d.size() != (int)W2.bl.size()){
                            fprintf(stderr, "ERROR: disposición incompleta, c=%d\n", c);
                            return 1;
                        }
                        if(jh < 0){ jh = j; B = B2; E = E2d; }
                    }
                }
                bool sinU0 = jbits[0] == '0';
                bool sinNinguna = (listas != "u0") && jh < 0;
                bool sinB = (listas == "todas") && bbits.find('1') == std::string::npos;
                int t = (int)E1[i1].size(), k = (int)E2[i2].size();
                for(Cuenta* q : { &tot, &porTK[{t, k}] }){
                    q->casos++; if(comp) q->compat++;
                    if(sinU0){ q->sinU0++; if(comp) q->sinU0c++; }
                    if(sinNinguna){ q->sinNinguna++; if(comp) q->sinNingunac++; }
                    if(sinB){ q->sinB++; if(comp) q->sinBc++; }
                }
                if(salida == "cadenas" || salida == "tabla"){
                    printf("%d;%s;%s;%d;%s;%s", c, texto_emp(E1[i1]).c_str(), texto_emp(E2[i2]).c_str(), comp ? 1 : 0, jbits.c_str(), bbits.c_str());
                    if(salida == "cadenas"){
                        if(jh >= 0) printf(";%d;%s;%s", jh, texto_disp(B).c_str(), texto_disp(E).c_str());
                        else printf(";-1;;");
                    }
                    printf("\n");
                }
            }
        }
        for(auto& kv : porTKC){
            printf("#P c=%d t=%d k=%d compatible=%d casos=%lld listas=%lld vivas=%lld sin_cadena=%lld sin_cadena_y_vivas=%lld casos_con_falla_de_dos_pasos=%lld\n",
                   c, kv.first[0], kv.first[1], kv.first[2], kv.second.casos, kv.second.listas, kv.second.vivas,
                   kv.second.sin, kv.second.sin_vivas, kv.second.casos_con_falla);
        }
        if(listas == "perms"){ fflush(stdout); continue; }
        printf("# c=%d pares_de_palabras=%lld casos=%lld compatibles=%lld sinU0=%lld sinU0_compat=%lld sinNinguna=%lld sinNinguna_compat=%lld sinB=%lld sinB_compat=%lld\n",
               c, todos_los_casos, tot.casos, tot.compat, tot.sinU0, tot.sinU0c, tot.sinNinguna, tot.sinNingunac, tot.sinB, tot.sinBc);
        for(auto& kv : porTK){
            printf("#   c=%d t=%d k=%d casos=%lld compatibles=%lld sinU0=%lld sinU0_compat=%lld sinNinguna=%lld sinNinguna_compat=%lld sinB=%lld sinB_compat=%lld\n",
                   c, kv.first.first, kv.first.second, kv.second.casos, kv.second.compat, kv.second.sinU0, kv.second.sinU0c,
                   kv.second.sinNinguna, kv.second.sinNingunac, kv.second.sinB, kv.second.sinBc);
        }
        fflush(stdout);
        gran_total += tot.casos; gran_sinU0 += tot.sinU0; gran_sinNinguna += tot.sinNinguna;
    }
    gran_nodos = bus.nodos;
    printf("# TOTAL casos=%lld sinU0=%lld sinNinguna=%lld nodos=%lld (listas=%s; con u0, sinNinguna no se calcula)\n",
           gran_total, gran_sinU0, gran_sinNinguna, gran_nodos, listas.c_str());
    return 0;
}
