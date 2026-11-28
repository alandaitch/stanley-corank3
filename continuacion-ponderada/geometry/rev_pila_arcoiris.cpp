// Control de las transiciones mediante intervalos abiertos entre cortes, incluyendo empates.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <utility>
#include <vector>
using namespace std;
vector<int> modular(int k,int m,int pairs,int B,int C){
    int R=min(k,m-m%2),twos=min(pairs,R/2);
    vector<int> v;
    for(int i=0;i<twos;i++){v.push_back(C);v.push_back(2*B);v.push_back(C);}
    for(int i=0;i<R-2*twos;i++){v.push_back(C);v.push_back(B);}
    v.insert(v.end(),pairs-twos,2*B);v.insert(v.end(),k-R-2*(pairs-twos),B);
    v.insert(v.end(),m-R,C);return v;
}
vector<int> mixed(int n,int m,int r,int B,int C){
    vector<int> v(r,B+C);
    for(int i=r;i<min(n,m);i++){v.push_back(B);v.push_back(C);}
    v.insert(v.end(),max(0,n-m),B);v.insert(v.end(),max(0,m-n),C);return v;
}
void test(const vector<int>& old,const vector<int>& next,int w){
    vector<int> prefix;int p=0;
    for(auto a:old){p+=a;prefix.push_back(p);}
    int r=0;for(int j=0;j+1<(int)next.size();j++){
        r+=next[j];auto at=lower_bound(prefix.begin(),prefix.end(),r);
        assert(at!=prefix.end()&&*at<=r+w&&at+1!=prefix.end());
    }
    assert(accumulate(next.begin(),next.end(),w)==p);
}
int main(){
    vector<pair<int,int>> f;
    for(int b=1;b<=24;b++)for(int c=0;c<=b;c++)if(gcd(c,b)==1)f.emplace_back(c,b);
    sort(f.begin(),f.end(),[](auto a,auto b){return a.first*b.second<b.first*a.second;});
    auto fs=f;for(size_t i=1;i<f.size();i++)fs.emplace_back(f[i-1].first+f[i].first,f[i-1].second+f[i].second);
    long long steps=0,starts=0;
    for(auto [C,B]:fs)if(C)for(int k=0;k<13;k++)for(int m=1;m<=12;m++){
        for(int b=0;b<=k/2;b++){
            auto now=modular(k,m,b,B,C);
            for(int a=0;a<=(k+1)/2;a++){test(modular(k+1,m,a,B,C),now,B);steps++;}
            for(int a=0;a<=min(k+1,m);a++){test(mixed(k+1,m,a,B,C),now,B);starts++;}
        }
    }
    cout<<"Cocientes y cámaras "<<fs.size()-1<<". Transiciones B-B "<<steps<<"; H-B "<<starts<<".\n";
}
