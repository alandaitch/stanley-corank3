// Busqueda exhaustiva de un orden de actividad global con pesos uno.
// Entrada: m, cantidad de rectas grandes, y cada recta como: tamano, puntos.
// Opcion: prefijo fijo de puntos (por simetria).
// Salida: un orden valido, o "ninguno", y la cantidad de nodos.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstring>
using namespace std;
int m; int lineid[64][64]; int nl;
int w[64]; bool used[64];
int rows[65][64]; int nrows[65];
long long nodes=0, limite;
int cntline[64][4096]; // cntline[pos][line] no se usa; conteo incremental abajo
// rho_c(u) = (u-1) - #{e<u : w_e en la recta de w_u y w_c}
bool nivel(int c){ // c = posicion 1-based del nuevo elemento
    int pc=w[c-1];
    int nr=0;
    for(int u=c-1;u>=1;u--){
        int pu=w[u-1];
        int L=lineid[pu][pc];
        int en=0;
        for(int e=1;e<u;e++){ int pe=w[e-1]; if(pe==pc||pe==pu||lineid[pe][pc]==L) en++; }
        rows[c][nr++]=u-1-en;
    }
    nrows[c]=nr;
    for(int y=0;y+1<nr;y++) if(rows[c][y]<rows[c][y+1]) return false;
    int np=nrows[c-1];
    for(int y=0;y<np;y++){ int r=rows[c-1][y]; if(r>0 && (y>=nr || rows[c][y]<r)) return false; }
    for(int y=0;y<nr;y++){
        int r=rows[c][y]; if(r==0) break;
        int sig=(y+1<nr)?rows[c][y+1]:0;
        if(r>sig){
            if(r-1+y!=c-3){
                if(!(y<np && rows[c-1][y]==r)) return false;
            }
        }
    }
    return true;
}
bool dfs(int c){
    if(c==m) return true;
    if(nodes>limite) return false;
    for(int p=0;p<m;p++){
        if(used[p]) continue;
        nodes++;
        w[c]=p; used[p]=true;
        if(nivel(c+1)){ if(dfs(c+1)) return true; }
        used[p]=false;
    }
    return false;
}
int main(int argc,char**argv){
    limite = argc>1 ? atoll(argv[1]) : 1000000000LL;
    int nb; if(scanf("%d %d",&m,&nb)!=2) return 1;
    memset(lineid,-1,sizeof(lineid)); nl=0;
    for(int i=0;i<nb;i++){ int k; scanf("%d",&k); vector<int> v(k); for(auto&x:v) scanf("%d",&x);
        for(int a=0;a<k;a++)for(int b=0;b<k;b++) if(a!=b) lineid[v[a]][v[b]]=nl; nl++; }
    for(int a=0;a<m;a++)for(int b=a+1;b<m;b++) if(lineid[a][b]<0){ lineid[a][b]=lineid[b][a]=nl++; }
    int npre; if(scanf("%d",&npre)!=1) npre=0;
    nrows[0]=0;
    bool ok=true; int c=0;
    for(int i=0;i<npre;i++){ int p; scanf("%d",&p); w[c]=p; used[p]=true; if(!nivel(c+1)) ok=false; c++; }
    bool res = ok && dfs(c);
    if(res){ printf("orden:"); for(int i=0;i<m;i++) printf(" %d",w[i]); printf("\n"); }
    else printf(nodes>limite? "indeciso\n":"ninguno\n");
    printf("nodos %lld\n",nodes);
    return 0;
}
