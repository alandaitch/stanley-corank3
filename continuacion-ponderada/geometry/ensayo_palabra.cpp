// Busca exhaustivamente palabras sobre perfiles de restricciones de planos pequeños.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <set>
#include <vector>
using namespace std;using U=unsigned long long;
struct Solver{
 vector<int> f,F,max_suf,v;int J,k;long long nodes=0;
 bool visita(int i,int last){
    nodes++;
    if(i==k)return all_of(F.begin()+1,F.end(),[](int x){return x<=0;});
    int faltan=0;for(int j=1;j<=J;j++)faltan+=max(0,F[j]);
    if(faltan>max_suf[i])return false;
    if(!faltan)return true;
    // Demanda de una misma etiqueta: se repite como máximo cada j+1 lugares.
    for(int j=1;j<=J;j++)if(F[j]>0){
        int upper=0,st=i+((last<j)?j-1-last:j);
        if(st>=k)return false;
        for(int p=st;p<k;p+=j+1)
            upper+=*max_element(f.begin()+p,f.begin()+min(k,p+j+1));
        if(upper<F[j])return false;
    }
    int next=last+1;
    if(next<=J){
        F[next]-=f[i];
        if(visita(i+1,next))return true;
        F[next]+=f[i];
    }
    return visita(i+1,0);
 }
 bool solve(vector<int> a,vector<int> b){
    f=a;F=b;J=F.size()-1;k=f.size();max_suf.assign(k+1,0);
    for(int i=k-1;i>=0;i--)max_suf[i]=f[i]+max_suf[i+1];
    return visita(1,0);
 }
};
vector<U> plane(int q){
    auto prod=[&](int a,int b){
        if(q!=4)return a*b%q;
        int r=0;
        for(int i=0;i<2;i++){if(b&1)r^=a;b>>=1;a<<=1;if(a&4)a^=7;}
        return r;};
    vector<array<int,3>> P;
    for(int i=1;i<q*q*q;i++){
        array<int,3> z{i/(q*q),i/q%q,i%q};
        if(*find_if(z.begin(),z.end(),[](int x){return x;})==1)P.push_back(z);
    }
    vector<U> ls;
    for(auto v:P){
        U l=0;
        for(int j=0;j<int(P.size());j++){
            int s=0;for(int x=0;x<3;x++)if(q==4)s^=prod(v[x],P[j][x]);else s+=prod(v[x],P[j][x]);
            if(s%q==0)l|=1ull<<j;
        }ls.push_back(l);
    }
    return ls;
}
int main(int argc,char** argv){
    int q=stoi(argv[1]),nr=argc>2?stoi(argv[2]):0;vector<U> lines=plane(q);
    int n=lines.size();assert(n<=63);U full=(1ull<<n)-1;set<vector<int>> seen;
    mt19937_64 gen(25018);int cases=0;long long total=0;
    U lim=nr?nr:(1ull<<(n-1));
    for(U t=0;t<lim;t++){
        U subset=nr?(gen()&full&~1ull):t*2;int W=__builtin_popcountll(subset);if(W<3)continue;
        vector<int> L(q+2),G(q+2);
        for(U ell:lines){
            int l=__builtin_popcountll(subset&ell);
            if(ell&1){if(l)G[l]++;}
            else if(l>=2)L[l]++;
        }
        vector<int> key=G;key.insert(key.end(),L.begin(),L.end());
        if(!seen.insert(key).second)continue;
        int j=q-1;while(j && !L[j+2])j--;
        vector<int> F(j+1),f;
        for(int k=0;k<=j;k++)for(int l=k+2;l<=q+1;l++)F[k]+=L[l]*(l-k-1);
        for(int i=0;i<W-1;i++){
            int c=W-1-i;for(int l=i+2;l<=q+1;l++)c-=G[l]*(l-i-1);f.push_back(c);
        }
        if(!j)continue;
        if(accumulate(f.begin(),f.end(),0)!=accumulate(F.begin(),F.end(),0))return 3;
        Solver s;bool ok=s.solve(f,F);total+=s.nodes;cases++;
        if(!ok){cout<<"CONTRAEJEMPLO q "<<q<<" subset "<<subset<<" demanda";for(int a:F)cout<<" "<<a;cout<<" capacidad";for(int a:f)cout<<" "<<a;cout<<endl;return 1;}
    }
    cout<<"PG(2,"<<q<<") máscaras "<<lim<<" perfiles "<<seen.size()<<" no triviales "<<cases<<" nodos "<<total<<endl;
}
