// C++17. Auditoría local del programa de SG12'. No ejecuta su recorrido.
#include <array>
#include <fstream>
#include <numeric>
#define main control_publicado_sg
#include "control_sin_genericas.cpp"
#undef main

static void exigir(bool b) {
    if (!b) { fprintf(stderr,"Discrepancia\n"); exit(1); }
}
static u32 bit(int i) { return 1u<<i; }
// Comparación directa por las letras de mayor a menor.
static bool orden(u32 p,u32 q) {
    while(p) {
        if (!q) return false;
        int a=31-__builtin_clz(p), b=31-__builtin_clz(q);
        if (a>b) return false;
        p^=bit(a); q^=bit(b);
    }
    return true;
}
static bool literal(const Disp&D,const Disp&C,int m) {
    u32 p=0;
    for(u32 r:D) {
        p|=r;
        int t=__builtin_popcount(p);
        bool ok=false;
        u32 q=0;
        for(u32 a:C) {
            q|=a;
            int s=__builtin_popcount(q);
            if ((s==t && orden(p,q)) || (s==t+1 && orden(q,p|bit(m)))) { ok=true; break; }
        }
        if (!ok) return false;
    }
    return true; // El vacío siempre admite el vacío.
}
static bool compatibleDirecta(const Pal&A,const Pal&B) {
    for(int i=0;i<A.n;++i) if(A.m[i]>i)
        for(int j=0;j<B.n;++j) if(B.m[j]>j)
            if(__builtin_popcount((bit(i)|bit(A.m[i])|bit(A.n)) &
                                  (bit(j)|bit(B.m[j])|bit(B.n)))>1) return false;
    return true;
}
static vector<Pal> lista[11];
static void pal(int m) {
    // El número de involuciones satisface I_n=I_(n-1)+(n-1)I_(n-2).
    int p=1,q=1;
    for(int i=2;i<=m;++i) { int r=q+(i-1)*p; p=q; q=r; }
    set<Disp> vistos;
    todos(m,[&](Pal&W){
        Disp b=bloques(W);
        u32 usados=0;
        for(u32 z:b) {
            exigir(z && __builtin_popcount(z)<=2 && (z&usados)==0);
            usados|=z;
        }
        exigir(usados==bit(m)-1 && vistos.insert(b).second);
        lista[m].push_back(W);
    });
    exigir(int(vistos.size())==q);
}
static void pred(int m,const Disp&C) {
    long casos=0,flechas=0;
    for(auto &W:lista[m]) {
        Disp p=bloques(W),probar;
        Pred f;
        f.pon(C,m,p);
        vector<u64> hallados,validos;
        auto g=[&]{hallados.push_back(codC(f.P));};
        f.rec(0,0,g);
        do {
            ++casos;
            decodEn(codC(p),probar);
            exigir(p==probar);
            bool ok=literal(p,C,m);
            exigir(pasoR(p,C,bit(m))==ok);
            if(ok) validos.push_back(codC(p));
        } while (next_permutation(p.begin(),p.end()));
        exigir(hallados==validos);
        flechas+=validos.size();
    }
    printf("n=%d palabras=%zu disposiciones=%ld destino=%s predecesores=%ld\n",
           m,lista[m].size(),casos,ds(C).c_str(),flechas);
}
static void cont() {
    long casos=0,flechas=0;
    for(auto &A:lista[4]) {
        Disp D=bloques(A);
        do {
            for(auto &B:lista[5]) {
                Disp C=bloques(B);
                vector<Disp> hallados,validos;
                Cont f;
                f.pon(D,4,C);
                auto g=[&]{hallados.push_back(f.C);return false;};
                f.rec(0,0,g);
                do {
                    ++casos;
                    if(literal(D,C,4)) validos.push_back(C);
                } while (next_permutation(C.begin(),C.end()));
                exigir(validos==hallados);
                flechas+=validos.size();
            }
        } while(next_permutation(D.begin(),D.end()));
    }
    printf("Cont 4 a 5 casos=%ld flechas=%ld\n",casos,flechas);
}
static void registro(const vector<Par>&P) {
    ifstream in("sin_genericas.log");
    exigir(bool(in));
    string linea;
    bool seis=false;
    size_t n1=0,n2=0;
    bool hijo=false;
    set<int> ids;
    long dpp=0,simples=0,otras=0;
    while(getline(in,linea)) {
        if(linea.find("== Parte 6:")==0) seis=true;
        if(linea.find("== Parte 7:")==0) break;
        if(!seis) continue;
        if(linea=="-- proceso 2") hijo=true;
        if(linea.find("  par ")!=0) continue;
        int i=stoi(linea.substr(6));
        exigir(i>=0 && size_t(i)<P.size() && ids.insert(i).second);
        string esperada="  par "+to_string(i)+": W0="+P[i].W0.s()+" "+qs_(P[i].q)+" x="+to_string(P[i].q.x)+" ";
        exigir(linea.find(esperada)==0);
        auto valor=[&](string clave){
            size_t pos=linea.find(" "+clave+"=");
            exigir(pos!=string::npos);
            return stol(linea.substr(pos+clave.size()+2));
        };
        long a=valor("D''_revisadas"),b=valor("salida_simple"),c=valor("otra_salida");
        exigir(a>=0 && b>=0 && c>=0 && a==b+c && valor("atascadas_de_cinco_pasos")==0);
        dpp+=a; simples+=b; otras+=c;
        if(hijo) ++n2; else ++n1;
    }
    exigir(ids.size()==P.size());
    printf("Registro parte 6 procesos=%zu,%zu revisadas=%ld simples=%ld otras=%ld\n",
           n1,n2,dpp,simples,otras);
}
int main() {
    initCnt(16);
    for(u32 a=0;a<1024;++a) for(u32 b=0;b<1024;++b) exigir(gale(a,b)==orden(a,b));
    printf("Gale 1048576 pares\n");
    for(int m:{4,5,7,8,9}) pal(m);
    long np,ni;
    auto P=paresConLista(12,np,ni);
    set<string> nombres;
    long comp=0;
    for(auto &p:P) {
        int h[3]={p.q.w,p.q.x,p.q.y};
        sort(h,h+3);
        exigir(p.q.p==9 && h[0]==6 && h[1]==7 && h[2]==8);
        exigir(p.W0.k()==4 && p.W0.m[p.q.w]==p.q.y && p.W0.m[9]<0 && p.W0.m[p.q.x]<0);
        exigir(nombres.insert(p.W0.s()+qs_(p.q)).second);
        exigir(p.S.size()==24 && p.L.size()==24);
        for(const Disp&C:p.L) {
            Disp copia;
            decodEn(codC(C),copia);
            exigir(copia==C && enLista(p.S,C));
            sort(copia.begin(),copia.end());
            exigir(copia==bloques(p.W0));
        }
        Pal W1,W2;
        palabras(p.q,12,W1,W2);
        for(auto &V:lista[9]) for(auto B:{p.W0,W1,W2}) {
            exigir(compat(V,9,B)==compatibleDirecta(V,B));
            ++comp;
        }
    }
    exigir(nombres.size()==90);
    printf("Pares=%zu listas de 24 controles de compatibilidad=%ld\n",nombres.size(),comp);
    registro(P);
    pred(7,{bit(7),3,12,bit(4),bit(5),bit(6)});
    pred(8,{bit(2)|bit(5),bit(4),bit(3)|bit(7),bit(6),bit(1),bit(0)|bit(8)});
    pred(9,P[0].L[0]);
    cont();
    MapaC cache;
    for(u64 i=1;i<=40000;i++) cache.put(i,char(i%3));
    for(u64 i=1;i<=40000;i++) {
        char r;
        exigir(cache.get(i,r) && r==i%3);
        exigir(!cache.get(i+40000,r));
    }
    printf("MapaC 40000 claves. Sin discrepancias.\n");
}
