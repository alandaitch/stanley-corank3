// Verifica simultáneamente todas las razones B/C mediante intersección de semirrectas.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using Vec=pair<int,int>;
using Mask=array<unsigned long long,3>;
struct Row{int mix,bb;vector<Vec> cuts;};
vector<Row> rows(int k,int m){
    vector<Row> out;
    for(int t=0;t<=min(k,m);t++)
     for(int T=0;2*T<=k-t;T++)for(int S=0;2*S<=m-t;S++){
        vector<Vec> parts;
        int b=T,c=S,ib=k-t-2*b,ic=m-t-2*c,mix=t;
        int bands=max(0,(min(k,m)-1)/2);
        while(bands--){
            if(mix>=2){parts.push_back({1,1});parts.push_back({1,1});mix-=2;}
            else{
              if(c){parts.push_back({0,2});c--;}else{parts.insert(parts.end(),2,{0,1});ic-=2;}
              if(b){parts.push_back({2,0});b--;}else{parts.insert(parts.end(),2,{1,0});ib-=2;}
            }
        }
        int target=2-mix,d1=0,d2=0;
        if(target==2&&c){c--;d2++;target-=2;}
        while(target&&ic){target--;ic--;d1++;}
        if(target&&c){c--;d2++;}
        parts.insert(parts.end(),d1,{0,1});parts.insert(parts.end(),d2,{0,2});
        parts.insert(parts.end(),mix,{1,1});parts.insert(parts.end(),b,{2,0});parts.insert(parts.end(),ib,{1,0});
        parts.insert(parts.end(),ic,{0,1});parts.insert(parts.end(),c,{0,2});
        Vec sum{0,0};for(auto& [x,y]:parts){sum.first+=x;sum.second+=y;x=sum.first;y=sum.second;}
        assert(sum==make_pair(k,m));if(!parts.empty())parts.pop_back();
        out.push_back({t,T,parts});
     }
    return out;
}
int main(){
    // Se codifica la cobertura en los 192 intervalos/puntos de una recta racional.
    vector<Vec> limits,repr;
    for(int q=1;q<=17;q++)for(int p=q;p<=17;p++)if(gcd(p,q)==1)limits.emplace_back(p,q);
    sort(limits.begin(),limits.end(),[](auto a,auto b){return a.first*b.second<b.first*a.second;});
    for(unsigned i=0;i<limits.size();i++){
        repr.push_back(limits[i]);
        if(i+1<limits.size())repr.emplace_back(limits[i].first+limits[i+1].first,limits[i].second+limits[i+1].second);
    }
    repr.emplace_back(21,1);assert(repr.size()==192);
    Mask cover[37][37]{};
    for(int db=-18;db<=18;db++)for(int dc=-18;dc<=18;dc++){
        auto& sig=cover[db+18][dc+18];
        for(unsigned z=0;z<repr.size();z++){auto [b,c]=repr[z];int dx=db*b+dc*c;
            if(0<=dx&&dx<=b)sig[z/64]|=1ULL<<(z%64);}
    }
    long long windows=0;
    auto check=[&](const vector<Vec>& old,const set<Vec>& now){
        for(auto [b,c]:now){
            Mask sig{};
            for(auto [p,q]:old){auto& val=cover[18+p-b][18+q-c];for(int j=0;j<3;j++)sig[j]|=val[j];}
            assert(sig[0]==~0ULL&&sig[1]==~0ULL&&sig[2]==~0ULL);windows++;
        }
    };
    for(int k=0;k<=16;k++)for(int m=0;m<=16;m++)if(min(k,m)<=6){
        auto same=rows(k,m);auto next=(k?rows(k-1,m):vector<Row>{});
        for(const auto& low:same){
            set<Vec>keep,down;
            for(auto& row:same)if(row.mix<=low.mix)keep.insert(row.cuts.begin(),row.cuts.end());
            for(auto& row:next)if(!low.bb||row.mix<=low.mix)down.insert(row.cuts.begin(),row.cuts.end());
            auto extended=low.cuts;extended.push_back({k,m});check(extended,keep);check(low.cuts,down);
        }
        vector<Vec> basic;int b=0,c=0;
        while(b<k+1||c<m){if(b<k+1)b++;if(c<m)c++;basic.emplace_back(b,c);}
        basic.pop_back();set<Vec>top;
        for(auto& row:same)top.insert(row.cuts.begin(),row.cuts.end());check(basic,top);
    }
    cout<<"Ventanas diferentes por fila "<<windows<<", razones "<<repr.size()<<endl;
}
