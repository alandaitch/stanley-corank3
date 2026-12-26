// Auditoria de la Hipotesis U. Programa propio del auditor.
// Control con la definicion literal de la decima nota, con pesos y orden de Gale.
// No usa rangos ni cuentas L_t: compara listas ordenadas de pesos, una a una.
//
// Lee palabras de rangos (formato "a [0 e] f b 4": a,b,e,f y clases 0..4; corchetes = pareja).
// A cada letra le da un peso: clase j entre las especiales que le tocan, al azar dentro de la clase.
// Comprueba: la palabra tiene continuacion; ninguna reduccion la tiene.
// Uso: literal SEMILLA < lista
//      literal SEMILLA contar K   cuenta, con la definicion literal, las palabras de rangos
//                                 con K letras de mas que tienen continuacion, por cantidad de parejas.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <iostream>
#include <sstream>
#include <functional>
using namespace std;

struct Bloque{ vector<int> l; };            // una o dos letras (pesos)
typedef vector<Bloque> Disp;                // disposicion
static int A_,B_,E_,F_,GG=100000;           // pesos de a,b,e,f y g

// P <= V en el orden de Gale: mismas cantidades, ordenadas, una a una.
static bool gale(vector<int> P,vector<int> V){
  if(P.size()!=V.size()) return false;
  sort(P.begin(),P.end()); sort(V.begin(),V.end());
  for(size_t i=0;i<P.size();i++) if(P[i]>V[i]) return false; return true;
}
static vector<vector<int>> prefijos(const Disp&D){ // propios
  vector<vector<int>> r; vector<int> acc;
  for(size_t i=0;i+1<D.size();i++){ for(int x:D[i].l) acc.push_back(x); r.push_back(acc); }
  return r;
}
static bool continua(const Disp&S,const Disp&Y){
  auto PS=prefijos(S), PY=prefijos(Y);
  for(auto&P:PS){ bool ok=false;
    for(auto&V:PY){
      if(V.size()==P.size() && gale(P,V)){ ok=true; break; }                 // (i)
      if(V.size()==P.size()+1){ vector<int> Pg=P; Pg.push_back(GG); if(gale(V,Pg)){ ok=true; break; } } // (ii)
    }
    if(!ok) return false; }
  return true;
}
static bool tieneCont(const Disp&S){
  vector<int> sueltas; for(auto&b:S) for(int x:b.l) if(x!=A_&&x!=B_&&x!=E_&&x!=F_) sueltas.push_back(x);
  sueltas.push_back(GG);
  // bloques del destino: sueltas, {a,b} (codigo -1) y {e,f} (codigo -2)
  vector<int> cod=sueltas; cod.push_back(-1); cod.push_back(-2); sort(cod.begin(),cod.end());
  do{
    Disp Y; for(int c:cod){ Bloque b; if(c==-1) b.l={A_,B_}; else if(c==-2) b.l={E_,F_}; else b.l={c}; Y.push_back(b); }
    if(continua(S,Y)) return true;
  } while(next_permutation(cod.begin(),cod.end()));
  return false;
}
static int ranD(){ return rand()%997+1; }
static void contar(int K){
  long long pal[8]={0},con[8]={0};
  vector<int> m(K,0);
  vector<int> z; vector<bool> par;
  // recorre parejas de una sucesion de rangos
  vector<int> w;
  auto armar=[&](const vector<int>&r,const vector<bool>&pr){
    vector<int> usados; A_=1500; B_=3500; E_=5500; F_=7500; usados={A_,B_,E_,F_};
    vector<int> pw(r.size());
    for(size_t i=0;i<r.size();i++){
      if(r[i]==1) pw[i]=A_; else if(r[i]==3) pw[i]=B_; else if(r[i]==5) pw[i]=E_; else if(r[i]==7) pw[i]=F_;
      else { int x; do{ x=r[i]*1000+ranD(); } while(find(usados.begin(),usados.end(),x)!=usados.end()); usados.push_back(x); pw[i]=x; } }
    Disp S; for(size_t i=0;i<r.size();i++){ Bloque b; b.l={pw[i]}; if(pr[i]){ b.l.push_back(pw[i+1]); i++; } S.push_back(b); }
    return S; };
  function<void(const vector<int>&,vector<bool>&,size_t,int)> pp=[&](const vector<int>&r,vector<bool>&pr,size_t i,int np){
    if(i>=r.size()){ pal[np]++; if(tieneCont(armar(r,pr))) con[np]++; return; }
    pr[i]=false; pp(r,pr,i+1,np);
    if(i+1<r.size()){ int u=r[i],v=r[i+1];
      if(u<=v && !(u==1&&v==3) && !(u==5&&v==7)){ pr[i]=true; pp(r,pr,i+2,np+1); pr[i]=false; } } };
  function<void(int,int)> g=[&](int i,int d){
    if(i==K){ vector<int> r={1,3,5,7}; for(int x:m) r.push_back(x); sort(r.begin(),r.end());
      do{ vector<bool> pr(r.size(),false); pp(r,pr,0,0); } while(next_permutation(r.begin(),r.end())); return; }
    for(int x=d;x<=8;x+=2){ m[i]=x; g(i+1,x); } };
  g(0,0);
  for(int np=0;np<8;np++) if(pal[np]) printf("literal k=%d parejas=%d: palabras %lld; con continuacion %lld\n",K,np,pal[np],con[np]);
}
int main(int argc,char**argv){
  srand(atoi(argv[1]));
  if(argc>=4 && string(argv[2])=="contar"){ contar(atoi(argv[3])); return 0; }
  string linea; long long palabras=0,fallas=0,reducciones=0;
  while(getline(cin,linea)){
    if(linea.empty()) continue;
    // pesos: rango r -> r*1000 + azar (distintos)
    vector<int> usados;
    auto peso=[&](int r){ int w; do{ w=r*1000+ranD(); } while(find(usados.begin(),usados.end(),w)!=usados.end()); usados.push_back(w); return w; };
    A_=1*1000+500; B_=3*1000+500; E_=5*1000+500; F_=7*1000+500; usados={A_,B_,E_,F_};
    Disp S; stringstream ss(linea); string tok; bool abierto=false;
    while(ss>>tok){
      bool ab=false,ce=false;
      if(tok[0]=='['){ ab=true; tok=tok.substr(1); }
      if(tok.back()==']'){ ce=true; tok.pop_back(); }
      int w;
      if(tok=="a") w=A_; else if(tok=="b") w=B_; else if(tok=="e") w=E_; else if(tok=="f") w=F_;
      else w=peso(2*atoi(tok.c_str()));
      if(ab){ Bloque b; b.l={w}; S.push_back(b); abierto=true; }
      else if(abierto){ S.back().l.push_back(w); abierto=false; (void)ce; }
      else { Bloque b; b.l={w}; S.push_back(b); }
    }
    palabras++;
    bool ok=tieneCont(S);
    if(!ok){ fallas++; printf("SIN CONTINUACION: %s\n",linea.c_str()); }
    // reducciones
    for(size_t i=0;i<S.size();i++){
      if(S[i].l.size()==2){
        for(int o=0;o<2;o++){ Disp R; for(size_t j=0;j<S.size();j++){ if(j!=i){ R.push_back(S[j]); continue; }
            Bloque x,y; x.l={S[i].l[o]}; y.l={S[i].l[1-o]}; R.push_back(x); R.push_back(y); }
          reducciones++; if(tieneCont(R)){ fallas++; printf("REDUCCION CON CONTINUACION (partir): %s\n",linea.c_str()); } }
      } else {
        int x=S[i].l[0]; if(x==A_||x==B_||x==E_||x==F_) continue;
        Disp R; for(size_t j=0;j<S.size();j++) if(j!=i) R.push_back(S[j]);
        reducciones++; if(tieneCont(R)){ fallas++; printf("REDUCCION CON CONTINUACION (quitar): %s\n",linea.c_str()); }
      }
    }
  }
  printf("semilla %s: palabras %lld; reducciones %lld; fallas %lld\n",argv[1],palabras,reducciones,fallas);
  return 0;
}
