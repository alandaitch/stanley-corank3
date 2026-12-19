// Contracción final en nueve puntos. Codex, 19 de diciembre de 2026.
// Ningún humano revisó este archivo. C++17, compilar con -O3.
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <array>
#include <iostream>
#include <sstream>
#include <chrono>
using namespace std;
constexpr int MAX=512;
int countb(int x){return __builtin_popcount(x);}
int mask(int i){return 1<<i;}
int top(int x){return 31-__builtin_clz(x);}
int point(int s){return __builtin_ctz(s);}
bool le[MAX][MAX],cubre[9][MAX][MAX];
struct Row {
 int g,k;
 int c[10];
 void print(){
    cout<<g<<":";
    for(int i=1;i<=k;i++){
        int t=c[i]^c[i-1];
        for(int x=t;x;x&=x-1)cout<<point(x);
        if(i<k)cout<<".";
    }
    cout<<" ";
 }
};
struct Search{
 int n,all;
 int bloque[9][9]={};
 Row w[10];
 bool rot;

 void add(int t){
    for(int x=t;x;x&=x-1)for(int y=t;y;y&=y-1)if(point(x)!=point(y)){
        auto& v=bloque[point(x)][point(y)];
        assert(!v);
        v=t;
    }
 }
 bool complet(int s,Row& r,int a){
    int len=countb(s);
    if(!a){
        if(len<=3) return true;
        return drop(s^mask(r.g));
    }
    Row& b=w[len+1];
    // En la fila se va eligiendo el siguiente bloque. Cada bloque se visita una vez.
    for(int e=a;e;e^=mask(top(e))){
        int u=top(e),d=(bloque[r.g][u]&a)|mask(u);
        if(top(d)!=u) continue;
        int t=r.c[r.k]|d;
        if(a!=d&&len<n){
            bool ok=false;
            if(rot&&len==n-1)ok=true;
            else for(int j=1;j<b.k;j++)
                if(cubre[r.g][t][b.c[j]]){ok=true;break;}
            if(!ok)continue;
        }
        r.c[++r.k]=t;
        bool keep=true;
        // La última división de la fila controla todo el rectángulo proyectado.
        if(rot&&len<n&&a==d&&r.k>1){
            keep=false;
            Row& ray=w[n];
            for(int j=1;j<ray.k;j++){
                int h=ray.c[j];
                if(le[r.c[r.k-1]][h]&&le[h][t]){keep=true;break;}
            }
        }
        if(keep&&complet(s,r,a^d))return true;
        r.k--;
    }
    return false;
 }
 bool drop(int s){
    int len=countb(s);
    Row& r=w[len];
    // Se quita el centro final y se sigue hacia atrás hasta tres puntos.
    for(int u=len==n?mask(n-1):s;u;u^=mask(top(u))){
        r.k=0;r.c[0]=0;r.g=top(u);
        if(complet(s,r,s^mask(r.g)))return true;
    }
    return false;
 }
 bool run(bool girar){
    rot=girar;
    return drop(all);
 }
};
void prep(){
 for(int a=0;a<MAX;a++)for(int b=0;b<MAX;b++){
    bool h=true;
    for(int i=0;i<9;i++)if(countb(a>>i)>countb(b>>i))h=false;
    le[a][b]=h;
 }
 for(int a=0;a<MAX;a++)for(int b=0;b<MAX;b++)
    for(int i=0;i<9;i++)cubre[i][a][b]=le[a][b]&&le[b][a|mask(i)];
}

vector<int> candidatas,usadas;
using Cuenta=long long;
Cuenta tot[10][4],rotadas[13];
void imprimir(int t){
    for(int r=t;r;r&=r-1)cout<<point(r);
}
void visitar(Search &q, int desde){
    int n=q.n;
    // El punto n-1 es el centro final fijado. Comprobar primero sin giro.
    if(q.run(false))tot[n][0]++;
    else if(q.run(true)){
        tot[n][1]++;
        rotadas[usadas.size()]++;
        cout<<"giro "<<n;
        for(int l:usadas){cout<<" ";imprimir(l);}
        cout<<" / ";
        for(int j=n;j>=3;j--)q.w[j].print();
        cout<<"."<<endl;
    }else{
        tot[n][2]++;
        cout<<"falla "<<n;
        for(int l:usadas){cout<<" ";imprimir(l);}
        cout<<endl;
    }
    for(int j=desde;j<(int)candidatas.size();j++){
        int l=candidatas[j];
        bool ok=true;
        for(int d:usadas)if(countb(d&l)>1){ok=false;break;}
        if(!ok)continue;
        usadas.push_back(l);
        q.add(l);
        visitar(q,j+1);
        for(int i=l;i;i&=i-1)for(int k=l;k;k&=k-1)
            q.bloque[point(i)][point(k)]=0;
        usadas.pop_back();
    }
}
int main(){
    prep();
    cout<<"Codex, 19 de diciembre de 2026. Ningún humano revisó este archivo.\n";
    for(int n=3;n<=9;n++){
        Search q{};q.n=n;q.all=mask(n)-1;
        candidatas.clear();
        for(int l=0;l<=q.all;l++)if(countb(l)==3)candidatas.push_back(l);
        visitar(q,0);
        auto& t=tot[n];
        cout<<n<<" puntos, total "<<t[0]+t[1]+t[2]<<", sin giro "<<t[0]<<", con giro "<<t[1]<<", sin solución "<<t[2]<<endl;
        assert(!t[2]);
    }
    for(int k=0;k<13;k++)if(rotadas[k])cout<<k<<" ternas, giros "<<rotadas[k]<<endl;
}
