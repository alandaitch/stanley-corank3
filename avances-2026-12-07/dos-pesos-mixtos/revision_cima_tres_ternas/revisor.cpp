// Revision independiente de CIMA_TRES_TERNAS.md. Programa del revisor.
// No usa codigo del autor. Las definiciones salen del texto de las notas.
// Compilar: c++ -O2 -std=c++17 -o revisor revisor.cpp
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef unsigned M;
typedef long long ll;
typedef vector<pair<int,int>> Par;   // parejas, cada una con x<y
typedef vector<M> Disp;              // bloques en orden, como mascaras

static int pc(M x){ return __builtin_popcount(x); }

// ---------- Orden de Gale, por la definicion con umbrales ----------
static bool gale_def(M X, M Y){
  for(int t=0;t<12;t++) if(pc(X>>t)>pc(Y>>t)) return false;
  return true;
}
static vector<unsigned char> GT;     // tabla de 1024 x 1024
static void tabla(){ GT.assign(1<<20,0); for(M x=0;x<1024;x++) for(M y=0;y<1024;y++) GT[x<<10|y]=gale_def(x,y); }
static inline bool G(M x,M y){ return GT[x<<10|y]; }

// ---------- Verificador literal: solo conjuntos y umbrales ----------
static bool sirve_lit(const set<int>&V,const set<int>&P,int g){
  auto gal=[](const set<int>&X,const set<int>&Y){
    for(int t=0;t<=12;t++){ int a=0,b=0; for(int x:X) a+=x>=t; for(int y:Y) b+=y>=t; if(a>b) return false; }
    return true; };
  if(V.size()==P.size() && gal(P,V)) return true;
  if(V.size()==P.size()+1){ set<int> Q=P; Q.insert(g); return gal(V,Q); }
  return false;
}
static vector<set<int>> prefijos(const Disp&D){
  vector<set<int>> r; set<int> s; r.push_back(s);
  for(M b:D){ for(int i=0;i<12;i++) if(b>>i&1) s.insert(i); r.push_back(s); }
  return r;
}
static bool trans_lit(const Disp&D,const Disp&E,int g){
  auto A=prefijos(D),B=prefijos(E);
  for(auto&P:A){ bool ok=false; for(auto&V:B) if(sirve_lit(V,P,g)){ok=true;break;} if(!ok) return false; }
  return true;
}
static bool es_disp(const Disp&D,int m,const Par&W){   // D es disposicion de la palabra (m,W)
  M u=0; size_t np=0; for(M b:D){ if(u&b) return false; u|=b; if(pc(b)==2){ np++; bool k=false; for(auto&p:W) if(b==((1u<<p.first)|(1u<<p.second))) k=true; if(!k) return false; } else if(pc(b)!=1) return false; }
  return u==(1u<<m)-1 && np==W.size();
}

// ---------- Prefijos por tamano ----------
struct Pre{ M p[13]; bool hay[13]; int m; };
static Pre pre(const Disp&D){ Pre r; memset(&r,0,sizeof r); M s=0; r.hay[0]=true; for(M b:D){ s|=b; r.p[pc(s)]=s; r.hay[pc(s)]=true; } r.m=pc(s); return r; }

// ---------- Palabras ----------
static vector<Par> emparejamientos(int m,int j){
  vector<Par> r; Par cur;
  function<void(int,M)> f=[&](int i,M us){
    if((int)cur.size()==j){ r.push_back(cur); return; }
    for(int x=i;x<m;x++) if(!(us>>x&1)) for(int y=x+1;y<m;y++) if(!(us>>y&1)){ cur.push_back({x,y}); f(x+1,us|1u<<x|1u<<y); cur.pop_back(); }
  };
  f(0,0); return r;
}
static vector<Par> todos(int m){ vector<Par> r; for(int j=0;2*j<=m;j++) for(auto&p:emparejamientos(m,j)) r.push_back(p); return r; }
static vector<M> bloques(int m,const Par&W){ vector<M> b; M u=0; for(auto&p:W){ M q=1u<<p.first|1u<<p.second; b.push_back(q); u|=q; } for(int i=0;i<m;i++) if(!(u>>i&1)) b.push_back(1u<<i); return b; }
template<class F> static void disposiciones(int m,const Par&W,F f){ Disp b=bloques(m,W); sort(b.begin(),b.end()); do f(b); while(next_permutation(b.begin(),b.end())); }
static bool comp(const Par&V,const Par&W,int nv){  // V: palabra vieja con centro nv; W: palabra nueva
  for(auto&w:W) for(auto&v:V){ if(w==v) return false; if(w.second==nv && (w.first==v.first||w.first==v.second)) return false; }
  return true;
}
static bool sep(const pair<int,int>&a,const pair<int,int>&b){ return a.second<b.first || b.second<a.first; }
static int npares_sep(const Par&W){ int s=0; for(size_t i=0;i<W.size();i++) for(size_t k=i+1;k<W.size();k++) s+=sep(W[i],W[k]); return s; }

// ---------- Busqueda exacta de una continuacion ----------
// El prefijo viejo de tamano s solo puede tener servidor de tamano s o s+1.
struct Bus{
  M bl[12]; int nb; int m; M g; const Pre*P; Disp cam;
  function<bool()> *hoja; bool guardar;
  bool rec(M V,int s,unsigned us){
    if(s==m+1) return hoja? (*hoja)() : true;
    bool pend = P->hay[s] && !G(P->p[s],V);
    for(int i=0;i<nb;i++) if(!(us>>i&1)){
      M b=bl[i]; int k=pc(b); M V2=V|b;
      if(k==1){ if(pend && !G(V2,P->p[s]|g)) continue; }
      else { if(pend) continue; if(s+1<=m && P->hay[s+1] && !G(V2,P->p[s+1]|g)) continue; }
      if(guardar) cam.push_back(b);
      if(rec(V2,s+k,us|1u<<i)) return true;
      if(guardar) cam.pop_back();
    }
    return false;
  }
};
static void prep(Bus&b,int m,const vector<M>&bl){ b.nb=bl.size(); for(int i=0;i<b.nb;i++) b.bl[i]=bl[i]; b.m=m; b.g=1u<<m; b.hoja=nullptr; b.guardar=false; }
static bool viva(const Pre&P,const vector<M>&bl){ Bus b; prep(b,P.m,bl); b.P=&P; return b.rec(0,0,0); }
static bool viva_d(const Pre&P,const vector<M>&bl,Disp&E){ Bus b; prep(b,P.m,bl); b.P=&P; b.guardar=true; if(!b.rec(0,0,0)) return false; E=b.cam; return true; }
// Cadena C->B->E. bB: bloques de W_{c-1}; bE: bloques de W_c.
static bool cadena(const Disp&C,const vector<M>&bB,const vector<M>&bE,Disp&B,Disp&E){
  Pre P=pre(C); Bus b; prep(b,P.m,bB); b.P=&P; b.guardar=true;
  function<bool()> h=[&]{ Pre Q=pre(b.cam); return viva_d(Q,bE,E); };
  b.hoja=&h; if(!b.rec(0,0,0)) return false; B=b.cam; return true;
}
static string txt(const Par&W){ string s; for(auto&p:W){ s+="{"+to_string(p.first)+","+to_string(p.second)+"}"; } return s.empty()?"-":s; }
static string txd(const Disp&D){ string s; for(M b:D){ if(pc(b)==2) s+="["; for(int i=0;i<12;i++) if(b>>i&1) s+=to_string(i); if(pc(b)==2) s+="]"; s+=" "; } return s; }
static Disp lista(const vector<int>&v){ Disp d; for(int x:v) d.push_back(1u<<x); return d; }

// ---------- Criterio P3, por la definicion ----------
static bool fuerte(const vector<int>&b,M pi,int g){ M a=1u<<b[0]|1u<<b[1]; return gale_def(a,pi)&&gale_def(pi,1u<<b[0]|1u<<g); }
static bool debil(const vector<int>&b,M pi,int g){ if(fuerte(b,pi,g)) return true; M a=1u<<b[0]|1u<<b[1]; return gale_def(pi,a)&&gale_def(a|1u<<b[2],pi|1u<<g); }
static bool criterio(const vector<int>&N,const Par&W,int g){  // N usa letras 0..; g la nueva
  vector<int> R(N.rbegin(),N.rend()); bool gs=true; for(auto&p:W) if(p.second==g) gs=false;
  for(size_t i=0;i<W.size();i++) for(size_t k=0;k<W.size();k++) if(i!=k){
    M a=1u<<W[i].first|1u<<W[i].second, b=1u<<W[k].first|1u<<W[k].second;
    if(gs){ if(fuerte(N,a,g)&&debil(R,b,g)) return true; if(fuerte(R,a,g)&&debil(N,b,g)) return true; }
    else if(fuerte(N,a,g)&&fuerte(R,b,g)) return true;
  }
  return false;
}
// Nucleos: tabla (emparejamiento comprimido, lista comprimida) -> {viva, criterio}
struct Nuc{ map<pair<Par,int>,int> id; vector<vector<unsigned char>> t; };
static int cod(const int*a,int n){ int c=0; for(int i=0;i<n;i++) c=c*8+a[i]; return c; }
static Nuc nucleos(int j,ll*cu){ // cu: total/muertas/discrepancias con g suelta y con g en pareja
  Nuc N;
  for(int caso=0;caso<2;caso++){ int n=2*j-caso; // letras de la lista
    for(auto&W:emparejamientos(n+1,j)){ bool gs=true; for(auto&p:W) if(p.second==n) gs=false; if(gs!=(caso==0)) continue;
      int id=N.t.size(); N.id[{W,n}]=id; N.t.emplace_back(1<<(3*n),0); auto bl=bloques(n+1,W);
      vector<int> v(n); for(int i=0;i<n;i++) v[i]=i;
      do{ bool a=viva(pre(lista(v)),bl); bool cr= j==3? criterio(v,W,n):false; N.t[id][cod(v.data(),n)]=1|(a?2:0)|(cr?4:0);
        if(cu){ cu[caso*4]++; cu[caso*4+1]+=!a; cu[caso*4+2]+=(a!=cr); }
      } while(next_permutation(v.begin(),v.end()));
    } }
  return N;
}
struct Comp{ int id,n; int r[12]; };
static Comp comprimir(const Nuc&N,const Par&W,int m){ // m letras viejas, g=m
  Comp c; vector<int> k; for(auto&p:W){ if(p.first!=m) k.push_back(p.first); if(p.second!=m) k.push_back(p.second);} sort(k.begin(),k.end());
  for(int i=0;i<12;i++) c.r[i]=-1; for(size_t i=0;i<k.size();i++) c.r[k[i]]=i; c.n=k.size(); c.r[m]=c.n; Par w; for(auto&p:W) w.push_back({c.r[p.first],c.r[p.second]}); sort(w.begin(),w.end()); c.r[m]=-1;
  c.id=N.id.at({w,c.n}); return c;
}
static int nuc_or(const Nuc&N,const Comp&c,const Disp&B){ // OR de las banderas de todos los nucleos
  int a[12]; int res=0; const auto&T=N.t[c.id];
  function<void(size_t,int)> f=[&](size_t i,int k){
    while(i<B.size()){ M b=B[i]; int x=__builtin_ctz(b); int y=pc(b)==2?31-__builtin_clz(b):-1; int rx=c.r[x],ry=y<0?-1:c.r[y];
      if(rx>=0&&ry>=0){ a[k]=rx;a[k+1]=ry; f(i+1,k+2); a[k]=ry;a[k+1]=rx; k+=2; i++; continue; }
      if(rx>=0) a[k++]=rx; if(ry>=0) a[k++]=ry; i++; }
    res|=T[cod(a,k)]; };
  f(0,0); return res;
}

// ================= Partes =================
static void p_valida(){ // completo con hasta 4 letras viejas; 1 de cada 7 casos con 5
  ll k=0,n=0,mal=0; for(int m=1;m<=5;m++) for(auto&V:todos(m)) for(auto&W:todos(m+1)) disposiciones(m,V,[&](const Disp&D){ bool a=viva(pre(D),bloques(m+1,W)); bool b=false; if(m<=4||((k%7)==0)) { disposiciones(m+1,W,[&](const Disp&E){ if(!b&&trans_lit(D,E,m)) b=true; }); mal+=a!=b; n++; } k++; });
  printf("VALIDA busqueda contra fuerza bruta literal: %lld casos vistos, %lld discrepancias\n",n,mal);
}
static void p_nucleos(){
  ll c[8]={0}; nucleos(2,c); printf("NUCLEOS j=2: g suelta %lld, muertos %lld; g en pareja %lld, muertos %lld\n",c[0],c[1],c[4],c[5]);
  int cr=0,mu=0; for(int n:{4,3}) for(auto&W:emparejamientos(n+1,2)){ bool gs=true; for(auto&p:W) if(p.second==n) gs=false; if(gs!=(n==4)) continue; if(npares_sep(W)) continue; vector<int> v(n); for(int i=0;i<n;i++) v[i]=i; do{ cr++; mu+=!viva(pre(lista(v)),bloques(n+1,W)); }while(next_permutation(v.begin(),v.end())); }
  printf("NUCLEOS j=2 cruzados: %d, muertos %d\n",cr,mu);
  ll d[8]={0}; nucleos(3,d); printf("NUCLEOS j=3: g suelta %lld, muertos %lld, discrepancias del criterio %lld; g en pareja %lld, muertos %lld, discrepancias %lld\n",d[0],d[1],d[2],d[4],d[5],d[6]);
}
static void p_paso(int c,int j,int parte,int de){ // toda B, toda W_c compatible con j parejas
  int m=c-1; Nuc N; if(j>=2&&j<=3) N=nucleos(j,nullptr);
  auto Ws=emparejamientos(c,j); vector<vector<M>> bl; vector<Comp> cs; vector<int> se; for(auto&W:Ws){ bl.push_back(bloques(c,W)); if(j>=2&&j<=3) cs.push_back(comprimir(N,W,m)); se.push_back(npares_sep(W)); }
  ll cas=0,mue=0,exc=0,viol=0,violn=0,ccas=0,cmue=0; int k=0;
  for(auto&V:todos(m)){ vector<int> ok; for(size_t i=0;i<Ws.size();i++) if((k++%de)==parte && comp(V,Ws[i],m)) ok.push_back(i);
    disposiciones(m,V,[&](const Disp&B){ Pre P=pre(B); for(int i:ok){ bool a=viva(P,bl[i]); cas++; mue+=!a; if(!se[i]){ ccas++; cmue+=!a; } if(j>=2&&j<=3){ int f=nuc_or(N,cs[i],B); if((f&2)&&!a) violn++; if(j==3){ if(!(f&4)) exc++; else if(!a) viol++; } } } }); }
  printf("PASO c=%d j=%d parte %d/%d: casos %lld muertas %lld excepcion %lld violaciones_P3 %lld violaciones_nucleo %lld | cruzadas: casos %lld muertas %lld\n",c,j,parte,de,cas,mue,exc,viol,violn,ccas,cmue);
}
static void p_ejemplo(){
  Par W={{0,3},{1,4},{2,5}}; Disp B=lista({0,1,2,3,4,5}); int n=0,b=0; disposiciones(7,W,[&](const Disp&E){ n++; b+=trans_lit(B,E,6); }); printf("EJEMPLO c=7: %d disposiciones, %d continuaciones (definicion literal)\n",n,b);
  for(int c=6;c<=10;c++) for(int j=3;j<=4;j++){ if(2*j>c) continue; ll t=0,mal=0,fuera=0,todas=0; for(auto&X:emparejamientos(c,j)){ int q[3]={-1,-1,-1}; for(size_t i=0;i<X.size();i++){ if(X[i].first<3) q[X[i].first]=i; if(X[i].second<3) q[X[i].second]=i; } bool h=q[0]>=0&&q[1]>=0&&q[2]>=0&&q[0]!=q[1]&&q[0]!=q[2]&&q[1]!=q[2]; vector<int> v; for(int i=0;i<c-1;i++) v.push_back(i); bool a=viva(pre(lista(v)),bloques(c,X)); todas++; if(h){ t++; mal+=a; } else fuera+=!a; }
    printf("PROP L c=%d j=%d: palabras %lld, con la hipotesis %lld, con continuacion %lld; fuera de la hipotesis y sin salida %lld\n",c,j,todas,t,mal,fuera); }
  for(auto&X:emparejamientos(6,3)) if(!npares_sep(X)){ int con=0; for(int i=0;i<=6;i++){ vector<int> v; for(int k=0;k<6;k++){ if(k==i) v.push_back(6); v.push_back(k);} if(i==6) v.push_back(6); con+=viva(pre(lista(v)),bloques(8,X)); } printf("LISTAS U c=8 %s: con continuacion %d de 7\n",txt(X).c_str(),con); }
}
// Base de dos pasos. filtro: 0 todas, 1 compatibles, 2 compatibles y separadas, 3 compatibles y cruzadas, 4 incompatibles
static void p_base(int i,int j,int filtro,int parte,int de,int cmax){
  map<int,array<ll,4>> r; int k=0;
  for(int c=2*j;c<=2*(i+j)+2&&c<=cmax;c++) for(auto&V:emparejamientos(c-1,i)) for(auto&W:emparejamientos(c,j)){
    M u=0; for(auto&p:V) u|=1u<<p.first|1u<<p.second; for(auto&p:W) u|=1u<<p.first|1u<<p.second; M fin=(1u<<(c-2))-1; if((u&fin)!=fin) continue;
    bool co=comp(V,W,c-1); int s=npares_sep(W); if(filtro>=1&&filtro<=3&&!co) continue; if(filtro==2&&!s) continue; if(filtro==3&&s) continue; if(filtro==4&&co) continue;
    if((k++%de)!=parte) continue;
    auto bB=bloques(c-1,V), bE=bloques(c,W); ll sin=0; vector<int> v; for(int x=0;x<c-2;x++) v.push_back(x); string ej; auto&R=r[c]; R[0]++;
    do{ Disp C=lista(v),B,E; R[1]++; if(cadena(C,bB,bE,B,E)){ if(!es_disp(B,c-1,V)||!es_disp(E,c,W)||!trans_lit(C,B,c-2)||!trans_lit(B,E,c-1)){ printf("ERROR de verificacion\n"); exit(1); } } else { if(!sin) ej=txd(C); sin++; } }while(next_permutation(v.begin(),v.end()));
    if(sin){ R[2]++; R[3]+=sin; if(filtro!=4) printf("SIN CADENA c=%d W_{c-1}=%s W_c=%s sep=%d listas %lld ej %s\n",c,txt(V).c_str(),txt(W).c_str(),s,sin,ej.c_str()); }
  }
  for(auto&q:r) printf("BASE i=%d j=%d filtro=%d parte %d/%d c=%d: ventanas %lld listas %lld ventanas_con_falla %lld listas_sin_cadena %lld\n",i,j,filtro,parte,de,q.first,q.second[0],q.second[1],q.second[2],q.second[3]);
}
static void p_cota(){ // ventanas finales, sin usar la cota: c hasta 12
  for(auto ij:vector<pair<int,int>>{{0,3},{0,4},{1,3},{1,4}}) for(int c=2*ij.second;c<=13;c++){ ll t=0,co=0,se=0; auto Ws=emparejamientos(c,ij.second); for(auto&V:emparejamientos(c-1,ij.first)) { M v=0; for(auto&p:V) v|=1u<<p.first|1u<<p.second; for(auto&W:Ws){ M u=v; for(auto&p:W) u|=1u<<p.first|1u<<p.second; M fin=(1u<<(c-2))-1; if((u&fin)!=fin) continue; t++; if(comp(V,W,c-1)){ co++; se+=npares_sep(W)>0; } } }
    printf("COTA i=%d j=%d c=%d: ventanas finales %lld, compatibles %lld, compatibles con dos separadas %lld\n",ij.first,ij.second,c,t,co,se); }
}
static void p_reduccion(int cmax){ // el Lema de reduccion en ventanas cualesquiera, con W_{c-2} con parejas
  for(int c=4;c<=cmax;c++){ ll n=0,mal=0,conred=0; for(auto&V:todos(c-1)) for(auto&W:todos(c)){ auto bB=bloques(c-1,V),bE=bloques(c,W); M esp=1u<<(c-2)|1u<<(c-1); for(auto&p:V) esp|=1u<<p.first|1u<<p.second; for(auto&p:W) esp|=1u<<p.first|1u<<p.second;
      int r[12],k=0; for(int x=0;x<c;x++) r[x]=(esp>>x&1)?k++:-1; int c2=k; Par V2,W2; for(auto&p:V) V2.push_back({r[p.first],r[p.second]}); for(auto&p:W) W2.push_back({r[p.first],r[p.second]}); auto b2=bloques(c2-1,V2),e2=bloques(c2,W2); map<vector<int>,bool> memo;
      for(auto&U:todos(c-2)) disposiciones(c-2,U,[&](const Disp&C){ n++; Disp B,E; bool full=cadena(C,bB,bE,B,E); int np=U.size(); bool alg=false; for(int o=0;o<(1<<np);o++){ vector<int> l; int q=0; for(M b:C){ int x=__builtin_ctz(b),y=31-__builtin_clz(b); if(x==y) l.push_back(r[x]); else { if(o>>q&1) swap(x,y); q++; l.push_back(r[x]); l.push_back(r[y]); } } l.erase(remove(l.begin(),l.end(),-1),l.end()); auto it=memo.find(l); if(it==memo.end()) it=memo.emplace(l,cadena(lista(l),b2,e2,B,E)).first; if(it->second) alg=true; } if(alg){ conred++; if(!full) mal++; } }); }
    printf("REDUCCION c=%d: casos %lld, con caso final con cadena %lld, violaciones %lld\n",c,n,conred,mal); }
}
static void p_tres(int c,int j,int parte,int de){ // tres palabras compatibles; C con continuacion
  ll cas=0,fal=0,sin=0; ll ps[4]={0}; ll fi[6]={0},si[6]={0}; int k=0; auto Vs=todos(c-1); auto Ws=emparejamientos(c,j); auto Us=todos(c-2);
  for(auto&V:Vs){ auto bB=bloques(c-1,V); for(auto&W:Ws){ if(!comp(V,W,c-1)) continue; if((k++%de)!=parte) continue; auto bE=bloques(c,W); int s=npares_sep(W);
    for(auto&U:Us){ if(!comp(U,V,c-2)) continue; bool ok=true; for(auto&w:W) for(auto&u:U){ if(w==u) ok=false; if(w.second==c-2&&(w.first==u.first||w.first==u.second)) ok=false; } if(!ok) continue;
      disposiciones(c-2,U,[&](const Disp&C){ Disp B,E; if(cadena(C,bB,bE,B,E)){ cas++; return; } sin++; si[V.size()]++; if(viva(pre(C),bB)){ cas++; fal++; ps[s]++; fi[V.size()]++; } }); } } }
  printf("TRES c=%d j=%d parte %d/%d: casos %lld fallas %lld por pares separados %lld %lld %lld %lld | sin cadena (con o sin continuacion) %lld; por parejas de W_{c-1}: %lld %lld %lld %lld %lld; fallas %lld %lld %lld %lld %lld\n",c,j,parte,de,cas,fal,ps[0],ps[1],ps[2],ps[3],sin,si[0],si[1],si[2],si[3],si[4],fi[0],fi[1],fi[2],fi[3],fi[4]);
}
// Casos minimos: k letras de mas, B con a lo sumo tres parejas, cada clase en orden creciente
static void p_minimos(int j,int gpar,int k,int solosep,int compat){
  int m=2*j-gpar+k; ll cu=0,por[5]={0};
  for(auto&W:emparejamientos(m+1,j)){ bool gp=false; M esp=0; for(auto&p:W){ if(p.second==m) gp=true; esp|=1u<<p.first|1u<<p.second; } if(gp!=(gpar==1)) continue; if(solosep&&!npares_sep(W)) continue;
    auto bl=bloques(m+1,W); int cl[12],q=0; for(int x=0;x<m;x++){ if(esp>>x&1){ q++; cl[x]=-1; } else cl[x]=q; }
    for(int nb=0;nb<=3&&2*nb<=m;nb++) for(auto&V:emparejamientos(m,nb)){ if(compat&&!comp(V,W,m)) continue; disposiciones(m,V,[&](const Disp&B){
      int ult[12]; memset(ult,-1,sizeof ult); for(M b:B) for(int x=0;x<m;x++) if(b>>x&1){ if(cl[x]>=0){ if(x<ult[cl[x]]) return; ult[cl[x]]=x; } }
      if(!viva(pre(B),bl)) return;
      for(size_t i=0;i<B.size();i++) if(pc(B[i])==2) for(int o=0;o<2;o++){ Disp D(B.begin(),B.begin()+i); M x=B[i]&-B[i],y=B[i]^x; D.push_back(o?y:x); D.push_back(o?x:y); D.insert(D.end(),B.begin()+i+1,B.end()); if(viva(pre(D),bl)) return; }
      for(size_t i=0;i<B.size();i++) if(pc(B[i])==1){ int z=__builtin_ctz(B[i]); if(cl[z]<0) continue; auto q=[&](M a){ return (a&((1u<<z)-1))|((a>>(z+1))<<z); }; Disp D; for(size_t t=0;t<B.size();t++) if(t!=i) D.push_back(q(B[t])); vector<M> b2; for(M b:bl) if(q(b)) b2.push_back(q(b)); if(viva(pre(D),b2)) return; }
      cu++; por[nb]++; }); } }
  printf("MINIMOS j=%d g_en_pareja=%d k=%d solo_separadas=%d compatibles=%d: %lld (por parejas de B: %lld %lld %lld %lld)\n",j,gpar,k,solosep,compat,cu,por[0],por[1],por[2],por[3]);
}
static void p_literal(){ // la primera lista sin cadena de cada una de las 20 ventanas, por fuerza bruta literal
  struct V{ int c; Par v,w; vector<int> l; }; vector<V> t;
  for(auto&W:emparejamientos(6,3)) if(!npares_sep(W)){ t.push_back({6,{{3,4}},W,{0,1,2,3}}); t.push_back({9,{{6,7}},W,{0,1,2,6,3,4,5}}); t.push_back({10,{{6,7}},W,{0,1,2,6,7,3,4,5}}); if(W[2]==make_pair(2,3)) t.push_back({6,{{2,4}},W,{2,0,1,3}}); }
  int ok=0; ll nb=0; for(auto&x:t){ bool cad=false; Disp C=lista(x.l); disposiciones(x.c-1,x.v,[&](const Disp&B){ if(cad||!trans_lit(C,B,x.c-2)) return; nb++; disposiciones(x.c,x.w,[&](const Disp&E){ if(!cad&&trans_lit(B,E,x.c-1)) cad=true; }); }); ok+=!cad; }
  printf("LITERAL: ventanas %zu, sin cadena por fuerza bruta %d, disposiciones B miradas %lld\n",t.size(),ok,nb);
}
int main(int n,char**a){ tabla(); setvbuf(stdout,nullptr,_IOLBF,0); string s=n>1?a[1]:""; auto A=[&](int i,int d){ return n>i?atoi(a[i]):d; };
  if(s=="valida") p_valida(); else if(s=="literal") p_literal(); else if(s=="nucleos") p_nucleos(); else if(s=="paso") p_paso(A(2,6),A(3,3),A(4,0),A(5,1));
  else if(s=="ejemplo") p_ejemplo(); else if(s=="base") p_base(A(2,0),A(3,3),A(4,0),A(5,0),A(6,1),A(7,10)); else if(s=="cota") p_cota();
  else if(s=="reduccion") p_reduccion(A(2,6)); else if(s=="tres") p_tres(A(2,6),A(3,3),A(4,0),A(5,1)); else if(s=="minimos") p_minimos(A(2,2),A(3,0),A(4,0),A(5,0),A(6,1));
  else { puts("partes: valida literal nucleos paso ejemplo base cota reduccion tres minimos"); return 1; } }
