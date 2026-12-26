// Auditoria de la Hipotesis U. Programa propio del auditor.
// Escrito desde las definiciones de las notas 10 y 11, sin leer los programas del autor.
//
// Modelo por rangos. Rangos 0..9: clase 0, a, clase 1, b, clase 2, e, clase 3, f, clase 4, g.
// Especiales: 1,3,5,7. Letras de mas: 0,2,4,6,8. Letra nueva: 9.
// Origen S: N = 4+k letras, cada especial una vez. Parejas: lugares j,j+1 seguidos,
// disjuntas, sin {1,3} ni {5,7}. Una pareja es un conjunto: la contamos una vez.
// Destino Y: las letras de S y la 9. Parejas {1,3} y {5,7}. Las demas, sueltas.
// Continuacion: todo m de 1 a N-1 que no es primer lugar de una pareja de S cumple
//   (i)  m no es hueco de Y y L_t(Y_m) <= L_t(S_m) para t=1..9, o
//   (ii) m+1 no es hueco de Y y L_t(Y_{m+1}) >= L_t(S_m) para t=1..9.
// Hueco: primer lugar de una pareja de Y.
// Reduccion: partir una pareja (en los dos ordenes) o quitar una letra suelta de mas.
// Caso minimo: tiene continuacion y ninguna reduccion la tiene.
//
// Uso: minimos KMAX [PARTE PARTES]   recorre k=0..KMAX (con PARTE/PARTES, solo k=KMAX, una parte)
//      La salida lista las cifras por k y por cantidad de parejas, y los casos minimos.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <functional>
using namespace std;
typedef uint64_t u64;

// Vector L: nueve campos de 7 bits; el bit 6 de cada campo es guarda.
static u64 G, U[10];
static void inicia(){
  G=0; for(int t=1;t<=9;t++) G|=1ull<<(7*(t-1)+6);
  for(int r=0;r<=9;r++){ U[r]=0; for(int t=1;t<=9;t++) if(r<t) U[r]|=1ull<<(7*(t-1)); }
}
// x >= y en cada campo (valores < 64).
static inline bool ge(u64 x,u64 y){ return (((x|G)-y)&G)==G; }

static int N; static int s[24]; static bool par[24]; // par[j]: pareja en j,j+1
static u64 A[24]; static bool pide[24];
static int cnt[10]; // multiplicidad de cada rango suelto en Y (0,2,4,6,8,9)
static const int RS[6]={0,2,4,6,8,9};
static int base[6]; static int nest;
static vector<uint32_t> visto; static uint32_t marca=0;
static int uso[6];

static bool dfs(int m,u64 w,int pu,bool f,int key){
  if(m==N+1) return true;
  int idx=(key*4+pu)*2+(f?1:0);
  if(visto[idx]==marca) return false;
  for(int i=0;i<6;i++) if(uso[i]<cnt[RS[i]]){
    u64 w2=w+U[RS[i]];
    if(f && !ge(w2,A[m])) continue;          // (ii) para el lugar m
    bool f2=false;
    if(m+1<=N && pide[m+1] && !ge(A[m+1],w2)) f2=true; // el lugar m+1 queda para (ii)
    uso[i]++; bool z=dfs(m+1,w2,pu,f2,key+base[i]); uso[i]--;
    if(z) return true;
  }
  if(!f && m+2<=N+1) for(int q=0;q<2;q++) if(!(pu>>q&1)){
    u64 w2=w+(q?U[5]+U[7]:U[1]+U[3]);
    if(m+1<=N && pide[m+1] && !ge(w2,A[m+1])) continue; // el hueco m+1 solo por (ii)
    bool f2=false;
    if(m+2<=N && pide[m+2] && !ge(A[m+2],w2)) f2=true;
    if(dfs(m+2,w2,pu|(1<<q),f2,key)) return true;
  }
  visto[idx]=marca; return false;
}
static bool tiene(){
  memset(cnt,0,sizeof cnt); A[0]=0;
  for(int m=1;m<=N;m++){ A[m]=A[m-1]+U[s[m]]; pide[m]=(m<N)&&!par[m]; if(s[m]%2==0) cnt[s[m]]++; }
  cnt[9]=1; nest=1;
  for(int i=0;i<6;i++){ base[i]=nest; nest*=cnt[RS[i]]+1; }
  size_t need=(size_t)nest*8; if(visto.size()<need) visto.assign(need,0);
  if(++marca==0){ fill(visto.begin(),visto.end(),0); marca=1; }
  memset(uso,0,sizeof uso);
  return dfs(0,0,0,false,0);
}
// Copia de trabajo para reducciones.
struct W{ int N; int s[24]; bool par[24]; };
static bool tieneW(const W&x){ N=x.N; memcpy(s,x.s,sizeof s); memcpy(par,x.par,sizeof par); return tiene(); }
static W cur;
static bool algunaReduccion(){
  W x;
  // quitar una letra suelta de mas
  for(int i=1;i<=cur.N;i++){
    bool enPar=(cur.par[i])||(i>1&&cur.par[i-1]);
    if(enPar||cur.s[i]%2!=0) continue;
    x.N=cur.N-1; int k=0; memset(x.par,0,sizeof x.par);
    for(int j=1;j<=cur.N;j++){ if(j==i) continue; k++; x.s[k]=cur.s[j]; x.par[k]=cur.par[j]; }
    if(tieneW(x)) return true;
  }
  // partir una pareja, en los dos ordenes
  for(int j=1;j<cur.N;j++) if(cur.par[j]){
    x=cur; x.par[j]=false; if(tieneW(x)) return true;
    swap(x.s[j],x.s[j+1]); if(tieneW(x)) return true;
  }
  return false;
}
static const char* nom(int r){ static const char* n[]={"0","a","1","b","2","e","3","f","4","g"}; return n[r]; }
static string txt(const W&x){ string r; for(int i=1;i<=x.N;i++){ if(i>1) r+=" ";
  if(x.par[i]){ r+="["; r+=nom(x.s[i]); r+=" "; r+=nom(x.s[i+1]); r+="]"; i++; } else r+=nom(x.s[i]); } return r; }
static int bloqueDe(const W&x,int r){ int b=0; for(int i=1;i<=x.N;i++){ b++; if(x.s[i]==r) return b; if(x.par[i]){ i++; if(x.s[i]==r) return b; } } return -1; }
static bool regimen(const W&x){ int ba=bloqueDe(x,1),bb=bloqueDe(x,3),be=bloqueDe(x,5),bf=bloqueDe(x,7);
  int lo=min(ba,bb),hi=max(ba,bb); return be>lo&&be<hi&&bf>lo&&bf<hi; }

// Contadores [k][parejas]
static long long nPal[12][8], nCon[12][8], nMin[12][8];
static long long nMinReg[12], nMinAB[12], nSinPart[12][8];
static vector<string> lista;
static int K; static long long contador=0; static int PARTE=0,PARTES=1;

static void parejas(int i,int np){
  if(i>cur.N){
    contador++;
    nPal[K][np]++;
    if(!tieneW(cur)) return;
    nCon[K][np]++;
    if(np>=1){ // Corolario D1, primera frase: alguna pareja partible (con una pareja: control)
      bool hay=false; W x;
      for(int j=1;j<cur.N && !hay;j++) if(cur.par[j]){
        x=cur; x.par[j]=false; if(tieneW(x)){ hay=true; break; }
        swap(x.s[j],x.s[j+1]); if(tieneW(x)){ hay=true; break; } }
      if(!hay){ nSinPart[K][np]++; if(np>=2) lista.push_back("SIN PAREJA PARTIBLE: "+txt(cur)); }
    }
    if(algunaReduccion()) return;
    nMin[K][np]++;
    bool rg=regimen(cur); if(rg) nMinReg[K]++;
    int pa=0,pb=0; for(int t=1;t<=cur.N;t++){ if(cur.s[t]==1) pa=t; if(cur.s[t]==3) pb=t; }
    if(pa<pb) nMinAB[K]++;
    char buf[200]; snprintf(buf,sizeof buf,"minima k=%d parejas=%d %s: %s",K,np,rg?"regimen":"fuera",txt(cur).c_str());
    lista.push_back(buf);
    return;
  }
  cur.par[i]=false; parejas(i+1,np);
  if(i+1<=cur.N){
    int u=cur.s[i],v=cur.s[i+1];
    if(u<=v && !(u==1&&v==3) && !(u==5&&v==7)){ cur.par[i]=true; cur.par[i+1]=false; parejas(i+2,np+1); cur.par[i]=false; }
  }
}
int main(int argc,char**argv){
  inicia();
  int KMAX=atoi(argv[1]); int K0=0;
  if(argc>=4){ PARTE=atoi(argv[2]); PARTES=atoi(argv[3]); K0=KMAX; }
  for(K=K0;K<=KMAX;K++){
    // multiconjuntos de K letras de mas, luego permutaciones con las especiales
    vector<int> m(K,0); long long nseq=0;
    function<void(int,int)> g=[&](int i,int d){
      if(i==K){
        vector<int> z={1,3,5,7}; for(int r:m) z.push_back(r); sort(z.begin(),z.end());
        do{ nseq++; if(nseq%PARTES!=PARTE) continue;
          cur.N=4+K; memset(cur.par,0,sizeof cur.par);
          for(int t=0;t<cur.N;t++) cur.s[t+1]=z[t];
          parejas(1,0);
        } while(next_permutation(z.begin(),z.end()));
        return; }
      for(int r=d;r<=8;r+=2){ m[i]=r; g(i+1,r); } };
    g(0,0);
    printf("k=%d sucesiones=%lld\n",K,nseq);
    long long tp=0,tc=0,tm=0;
    for(int np=0;np<8;np++) if(nPal[K][np]){
      printf("  k=%d parejas=%d: palabras %lld; con continuacion %lld; casos minimos %lld; sin pareja partible %lld\n",K,np,nPal[K][np],nCon[K][np],nMin[K][np],nSinPart[K][np]);
      tp+=nPal[K][np]; tc+=nCon[K][np]; tm+=nMin[K][np]; }
    printf("  k=%d total: palabras %lld; con continuacion %lld; casos minimos %lld; en el regimen %lld; con a antes de b %lld\n",K,tp,tc,tm,nMinReg[K],nMinAB[K]);
    fflush(stdout);
  }
  sort(lista.begin(),lista.end());
  for(auto&x:lista) printf("%s\n",x.c_str());
  return 0;
}
