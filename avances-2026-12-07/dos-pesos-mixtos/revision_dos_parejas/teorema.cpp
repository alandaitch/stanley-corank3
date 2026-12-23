// Teorema D: el enunciado directo y los siete pasos, forma por forma.
// Uso: teorema exh K PARTE PARTES [2] | teorema fam K PARTE PARTES | teorema azar K CASOS SEMILLA
// Con un argumento mas en exh, mira solo el enunciado directo. FORMAS=1 cuenta las formas completas.
// MUTA=1 rompe a proposito el destino del Paso 7.
// exh: todas las letras de mas. fam: rangos 0 y 2, con una pareja {0,0}.
#include "marco.h"
static map<string,long long> C; static map<string,string> EJ;
static bool soloDirecto=false,conFormas=false;
static void suma1(const char*q){ C[q]++; }
struct Ctx{ const Origen*S; int j1,p; int cq1,cqc; };
static bool Q1part(Ctx&c){ if(c.cq1<0) c.cq1=partible(*c.S,c.j1); return c.cq1; }
static bool Qcpart(Ctx&c){ if(c.cqc<0) c.cqc=partible(*c.S,c.p-1); return c.cqc; }
static void falla(const string&q,const Origen&S,const Destino&Y,int p){ string k="FALLA "+q; if(C[k]++<3) printf("%s S=%s Y=%s p=%d\n",k.c_str(),txt(S).c_str(),txt(Y).c_str(),p); }
#define PIDE(cond,q) do{ if(!(cond)) falla(q,S,Y,p); }while(0)
static void ejemplo(const char*q,const Origen&S,const Destino&Y,const string&e=""){ if(!EJ.count(q)) EJ[q]="S="+txt(S)+" Y="+txt(Y)+e; }
static u64 ligeras(V x,int n){ sort(x.rbegin(),x.rend()); u64 r=0; for(int i=0;i<n;i++) r+=UNO[x[i]]; return r; }
static bool condM(const Origen&S,int p,bool*m1,bool*m2,bool*m0){ // Lema M con la pareja en p-1,p
  V L={9}; for(int i=1;i<=S.N;i++) if(S.s[i]%2==0) L.push_back(S.s[i]);
  *m0=false; for(int i=p+1;i<=S.N;i++) *m0|=S.s[i]>0; if(!*m0) return false;
  u64 W=ligeras(L,p-2),A=0,SP=0; for(int i=1;i<=p;i++){ if(i<=p-2)A+=UNO[S.s[i]]; SP+=UNO[S.s[i]]; }
  *m1=ge(A,W); *m2=ge(SP,W+UNO[5]+UNO[7]); return *m1&&*m2; }
static bool condMp(const Origen&S,int p,bool*m1,bool*m2,bool*m0){
  V L={9}; for(int i=1;i<=S.N;i++) if(S.s[i]%2==0) L.push_back(S.s[i]);
  *m0=false; for(int i=1;i<=p-2;i++) *m0|=S.s[i]>0; if(!*m0) return false;
  u64 W=ligeras(L,S.N-p),T=0; for(int i=p+1;i<=S.N;i++) T+=UNO[S.s[i]];
  *m1=ge(T,W); *m2=ge(T+UNO[S.s[p-1]]+UNO[S.s[p]],W+UNO[5]+UNO[7]); return *m1&&*m2; }

// Forma completa: ademas, un modo en [0,a1], modo I en [p,h2-1] y modo II en [h2,N].
static void cuentaFormas(const Ctx&c,const Destino&Y){
  const Origen&S=*c.S; int p=c.p,a1=c.j1-1; auto fy=[&](int m){ return m!=Y.h1&&m!=Y.h2; };
  auto todos=[&](int u,int v,bool uno){ for(int m=max(u,1);m<=min(v,S.N-1);m++) if(!S.par[m]&&!(uno?fy(m)&&modoI(S,Y,m):fy(m+1)&&modoII(S,Y,m))) return false; return true; };
  if(!todos(p,Y.h2-1,true)||!todos(Y.h2,S.N,false)) return;
  bool kp=todos(0,a1,true),aii=c.j1==Y.h1-1&&todos(0,a1,false); if(kp) C["forma KP.K1.H"]++; if(aii) C["forma AII.K1.H"]++;
}
static void forma(Ctx&c,const Destino&Y0){
  const Origen&S=*c.S; const Destino&Y=Y0; int p=c.p,N=S.N,h1=Y.h1; suma1("situaciones (hipotesis de la Notacion)");
  u64 A=0,Yp1=0,Yp=0; for(int i=1;i<=p-2;i++) A+=UNO[S.s[i]]; for(int i=1;i<=p;i++){ Yp+=UNO[Y.y[i]]; if(i<p) Yp1+=UNO[Y.y[i]]; }
  int x=Y.y[p]; u64 Z=UNO[0];
  if(conFormas) cuentaFormas(c,Y);
  bool m0,m1,m2,n0,n1,n2; condM(S,p,&m1,&m2,&m0); PIDE(m0,"P1 (M0)"); if(!m0) return; PIDE(m2,"P1 (M2)");
  condMp(S,p,&n1,&n2,&n0); PIDE(n0,"P1 (M0')"); if(!n0) return; PIDE(n2,"P1 (M2')");
  if(m1||n1){ suma1(m1?"P1 cierra con (M1)":"P1 cierra con (M1') y sin (M1)"); PIDE(Q1part(c),"P1 Q1 no partible"); return; }
  suma1("quedan sin (M1) ni (M1')");
  // Paso 2
  PIDE(S.s[p-1]==0&&S.s[p]==0,"P2 Qc no es {0,0}");
  int nA=0,eA=0,nT=0,eT=0; for(int i=1;i<=p-2;i++){ nA+=S.s[i]>0; eA+=S.s[i]%2; } for(int i=p+1;i<=N;i++){ nT+=S.s[i]>0; eT+=S.s[i]%2; }
  bool al=nA==2&&eA==2,be=nT==2&&eT==2; PIDE(al||be,"P2 ni alfa ni beta"); if(!al&&!be) return;
  if(al&&be) suma1("P2 alfa y beta a la vez");
  Origen S1=S; S1.par[p-1]=false; // Qc partida
  if(al){ suma1("P3 alfa"); ejemplo("P3",S,Y);
    PIDE(ge(Yp1,A),"P3 E negativo"); PIDE(ge(A+Z,Yp1),"P3 E mayor que 1"); PIDE(modoI(S1,Y,p-1)&&continua(S1,Y),"P3 Y no continua"); }
  if(!be) return;
  V te,ae; for(int i=1;i<=N;i++) if(S.s[i]%2) (i>p?te:ae).push_back(S.s[i]); sort(te.begin(),te.end()); sort(ae.begin(),ae.end());
  if((te[0]==1&&te[1]==3)||(te[0]==5&&te[1]==7)){ suma1("P4 beta con T={a,b} o {e,f}"); C["P4 sin alfa"]+=!al; ejemplo("P4",S,Y); PIDE(Qcpart(c)&&Q1part(c),"P4 no todas partibles"); return; }
  int y=te[0],y2=te[1],b=ae[0],b2=ae[1]; PIDE(y<4&&y2>4,"P5 reparto");
  V suel; int ceros=0; for(int i=p+1;i<=N+1;i++) if(Y.y[i]%2==0||Y.y[i]==9){ suel.push_back(Y.y[i]); ceros+=Y.y[i]==0; }
  sort(suel.begin(),suel.end()); PIDE((int)suel.size()==N-p-1&&ceros>=N-p-2,"P5 sueltas"); int z=suel.back();
  u64 SP=A+2*Z; PIDE(ge(SP,Yp)&&Yp+UNO[b]+UNO[z]-UNO[y2]==SP,"P5 formula de F"); PIDE(Yp1+UNO[x]==Yp,"P5 x");
  if(z==0){ suma1("P5 z'=0"); ejemplo("P5 z'=0",S,Y); PIDE(modoI(S1,Y,p-1)&&continua(S1,Y),"P5a Y no continua"); return; }
  if(z>y2){ suma1(z==9?"P5 z'=g":"P5 z' mayor que y'"); ejemplo("P5 z' mayor",S,Y); if(b==3) suma1("P5 z' mayor, con la otra letra b"); PIDE(modoII(S1,Y,p-1)&&continua(S1,Y),"P5b Y no continua"); return; }
  suma1("P5 delta"); if(x==9) suma1("P5 delta, con g en el lugar p"); { bool ok=z==2&&b==1&&y==3; int c2=0; for(int i=1;i<=p-2;i++){ int r=S.s[i]; ok&=r==0||r==1||r==2||r==b2; c2+=r==2; } ok&=c2>0; for(int i=p+1;i<=N;i++) ok&=S.s[i]==0||S.s[i]==3||S.s[i]==y2; PIDE(ok,"P5 no es delta"); }
  // Paso 6
  int p1=c.j1+1; bool alguna=false; for(int i=p1-1;i<=p-2;i++) alguna|=S.s[i]>0;
  if(alguna){ suma1("P6"); ejemplo("P6",S,Y); bool q0,q1,q2; PIDE(condM(S,p1,&q1,&q2,&q0),"P6 (M0),(M1),(M2) para Q1"); PIDE(Qcpart(c),"P6 Qc no partible"); return; }
  // Paso 7
  suma1("P7"); PIDE(c.j1==h1-1,"P7 Q1 en h1,h1+1"); PIDE(h1>=3&&modoII(S,Y,h1-2)&&!modoI(S,Y,h1-2),"P7 modo en h1-2");
  Destino X=Y; sort(X.y+2,X.y+h1); PIDE(continua(S,X),"P7 el puente no continua");
  auto fx=[&](int m){ return m!=X.h1&&m!=X.h2; };
  for(int m=1;m<=p-2;m++) if(!S.par[m]) PIDE(fx(m+1)&&modoII(S,X,m),"P7 modo II hasta p-2");
  int lg=0; for(int i=1;i<=p;i++) if(X.y[i]==9) lg=i; PIDE(lg>0,"P7 g no esta en Y_p"); if(!lg) return;
  int cc=N; while(S.s[cc]==0) cc--; PIDE(cc>=p+2,"P7 c"); int l=N-cc;
  if(lg==p) suma1("P7 g en el lugar p"); if(lg==1) suma1("P7 g en el lugar 1"); if(cc==p+2) suma1("P7 c=p+2"); if(l==0) suma1("P7 l=0"); if(lg<h1) suma1("P7 g antes del hueco 1");
  Destino D; D.N=N; D.h1=h1; D.h2=cc; for(int i=1;i<=p;i++) D.y[i]=X.y[i]; D.y[lg]=z; D.y[p+1]=9; for(int i=p+2;i<cc;i++) D.y[i]=0; D.y[cc]=1; D.y[cc+1]=3; for(int i=cc+2;i<=N+1;i++) D.y[i]=0;
  if(getenv("MUTA")){ int u=D.y[cc-1]; D.y[cc-1]=1; D.y[cc]=3; D.y[cc+1]=u; D.h2=cc-1; } // control: {a,b} un lugar antes
  PIDE(valido(S1,D),"P7 Y' no es un destino"); PIDE(continua(S1,D),"P7 Y' no continua a S'");
  auto fd=[&](int m){ return m!=D.h1&&m!=D.h2; };
  for(int m=1;m<N;m++) if(!S1.par[m]){ bool uno=m>=p&&m<cc; PIDE(uno?(fd(m)&&modoI(S1,D,m)):(fd(m+1)&&modoII(S1,D,m)),"P7 el modo que dice la nota"); }
  ejemplo("P7",S,Y," Y'="+txt(D));
}
// Continuaciones con {e,f} en h1 y las condiciones de la Notacion.
struct Enum{ const Origen*S; Ctx*c; int N,p,b1,h1; u64 A[20]; bool pide[20]; int resta[10]; Destino Y; bool ab;
  void rec(int m,u64 v,bool okI){
    if(m==N+1){ if(!ab) forma(*c,Y); return; }
    if(m+1==h1){ if(!okI) return; u64 w=v+UNO[5]+UNO[7]; if(pide[m+1]&&!ge(w,A[m+1])) return; Y.y[m+1]=5; Y.y[m+2]=7; Y.h1=h1; llega(m+2,w,m+1); return; }
    for(int r=0;r<=9;r++) if(resta[r]){ u64 w=v+UNO[r]; if(!okI&&!ge(w,A[m])) continue; Y.y[m+1]=r; resta[r]--; llega(m+1,w,m); resta[r]++; }
    if(ab&&m+1>p&&m+2<=N+1&&okI){ u64 w=v+UNO[1]+UNO[3]; if(m+1<=N&&pide[m+1]&&!ge(w,A[m+1])) return; ab=false; Y.y[m+1]=1; Y.y[m+2]=3; Y.h2=m+1; llega(m+2,w,m+1); ab=true; }
  }
  void llega(int m,u64 w,int prev){ // m esta en la frontera de Y
    if(prev>=b1&&prev<=p-2&&pide[prev]&&!ge(w,A[prev])) return;
    bool ok=m>N||!pide[m]||ge(A[m],w); if(m==p&&!ge(A[p],w)) return; rec(m,w,ok); }
  void corre(const Origen&O,Ctx&cc,int h){ S=&O; c=&cc; N=O.N; p=cc.p; h1=h; b1=cc.j1+1; if(h<1||b1>p-2) return; memset(resta,0,sizeof resta); A[0]=0; pide[0]=false;
    for(int m=1;m<=N;m++){ A[m]=A[m-1]+UNO[O.s[m]]; pide[m]=m<N&&!O.par[m]; if(O.s[m]%2==0) resta[O.s[m]]++; } resta[9]=1; ab=true; Y.N=N; rec(0,0,true); }
};
static void origen(const Origen&S,int j1,int j2){
  suma1("origenes con dos parejas"); Ctx c{&S,j1,j2+1,-1,-1};
  if(hayCont(S)){ suma1("con continuacion"); bool z=Q1part(c)||Qcpart(c); if(z) suma1("con pareja partible"); else { C["FALLA Teorema D"]++; printf("CONTRAEJEMPLO %s\n",txt(S).c_str()); } }
  else return; if(soloDirecto) return;
  static Enum e; e.corre(S,c,j1); e.corre(S,c,j1+1);
}
static void parejas(const V&s,bool cero){ int N=s.size(); Origen S; S.N=N; memset(S.par,0,sizeof S.par); for(int i=0;i<N;i++) S.s[i+1]=s[i];
  for(int j=1;j<N;j++) if(parejaBuena(s[j-1],s[j])) for(int k=j+2;k<N;k++) if(parejaBuena(s[k-1],s[k])){
    if(cero&&!(s[j]==0||s[k]==0)) continue; // la pareja va ordenada: s[j]=0 dice {0,0}
    S.par[j]=S.par[k]=true; origen(S,j,k); S.par[j]=S.par[k]=false; } }
int main(int c,char**v){
  inicia(); string o=v[1]; int K=atoi(v[2]); conFormas=getenv("FORMAS")!=nullptr; V R={0,2,4,6,8};
  if(o=="azar"){ long n=atol(v[3]); semilla=atol(v[4])*7919+1; for(long i=0;i<n;){ V s={1,3,5,7}; for(int k=0;k<K;k++) s.push_back(R[azar()%5]); int N=s.size(); for(int q=N-1;q>0;q--) swap(s[q],s[azar()%(q+1)]);
      int j=1+azar()%(N-1),k=1+azar()%(N-1); if(j>k) swap(j,k); if(k<j+2) continue; if(s[j-1]>s[j]) swap(s[j-1],s[j]); if(s[k-1]>s[k]) swap(s[k-1],s[k]); if(!parejaBuena(s[j-1],s[j])||!parejaBuena(s[k-1],s[k])) continue;
      Origen S; S.N=N; memset(S.par,0,sizeof S.par); for(int q=0;q<N;q++) S.s[q+1]=s[q]; S.par[j]=S.par[k]=true; origen(S,j,k); i++; } }
  else { long parte=atol(v[3]),partes=atol(v[4]),i=0; soloDirecto=c>5; bool fam=o=="fam"; sucesiones(K,fam?V{0,2}:R,[&](const V&s){ if(i++%partes==parte) parejas(s,fam); }); }
  printf("== %s",o.c_str()); for(int i=2;i<c;i++) printf(" %s",v[i]); puts(""); long long f=0; for(auto&x:C){ printf("%s: %lld\n",x.first.c_str(),x.second); if(x.first.substr(0,5)=="FALLA") f+=x.second; } for(auto&x:EJ) printf("ejemplo %s: %s\n",x.first.c_str(),x.second.c_str()); printf("FALLAS TOTALES: %lld\n",f);
}
