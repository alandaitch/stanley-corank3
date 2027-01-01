// Marco propio del revisor de DOS_PAREJAS.md. Todo va por rangos.
// Lugares de 1 a N. par[j]=1: una pareja de S ocupa j y j+1.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <functional>
#include <string>
#include <map>
using namespace std;
typedef uint64_t u64;
typedef vector<int> V;
// Vector L empaquetado: nueve campos de 7 bits, con el bit alto de guarda.
static u64 GUARDA, UNO[10];
static void inicia(){
  GUARDA=0; for(int t=1;t<=9;t++) GUARDA|=1ull<<(7*(t-1)+6);
  for(int r=0;r<=9;r++){ UNO[r]=0; for(int t=1;t<=9;t++) if(r<t) UNO[r]|=1ull<<(7*(t-1)); }
}
static inline bool ge(u64 x,u64 y){ return (((x|GUARDA)-y)&GUARDA)==GUARDA; }
static inline int campo(u64 x,int t){ return (x>>(7*(t-1)))&63; }
static u64 LL(const V&x){ u64 r=0; for(int c:x) r+=UNO[c]; return r; }

struct Origen{ int N; int s[20]; bool par[20]; }; // s[1..N]
struct Destino{ int N; int y[20]; int h1,h2; };   // y[1..N+1]

static string txt(const Origen&S){ string r; for(int i=1;i<=S.N;i++){ if(i>1)r+=",";
  if(S.par[i]){ r+="{"+to_string(S.s[i])+","+to_string(S.s[i+1])+"}"; i++; } else r+=to_string(S.s[i]); } return r; }
static string txt(const Destino&Y){ string r; for(int i=1;i<=Y.N+1;i++){ if(i>1)r+=",";
  if(i==Y.h1||i==Y.h2){ r+="{"+to_string(Y.y[i])+","+to_string(Y.y[i+1])+"}"; i++; } else r+=to_string(Y.y[i]); } return r; }

// Comprobacion directa, sin vectores empaquetados: cuenta letra por letra.
static int cuenta(const int*z,int m,int t){ int c=0; for(int i=1;i<=m;i++) c+=z[i]<t; return c; }
static bool modoI(const Origen&S,const Destino&Y,int m){ for(int t=1;t<=9;t++) if(cuenta(Y.y,m,t)>cuenta(S.s,m,t)) return false; return true; }
static bool modoII(const Origen&S,const Destino&Y,int m){ for(int t=1;t<=9;t++) if(cuenta(Y.y,m+1,t)<cuenta(S.s,m,t)) return false; return true; }
static bool valido(const Origen&S,const Destino&Y){
  if(Y.N!=S.N||Y.h1<1||Y.h2<Y.h1+2||Y.h2+1>Y.N+1) return false;
  auto P=[&](int h,int u,int v){ return min(Y.y[h],Y.y[h+1])==u && max(Y.y[h],Y.y[h+1])==v; };
  if(!((P(Y.h1,1,3)&&P(Y.h2,5,7))||(P(Y.h1,5,7)&&P(Y.h2,1,3)))) return false;
  V x(S.s+1,S.s+S.N+1),z(Y.y+1,Y.y+Y.N+2); x.push_back(9); sort(x.begin(),x.end()); sort(z.begin(),z.end()); return x==z;
}
static bool continua(const Origen&S,const Destino&Y){
  if(!valido(S,Y)) return false;
  auto fy=[&](int m){ return m!=Y.h1&&m!=Y.h2; };
  for(int m=1;m<S.N;m++){ if(S.par[m]) continue;
    if(fy(m)&&modoI(S,Y,m)) continue;
    if(fy(m+1)&&modoII(S,Y,m)) continue;
    return false; }
  return true;
}
// Busqueda directa: hay continuacion?
struct Busca{
  int N; u64 A[20]; bool pide[20]; int resta[10]; bool ab,ef;
  bool rec(int m,u64 v,bool okI){
    if(m==N+1) return true;
    for(int r=0;r<=9;r++) if(resta[r]){
      u64 w=v+UNO[r];
      if(!okI&&!ge(w,A[m])) continue;
      resta[r]--;
      bool ok=(m+1>N)||!pide[m+1]||ge(A[m+1],w);
      bool z=rec(m+1,w,ok); resta[r]++; if(z) return true;
    }
    if(okI&&m+2<=N+1) for(int k=0;k<2;k++){ bool&f=k?ef:ab; if(!f) continue;
      u64 w=v+(k?UNO[5]+UNO[7]:UNO[1]+UNO[3]);
      if(m+1<=N&&pide[m+1]&&!ge(w,A[m+1])) continue;
      f=false; bool ok=(m+2>N)||!pide[m+2]||ge(A[m+2],w);
      bool z=rec(m+2,w,ok); f=true; if(z) return true;
    }
    return false;
  }
  bool hay(const Origen&S){
    N=S.N; memset(resta,0,sizeof resta); A[0]=0; pide[0]=false;
    for(int m=1;m<=N;m++){ A[m]=A[m-1]+UNO[S.s[m]]; pide[m]=m<N&&!S.par[m]; if(S.s[m]%2==0) resta[S.s[m]]++; }
    resta[9]=1; ab=ef=true; return rec(0,0,true);
  }
};
static bool hayCont(const Origen&S){ static Busca b; return b.hay(S); }
static bool partible(const Origen&S,int j){ Origen T=S; T.par[j]=false; if(hayCont(T)) return true; swap(T.s[j],T.s[j+1]); return hayCont(T); }

// Recorre sucesiones con K letras de mas de los rangos dados.
static void sucesiones(int K,const V&rangos,const function<void(const V&)>&f){
  V m(K); function<void(int,int)> g=[&](int i,int d){
    if(i==K){ V z={1,3,5,7}; for(int k:m) z.push_back(rangos[k]); sort(z.begin(),z.end()); do f(z); while(next_permutation(z.begin(),z.end())); return; }
    for(int k=d;k<(int)rangos.size();k++){ m[i]=k; g(i+1,k); } };
  g(0,0);
}
static bool parejaBuena(int u,int v){ return u<=v && !(u==1&&v==3) && !(u==5&&v==7); }
static u64 semilla=1; static u64 azar(){ semilla^=semilla<<13; semilla^=semilla>>7; semilla^=semilla<<17; return semilla*2685821657736338717ull>>11; }
