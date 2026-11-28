// Lector autónomo. Lee líneas G/S/T sin comprimir por stdin.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Mask=bitset<30240>;
array<int,10> powers{1,3,9,27,81,243,729,2187,6561,19683};
array<Mask,59049> comp;
int code(int a,int b){
    int ans=0;
    for(int i=0;i<10;i++){
        int bit=1<<i;
        if((a^b)&bit)ans+=powers[i]*(a&bit?1:2);
    }
    return ans;
}
using Key=vector<int>;
Key canonical(Key ls){
    vector<pair<int,int>> colored;
    for(int l:ls)if(l!=992)colored.emplace_back(l&31,l>>5);
    sort(colored.begin(),colored.end(),[](auto a,auto b){int x=__builtin_popcount(a.first),y=__builtin_popcount(b.first);return x!=y?x>y:a.first<b.first;});
    map<int,int> label;Key ans{992};
    for(auto [sub,anchor]:colored){
        if(anchor&&!label.count(anchor))label[anchor]=32<<label.size();
        ans.push_back(sub|(anchor?label[anchor]:0));
    }
    sort(ans.begin(),ans.end());return ans;
}
set<Key> supplied[2],real[2];long long literal=0;
int footprint[32];
void geoms(int used,array<int,5>busy,Key&ls,bool has){
    if(used==1023){if(any_of(busy.begin(),busy.end(),[](int v){return v==0;}))return; real[has].insert(canonical(ls));literal++;return;}
    int first=(~used)&(used+1);
    for(int s=3;s<32;s++){
        int p=footprint[s];if(!(p&first)||(p&used))continue;
        bool big=__builtin_popcount(s)>2;
        if(big)ls.push_back(s);
        geoms(used|p,busy,ls,has||big);
        if(big)ls.pop_back();
        for(int a=0;a<5;a++)if(!(s&busy[a])){
            busy[a]|=s;ls.push_back(s|(32<<a));geoms(used|p,busy,ls,has||big);
            busy[a]^=s;ls.pop_back();
        }
    }
}
int main(int argc,char** argv){
    bool extend=argc>1;long long ports=0;
    int ij=0;
    for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
        for(int m=0;m<32;m++)if((m&(1<<i))&&(m&(1<<j)))footprint[m]|=1<<ij;
        ij++;
    }
    array<int,10> order;iota(order.begin(),order.end(),0);vector<array<int,10>> cones;
    do{
        int expect=0;for(int i:order)if(i<5 && i==expect)expect++;
        if(expect==5)cones.push_back(order);
    }while(next_permutation(order.begin(),order.end()));
    assert(cones.size()==30240);
    for(int key=0;key<59049;key++){
        array<int,10> dif{};int v=key;
        for(int i=0;i<10;i++){dif[i]=(v%3==1?-1:v%3==2?1:0);v/=3;}
        for(int j=0;j<30240;j++){
            int run=0;bool ok=true;
            for(int i:cones[j]){run+=dif[i];if(run<0){ok=false;break;}}
            if(ok)comp[key].set(j);
        }
    }
    long long records=0,geometries=0,seams=0;string s;Mask cover;Key current;
    while(getline(cin,s)){
        if(s.empty())continue;
        if(s.front()=='G'){
            if(geometries)assert(cover.all());cover.reset();geometries++;current.clear();
            istringstream in(s);char g;string kind;int n,v;in>>g>>kind>>n;
            while(in>>v)current.push_back(v);
            assert(supplied[any_of(current.begin(),current.end(),[](int x){return __builtin_popcount(x&31)>=3;})].insert(canonical(current)).second);continue;
        }
        vector<vector<int>> blocks;istringstream is(s);char c;int seed;is>>c>>seed;
        assert(c=='S'||c=='T'||(extend&&(c=='P'||c=='X')));string word;vector<int> lateral;bool port=false;
        while(is>>word){if(word=="|"){port=true;continue;}if(port){lateral.push_back(stoi(word));continue;}
            if(word=="/")blocks.emplace_back();else blocks.back().push_back(stoi(word));}
        int out=0;
        if(c=='X'){
            ports++;assert(!lateral.empty());int q=lateral.front();assert(q>=5 && q<10);
            out=1<<q;lateral.erase(lateral.begin());int all=1023^out;set<int> groups;
            for(int v=0;v<10;v++)if(v!=q){
                int line=(1<<v)|out;
                for(int l:current)if((l&line)==line){line=l;break;}
                groups.insert(line&all);
            }
            int a=0;for(int d:lateral){assert((a&d)==a&&groups.erase(a^d));a=d;}
            assert(groups.size()==1&&*groups.begin()==(all^a));
        }else if(c=='P'){
            ports++;assert(lateral.size()==5);set<int> atoms{992,1,2,4,8,16};
            int prior=0;for(int cut:lateral){assert((cut&prior)==prior&&atoms.erase(cut^prior));prior=cut;}
            assert(atoms.size()==1 && atoms.count(1023^prior));
        }else if(extend)assert(seed==992||blocks.back().front()>=5);
        assert(__builtin_popcount(seed)>=2);
        if(__builtin_popcount(seed)>2)assert(any_of(current.begin(),current.end(),[&](int l){return (seed&l)==seed;}));
        int active=seed;Mask caps;caps.set();vector<int> prior;int pp=-1;
        for(auto v:blocks){
            int q=v[0];v.erase(v.begin());int bit=1<<q;assert(!(active&bit));
            set<int> gs;
            for(int j=0;j<10;j++)if(active>>j&1){
                int l=(1<<j)|bit;
                for(int S:current)if((l&S)==l){l=S;break;}
                gs.insert(active&l);
            }
            assert(gs.size()==1+v.size()&&gs.size()>=2);
            if(prior.empty())assert(gs.size()==static_cast<size_t>(__builtin_popcount(seed)));
            int prev=0;for(int x:v){assert((x&prev)==prev);assert(gs.erase(x^prev));prev=x;}
            assert(gs.size()==1&&*gs.begin()==(prev^active));
            for(int p:prior){
                Mask ok;
                for(int x:v)ok|=comp[code(p,x)]&comp[code(x,p|(1<<pp))];
                caps&=ok;seams++;
            }
            if(c=='P'||c=='X'){
                assert(!v.empty());Mask ok;
                for(int d:lateral)ok|=comp[code(v.back(),d)]&comp[code(d,active)];
                caps&=ok;seams++;
            }
            active|=bit;prior=v;pp=q;
        }
        assert(active==(1023^out));cover|=caps;records++;
        if(c=='S')assert(caps.all());
    }
    assert(cover.all());
    Key empty{992};geoms(0,{},empty,false);
    assert(supplied[0]==real[0]&&supplied[1]==real[1]);
    cout<<"cambios de eje "<<ports<<" incidencias con anclas identificadas "<<literal<<" uniformes "<<real[0].size()<<" no uniformes "<<real[1].size()<<" pilas "<<records<<" cortes "<<seams<<" coberturas "<<geometries*30240<<"\n";
}
