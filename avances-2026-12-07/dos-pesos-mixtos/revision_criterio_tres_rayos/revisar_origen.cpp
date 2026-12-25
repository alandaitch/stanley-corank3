// Reutilizá la tabla de servicio del revisor.
#define main main_del_ultimo_paso
#include "revisar_rayos.cpp"
#undef main

void generar(int m, int quedan, Lista& actual, vector<Lista>& todas) {
    if (!quedan) {
        todas.push_back(actual);
        return;
    }
    for (int i = 0; i <= m; ++i) {
        if (!(quedan & bit(i))) continue;
        actual.push_back(bit(i));
        generar(m, quedan ^ bit(i), actual, todas);
        actual.pop_back();
        for (int j = i + 1; j < m; ++j) {
            if (!(quedan & bit(j))) continue;
            int pareja = bit(i) | bit(j);
            actual.push_back(pareja);
            generar(m, quedan ^ pareja, actual, todas);
            actual.pop_back();
        }
    }
}

Lista letras(Lista::const_iterator ini, Lista::const_iterator fin) {
    Lista v;
    for (; ini != fin; ++ini)
        for (int i = 0; i < 16; ++i)
            if (*ini & bit(i)) v.push_back(bit(i));
    return v;
}

bool grande(const Lista& v, int umbral) {
    return any_of(v.begin(), v.end(), [umbral](int y){ return y >= umbral; });
}

// Construí un destino con la condición suficiente, sin usarlo para decidir la existencia real.
int construir(const Lista& C, Lista& resultado, int m, int t, int s) {
    auto p = find(C.begin(), C.end(), bit(m));
    Lista X = letras(C.begin(), p);
    Lista R = letras(p + 1, C.end());
    int clase = 0;
    if (grande(X, t) && grande(R, t)) {
        sort(X.rbegin(), X.rend());
        clase = 1;
    } else {
        for (auto q = p + 1; q + 1 < C.end(); ++q) {
            if (tam(*q) != 2) continue;
            Lista Z = letras(p + 1, q);
            Lista Q = letras(q, q + 1);
            Lista L{Q[0]};
            L.insert(L.end(), X.begin(), X.end());
            L.push_back(Q[1]);
            L.insert(L.end(), Z.begin(), Z.end());
            if (!grande(L, t)) continue;
            X = L;
            R = letras(q + 1, C.end());
            clase = 2;
            if (!grande(R, s)) {
                iter_swap(max_element(X.begin(), X.end()), R.begin());
                clase = 3;
            }
            break;
        }
    }
    if (!clase) return 0;
    sort(R.begin(), R.end());
    resultado = X;
    resultado.push_back(bit(m) | bit(m + 1));
    resultado.insert(resultado.end(), R.begin(), R.end());
    return clase;
}

bool forma(const Lista& C, int m, int t) {
    bool anterior = true, aparece = false;
    for (size_t i = 0; i < C.size(); ++i) {
        if (C[i] == bit(m)) {
            anterior = false;
            continue;
        }
        if (C[i] >= t) aparece = true;
        if (anterior && aparece) return false;
        if (tam(C[i]) != 2) continue;
        if (anterior && i != 0) return false;
        if (aparece && i + 1 < C.size()) return false;
    }
    return true;
}

bool sin_genericas(const Lista& C, int m, int w, int x, int y) {
    if (min({w, x, y}) != m - 3) return false;
    if (C.back() != (bit(w) | bit(y)) || C[C.size() - 2] != bit(x)) return false;
    return C[0] == bit(m) || C[1] == bit(m);
}

void probar(int c) {
    int g = c - 1, n = c - 2, m = c - 3;
    vector<Lista> destE(bit(c)), destB(bit(g));
    for (int e = 0; e < bit(c); ++e)
        for (int a = 0; a < bit(g); ++a)
            if (sirve(a, e, g)) destE[e].push_back(a);
    for (int b = 0; b < bit(g); ++b)
        for (int a = 0; a < bit(n); ++a)
            if (sirve(a, b, n)) destB[b].push_back(a);

    vector<Lista> origenes;
    Lista buf;
    generar(m, bit(n) - 1, buf, origenes);
    // Con c=10 recorre solo la familia compatible sin genéricas.
    if (c == 10) {
        origenes.erase(remove_if(origenes.begin(), origenes.end(),
            [](const Lista& a){ return a.size() != 5; }), origenes.end());
    }
    Lista inicial;
    for (int i = 0; i < m; ++i) inicial.push_back(bit(i));
    inicial.push_back(bit(m) | bit(n));
    Tabla CB(inicial, n, destB);
    long long total = 0, compatibles = 0, abiertas = 0, admisibles = 0;
    array<long long, 4> metodos{};
    long long ninguna = 0, cerradas = 0;
    for (int w = 0; w < m; ++w)
    for (int x = 0; x < m; ++x)
    for (int y = 0; y < m; ++y) {
        if (w == x || y == x || y == w) continue;
        Lista marcas{bit(w), bit(x), bit(y)};
        sort(marcas.begin(), marcas.end());
        Lista fin{bit(m) | bit(w), bit(n) | bit(x), bit(g) | bit(y)};
        for (int a = 0; a < m; ++a)
            if (a != w && a != x && a != y) fin.push_back(bit(a));
        Tabla BE(fin, g, destE);
        int k = 0;
        fill(CB.filas[0].begin(), CB.filas[0].end(), 0);
        Lista b = inicial;
        do {
            if (BE.existe(b)) CB.filas[0][k / 64] |= Palabra(1) << (k % 64);
            ++k;
        } while (next_permutation(b.begin(), b.end()));
        // Toda C tiene el prefijo vacío. En esa fila se conservan solo las B con continuación.
        for (const auto& C : origenes) {
            if (c == 10 && find(C.begin(), C.end(), bit(x)) == C.end()) continue;
            bool real = CB.existe(C);
            bool compatible = find(C.begin(), C.end(), bit(x)) != C.end();
            Lista objetivo;
            int metodo = construir(C, objetivo, m, marcas[0], marcas[1]);
            Lista opuesta;
            if (!metodo) {
                opuesta.assign(C.rbegin(), C.rend());
                metodo = construir(opuesta, objetivo, m, marcas[0], marcas[1]);
            }
            if (real != (metodo != 0)) abort();
            if (metodo) {
                const Lista& base = opuesta.empty() ? C : opuesta;
                if (!literal(base, objetivo, n) || !BE.existe(objetivo)) abort();
                Lista orden = objetivo;
                sort(orden.begin(), orden.end());
                if (orden != inicial) abort();
            }
            if (opuesta.empty()) opuesta.assign(C.rbegin(), C.rend());
            if (real == (forma(C, m, marcas[0]) || forma(opuesta, m, marcas[0]))) abort();
            if (compatible && count_if(C.begin(), C.end(), [](int b){ return tam(b) == 1; }) == 2) {
                ++ninguna;
                cerradas += !real;
                if (real == (sin_genericas(C, m, w, x, y) ||
                             sin_genericas(opuesta, m, w, x, y))) abort();
            }
            ++metodos[metodo];
            ++total;
            abiertas += real;
            compatibles += compatible;
            admisibles += compatible && real;
        }
    }
    cout << "c=" << c << " C=" << origenes.size() << " casos=" << total
         << " abiertas=" << abiertas << " compatibles=" << compatibles
         << " abiertas_compatibles=" << admisibles << " sin_genericas=" << ninguna
         << " cerradas_sin_genericas=" << cerradas << " metodos=";
    for (int k = 1; k <= 3; ++k) cout << " " << metodos[k];
    cout << endl;
}

int main() {
    for (int c = 6; c <= 10; ++c) probar(c);
}
