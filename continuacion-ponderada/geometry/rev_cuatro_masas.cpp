// Revisión independiente de dos paredes mediante barridos separados de sus subconjuntos.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Hist=array<int,5>;
string orbit(string s){
    set<string> images;
    for(int rev=0;rev<2;rev++){
        reverse(s.begin(),s.end());
        for(size_t j=0;j<s.size();j++){images.insert(s);rotate(s.begin(),s.begin()+1,s.end());}
    }
    return *images.begin();
}
set<string> cycles(int values,int maxlen){
    set<string> out;
    auto fill=[&](auto&& self,string s,int len)->void{
        if(int(s.size())==len){out.insert(orbit(s));return;}
        for(int a=0;a<values;a++){
            bool valid=true;
            for(size_t j=0;j<s.size();j++)if(s[j]==a+'0' && (a==0||j%2==s.size()%2))valid=false;
            if(valid)self(self,s+char(a+'0'),len);
        }
    };
    for(int len=2;len<=maxlen;len+=2)fill(fill,"",len);
    return out;
}
Hist more(Hist h,int a){for(int i=a;i>=0;i--)h[i]++;return h;}
bool lessEq(Hist a,Hist b){
    for(int i=0;i<5;i++)if(a[i]>b[i])return false;
    return true;
}
struct Wall{
    vector<Hist> cut;
    vector<int> levels;
    int hook(const string& seq,int guard,int light)const{
        vector<unsigned> possible(cut.size());possible[0]=1;
        Hist point{};
        for(int j=0;j<int(seq.size());j+=2){
            Hist odd=more(point,seq[j]-'0');point=more(odd,seq[j+1]-'0');Hist top=more(odd,guard),loose=more(point,guard);
            unsigned alive=0;
            for(unsigned mask=1;mask<cut.size();mask++)if(levels[mask]==j/2+1){
                if(!lessEq(point,cut[mask]) || !lessEq(cut[mask],top))continue;
                unsigned trail=0;
                for(unsigned r=mask;r;r&=r-1)trail|=possible[mask^(r&-r)];
                if(trail&&lessEq(more(cut[mask],light),loose))trail|=2u<<(j/2);
                possible[mask]=trail;alive|=trail;
            }
            if(!alive)return 0;
            if(j+2==int(seq.size()))return int(alive&~1u);
        }
        return 0;
    }
};
Wall buildwall(const string& c,const string& f,int phase,int color){
    vector<pair<int,int>> e;
    for(auto [s,offset]:{pair{c,color},pair{f,phase^color}})
        for(int j=offset;j<int(s.size());j+=2)e.emplace_back(s[j]-'0',s[(j+1)%s.size()]-'0');
    Wall w;w.cut.resize(1<<e.size());w.levels.resize(w.cut.size());
    for(unsigned mask=1;mask<w.cut.size();mask++){
        int t=__builtin_ctz(mask),r=mask&(mask-1);w.levels[mask]=w.levels[r]+1;
        w.cut[mask]=more(more(w.cut[r],e[t].first),e[t].second);
    }
    return w;
}
bool verify(const string& c,const string& f,int flip){
    string s=c+f;sort(s.begin(),s.end());int M=s.back()-'0';s.pop_back();int N=s.back()-'0';s.pop_back();
    char first=s.back();s.pop_back();int light=*max_element(f.begin(),f.end())-'0';
    Wall B=buildwall(c,f,flip,0),C=buildwall(c,f,flip,1);
    do{
        string order=first+s;bool valid=true;
        for(size_t i=0;i<order.size();i+=2)if(order[i]<order[i+1])valid=false;
        if(!valid)continue;
        for(auto [g,h]:{pair{M,N},pair{N,M}}){
            int hooks=B.hook(order,g,light);
            if(hooks && (hooks&C.hook(order,h,light)))return true;
        }
    }while(next_permutation(s.begin(),s.end()));
    return false;
}
int main(){
    auto core=cycles(5,8),samples=cycles(3,4);int n=0;
    for(const string& c:core){
        int M=count(c.begin(),c.end(),'4'),N=count(c.begin(),c.end(),'3');
        if(!((M==1&&N==2)||(M==2&&(N==1||N==2))))continue;
        for(const string& f:samples)if(count(c.begin(),c.end(),'0')+count(f.begin(),f.end(),'0')<=1)
            for(int phase:{0,1}){assert(verify(c,f,phase));n++;}
    }
    cout<<"Perfiles de ciclos con dos paredes y un corte extensible compartido: "<<n<<"\n";
}
