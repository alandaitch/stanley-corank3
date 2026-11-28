// Decide las pilas en tres ejes para un orden prescrito de centros exteriores.
// Cada punto de la recta principal tiene masa mayor que la masa exterior total.
// Todas sus distintas sumas parciales difieren por más que esa masa.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Vec=vector<int>;
using Par=array<int,2>;
struct Busqueda{
    int n,m,N;Vec ap,ac,orden,ejes,acum;
    vector<Vec> fuera,total,prevD;vector<array<int,3>> vs;
    vector<vector<int>> pertenece;
    int patrones=0,con_ordenes=0;bool mostrar=false;
    Busqueda(const Vec&p,const Vec&c,const Vec&o,const vector<Vec>&color):
        n(p.size()),m(c.size()),N(1<<m),ap(p),ac(c),orden(o),ejes(n),acum(N),fuera(n,Vec(N)),total(n,Vec(1)),vs(n+1),pertenece(color){
        for(int s=0;s<n;s++){
            Vec g(m);
            for(int j=s+1;j<n;j++)g[color[o[s]][o[j]]]+=p[o[j]];
            for(int u=1;u<N;u++){int a=__builtin_ctz(u);fuera[s][u]=fuera[s][u&(u-1)]+g[a];acum[u]=acum[u&(u-1)]+ac[a];}
            total[s][0]=fuera[s].back()+acum.back();
        }
        int ext=std::accumulate(p.begin(),p.end(),0);Vec sumas=acum;sort(sumas.begin(),sumas.end());
        for(int j=1;j<N;j++) assert(sumas[j]-sumas[j-1]>ext);
    }
    int izq(int d){return d==0?1:0;}
    int der(int d){return d==2?1:2;}
    int grupo(Par v,int d,int k){return k==izq(d)?v[0]:v[1];}
    bool compatible(int s,int t,int k,Par a,Par b){
        int j=grupo(a,ejes[s],k),l=grupo(b,ejes[t],k);
        int capS=total[s][0]-ac[j]-fuera[s][1<<j];
        int capT=total[t][0]-ac[l]-fuera[t][1<<l];
        return capS>=capT+vs[t][k]-vs[s+1][k];
    }
    bool probar(int dmax){
        patrones++;
        for(int s=0;s<n;s++){vs[s+1]=vs[s];vs[s+1][ejes[s]]+=ap[orden[s]];}
        array<vector<Par>,3> opciones;
        for(int d=0;d<=dmax;d++){
            Vec ok(N,1);
            for(int s=0;s<n;s++)if(ejes[s]==d)for(int t=s+1;t<n;t++)if(ejes[t]==d){
                int le=vs[t][izq(d)]-vs[s+1][izq(d)],ri=vs[t][der(d)]-vs[s+1][der(d)];
                for(int u=1;u<N-1;u++){int gap=fuera[s][u]-fuera[t][u];
                    if(gap<ri||gap>total[s][0]-total[t][0]-le)ok[u]=0;}
            }
            // Para cada primer grupo propagamos todas las terminaciones posibles.
            for(int a=0;a<m;a++)if(ok[1<<a]){
                Vec dp(N);dp[1<<a]=1;
                for(int u=1;u<N-1;u++)if(dp[u]){
                    int r=(N-1)^u;
                    while(r){int bit=r&-r;r-=bit;if(ok[u|bit])dp[u|bit]=1;}
                }
                for(int b=0;b<m;b++)if(b!=a&&dp[(N-1)^(1<<b)])opciones[d].push_back({a,b});
            }
            if(opciones[d].empty())return false;
        }
        con_ordenes++;
        array<Par,3> el{};
        auto choose=[&](auto&& self,int d)->bool{
            if(d>dmax)return true;
            for(Par o:opciones[d]){
                el[d]=o;bool ok=true;
                for(int s=0;s<n&&ok;s++)for(int t=s+1;t<n&&ok;t++){
                    int h=ejes[s],j=ejes[t];if(h==j||max(h,j)!=d)continue;
                    ok=compatible(s,t,3-h-j,el[h],el[j]);
                }
                if(ok&&self(self,d+1))return true;
            }
            return false;
        };
        bool sol=choose(choose,0);
        if(mostrar&&sol){cout<<"ejes";for(int d:ejes)cout<<" "<<d;cout<<" extremos";for(int d=0;d<=dmax;d++)cout<<" "<<el[d][0]<<","<<el[d][1];cout<<endl;}
        return sol;
    }
    bool run(int i=1,int dmax=0){
        if(i==n)return probar(dmax);
        for(int d=0;d<=min(2,dmax+1);d++){ejes[i]=d;if(run(i+1,max(d,dmax)))return true;}
        return false;
    }
};
vector<Vec> matriz(int n,const vector<Vec>& rectas, const Vec& ancla){
    vector<Vec> color(n,Vec(n,-1));
    for(int j=0;j<(int)rectas.size();j++)for(int u:rectas[j])for(int v:rectas[j])if(u!=v){
        assert(color[u][v]<0);color[u][v]=ancla[j];}
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)assert(color[i][j]>=0);
    return color;
}
#ifndef SIN_MAIN
int main(int argc,char**argv){
    int n=argc>1?atoi(argv[1]):7,lim=argc>2?atoi(argv[2]):10;
    vector<Vec> f;
    if(n==7){for(int i=0;i<7;i++)f.push_back({i,(i+1)%7,(i+3)%7});}
    else if(n==9){
        for(int i=0;i<3;i++){f.push_back({3*i,3*i+1,3*i+2});for(int a=0;a<3;a++){Vec l;for(int x=0;x<3;x++)l.push_back(3*x+(a*x+i)%3);f.push_back(l);}}}
    else return 2;
    Vec c(f.size()),p(n,1),o(n);iota(o.begin(),o.end(),0);for(int i=0;i<(int)c.size();i++)c[i]=(n+1)*(1<<i);
    Vec id(f.size());iota(id.begin(),id.end(),0);auto color=matriz(n,f,id);
    int count=0;
    do{
        Busqueda b(p,c,o,color);b.mostrar=count==0;
        if(!b.run()){cout<<"SIN PILA orden";for(int i:o)cout<<" "<<i;cout<<" patrones "<<b.patrones<<" con ordenes por eje "<<b.con_ordenes<<endl;return 0;}
        count++;
    }while(count<lim&&next_permutation(o.begin(),o.end()));
    cout<<"positivos "<<count<<endl;
}

#endif
