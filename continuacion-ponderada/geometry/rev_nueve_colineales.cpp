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
using Mask=bitset<3024>;
array<int,9> powers{1,3,9,27,81,243,729,2187,6561};
array<Mask,19683> comp;
int code(int a,int b){
    int ans=0;
    for(int i=0;i<9;i++){
        int bit=1<<i;
        if((a^b)&bit)ans+=powers[i]*(a&bit?1:2);
    }
    return ans;
}
using Key=vector<int>;
Key canonical(Key ls){
    vector<pair<int,int>> colored;
    for(int l:ls)if(l!=480)colored.emplace_back(l&31,l>>5);
    sort(colored.begin(),colored.end(),[](auto a,auto b){int x=__builtin_popcount(a.first),y=__builtin_popcount(b.first);return x!=y?x>y:a.first<b.first;});
    map<int,int> label;Key ans{480};
    for(auto [sub,anchor]:colored){
        if(anchor&&!label.count(anchor))label[anchor]=32<<label.size();
        ans.push_back(sub|(anchor?label[anchor]:0));
    }
    sort(ans.begin(),ans.end());return ans;
}
set<Key> supplied[2],real[2];long long literal=0;
int footprint[32];
void geoms(int used,array<int,4>busy,Key&ls,bool has){
    if(used==1023){real[has].insert(canonical(ls));literal++;return;}
    int first=(~used)&(used+1);
    for(int s=3;s<32;s++){
        int p=footprint[s];if(!(p&first)||(p&used))continue;
        bool big=__builtin_popcount(s)>2;
        if(big)ls.push_back(s);
        geoms(used|p,busy,ls,has||big);
        if(big)ls.pop_back();
        for(int a=0;a<4;a++)if(!(s&busy[a])){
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
    array<int,9> order;iota(order.begin(),order.end(),0);vector<array<int,9>> cones;
    do{
        int expect=0;for(int i:order)if(i<5 && i==expect)expect++;
        if(expect==5)cones.push_back(order);
    }while(next_permutation(order.begin(),order.end()));
    assert(cones.size()==3024);
    for(int key=0;key<19683;key++){
        array<int,9> dif{};int v=key;
        for(int i=0;i<9;i++){dif[i]=(v%3==1?-1:v%3==2?1:0);v/=3;}
        for(int j=0;j<3024;j++){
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
            assert(supplied[kind=="no_uniformes"].insert(canonical(current)).second);continue;
        }
        vector<vector<int>> blocks;istringstream is(s);char c;int seed;is>>c>>seed;
        assert(c=='S'||c=='T'||(extend&&c=='P'));string word;vector<int> lateral;bool port=false;
        while(is>>word){if(word=="|"){port=true;continue;}if(port){lateral.push_back(stoi(word));continue;}
            if(word=="/")blocks.emplace_back();else blocks.back().push_back(stoi(word));}
        if(c=='P'){
            ports++;assert(lateral.size()==5);set<int> atoms{480,1,2,4,8,16};
            int prior=0;for(int cut:lateral){assert((cut&prior)==prior&&atoms.erase(cut^prior));prior=cut;}
            assert(atoms.size()==1 && atoms.count(511^prior));
        }else if(extend)assert(seed==480||blocks.back().front()>=5);
        assert(__builtin_popcount(seed)>=2);
        if(__builtin_popcount(seed)>2)assert(any_of(current.begin(),current.end(),[&](int l){return (seed&l)==seed;}));
        int active=seed;Mask caps;caps.set();vector<int> prior;int pp=-1;
        for(auto v:blocks){
            int q=v[0];v.erase(v.begin());int bit=1<<q;assert(!(active&bit));
            set<int> gs;
            for(int j=0;j<9;j++)if(active>>j&1){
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
            if(c=='P'){
                assert(!v.empty());Mask ok;
                for(int d:lateral)ok|=comp[code(v.back(),d)]&comp[code(d,active)];
                caps&=ok;seams++;
            }
            active|=bit;prior=v;pp=q;
        }
        assert(active==511);cover|=caps;records++;
        if(c=='S')assert(caps.all());
    }
    assert(cover.all());
    Key empty{480};geoms(0,{},empty,false);
    assert(supplied[0]==real[0]&&supplied[1]==real[1]);
    cout<<"cambios de eje "<<ports<<" incidencias con anclas identificadas "<<literal<<" uniformes "<<real[0].size()<<" no uniformes "<<real[1].size()<<" pilas "<<records<<" cortes "<<seams<<" coberturas "<<geometries*3024<<"\n";
}
