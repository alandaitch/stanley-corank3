// Prueba sin z3 y sin catalogo, en C++.
// Recorre todos los espacios lineales etiquetados de rango 3 sobre m puntos.
// Para cada uno busca una pila anidada por dominancia respecto del orden natural
// (punto 0 = el mas pesado). Cada pila hallada pasa un chequeo directo e independiente.
// Cada par (matroide simple, orden total de puntos) aparece asi al menos una vez.
// Uso: ./domlabel m partes parte
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <utility>

static int m, FULL, NS;
static unsigned char *DOMT;  // DOMT[B * NS + A] = 1 si B esta dominado por A
static int cov[16];
static std::vector<int> lines_;
static long long spaces = 0, fails = 0, checked = 0, topcount = 0;
static int PARTS = 1, PART = 0;

static inline bool dom(int B, int A) { return DOMT[B * NS + A]; }

// ---------- busqueda de pila por dominancia ----------
static std::vector<int> thru[16];
struct Stage { int j; std::vector<int> cls; };
static std::vector<Stage> trace_;

static bool collinear(int Q) {
    int p = __builtin_ctz(Q);
    for (int H : thru[p]) if (!(Q & ~H)) return true;
    return false;
}

static bool rec_stack(int Q, const std::vector<std::pair<int, int>> *prev);

static bool orders(int Q2, bool last, const std::vector<int> &cl, int d,
                   const std::vector<std::pair<int, int>> *prev,
                   int low, int used, int k, std::vector<int> &cutl, std::vector<int> &odl, int j) {
    if (k == d - 1) {
        Stage st;
        st.j = j;
        for (int i : odl) st.cls.push_back(cl[i]);
        for (int i = 0; i < d; i++) if (!(used >> i & 1)) st.cls.push_back(cl[i]);
        trace_.push_back(st);
        if (last) return true;
        std::vector<std::pair<int, int>> cuts;
        for (int L : cutl) cuts.push_back({L, Q2 ^ L});
        if (rec_stack(Q2, &cuts)) return true;
        trace_.pop_back();
        return false;
    }
    for (int i = 0; i < d; i++) {
        if (used >> i & 1) continue;
        int nl = low | cl[i];
        if (prev) {
            int nu = Q2 ^ nl;
            bool ok = false;
            for (auto &pr : *prev) if (dom(nl, pr.first) && dom(nu, pr.second)) { ok = true; break; }
            if (!ok) continue;
        }
        cutl.push_back(nl);
        odl.push_back(i);
        if (orders(Q2, last, cl, d, prev, nl, used | (1 << i), k + 1, cutl, odl, j)) return true;
        cutl.pop_back();
        odl.pop_back();
    }
    return false;
}

static bool rec_stack(int Q, const std::vector<std::pair<int, int>> *prev) {
    for (int q = Q; q; q &= q - 1) {
        int j = __builtin_ctz(q);
        int Q2 = Q ^ (1 << j);
        std::vector<int> cl;
        for (int H : thru[j]) if (H & Q2) cl.push_back(H & Q2);
        int d = (int)cl.size();
        bool last = collinear(Q2);
        std::vector<int> cutl, odl;
        if (orders(Q2, last, cl, d, prev, 0, 0, 0, cutl, odl, j)) return true;
    }
    return false;
}

// ---------- chequeo directo e independiente ----------
static bool dominated_direct(int B, int A) {
    int cb = 0, ca = 0;
    for (int k = 0; k < m; k++) {
        cb += (B >> k) & 1;
        ca += (A >> k) & 1;
        if (cb > ca) return false;
    }
    return true;
}

static int line_of(int p, int q) {
    int found = -1, cnt = 0;
    for (int H : lines_) if ((H >> p & 1) && (H >> q & 1)) { found = H; cnt++; }
    if (cnt != 1) { fprintf(stderr, "ERROR: par en %d rectas\n", cnt); exit(2); }
    return found;
}

static bool rank3(int Q) {
    if (__builtin_popcount(Q) < 3) return false;
    for (int H : lines_) if (!(Q & ~H)) return false;
    return true;
}

static void check_trace() {
    int Q = FULL;
    std::vector<std::pair<int, int>> prev;
    bool have_prev = false;
    for (auto &st : trace_) {
        int j = st.j;
        if (!(Q >> j & 1) || !rank3(Q)) { fprintf(stderr, "ERROR: etapa invalida\n"); exit(2); }
        int rest = Q ^ (1 << j);
        // las clases deben ser exactamente las rectas por j cortadas con el resto
        int seen = 0;
        for (int c : st.cls) {
            if (!c || (c & seen) || (c & ~rest)) { fprintf(stderr, "ERROR: clases\n"); exit(2); }
            int p = __builtin_ctz(c);
            int want = line_of(j, p) & rest;
            if (want != c) { fprintf(stderr, "ERROR: clase distinta de la recta\n"); exit(2); }
            seen |= c;
        }
        if (seen != rest) { fprintf(stderr, "ERROR: las clases no cubren\n"); exit(2); }
        std::vector<std::pair<int, int>> cuts;
        int low = 0;
        for (size_t i = 0; i + 1 < st.cls.size(); i++) {
            low |= st.cls[i];
            cuts.push_back({low, rest ^ low});
        }
        if (have_prev) {
            for (auto &c : cuts) {
                bool ok = false;
                for (auto &p : prev) if (dominated_direct(c.first, p.first) && dominated_direct(c.second, p.second)) { ok = true; break; }
                if (!ok) { fprintf(stderr, "ERROR: dominancia\n"); exit(2); }
            }
        }
        prev = cuts;
        have_prev = true;
        Q = rest;
    }
    if (__builtin_popcount(Q) < 2 || rank3(Q)) { fprintf(stderr, "ERROR: resto no colineal\n"); exit(2); }
    checked++;
}

// ---------- enumeracion de espacios lineales etiquetados ----------
static void process() {
    if (lines_.size() <= 1) return;  // rango 2: una sola recta
    spaces++;
    for (int p = 0; p < m; p++) thru[p].clear();
    for (int H : lines_) for (int p = 0; p < m; p++) if (H >> p & 1) thru[p].push_back(H);
    trace_.clear();
    if (!rec_stack(FULL, nullptr)) {
        fails++;
        printf("FALLA:");
        for (int H : lines_) printf(" %d", H);
        printf("\n");
        fflush(stdout);
        return;
    }
    check_trace();
}

static void rec_enum();

static void choose(int H, int rem) {
    bool top = lines_.empty();
    bool doit = true;
    if (top) {
        long long idx = topcount++;
        doit = (idx % PARTS == PART);
    }
    if (doit) {
        int old[16];
        for (int x = 0; x < m; x++) if (H >> x & 1) { old[x] = cov[x]; cov[x] |= H; }
        lines_.push_back(H);
        rec_enum();
        lines_.pop_back();
        for (int x = 0; x < m; x++) if (H >> x & 1) cov[x] = old[x];
    }
    while (rem) {
        int b = rem & -rem;
        rem ^= b;
        int r = __builtin_ctz(b);
        choose(H | b, rem & ~cov[r]);
    }
}

static void rec_enum() {
    int p = -1;
    for (int x = 0; x < m; x++) if (cov[x] != FULL) { p = x; break; }
    if (p < 0) { process(); return; }
    int unc = FULL & ~cov[p];
    int q = __builtin_ctz(unc);
    int cand = unc & ~cov[q] & ~((1 << (q + 1)) - 1);
    choose((1 << p) | (1 << q), cand);
}

int main(int argc, char **argv) {
    m = atoi(argv[1]);
    if (argc > 3) { PARTS = atoi(argv[2]); PART = atoi(argv[3]); }
    FULL = (1 << m) - 1;
    NS = 1 << m;
    DOMT = (unsigned char *)malloc((size_t)NS * NS);
    for (int B = 0; B < NS; B++)
        for (int A = 0; A < NS; A++) {
            int cb = 0, ca = 0, ok = 1;
            for (int k = 0; k < m; k++) {
                cb += (B >> k) & 1;
                ca += (A >> k) & 1;
                if (cb > ca) { ok = 0; break; }
            }
            DOMT[B * NS + A] = ok;
        }
    for (int x = 0; x < m; x++) cov[x] = 1 << x;
    rec_enum();
    printf("m %d parte %d de %d: espacios etiquetados de rango 3: %lld, fallas: %lld, pilas rechequeadas: %lld\n",
           m, PART, PARTS, spaces, fails, checked);
    return 0;
}
