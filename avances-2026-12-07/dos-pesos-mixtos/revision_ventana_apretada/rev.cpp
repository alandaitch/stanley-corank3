// rev.cpp -- programa del revisor independiente de VENTANA_APRETADA.md
// Escrito desde el texto de las notas. No usa codigo del autor.
// Compilar: c++ -O2 -std=c++17 -o rev rev.cpp
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <random>
#include <string>
#include <utility>
#include <map>

typedef uint32_t M;
static inline int pc(M x){ return __builtin_popcount(x); }
static inline M above(int t){ return ~((2u<<t)-1u); }   // letras > t
static inline M below(int t){ return (1u<<t)-1u; }       // letras < t

// Orden de Gale: X <= Y si para todo umbral t, #{x>=t} <= #{y>=t}.
static inline bool galeLE(M X, M Y){
    M u=X|Y;
    for(int t=0; (u>>t)!=0; ++t) if(pc(X>>t)>pc(Y>>t)) return false;
    return true;
}

// Busqueda de continuaciones de una disposicion D (N letras) en la palabra siguiente.
struct Fwd {
    int N; M preD[24]; bool valD[24];
    int nb; M eb[16]; int es[16];
    uint8_t memo[1<<12];
    uint32_t full;
    bool useMemo=true;
    void setD(const M* bl, int nbl, int L){
        N=L; for(int s=0;s<24;s++){valD[s]=false;preD[s]=0;}
        M cur=0; int s=0; valD[0]=true;
        for(int i=0;i<nbl;i++){cur|=bl[i]; s+=pc(bl[i]); preD[s]=cur; valD[s]=true;}
    }
    void setE(const std::vector<M>& blocks){
        nb=(int)blocks.size();
        for(int i=0;i<nb;i++){eb[i]=blocks[i]; es[i]=pc(blocks[i]);}
        full=(1u<<nb)-1u;
    }
    void reset(){ memset(memo,0,(size_t)1<<nb); }
    // Paso: el prefijo nuevo pasa de t letras (conjunto cur) a t+sz letras.
    // Decide el servicio de los prefijos viejos de tamano t y, si sz=2, t+1.
    inline bool stepOK(M cur,int t,int i) const {
        int sz=es[i]; M ns=cur|eb[i];
        if(t>=1 && t<=N-1 && valD[t]){
            bool ok=galeLE(preD[t],cur);                       // (i) con el prefijo nuevo de t letras
            if(!ok && sz==1) ok=galeLE(ns, preD[t]|(1u<<N));   // (ii) con el de t+1 letras
            if(!ok) return false;
        }
        if(sz==2){
            int s=t+1;
            if(s<=N-1 && valD[s]){                              // solo (ii): no hay prefijo nuevo de t+1 letras
                if(!galeLE(ns, preD[s]|(1u<<N))) return false;
            }
        }
        return true;
    }
    bool exists(uint32_t used, M cur, int t){
        if(used==full) return true;
        if(useMemo){ uint8_t mm=memo[used]; if(mm) return mm==2; }
        for(int i=0;i<nb;i++) if(!((used>>i)&1u)){
            if(stepOK(cur,t,i) && exists(used|(1u<<i), cur|eb[i], t+es[i])){ if(useMemo) memo[used]=2; return true; }
        }
        if(useMemo) memo[used]=1;
        return false;
    }
    template<class F> bool enumAll(uint32_t used, M cur, int t, int* ord, int d, F& f){
        if(used==full) return f(ord,d);
        for(int i=0;i<nb;i++) if(!((used>>i)&1u)){
            if(stepOK(cur,t,i) && exists(used|(1u<<i), cur|eb[i], t+es[i])){
                ord[d]=i;
                if(enumAll(used|(1u<<i), cur|eb[i], t+es[i], ord, d+1, f)) return true;
            }
        }
        return false;
    }
};

static void buildWordBlocks(int L, const std::vector<std::pair<int,int>>& pairs, std::vector<M>& bl){
    bl.clear(); M used=0;
    for(auto&pr:pairs){ M b=(1u<<pr.first)|(1u<<pr.second); bl.push_back(b); used|=b; }
    for(int i=0;i<L;i++) if(!((used>>i)&1u)) bl.push_back(1u<<i);
}

struct Top {
    int c;
    std::vector<M> b1; // bloques de W_{c-1}
    std::vector<M> b2; // bloques de W_c
    std::unordered_map<uint64_t,uint8_t> cache;
    Fwd fa, fc;
    long aliveCalls=0;
    void init(int c_, const std::vector<std::pair<int,int>>& p1, const std::vector<std::pair<int,int>>& p2){
        if(getenv("NOMEMO")){ fa.useMemo=false; fc.useMemo=false; }
        c=c_; buildWordBlocks(c-1,p1,b1); buildWordBlocks(c,p2,b2);
        fa.setE(b2); fc.setE(b1); cache.clear();
    }
    bool alive(const int* ord, int d){
        uint64_t key=0; for(int i=0;i<d;i++) key|=(uint64_t)ord[i]<<(4*i);
        auto it=cache.find(key); if(it!=cache.end()) return it->second!=0;
        M bl[16]; for(int i=0;i<d;i++) bl[i]=b1[ord[i]];
        fa.setD(bl,d,c-1); fa.reset(); bool r=fa.exists(0,0,0);
        cache.emplace(key,(uint8_t)r); aliveCalls++;
        return r;
    }
    void prepC(const M* cb, int ncb){ fc.setD(cb,ncb,c-2); fc.reset(); }
    bool hasCont(){ return fc.exists(0,0,0); }
    bool hasChain(){ int ord[16]; auto f=[&](int*o,int d){ return alive(o,d); }; return fc.enumAll(0,0,0,ord,0,f); }
};

struct DispInfo {
    int L; int nb; M bl[16]; M pre[24]; bool val[24]; int start[24]; int bidx[24]; int bsz[24];
    int letterAt[24]; // letra en cada lugar (1..L); dentro de una pareja, la menor primero
    void build(const M* b, int n_, int L_){
        L=L_; nb=n_;
        for(int s=0;s<24;s++){val[s]=false;pre[s]=0;start[s]=-1;bidx[s]=-1;bsz[s]=0;letterAt[s]=-1;}
        M cur=0; int s=0; val[0]=true;
        for(int i=0;i<nb;i++){
            bl[i]=b[i]; int sz=pc(b[i]); int off=0;
            for(int l=0;l<24;l++) if((b[i]>>l)&1u){ start[l]=s+1; bidx[l]=i; bsz[l]=sz; letterAt[s+1+off]=l; off++; }
            cur|=b[i]; s+=sz; pre[s]=cur; val[s]=true;
        }
    }
    void buildReversed(const DispInfo& o){
        M r[16]; for(int i=0;i<o.nb;i++) r[i]=o.bl[o.nb-1-i];
        build(r,o.nb,o.L);
    }
};

// Rasgos del lado alfa, segun el §1 de la nota. Devuelve -1 si m no esta entre p y h.
// bit 0: F1, bit 1: F2, bit 2: F3, bit 3: F4, bit 4: F5.
static int alphaMask(const DispInfo& D, int p, int h, int m, int* e1o=nullptr, int* eo=nullptr){
    const int* bi=D.bidx;
    bool ok=(bi[p]<bi[m]&&bi[m]<bi[h])||(bi[h]<bi[m]&&bi[m]<bi[p]);
    if(!ok) return -1;
    int e1=(bi[p]<bi[m])?p:h; int e=p+h-e1;
    if(e1o)*e1o=e1; if(eo)*eo=e;
    int res=0;
    for(int q=0;q<D.nb;q++){
        if(pc(D.bl[q])!=2) continue;
        if(!(q<bi[m])) continue;                 // pareja anterior a m
        if(q<=bi[e1]) res|=1;                    // F1: su bloque es el de e' o es anterior
        if(q>bi[e1]){                            // F2: Q posterior a e'
            for(int w=0;w<D.L;w++) if(bi[w]>=q && w>e1 && w!=m && w!=e){res|=2;break;}
        }
        for(int z=0;z<D.L;z++) if(bi[z]>bi[e1] && bi[z]<q && z<e){res|=4;break;}   // F3
        if(e1<e){ for(int z=0;z<D.L;z++) if(bi[z]<bi[e1] && z>e1 && z<e){res|=8;break;} }  // F4
        if(e<e1){                                // F5
            for(int w=0;w<D.L;w++) if(bi[w]<bi[e1] && w>e && w<e1)
                for(int z=0;z<D.L;z++) if(bi[w]<bi[z] && bi[z]<bi[e1] && z<e){res|=16;}
        }
    }
    return res;
}

static std::string dispStr(const M* bl, int nb){
    std::string s;
    for(int i=0;i<nb;i++){
        if(i) s+=" ";
        if(pc(bl[i])==2){ s+="["; bool first=true; for(int l=0;l<24;l++) if((bl[i]>>l)&1u){ if(!first) s+=" "; s+=std::to_string(l); first=false;} s+="]"; }
        else { for(int l=0;l<24;l++) if((bl[i]>>l)&1u) s+=std::to_string(l); }
    }
    return s;
}
static std::string pairsStr(const std::vector<std::pair<int,int>>& ps){
    std::string s; for(auto&pr:ps){ s+="{"+std::to_string(pr.first)+","+std::to_string(pr.second)+"}"; } if(ps.empty()) s="-"; return s;
}

// ---- Comprobacion del Lema de los rasgos y de los pasos de su prueba, para una continuacion del caso alfa.
enum { BR_F1=1, BR_P1=2, BR_P2_F2=3, BR_P2_F3=4, BR_I_F4=5, BR_I_QP=6, BR_II_F5=7, BR_II_QP=8, BR_BETA=100, BR_G=101 };
static const char* lastViol="";
#define VIOL(code,msg) do{ lastViol=msg; return -(code); }while(0)

// Precondicion: (CI,BI) es una transicion. Devuelve rama o negativo si falla algun enunciado.
static int lemmaAlpha(const DispInfo& CI, const DispInfo& BI, int c, int p, int h){
    int m=c-3, n=c-2;
    int j=BI.start[m];
    if(BI.bsz[m]!=2 || BI.bidx[n]!=BI.bidx[m]) VIOL(1,"[m n] no es bloque de B");
    if(j<1) VIOL(2,"j");
    if(!CI.val[j-1]) return BR_BETA;
    if(CI.val[j]) return BR_G;
    // caso alfa: C tiene una pareja en los lugares j y j+1
    if(!CI.val[j+1]) VIOL(3,"estructura de pareja");
    M Q=CI.pre[j+1]&~CI.pre[j-1];
    int i=CI.start[m];
    if(i<j+2) VIOL(4,"rigidez: i>=j+2");
    if(!galeLE(CI.pre[j-1],BI.pre[j-1])) VIOL(5,"rigidez: C_{j-1}<=B_{j-1}");
    int e1,e;
    int fa=alphaMask(CI,p,h,m,&e1,&e);
    if(fa<0) VIOL(6,"m no esta entre p y h");
    if(fa==0) VIOL(7,"LEMA: sin rasgo del lado alfa");
    if(fa&1) return BR_F1;
    // F1 falla
    if(CI.bsz[e1]!=1) VIOL(8,"e' no es suelta");
    int I=CI.start[e1];
    for(int s=0;s<=I;s++) if(!CI.val[s]) VIOL(9,"bloque anterior a e' no suelto");
    if(!(I<=j-1)) VIOL(10,"e' no esta en C_{j-1}");
    if((CI.pre[j-1]>>e)&1u) VIOL(11,"e esta en C_{j-1}");
    M Y=BI.pre[j-1], Cj=CI.pre[j-1];
    int k=BI.start[p];
    if(BI.bsz[p]!=2 || BI.bidx[h]!=BI.bidx[p]) VIOL(12,"[p h] no es bloque de B");
    if(k>j){
        // Paso 1
        if((Y>>e1)&1u) VIOL(13,"paso 1: e' en Y");
        M om=Y&~Cj&above(e1);
        if(!om) VIOL(14,"paso 1: no hay omega");
        if(om&((1u<<m)|(1u<<e))) VIOL(15,"paso 1: omega es m o e");
        // omega esta en Q o es posterior a Q; F2 con Q
        if(!(fa&2)) VIOL(16,"paso 1: F2 no vale");
        return BR_P1;
    }
    // Paso 2
    if(!(k+1<=j-1)) VIOL(17,"paso 2: k+1<=j-1");
    if(!((Y>>e)&1u) || !((Y>>e1)&1u)) VIOL(18,"paso 2: e, e' en Y");
    if(BI.val[k]) VIOL(19,"paso 2: B tiene prefijo de k letras");
    M Delta=Y&~Cj;
    if(!((Delta>>e)&1u)) VIOL(20,"e no esta en Delta");
    if(Delta&~(1u<<e)&above(e1)){
        if(!(fa&2)) VIOL(21,"paso 2: F2 no vale");
        return BR_P2_F2;
    }
    M mid=CI.pre[j-1]&~CI.pre[I];   // letras entre e' y Q
    if(mid&below(e)){
        if(!(fa&4)) VIOL(22,"paso 2: F3 no vale");
        return BR_P2_F3;
    }
    // valen (a) y (b)
    M before=CI.pre[I-1];
    if(e1<e){
        // Caso I
        if(before&above(e1)&below(e)){
            if(!(fa&8)) VIOL(23,"caso I: F4 no vale");
            return BR_I_F4;
        }
        // vale (c)
        M H=Cj&above(e);
        if(H&~Y) VIOL(24,"caso I: H no esta en Y");
        if((Y&above(e))!=H) VIOL(25,"caso I: altas de Y distintas de H");
        // (1): alfa_s >= a_s para I<=s<=j-1
        {
            int as[24], al[24]; as[0]=0; al[0]=0;
            for(int s=1;s<=j-1;s++){
                as[s]=as[s-1]+(CI.letterAt[s]>e?1:0);
                al[s]=al[s-1]+(BI.letterAt[s]>e?1:0);
            }
            if(as[j-1]!=pc(H)||al[j-1]!=pc(H)) VIOL(26,"caso I: a_{j-1}, alfa_{j-1}");
            for(int s=I;s<=j-1;s++){
                if(as[s]!=pc(H)-(j-1-s)) VIOL(27,"caso I (1): a_s");
                if(al[s]<as[s]) VIOL(28,"caso I (1): alfa_s<a_s");
            }
            // (2) y (3) como hechos generales
            for(int s=1;s<=j-2;s++) if(CI.val[s]){
                bool ii=BI.val[s+1]&&galeLE(BI.pre[s+1],CI.pre[s]|(1u<<n));
                bool ic=BI.val[s]&&galeLE(CI.pre[s],BI.pre[s]);
                if(!ii&&!ic) VIOL(29,"caso I: prefijo sin servidor");
                if(ii && s+1>=k+1){ if(!(al[s+1]+2<=as[s]+(s>=I?1:0)+1)) VIOL(30,"caso I (2)"); }
                if(ic){ if(!(as[s]<=al[s])) VIOL(31,"caso I (3)"); }
            }
        }
        if(CI.val[k]) VIOL(32,"caso I: k es tamano de prefijo (la prueba dice contradiccion)");
        if(!(k>=2) || !CI.val[k-1] || !CI.val[k+1]) VIOL(33,"caso I: pareja Q' en k,k+1");
        M Qp=CI.pre[k+1]&~CI.pre[k-1];
        if(!(k>I)) VIOL(34,"caso I: Q' posterior a e'");
        if(!(k+1<=j-1)) VIOL(35,"caso I: Q' anterior a Q");
        if(Qp&~above(e)) VIOL(36,"caso I: letras de Q' mayores que e");
        if(!(fa&2)) VIOL(37,"caso I: F2 no vale");
        (void)Q;
        return BR_I_QP;
    } else {
        // Caso II: e<e'
        if(Delta&~below(e1)) VIOL(38,"caso II: letra de Delta no menor que e'");
        bool f5=false;
        for(int a=1;a<I;a++){ int w=CI.letterAt[a]; if(w>e&&w<e1) for(int b=a+1;b<I;b++){ int z=CI.letterAt[b]; if(z<e) f5=true; } }
        if(f5){
            if(!(fa&16)) VIOL(39,"caso II: F5 no vale");
            return BR_II_F5;
        }
        // vale (d)
        int Lam=pc(Cj&below(e));
        int lam=0; for(int s=1;s<=j-1;s++) if(CI.letterAt[s]<e) lam=s;
        if(lam>I-1) VIOL(40,"caso II: lambda<=I-1");
        for(int s=1;s<=lam;s++){ int w=CI.letterAt[s]; if(!(w<e||w>e1)) VIOL(41,"caso II: lugares 1..lambda solo bajas y altas"); }
        int lpj=pc(Y&below(e));
        if(!(lpj<=Lam-1)) VIOL(42,"caso II (4)");
        // (5) y (6)
        {
            int ls[24], lp[24]; ls[0]=0; lp[0]=0;
            for(int s=1;s<=j-1;s++){ ls[s]=ls[s-1]+(CI.letterAt[s]<e?1:0); lp[s]=lp[s-1]+(BI.letterAt[s]<e?1:0); }
            for(int s=1;s<=j-2;s++) if(CI.val[s]){
                bool ii=BI.val[s+1]&&galeLE(BI.pre[s+1],CI.pre[s]|(1u<<n));
                bool ic=BI.val[s]&&galeLE(CI.pre[s],BI.pre[s]);
                if(!ii&&!ic) VIOL(43,"caso II: prefijo sin servidor");
                if(ii){ if(!(lp[s+1]>=ls[s])) VIOL(44,"caso II (5)"); }
                if(ii && s>=lam) VIOL(45,"caso II (6)");
            }
        }
        if(CI.val[k]) VIOL(46,"caso II: k es tamano de prefijo (la prueba dice contradiccion)");
        if(!(k>=2) || !CI.val[k-1] || !CI.val[k+1]) VIOL(47,"caso II: pareja Q' en k,k+1");
        if(!(k-1>=I)) VIOL(48,"caso II: k-1>=I");
        if(!(k+1<=j-1)) VIOL(49,"caso II: Q' anterior a Q");
        if(!BI.val[k-1] || !galeLE(CI.pre[k-1],BI.pre[k-1])) VIOL(50,"caso II: C_{k-1} servido por B_{k-1} por (i)");
        if((BI.pre[k-1]>>e1)&1u) VIOL(51,"caso II: B_{k-1} tiene a e'");
        M gg=BI.pre[k-1]&~CI.pre[k-1]&above(e1);
        if(!gg) VIOL(52,"caso II: no hay alta g fuera de C_{k-1}");
        if(gg&~Cj) VIOL(53,"caso II: g fuera de C_{j-1}");
        if(gg&((1u<<m)|(1u<<e))) VIOL(54,"caso II: g es m o e");
        if(!(fa&2)) VIOL(55,"caso II: F2 no vale");
        return BR_II_QP;
    }
}

// Decide el caso por los lugares. Para beta invierte C y B y aplica el analisis alfa. Devuelve rama (+20 si beta).
static int lemmaFull(const DispInfo& CI, const DispInfo& BI, int c, int p, int h){
    int r=lemmaAlpha(CI,BI,c,p,h);
    if(r==BR_BETA){
        DispInfo CR, BR; CR.buildReversed(CI); BR.buildReversed(BI);
        int r2=lemmaAlpha(CR,BR,c,p,h);
        if(r2<0) return r2-100;
        if(r2==BR_BETA||r2==BR_G){ lastViol="la inversion no da el caso alfa"; return -99; }
        return r2+20;
    }
    return r;
}

static void genMatchings(const std::vector<int>& letters, int maxPairs, std::vector<std::vector<std::pair<int,int>>>& out){
    std::vector<std::pair<int,int>> cur; int n=(int)letters.size();
    std::vector<char> used(n,0);
    struct R{ static void go(const std::vector<int>& L, int i, int maxP, std::vector<char>& used, std::vector<std::pair<int,int>>& cur, std::vector<std::vector<std::pair<int,int>>>& out){
        int n=(int)L.size();
        while(i<n && used[i]) i++;
        if(i>=n){ out.push_back(cur); return; }
        used[i]=1;
        go(L,i+1,maxP,used,cur,out);          // suelta
        if((int)cur.size()<maxP){
            for(int k=i+1;k<n;k++) if(!used[k]){
                used[k]=1; cur.push_back({L[i],L[k]});
                go(L,i+1,maxP,used,cur,out);
                cur.pop_back(); used[k]=0;
            }
        }
        used[i]=0;
    }};
    R::go(letters,0,maxPairs,used,cur,out);
}

static long gErr=0;
static long gCls[8]={0,0,0,0,0,0,0,0};
static void reportErr(const char* what, int c, const std::vector<std::pair<int,int>>& w0, const std::vector<std::pair<int,int>>& w1, const std::vector<std::pair<int,int>>& w2, const M* cb, int ncb, const std::string& extra=""){
    gErr++;
    if(gErr<=40) printf("ERROR %s | c=%d W_{c-2}=%s W_{c-1}=%s W_c=%s C=%s %s\n", what, c, pairsStr(w0).c_str(), pairsStr(w1).c_str(), pairsStr(w2).c_str(), dispStr(cb,ncb).c_str(), extra.c_str());
}

// ================= Modo T: casos finales del §2 =================
// Recorre los ordenes de nb bloques que respetan precedencias: pred[b] = mascara de bloques que van antes de b.
template<class F> static void permRec(int nb, const uint32_t* pred, uint32_t used, int d, int* perm, F& f){
    if(d==nb){ f(perm); return; }
    for(int b=0;b<nb;b++) if(!((used>>b)&1u) && (pred[b]&~used)==0){
        perm[d]=b; permRec(nb,pred,used|(1u<<b),d+1,perm,f);
    }
}
static void modeT(int c, int k, int evalAll, int mod, int res){
    int m=c-3, n=c-2;
    long windows=0, evaluated=0, noFeat=0, withFeat=0, withChain=0, withCont=0;
    long featCount[32]; memset(featCount,0,sizeof featCount);
    long topIdx=0;
    M low=(1u<<(c-3))-1u;
    for(int h=4;h<=c-4;h++)
    for(int u=0;u<h;u++) for(int v=u+1;v<h;v++) for(int x=v+1;x<h;x++) for(int y=x+1;y<h;y++)
    for(int p=0;p<h;p++){
        topIdx++; if((topIdx%mod)!=res) continue;
        std::vector<std::pair<int,int>> w1={{p,h},{m,n}}, w2={{u,v},{x,y}};
        Top T; bool inited=false;
        M S=(1u<<u)|(1u<<v)|(1u<<x)|(1u<<y)|(1u<<p)|(1u<<h);
        for(int a=0;a<=c-4;a++) for(int b=a+1;b<=c-4;b++){
            if(a==p&&b==h) continue;
            M Qm=(1u<<a)|(1u<<b);
            M extra=low&~S&~Qm;
            if(pc(extra)!=k) continue;
            windows++;
            if(!inited){ T.init(c,w1,w2); inited=true; }
            std::vector<std::pair<int,int>> w0={{a,b}};
            std::vector<M> bl; buildWordBlocks(c-2,w0,bl);
            int nb=(int)bl.size();
            int blkOf[24]; for(int i=0;i<nb;i++) for(int l=0;l<24;l++) if((bl[i]>>l)&1u) blkOf[l]=i;
            int perm[16];
            auto body=[&](int* pm){
                M cb[16]; for(int i=0;i<nb;i++) cb[i]=bl[pm[i]];
                DispInfo CI; CI.build(cb,nb,c-2);
                int bm=CI.bidx[m], bp=CI.bidx[p], bh=CI.bidx[h], bq=CI.bidx[a];
                if(!((bp<bm&&bm<bh)||(bh<bm&&bm<bp))){ reportErr("recorrido: m no entre",c,w0,w1,w2,cb,nb); return; }
                if(!(bq<bm)){ reportErr("recorrido: Q no anterior a m",c,w0,w1,w2,cb,nb); return; }
                int e1,e; int fa=alphaMask(CI,p,h,m,&e1,&e);
                if(k==2 && evalAll!=1){
                    // solo F5 con w y z las dos letras extra
                    bool ok=false;
                    if(e<e1){
                        for(int w=0;w<c-3;w++) if((extra>>w)&1u) for(int z=0;z<c-3;z++) if(((extra>>z)&1u)&&z!=w){
                            if(CI.bidx[w]<CI.bidx[z] && CI.bidx[z]<CI.bidx[e1] && w>e && w<e1 && z<e) ok=true;
                        }
                    }
                    if(!ok) return;
                    if(!(fa&16)) reportErr("F5 extra sin F5",c,w0,w1,w2,cb,nb);
                    int wq=-1,zq=-1; for(int w=0;w<c-3;w++) if((extra>>w)&1u){ if(w>e) wq=w; else zq=w; }
                    int cl;
                    if(bq==CI.bidx[e1]) cl=0; else if(bq<CI.bidx[wq]) cl=1; else if(bq<CI.bidx[zq]) cl=2; else if(bq<CI.bidx[e1]) cl=3; else cl=4;
                    if(evalAll==2 && !(cl==0||cl==4)) return;   // solo Q en el bloque de e' o posterior a e'
                    gCls[cl]++;
                    if(evalAll==3){ evaluated++; return; }       // solo contar
                }
                evaluated++;
                DispInfo CR; CR.buildReversed(CI); int fb=alphaMask(CR,p,h,m);
                if(fb!=0) reportErr("rasgo beta inesperado",c,w0,w1,w2,cb,nb);
                T.prepC(cb,nb);
                bool hc=T.hasCont();
                bool ch=false;
                if(hc) ch=T.hasChain();
                if(hc) withCont++;
                if(ch) withChain++;
                featCount[fa&31]++;
                if(fa){ withFeat++; if(!ch) reportErr("rasgo sin cadena",c,w0,w1,w2,cb,nb); }
                else { noFeat++; if(hc) reportErr("sin rasgo y con continuacion",c,w0,w1,w2,cb,nb); }
            };
            // dos pasadas: e'=p (p antes de m antes de h) y e'=h. Siempre Q antes de m.
            for(int pass=0;pass<2;pass++){
                int e1=pass?h:p, e=pass?p:h;
                uint32_t pred[16]; for(int i=0;i<nb;i++) pred[i]=0;
                int Bm=blkOf[m], Be1=blkOf[e1], Be=blkOf[e], Bq=blkOf[a];
                if(Be1==Bm||Be==Bm||Be1==Be) continue;
                pred[Bm]|=1u<<Be1; pred[Be]|=1u<<Bm;
                if(Bq==Bm) continue;
                pred[Bm]|=1u<<Bq;
                if(k==2 && evalAll!=1){
                    // z<e<w<e': hace falta e<e'. Las dos letras extra: w la mayor, z la menor.
                    if(!(e<e1)) continue;
                    int wq=-1,zq=-1; for(int w=c-4;w>=0;w--) if((extra>>w)&1u){ if(wq<0) wq=w; else zq=w; }
                    if(!(zq<e && e<wq && wq<e1)) continue;
                    pred[blkOf[zq]]|=1u<<blkOf[wq]; pred[Be1]|=1u<<blkOf[zq];
                }
                permRec(nb,pred,0,0,perm,body);
            }
        }
    }
    printf("T c=%d k=%d evalAll=%d mod=%d res=%d | ventanas=%ld evaluadas=%ld con_rasgo=%ld sin_rasgo=%ld con_continuacion=%ld con_cadena=%ld errores=%ld\n",
        c,k,evalAll,mod,res,windows,evaluated,withFeat,noFeat,withCont,withChain,gErr);
    if(k==2&&evalAll!=1) printf("  k=2, por lugar de Q: Q_con_e'=%ld Q_antes_de_w=%ld Q_entre_w_y_z=%ld Q_entre_z_y_e'=%ld Q_despues_de_e'=%ld\n",gCls[0],gCls[1],gCls[2],gCls[3],gCls[4]);
    long f1=0,f2=0,f3=0,f4=0,f5=0; for(int i=0;i<32;i++){ if(i&1)f1+=featCount[i]; if(i&2)f2+=featCount[i]; if(i&4)f3+=featCount[i]; if(i&8)f4+=featCount[i]; if(i&16)f5+=featCount[i]; }
    printf("  por rasgo: F1=%ld F2=%ld F3=%ld F4=%ld F5=%ld\n",f1,f2,f3,f4,f5);
}

struct LemStats { long cnt[64]; long conts=0, alphaC=0, betaC=0; LemStats(){ memset(cnt,0,sizeof cnt);} };

// Analiza una C con m entre p y h: continuacion, cadena, rasgos, lema en cada continuacion.
// Devuelve bits: 1 hasCont, 2 hasChain, 4 feat
static int analyzeBetween(Top& T, int c, int p, int h, const M* cb, int nb, const DispInfo& CI, int fa,
                          const std::vector<std::pair<int,int>>& w0, const std::vector<std::pair<int,int>>& w1, const std::vector<std::pair<int,int>>& w2,
                          LemStats& LS, bool doChain, bool doLemma){
    int m=c-3;
    DispInfo CR; CR.buildReversed(CI); int fb=alphaMask(CR,p,h,m);
    if(fb<0){ reportErr("invertida no entre",c,w0,w1,w2,cb,nb); fb=0; }
    T.prepC(cb,nb);
    bool hc=T.hasCont();
    bool ch=false;
    if(doChain){ if(hc) ch=T.hasChain(); }
    bool feat=(fa|fb)!=0;
    if(hc!=feat) reportErr(hc?"continuacion sin rasgo":"rasgo sin continuacion",c,w0,w1,w2,cb,nb);
    if(doChain && hc!=ch) reportErr("continuacion sin cadena (FALLA DE DOS PASOS)",c,w0,w1,w2,cb,nb);
    if(hc && doLemma){
        int ord[16];
        bool sawA=false, sawB=false;
        auto f=[&](int*o,int d){
            // camino rapido: si el lado del caso tiene F1, el lema vale sin mas cuenta
            {
                int t=0; for(int i=0;i<d;i++){ M b=T.b1[o[i]]; if((b>>m)&1u) break; t+=pc(b); }
                int j=t+1;
                bool alphaCase=CI.val[j-1]&&!CI.val[j], betaCase=!CI.val[j-1];
                if(alphaCase&&(fa&1)){ LS.cnt[BR_F1]++; LS.alphaC++; LS.conts++; return false; }
                if(betaCase&&(fb&1)){ LS.cnt[BR_F1+20]++; LS.betaC++; LS.conts++; return false; }
            }
            M bb[16]; for(int i=0;i<d;i++) bb[i]=T.b1[o[i]];
            DispInfo BI; BI.build(bb,d,c-1);
            int br=lemmaFull(CI,BI,c,p,h);
            LS.conts++;
            if(br<0){ reportErr("LEMA/prueba",c,w0,w1,w2,cb,nb, std::string("B=")+dispStr(bb,d)+" codigo="+std::to_string(br)+" "+lastViol); }
            else if(br==BR_G){ reportErr("caso (g) con m entre p y h",c,w0,w1,w2,cb,nb, std::string("B=")+dispStr(bb,d)); }
            else { LS.cnt[br]++; if(br<20){ LS.alphaC++; sawA=true; if(fa==0) reportErr("cont alfa sin rasgo alfa",c,w0,w1,w2,cb,nb);} else { LS.betaC++; sawB=true; if(fb==0) reportErr("cont beta sin rasgo beta",c,w0,w1,w2,cb,nb);} }
            return false;
        };
        T.fc.enumAll(0,0,0,ord,0,f);
        (void)sawA; (void)sawB;
    }
    return (hc?1:0)|(ch?2:0)|(feat?4:0);
}

static void printLem(const LemStats& LS){
    printf("  continuaciones=%ld alfa=%ld beta=%ld\n",LS.conts,LS.alphaC,LS.betaC);
    const char* names[9]={"","F1","Paso1->F2","Paso2:Delta->F2","Paso2->F3","CasoI->F4","CasoI:Q'->F2","CasoII->F5","CasoII:Q'->F2"};
    for(int b=1;b<=8;b++) printf("    rama %-16s alfa=%ld beta=%ld\n",names[b],LS.cnt[b],LS.cnt[b+20]);
}

// ================= Modo A: toda ventana apretada con (K1),(K2), W_{c-2} con 0..maxPairs parejas, m suelta =================
static void modeA(int c, int maxPairs, int mod, int res, int doChainNotBetween, int minPairs, int avoidPH){
    int m=c-3, n=c-2;
    std::vector<int> lowLetters; for(int i=0;i<=c-4;i++) lowLetters.push_back(i);
    std::vector<std::vector<std::pair<int,int>>> mats; genMatchings(lowLetters,maxPairs,mats);
    long tops=0, windows=0, disp=0, notBetween=0, notBetweenChain=0, between=0, bCont=0, bChain=0, bFeat=0;
    LemStats LS; long topIdx=0;
    for(int h=4;h<=c-4;h++)
    for(int u=0;u<h;u++) for(int v=u+1;v<h;v++) for(int x=v+1;x<h;x++) for(int y=x+1;y<h;y++)
    for(int p=0;p<h;p++){
        topIdx++; if((topIdx%mod)!=res) continue;
        tops++;
        std::vector<std::pair<int,int>> w1={{p,h},{m,n}}, w2={{u,v},{x,y}};
        Top T; T.init(c,w1,w2);
        for(auto& w0: mats){
            if((int)w0.size()<minPairs) continue;
            if(avoidPH){ bool touch=false; for(auto&pr:w0) if(pr.first==p||pr.second==p||pr.first==h||pr.second==h) touch=true; if(touch) continue; }
            windows++;
            std::vector<M> bl; buildWordBlocks(c-2,w0,bl);
            int nb=(int)bl.size();
            std::sort(bl.begin(),bl.end());
            int perm[16]; for(int i=0;i<nb;i++) perm[i]=i;
            do{
                M cb[16]; for(int i=0;i<nb;i++) cb[i]=bl[perm[i]];
                DispInfo CI; CI.build(cb,nb,c-2);
                disp++;
                int fa=alphaMask(CI,p,h,m);
                if(fa<0){
                    notBetween++;
                    if(doChainNotBetween){
                        T.prepC(cb,nb);
                        bool ch=T.hasCont()&&T.hasChain();
                        if(ch) notBetweenChain++; else reportErr("m fuera del tramo y sin cadena",c,w0,w1,w2,cb,nb);
                    }
                } else {
                    between++;
                    int r=analyzeBetween(T,c,p,h,cb,nb,CI,fa,w0,w1,w2,LS,true,true);
                    if(r&1) bCont++; if(r&2) bChain++; if(r&4) bFeat++;
                }
            }while(std::next_permutation(perm,perm+nb));
        }
    }
    printf("A c=%d minPairs=%d maxPairs=%d mod=%d res=%d | cimas=%ld ventanas=%ld disposiciones=%ld | fuera_del_tramo=%ld con_cadena=%ld | entre=%ld con_continuacion=%ld con_cadena=%ld con_rasgo=%ld | errores=%ld\n",
        c,minPairs,maxPairs,mod,res,tops,windows,disp,notBetween,notBetweenChain,between,bCont,bChain,bFeat,gErr);
    printLem(LS);
}

// ================= Modo S: muestreo con c grande =================
static void modeS(int c, long nTops, long perTop, unsigned seed, int minPairs, int maxPairs, int doChain, int biased){
    int m=c-3, n=c-2;
    std::mt19937 rng(seed);
    long samples=0, bCont=0, bChain=0, bFeat=0; LemStats LS;
    for(long t=0;t<nTops;t++){
        int h=4+(int)(rng()%(unsigned)(c-4-4+1));
        std::vector<int> lo; for(int i=0;i<h;i++) lo.push_back(i);
        std::shuffle(lo.begin(),lo.end(),rng);
        int q[4]={lo[0],lo[1],lo[2],lo[3]}; std::sort(q,q+4);
        int p=(int)(rng()%(unsigned)h);
        std::vector<std::pair<int,int>> w1={{p,h},{m,n}}, w2={{q[0],q[1]},{q[2],q[3]}};
        Top T; T.init(c,w1,w2);
        for(long s=0;s<perTop;s++){
            int r=minPairs+(int)(rng()%(unsigned)(maxPairs-minPairs+1));
            std::vector<int> let; for(int i=0;i<=c-4;i++) let.push_back(i);
            std::shuffle(let.begin(),let.end(),rng);
            if(2*r>(int)let.size()) r=(int)let.size()/2;
            std::vector<std::pair<int,int>> w0; bool bad=false;
            for(int i=0;i<r;i++){ int a=let[2*i], b=let[2*i+1]; if(a>b) std::swap(a,b); if(a==p&&b==h) bad=true; w0.push_back({a,b}); }
            if(bad){ s--; continue; }
            std::vector<M> bl; buildWordBlocks(c-2,w0,bl);
            int nb=(int)bl.size();
            M cb[16];
            std::shuffle(bl.begin(),bl.end(),rng);
            {
                int ip=-1,ih=-1,im=-1;
                for(int i=0;i<nb;i++){ if((bl[i]>>p)&1u) ip=i; if((bl[i]>>h)&1u) ih=i; if((bl[i]>>m)&1u) im=i; }
                M bp=bl[ip], bh=bl[ih], bm=bl[im];
                if(!biased){
                    // muestreo uniforme condicionado a "m entre p y h": m va al lugar del medio de los tres bloques
                    int idx[3]={ip,ih,im}; std::sort(idx,idx+3);
                    bool pFirst=(rng()&1u)!=0;
                    for(int i=0;i<nb;i++) cb[i]=bl[i];
                    cb[idx[0]]=pFirst?bp:bh; cb[idx[1]]=bm; cb[idx[2]]=pFirst?bh:bp;
                } else {
                    // sesgo: F1 falla siempre. Solo letras sueltas antes de e'. Todas las parejas entre e' y el final.
                    if(pc(bp)!=1||pc(bh)!=1){ s--; continue; }
                    bool pFirst=(rng()&1u)!=0; M be1=pFirst?bp:bh, be=pFirst?bh:bp;
                    std::vector<M> singles, pairsB;
                    for(int i=0;i<nb;i++){ if(i==ip||i==ih||i==im) continue; if(pc(bl[i])==1) singles.push_back(bl[i]); else pairsB.push_back(bl[i]); }
                    int t0=(int)(rng()%(unsigned)(singles.size()+1));
                    std::vector<M> out;
                    for(int i=0;i<t0;i++) out.push_back(singles[i]);
                    out.push_back(be1);
                    std::vector<M> rest; for(size_t i=t0;i<singles.size();i++) rest.push_back(singles[i]);
                    for(M b: pairsB) rest.push_back(b);
                    std::shuffle(rest.begin(),rest.end(),rng);
                    // m en un lugar al azar del resto, e despues de m
                    int pm=(int)(rng()%(unsigned)(rest.size()+1));
                    rest.insert(rest.begin()+pm,bm);
                    int pe=pm+1+(int)(rng()%(unsigned)(rest.size()-pm));
                    rest.insert(rest.begin()+pe,be);
                    for(M b: rest) out.push_back(b);
                    for(int i=0;i<nb;i++) cb[i]=out[i];
                }
            }
            DispInfo CI; CI.build(cb,nb,c-2);
            int fa=alphaMask(CI,p,h,m);
            samples++;
            int rr=analyzeBetween(T,c,p,h,cb,nb,CI,fa,w0,w1,w2,LS,doChain!=0,true);
            if(rr&1) bCont++; if(rr&2) bChain++; if(rr&4) bFeat++;
        }
    }
    printf("S c=%d cimas=%ld porCima=%ld semilla=%u parejas=%d..%d cadena=%d sesgo=%d | muestras=%ld con_continuacion=%ld con_cadena=%ld con_rasgo=%ld errores=%ld\n",
        c,nTops,perTop,seed,minPairs,maxPairs,doChain,biased,samples,bCont,bChain,bFeat,gErr);
    printLem(LS);
}

// ================= Modo P: m emparejada en W_{c-2} (fuera de la hipotesis fija) =================
static void modeP(int c, int maxOther, int mod, int res){
    int m=c-3, n=c-2;
    long windows=0, disp=0, fails=0, conts=0, chains=0, betweenFails=0; long topIdx=0;
    for(int h=4;h<=c-4;h++)
    for(int u=0;u<h;u++) for(int v=u+1;v<h;v++) for(int x=v+1;x<h;x++) for(int y=x+1;y<h;y++)
    for(int p=0;p<h;p++){
        topIdx++; if((topIdx%mod)!=res) continue;
        std::vector<std::pair<int,int>> w1={{p,h},{m,n}}, w2={{u,v},{x,y}};
        Top T; T.init(c,w1,w2);
        for(int a=0;a<=c-4;a++){
            std::vector<int> rest; for(int i=0;i<=c-4;i++) if(i!=a) rest.push_back(i);
            std::vector<std::vector<std::pair<int,int>>> mats; genMatchings(rest,maxOther,mats);
            for(auto& w0r: mats){
                std::vector<std::pair<int,int>> w0=w0r; w0.push_back({a,m});
                windows++;
                std::vector<M> bl; buildWordBlocks(c-2,w0,bl); std::sort(bl.begin(),bl.end());
                int nb=(int)bl.size(); int perm[16]; for(int i=0;i<nb;i++) perm[i]=i;
                do{
                    M cb[16]; for(int i=0;i<nb;i++) cb[i]=bl[perm[i]];
                    disp++;
                    T.prepC(cb,nb);
                    bool hc=T.hasCont(); bool ch=hc&&T.hasChain();
                    if(hc) conts++; if(ch) chains++;
                    if(hc&&!ch){ fails++; if(fails<=12) printf("FALLA con m emparejada: c=%d W_{c-2}=%s W_{c-1}=%s W_c=%s C=%s\n",c,pairsStr(w0).c_str(),pairsStr(w1).c_str(),pairsStr(w2).c_str(),dispStr(cb,nb).c_str()); }
                }while(std::next_permutation(perm,perm+nb));
            }
        }
    }
    (void)betweenFails;
    printf("P c=%d maxOtras=%d mod=%d res=%d | ventanas=%ld disposiciones=%ld con_continuacion=%ld con_cadena=%ld FALLAS=%ld\n",c,maxOther,mod,res,windows,disp,conts,chains,fails);
}

// ================= Modo E: ventanas de sistemas de ternas (o abstractas con (H)) =================
static bool hasPair(const std::vector<std::pair<int,int>>& w, int a, int b){ if(a>b) std::swap(a,b); for(auto&pr:w) if(pr.first==a&&pr.second==b) return true; return false; }
static int partnerOf(const std::vector<std::pair<int,int>>& w, int a){ for(auto&pr:w){ if(pr.first==a) return pr.second; if(pr.second==a) return pr.first; } return -1; }

static void modeE(int c, int restrictTight, int abstractH, int mod, int res, int dump){
    std::vector<int> L1; for(int i=0;i<=c-2;i++) L1.push_back(i);
    std::vector<int> L0; for(int i=0;i<=c-3;i++) L0.push_back(i);
    std::vector<std::vector<std::pair<int,int>>> M1, M0;
    if(restrictTight){
        std::vector<int> L1r; for(int i=0;i<=c-4;i++) L1r.push_back(i);
        genMatchings(L1r,99,M1); for(auto& w: M1) w.push_back({c-3,c-2});
    } else genMatchings(L1,99,M1);
    genMatchings(L0,99,M0);
    long tops=0, topsDead=0, deadB=0, allB=0, cEval=0, fails=0, failsTight=0, failsTriple=0, failsTightTriple=0; long idx=0;
    std::map<std::string,long> byWords;
    for(int a=0;a<c;a++) for(int b=a+1;b<c;b++) for(int a2=a+1;a2<c;a2++) for(int b2=a2+1;b2<c;b2++){
        if(a2==b||b2==b) continue;
        idx++; if((idx%mod)!=res) continue;
        std::vector<std::pair<int,int>> w2={{a,b},{a2,b2}};
        // y = la mas pesada de las cuatro; x su companera
        int yy=std::max(b,b2); int xx=(yy==b)?a:a2;
        for(auto& w1: M1){
            // (H)
            bool Hok;
            if(yy==c-1) Hok=(partnerOf(w1,xx)<0); else Hok=!hasPair(w1,xx,yy);
            // compatibilidad de ternas entre W_{c-1} y W_c
            bool comp=true;
            for(auto&pr:w2){
                if(pr.second==c-1){ if(partnerOf(w1,pr.first)>=0) comp=false; }
                else if(hasPair(w1,pr.first,pr.second)) comp=false;
            }
            if(abstractH){ if(!Hok) continue; } else { if(!comp) continue; }
            tops++;
            Top T; T.init(c,w1,w2);
            int nb1=(int)T.b1.size(); int perm1[16]; for(int i=0;i<nb1;i++) perm1[i]=i;
            bool anyDead=false;
            do{ allB++; if(!T.alive(perm1,nb1)){ anyDead=true; deadB++; } }while(std::next_permutation(perm1,perm1+nb1));
            if(!anyDead) continue;
            topsDead++;
            for(auto& w0: M0){
                // compatibilidad de W_{c-2} con las otras dos
                bool comp0=true;
                for(auto&pr:w0){ if(hasPair(w1,pr.first,pr.second)||hasPair(w2,pr.first,pr.second)) comp0=false; }
                int q1=partnerOf(w1,c-2); if(q1>=0 && q1<=c-3 && partnerOf(w0,q1)>=0) comp0=false;
                int q2=partnerOf(w2,c-2); if(q2>=0 && q2<=c-3 && partnerOf(w0,q2)>=0) comp0=false;
                bool triple=comp&&comp0;
                if(!abstractH && !triple) continue;
                std::vector<M> bl; buildWordBlocks(c-2,w0,bl); std::sort(bl.begin(),bl.end());
                int nb=(int)bl.size(); int perm[16]; for(int i=0;i<nb;i++) perm[i]=i;
                do{
                    M cb[16]; for(int i=0;i<nb;i++) cb[i]=bl[perm[i]];
                    cEval++;
                    T.prepC(cb,nb);
                    bool found=false, aliveFound=false; int ord[16];
                    auto f=[&](int*o,int d){ found=true; if(T.alive(o,d)){ aliveFound=true; return true; } return false; };
                    T.fc.enumAll(0,0,0,ord,0,f);
                    if(found&&!aliveFound){
                        fails++;
                        bool tight=hasPair(w1,c-3,c-2);
                        if(tight) failsTight++;
                        if(triple){ failsTriple++; if(tight) failsTightTriple++; }
                        if(dump && triple){
                            // formato de los archivos publicados: c=.. m1: .. | m2: .. | m3: .. | C (prefijos): hex...
                            auto ps=[&](std::vector<std::pair<int,int>> w){ std::sort(w.begin(),w.end()); std::string s; for(auto&pr:w){ char buf[16]; snprintf(buf,sizeof buf," %x%x",pr.first,pr.second); s+=buf; } return s; };
                            std::string line="c="+std::to_string(c)+" m1:"+ps(w0)+" | m2:"+ps(w1)+" | m3:"+ps(w2)+" | C (prefijos):";
                            M cur=0; for(int i=0;i<nb;i++){ cur|=cb[i]; char buf[16]; snprintf(buf,sizeof buf," %x",cur); line+=buf; }
                            printf("%s\n",line.c_str());
                        }
                        if(tight && failsTight<=10) printf("FALLA EN VENTANA CON {c-3,c-2}: c=%d W_{c-2}=%s W_{c-1}=%s W_c=%s C=%s ternas=%d\n",c,pairsStr(w0).c_str(),pairsStr(w1).c_str(),pairsStr(w2).c_str(),dispStr(cb,nb).c_str(),(int)triple);
                    }
                }while(std::next_permutation(perm,perm+nb));
            }
        }
    }
    printf("E c=%d soloApretadas=%d abstractas(H)=%d mod=%d res=%d | cimas=%ld cimas_con_B_muerta=%ld B=%ld B_muertas=%ld C_evaluadas=%ld | fallas=%ld en_ternas=%ld | con_{c-3,c-2}_en_W_{c-1}=%ld (en_ternas=%ld)\n",
        c,restrictTight,abstractH,mod,res,tops,topsDead,allB,deadB,cEval,fails,failsTriple,failsTight,failsTightTriple);
}

// ================= Modo X: tipo T no apretado, en sistemas de ternas (dato de exploracion del §5) =================
static void modeX(int c, int maxPairs, int countOnly){
    int n=c-2;
    std::vector<int> L0; for(int i=0;i<=c-3;i++) L0.push_back(i);
    std::vector<std::vector<std::pair<int,int>>> M0; genMatchings(L0,maxPairs,M0);
    long tops=0, windows=0, disp=0, conts=0, chains=0, fails=0;
    for(int r=0;r<=c-4;r++) for(int h=0;h<r;h++)
    for(int u=0;u<h;u++) for(int v=u+1;v<h;v++) for(int x=v+1;x<h;x++) for(int y=x+1;y<h;y++)
    for(int p=0;p<h;p++){
        std::vector<std::pair<int,int>> w1={{p,h},{r,n}}, w2={{u,v},{x,y}};
        tops++;
        Top T; if(!countOnly) T.init(c,w1,w2);
        for(auto& w0: M0){
            bool ok=true;
            for(auto&pr:w0){ if(hasPair(w1,pr.first,pr.second)||hasPair(w2,pr.first,pr.second)) ok=false; if(pr.first==r||pr.second==r) ok=false; }
            if(!ok) continue;
            windows++;
            if(countOnly) continue;
            std::vector<M> bl; buildWordBlocks(c-2,w0,bl); std::sort(bl.begin(),bl.end());
            int nb=(int)bl.size(); int perm[16]; for(int i=0;i<nb;i++) perm[i]=i;
            do{
                M cb[16]; for(int i=0;i<nb;i++) cb[i]=bl[perm[i]];
                disp++;
                T.prepC(cb,nb);
                bool hc=T.hasCont(); bool ch=hc&&T.hasChain();
                if(hc) conts++; if(ch) chains++;
                if(hc&&!ch){ fails++; if(fails<=10) printf("FALLA tipo T no apretado: c=%d W_{c-2}=%s W_{c-1}=%s W_c=%s C=%s\n",c,pairsStr(w0).c_str(),pairsStr(w1).c_str(),pairsStr(w2).c_str(),dispStr(cb,nb).c_str()); }
            }while(std::next_permutation(perm,perm+nb));
        }
    }
    printf("X c=%d maxPairs=%d soloContar=%d | cimas=%ld ventanas=%ld disposiciones=%ld con_continuacion=%ld con_cadena=%ld FALLAS=%ld\n",c,maxPairs,countOnly,tops,windows,disp,conts,chains,fails);
}

// ================= Modo C: continuacion <=> rasgo. No depende de W_c: solo de c, p, h, W_{c-2} y C. =================
static void modeC(int c, int maxPairs, int mod, int res){
    int m=c-3, n=c-2;
    std::vector<int> lowLetters; for(int i=0;i<=c-4;i++) lowLetters.push_back(i);
    std::vector<std::vector<std::pair<int,int>>> mats; genMatchings(lowLetters,maxPairs,mats);
    long combos=0, windows=0, between=0, bCont=0, bFeat=0; long idx=0;
    for(int h=4;h<=c-4;h++) for(int p=0;p<h;p++){
        idx++; if((idx%mod)!=res) continue;
        combos++;
        std::vector<std::pair<int,int>> w1={{p,h},{m,n}}, w2={{0,1},{2,3}};   // W_c no se usa
        Top T; T.init(c,w1,w2);
        for(auto& w0: mats){
            std::vector<M> bl; buildWordBlocks(c-2,w0,bl);
            int nb=(int)bl.size();
            int blkOf[24]; for(int i=0;i<nb;i++) for(int l=0;l<24;l++) if((bl[i]>>l)&1u) blkOf[l]=i;
            if(blkOf[p]==blkOf[h]) continue;
            windows++;
            int perm[16];
            auto body=[&](int* pm){
                M cb[16]; for(int i=0;i<nb;i++) cb[i]=bl[pm[i]];
                DispInfo CI; CI.build(cb,nb,c-2);
                int fa=alphaMask(CI,p,h,m);
                if(fa<0){ reportErr("recorrido C: m no entre",c,w0,w1,w2,cb,nb); return; }
                DispInfo CR; CR.buildReversed(CI); int fb=alphaMask(CR,p,h,m);
                T.prepC(cb,nb);
                bool hc=T.hasCont();
                bool feat=(fa|fb)!=0;
                between++; if(hc) bCont++; if(feat) bFeat++;
                if(hc!=feat) reportErr(hc?"continuacion sin rasgo":"rasgo sin continuacion",c,w0,w1,w2,cb,nb);
            };
            for(int pass=0;pass<2;pass++){
                int e1=pass?h:p, e=pass?p:h;
                uint32_t pred[16]; for(int i=0;i<nb;i++) pred[i]=0;
                int Bm=blkOf[m], Be1=blkOf[e1], Be=blkOf[e];
                pred[Bm]|=1u<<Be1; pred[Be]|=1u<<Bm;
                permRec(nb,pred,0,0,perm,body);
            }
        }
    }
    printf("C c=%d maxPairs=%d mod=%d res=%d | pares(p,h)=%ld ventanas=%ld | entre=%ld con_continuacion=%ld con_rasgo=%ld | errores=%ld\n",c,maxPairs,mod,res,combos,windows,between,bCont,bFeat,gErr);
}

int main(int argc,char**argv){
    if(argc<2){ printf("uso: rev modo ...\n"); return 1; }
    std::string mode=argv[1];
    auto A=[&](int i,int def){ return (argc>i)?atoi(argv[i]):def; };
    if(mode=="T") modeT(A(2,8),A(3,0),A(4,0),A(5,1),A(6,0));
    else if(mode=="A") modeA(A(2,8),A(3,3),A(4,1),A(5,0),A(6,1),A(7,0),A(8,0));
    else if(mode=="S") modeS(A(2,10),A(3,10),A(4,1000),(unsigned)A(5,1),A(6,1),A(7,4),A(8,0),A(9,0));
    else if(mode=="P") modeP(A(2,8),A(3,2),A(4,1),A(5,0));
    else if(mode=="C") modeC(A(2,9),A(3,9),A(4,1),A(5,0));
    else if(mode=="X") modeX(A(2,9),A(3,3),A(4,0));
    else if(mode=="E") modeE(A(2,7),A(3,0),A(4,0),A(5,1),A(6,0),A(7,0));
    else { printf("modo desconocido\n"); return 1; }
    if(gErr) printf("HAY %ld ERRORES\n",gErr); else printf("SIN ERRORES\n");
    return gErr?2:0;
}
