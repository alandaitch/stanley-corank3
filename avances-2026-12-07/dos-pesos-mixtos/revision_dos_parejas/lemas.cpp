// Lemas S, Id y A+, desde el texto de la nota.
#include "marco.h"
static const int EPS[10]={0,4,3,3,2,2,1,1,0,0};
static int st(const V&x,int t){ int c=0; for(int r:x) c+=r>=t; return c; }
static map<string,long long> C;
static void falla(const char*q,const V&s,int p){ C[string("FALLA ")+q]++; if(C[string("FALLA ")+q]<4){ printf("falla %s p=%d S=",q,p); for(int r:s)printf("%d ",r); puts(""); } }
static bool leq(const V&x,const V&y){ return ge(LL(y),LL(x)); }
static V suma(V a,const V&b){ a.insert(a.end(),b.begin(),b.end()); return a; }
// Cada pareja posible de una sucesion: lugares p-1 y p. Los lemas no miran las otras parejas.
static void lemaS(const V&s){
  int N=s.size(); V L={9}; for(int r:s) if(r%2==0) L.push_back(r); sort(L.rbegin(),L.rend());
  for(int p=2;p<=N;p++){
    int u=min(s[p-2],s[p-1]),v=max(s[p-2],s[p-1]); if(!parejaBuena(u,v)) continue;
    V A(s.begin(),s.begin()+p-2),Q={u,v},B(s.begin()+p,s.end()),ef={5,7},SP=suma(A,Q),QB=suma(Q,B);
    int tau=N-p; auto simple=[&](const V&X){ int c5=0,c7=0; for(int r:X){ c5+=r<=5; c7+=r<=7; } return c5>=1&&c7>=2; };
    if(p<=N-1){ V W(L.begin(),L.begin()+p-2); C["S1 casos"]++;
      for(int t=1;t<=9;t++){ bool f=campo(LL(W),t)>campo(LL(A),t); if(f!=(st(QB,t)<=EPS[t]-2)) falla("S1",s,p); if(f&&t>5) falla("S1 t>5",s,p); }
      if(st(B,1)){ C["S2 casos"]++; bool m2=leq(suma(W,ef),SP); if(m2!=simple(SP)) falla("S2",s,p); if(!m2) C["S2 con (M2) falsa"]++; }
      else if(leq(suma(W,ef),SP)) falla("(M2) sin (M0)",s,p); }
    if(tau<=N-3){ V W(L.begin(),L.begin()+tau); C["S3 casos"]++;
      for(int t=1;t<=9;t++){ bool f=campo(LL(W),t)>campo(LL(B),t); if(f!=(st(SP,t)<=EPS[t]-2)) falla("S3",s,p); }
      if(st(A,1)){ C["S4 casos"]++; if(leq(suma(W,ef),QB)!=simple(QB)) falla("S4",s,p); } }
  }
}
static bool destinoId(const V&s,Destino&Y,bool&hip){
  int N=s.size(); auto lug=[&](int r){ return int(find(s.begin(),s.end(),r)-s.begin())+1; };
  int a=min(lug(1),lug(3)),a2=max(lug(1),lug(3)),e=min(lug(5),lug(7)),e2=max(lug(5),lug(7));
  if(e<a){ swap(a,e); swap(a2,e2); } hip=a2<e;
  Y.N=N; Y.h1=a; Y.h2=e; int k=1;
  for(int i=1;i<a;i++) Y.y[k++]=s[i-1];
  if(k!=a) return false; Y.y[k++]=s[a-1]; Y.y[k++]=s[a2-1];
  for(int i=a+1;i<e;i++) if(i!=a2) Y.y[k++]=s[i-1];
  if(k!=e) return false; Y.y[k++]=s[e-1]; Y.y[k++]=s[e2-1];
  for(int i=e+1;i<=N;i++) if(i!=e2) Y.y[k++]=s[i-1];
  if(k!=N+1) return false; Y.y[k]=9; return true;
}
static void lemaId(const V&s){
  Destino Y; bool hip; bool arma=destinoId(s,Y,hip); if(!hip){ C["Id sin la hipotesis"]++; return; }
  C["Id casos"]++; Origen S; S.N=s.size(); memset(S.par,0,sizeof S.par); for(int i=0;i<S.N;i++) S.s[i+1]=s[i];
  if(!arma||!continua(S,Y)) falla("Id",s,0);
}
// Lema A+: todo destino, no solo las continuaciones.
static void lemaAmas(const V&s,const vector<Destino>&D){
  int N=s.size(); V L={9}; for(int r:s) if(r%2==0) L.push_back(r); sort(L.rbegin(),L.rend());
  for(auto&Y:D) for(int p=3;p<=N;p++){
    if(!parejaBuena(min(s[p-2],s[p-1]),max(s[p-2],s[p-1]))) continue;
    if(Y.y[Y.h1]!=5||Y.h1+1>p-1||Y.h2<p) continue;
    V yp(Y.y+1,Y.y+p),A(s.begin(),s.begin()+p-2); if(!leq(A,yp)) continue;
    C["A+ casos"]++; V QT(s.begin()+p-2,s.end()); int tau=N-p;
    if(tau>N-3||!st(A,1)){ falla("A+ (M0')",s,p); continue; }
    V W(L.begin(),L.begin()+tau); if(!leq(suma(W,{5,7}),QT)) falla("A+ (M2')",s,p);
  }
}
static vector<Destino> destinos(V sueltas){
  // sueltas con g; 11 y 12 marcan las parejas
  vector<Destino> D; V b=sueltas; b.push_back(11); b.push_back(12); sort(b.begin(),b.end());
  do{ Destino Y; Y.N=sueltas.size()+3; int k=1; Y.h1=0; for(int r:b){ if(r>10){ (Y.h1?Y.h2:Y.h1)=k; Y.y[k++]=r==11?1:5; Y.y[k++]=r==11?3:7; } else Y.y[k++]=r; } D.push_back(Y); }while(next_permutation(b.begin(),b.end()));
  return D;
}
int main(int c,char**v){
  inicia(); int K=atoi(v[2]); string o=v[1]; V R={0,2,4,6,8};
  if(o=="exh"){ sucesiones(K,R,[&](const V&s){ lemaS(s); lemaId(s); }); }
  else if(o=="amas"){ map<V,vector<Destino>> M; sucesiones(K,R,[&](const V&s){ V l={9}; for(int r:s) if(r%2==0) l.push_back(r); sort(l.begin(),l.end()); auto it=M.find(l); if(it==M.end()) it=M.emplace(l,destinos(l)).first; lemaAmas(s,it->second); }); }
  else { long n=atol(v[3]); semilla=atol(v[4]); for(long i=0;i<n;i++){ V s={1,3,5,7}; for(int k=0;k<K;k++) s.push_back(R[azar()%5]); for(int q=s.size()-1;q>0;q--) swap(s[q],s[azar()%(q+1)]);
      lemaS(s); // para Id, la mitad de los casos se ordena para que valga la hipotesis
      V z=s; V q; for(int i=0;i<(int)z.size();i++) if(z[i]%2) q.push_back(i); V e= azar()%2? V{1,3,5,7}:V{5,7,1,3}; if(azar()%2) swap(e[0],e[1]); if(azar()%2) swap(e[2],e[3]); for(int i=0;i<4;i++) z[q[i]]=e[i]; lemaId(z); } }
  printf("== %s K=%d\n",o.c_str(),K); long long f=0; for(auto&x:C){ printf("%s: %lld\n",x.first.c_str(),x.second); if(x.first.substr(0,5)=="FALLA") f+=x.second; } printf("FALLAS TOTALES: %lld\n",f);
}
