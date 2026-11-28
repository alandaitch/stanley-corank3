// Cobertura por particiones enteras, con demandas restantes en su frontera superior.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
const vector<string> words={"012010123","012301201","010123012","012301012","01230123","0120123012","0123012301","0120123","0123010123","01230120123","0123012010123","01230120101230101201230101201","0123012010123012"};
using Triple=array<int,3>;using Tabla=array<Triple,13>;
int W,nwords;long long parts=0,hard=0,qs=0;
Tabla rect[81];
using Valor=array<array<int,3>,3>;
Valor cost[81][82];
int den[3]={3,5,10};
long long ramas=0;
void verificar(const Tabla& cap,int B,int s){
    if(s<5)return;
    parts++;
    for(int j=0;j<nwords;j++){auto a=cap[j];if(a[0]>=B/3 && a[1]>=B/5 && a[2]>=B/10)return;}
    hard++;
    const int pair=(W-5)*(W-6)/2;
    for(int v=1;10*v<=B && 6*(v-1)<=pair && 9*v<=B-s;v++){
        vector<Triple> acts;
        for(int j=0;j<nwords;j++){auto a=cap[j];if(a[2]>=v)acts.push_back(a); }
        vector<int> examine{0};
        for(auto a:acts)if(a[1]+1>=2*v)examine.push_back(a[1]+1-2*v);
        sort(examine.begin(),examine.end());examine.erase(unique(examine.begin(),examine.end()),examine.end());
        for(int q:examine){
            if(6*q+10*v>B || 5*q+9*v>B-s || 3*q+6*(v-1)>pair)continue;
            int t=min({(B-6*q-10*v)/3,(B-s-5*q-9*v)/2,pair-3*q-6*(v-1)});
            int f1=t+2*q+3*v,f2=q+2*v;
            qs++;
            bool ok=any_of(acts.begin(),acts.end(),[&](Triple a){return a[0]>=f1 && a[1]>=f2;});
            if(!ok){cerr<<"sin cobertura "<<W<<" "<<B<<" "<<s<<" "<<t<<" "<<q<<" "<<v<<endl;abort();}
        }
    }
}
void part(int n,int lo,int s,int B,Tabla& cap){
    if(!n){verificar(cap,B,s);return;}
    for(int w=0;w<min(nwords,3);w++){
        bool ok=true;
        for(int j=0;j<3;j++)ok &= den[j]*cap[w][j]-B+cost[n][lo][w][j]>=1-den[j];
        if(ok){ramas++;return;}
    }
    for(int l=lo;l<=n && l<=W-4;l++){
        for(int w=0;w<nwords;w++)for(int j=0;j<3;j++)cap[w][j]-=rect[l][w][j];
        part(n-l,l,s+1,B-l*(l-1)/2,cap);
        for(int w=0;w<nwords;w++)for(int j=0;j<3;j++)cap[w][j]+=rect[l][w][j];
    }
}
int main(int argc,char**argv){
    nwords=argc>1?stoi(argv[1]):3;
    for(W=5;W<=80;W++){
        for(int g=0;g<=W;g++)for(int w=0;w<nwords;w++){
            rect[g][w]={};
            for(int i=0;i<g-1;i++){
                int j=words[w][i%words[w].size()]-'0';
                if(j)rect[g][w][j-1]+=g-1-i;
            }
        }
        for(int l=W-4+1;l>=1;l--)for(int n=0;n<=W;n++)for(int w=0;w<3;w++)for(int j=0;j<3;j++){
            int& v=cost[n][l][w][j];
            if(n==0)v=0;
            else if(l>W-4)v=100000000;
            else{
                v=cost[n][l+1][w][j];
                if(n>=l)v=min(v,l*(l-1)/2-den[j]*rect[l][w][j]+cost[n-l][l][w][j]);
            }
        }
        auto cap=rect[W];part(W,1,0,W*(W-1)/2,cap);
    }
    cout<<"palabras "<<nwords<<"; W=5..80; ramas cubiertas por mochila "<<ramas<<", particiones individuales "<<parts<<", requieren cotas conjuntas "<<hard<<", fronteras examinadas "<<qs<<endl;
}
