// Busca perfiles de rayos genuinamente necesarios para la cobertura por palabras.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Cuatro=array<int,4>;
int c2(int n){return n*(n-1)/2;}
int W,nf;
vector<string> pool;
vector<Cuatro> cap;
vector<vector<Cuatro>> simplex;
long long partitions=0,profiles=0,shorts=0,fronts=0;
vector<int> groups;
bool dom(const Cuatro&a,const Cuatro&b){return a[0]>=b[0]&&a[1]>=b[1]&&a[2]>=b[2]&&a[3]>=b[3];}
void check(int B){
    int s=groups.size();
    if(s<6)return;
    partitions++;
    // Conservar sólo los vectores de capacidades no dominados.
    vector<Cuatro> pp;
    for(auto z:cap){
        if(any_of(pp.begin(),pp.end(),[&](const Cuatro&a){return dom(a,z);}))continue;
        pp.erase(remove_if(pp.begin(),pp.end(),[&](const Cuatro&a){return dom(z,a);}),pp.end());
        pp.push_back(z);
    }
    int L=groups.back(),H=c2(W-6)+10-(c2(W)-B),L0=0,weak=0;
    for(int i=s-6;i<s;i++)H+=groups[i]-1;
    for(int g:groups){
        L0=max(L0,g*(W-g));weak+=g*((W-g)/5);
    }
    H=min(H,B-L0);
    for(int z=1;15*z<=B && 10*z<=H && 14*z<=B-s && 6*z<=weak;z++){
        // Tras descontar una séxtuple reservada quedan z-1 séxtuples.
        int ah=c2(W-6-L+1);
        int vmax=min({(B-15*z)/10,(H-10*z)/6,(B-s-14*z)/9, (ah-6*(z-1))/3});
        if(vmax<0)continue;
        vector<int> ends(vmax+1,-1);
        for(auto c:pp)if(c[3]>=z){
            int start=max(0,B-3*z-3*c[0]-2);int h=6*c[1]+5-B-3*z;
            if(start<=vmax && h>=0)ends[start]=max(ends[start],min(c[2]-2*z,h/2));
        }
        int end=-1;
        for(int p=0;p<=vmax;p++){
            end=max(end,ends[p]);if(end>=p){shorts++;continue;}
            profiles++;
            vector<Cuatro> ok;
            for(auto c:pp)if(c[3]>=z && c[2]>=p+2*z)ok.push_back(c);
            vector<int> Q={0};
            for(auto c:ok)if(c[1]+1>=2*p+3*z)Q.push_back(c[1]+1-2*p-3*z);
            sort(Q.begin(),Q.end());Q.erase(unique(Q.begin(),Q.end()),Q.end());
            for(int q:Q){
                int a=B-15*z-10*p-6*q,b=B-s-14*z-9*p-5*q,h=H-10*z-6*p-3*q;
                if(min({a,b,h})<0 || q+3*p+6*(z-1)>ah)continue;
                int t=min({a/3,b/2,h});fronts++;
                if(none_of(ok.begin(),ok.end(),[&](auto c){return c[0]>=t+2*q+3*p+4*z && c[1]>=q+2*p+3*z;})){
                    cerr<<"fallo W="<<W<<", rayos";
                    for(int g:groups)cerr<<" "<<g;cerr<<" rectas 3,4,5,6: "<<t<<" "<<q<<" "<<p<<" "<<z<<endl;
                    exit(1);
                }
            }
        }
    }
}
void rec(int rem,int low,int B){
    if(rem==0){check(B);return;}
    for(int g=low;g<=min(rem,W-5);g++){
        if(rem-g && rem-g<g)continue;
        groups.push_back(g);
        for(int w=0;w<nf;w++)for(int j=0;j<4;j++)cap[w][j]-=simplex[g][w][j];
        rec(rem-g,g,B-c2(g));
        for(int w=0;w<nf;w++)for(int j=0;j<4;j++)cap[w][j]+=simplex[g][w][j];
        groups.pop_back();
    }
}
int main(int argc,char**argv){
    assert(argc>=4);int lo=stoi(argv[1]),hi=stoi(argv[2]);
    for(int i=3;i<argc;i++){ifstream in(argv[i]);assert(in);string w;while(in>>w)pool.push_back(w);}
    for(W=lo;W<=hi;W++){
        set<string> seen;vector<string> ws;
        for(auto w:pool){
            string a;for(int i=0;i<W-1;i++)a+=w[i%w.size()];
            if(!seen.insert(a).second)continue;
            assert(a[0]=='0');for(int i=1;i<(int)a.size();i++)assert(a[i]=='0'||a[i]==a[i-1]+1);
            ws.push_back(a);
        }
        nf=ws.size();simplex.assign(W+1,vector<Cuatro>(nf));
        for(int w=0;w<nf;w++)for(int i=0;i<W-1;i++){
            int j=ws[w][i]-'1';if(j<0)continue;assert(j<4);
            for(int g=i+2;g<=W;g++)simplex[g][w][j]+=g-i-1;
        }
        cap=simplex[W];rec(W,1,c2(W));cerr<<"W="<<W<<" final "<<partitions<<endl;
    }
    cout<<"W "<<lo<<".."<<hi<<": particiones "<<partitions<<", cargas cubiertas directamente "<<shorts<<", cargas conjuntas "<<profiles<<", fronteras "<<fronts<<endl;
}
