// Control independiente por cadenas crecientes de subconjuntos de grupos.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using Profile=array<int,5>;
const Profile heavy{1,0,1,2,0},light{0,1,1,0,2};
vector<Profile> profiles(int k,int m){
    vector<Profile> res;
    for(int a=0;a<=k;++a)for(int b=0;b<=m;++b)for(int x=0;x<=min(k-a,m-b);++x)
        if((k-a-x)%2==0 && (m-b-x)%2==0)res.push_back({a,b,x,(k-a-x)/2,(m-b-x)/2});
    return res;
}
vector<int> starts(const Profile& p,int B,int C){
    auto [a,b,x,d,e]=p;int single=0,doub=0,need=2-x;
    while(need>0 && (single<b || doub<e)){
        if(doub<e && (need>=2 || single==b)){++doub;need-=2;}
        else{++single;--need;}
    }
    vector<int> cuts;
    for(auto [count,w]: vector<pair<int,int>>{{single,C},{doub,2*C},{x,B+C},{d,2*B},{a,B},{b-single,C},{e-doub,2*C}})
        for(int j=0;j<count;++j)cuts.push_back(cuts.empty()?w:cuts.back()+w);
    if(!cuts.empty())cuts.pop_back();
    return cuts;
}
bool path(const Profile& total,const vector<int>& hi,int k,int m,int B,int C){
    Profile mult,weights;int states=1;
    for(int t=0;t<5;t++){
        mult[t]=states;states*=total[t]+1;weights[t]=heavy[t]*B+light[t]*C;
    }
    vector<bool> reachable(states);reachable[0]=true;
    for(int st=1;st<states;st++){
        int b=0,c=0;Profile used;
        for(int t=0;t<5;t++){used[t]=st/mult[t]%(total[t]+1);b+=used[t]*heavy[t];c+=used[t]*light[t];}
        int pos=b*B+c*C;
        for(int t=0;t<5;t++)if(used[t] && reachable[st-mult[t]]){
            if((k>=12 && light[t] && k-b<4) || (m>=12 && heavy[t] && m-c<4))continue;
            bool lost=any_of(hi.begin(),hi.end(),[&](int u){return pos-weights[t]<u && u+B<pos;});
            if(!lost){reachable[st]=true;break;}
        }
    }
    return reachable.back();
}
int main(int argc,char** argv){
    const int removed=(argc>1 && string(argv[1])=="iguales")?0:1;
    vector<pair<int,int>> border;
    for(int c=1;c<=14;c++)for(int b=c;b<=14;b++)if(gcd(c,b)==1)border.push_back({b,c});
    sort(border.begin(),border.end(),[](auto p,auto q){return p.first*q.second<q.first*p.second;});
    vector<pair<int,int>> ratios=border;
    for(size_t j=1;j<border.size();j++)ratios.push_back({2*border[j].first+border[j-1].first,2*border[j].second+border[j-1].second});
    ratios.push_back({27,1});long long runs=0,last=0;
    for(auto [B,C]:ratios)for(int k=removed;k<=13;k++)for(int m=0;m<=13;m++)if(min(k-removed,m)<=2){
        auto lows=profiles(k,m);
        for(auto top:profiles(k-removed,m)){
            auto cuts=starts(top,B,C);
            for(auto bottom:lows){
                assert(path(bottom,cuts,k,m,B,C));runs++;last+=max(k,m)>=12;
            }
        }
    }
    cout<<"Razones "<<ratios.size()<<"; transiciones "<<runs<<"; terminaciones resguardadas "<<last<<"\n";
}
