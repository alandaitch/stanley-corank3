// Verificación independiente con intervalos de pares y complementos.
// Cada pared de tres parejas admite dos cortes distintos, definidos por la primera y la última.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <unordered_map>
#include <vector>
using namespace std;
using Triple=array<int,3>;
using Signature=array<int,12>;
int smaller[64]{};
vector<array<int,64>> chambers;
array<int,64> rankp{};
vector<int> pairs;
void generate(int prefix,int left){
    if(!left){ chambers.push_back(rankp);return; }
    for(int i=0;i<15;i++)if(!(prefix>>i&1)&&!(smaller[pairs[i]]&~prefix)){
        rankp[pairs[i]]=15-left;generate(prefix|(1<<i),left-1);
    }
}
int main(int argc,char**){
    bool oriented=argc>1;
    for(int j=1;j<6;j++)for(int i=0;i<j;i++)pairs.push_back((1<<i)|(1<<j));
    for(int a:pairs)for(int i=0;i<15;i++){
        int b=pairs[i];
        if(a!=b&&__builtin_ctz(b)<=__builtin_ctz(a)&&__builtin_clz(b)>=__builtin_clz(a))smaller[a]|=1<<i;
    }
    generate(0,15);
    assert(chambers.size()==286);
    vector<Triple> match;
    for(int a:pairs)for(int b:pairs)for(int c:pairs)if(a<b&&b<c&&(a|b|c)==63)match.push_back({a,b,c});
    assert(match.size()==15);
    set<Signature> signatures;
    array<int,6> p={0,1,2,3,4,5};
    do{
        if(oriented&&p[0]!=5)continue;
        array<int,6> pos{};for(int i=0;i<6;i++)pos[p[i]]=i;
        auto t=p;
        sort(t.begin(),t.end());do{
            bool ok=true;
            for(int i=0;i<6;i++){
                int before=0;for(int k=0;k<i;k++)before+=pos[t[k]]>pos[t[i]];
                if(before>=2)ok=false;
            }
            if(!ok)continue;
            array<int,7> P{},T{};for(int i=0;i<6;i++){P[i+1]=P[i]|(1<<p[i]);T[i+1]=T[i]|(1<<t[i]);}
            // Los rangos contienen la primera pareja y el complemento del segundo corte.
            Signature sg={P[2],T[2],63^T[4],63^P[4],
                P[2],P[1]|(1<<t[5]),63^(P[3]|(1<<t[5])),63^P[4],
                T[3]^(1<<p[0]),T[2],63^T[4],63^(T[5]^(1<<p[0]))};
            for(int m:sg)assert(__builtin_popcount((unsigned)m)==2);
            signatures.insert(sg);
        }while(next_permutation(t.begin(),t.end()));
    }while(next_permutation(p.begin(),p.end()));
    vector<Triple> targets;for(int i=0;i<15;i++)for(int j=i;j<15;j++)for(int k=j;k<15;k++)targets.push_back({i,j,k});
    int inactive=0;
    for(const auto& rank:chambers){
        unordered_map<int,int> cache;
        auto eligible=[&](int a,int b,int c,int d){
            a=rank[a];b=rank[b];c=rank[c];d=rank[d];
            if(a>b||c>d)return 0;
            int id=a+16*b+256*c+4096*d;
            auto it=cache.find(id);if(it!=cache.end())return it->second;
            int possible=0;
            for(int i=0;i<15;i++)for(int e:match[i])if(a<=rank[e]&&rank[e]<=b)
                for(int f:match[i])if(e!=f&&c<=rank[f]&&rank[f]<=d)possible|=1<<i;
            return cache[id]=possible;
        };
        bool cover[15][15][15]{};
        for(const auto& S:signatures){
            int m=eligible(S[0],S[1],S[2],S[3]);if(!m)continue;
            int n=eligible(S[4],S[5],S[6],S[7]);if(!n)continue;
            int o=eligible(S[8],S[9],S[10],S[11]);if(!o)continue;
            for(int f=m;f;f&=f-1)for(int g=n;g;g&=g-1)for(int h=o;h;h&=h-1)
                cover[__builtin_ctz(f)][__builtin_ctz(g)][__builtin_ctz(h)]=true;
        }
        if(oriented){
            for(int a=0;a<15;a++)for(int b=0;b<15;b++)for(int c=0;c<15;c++){
                set<int> edges;for(int col:{a,b,c})edges.insert(match[col].begin(),match[col].end());
                if(edges.size()==9){assert(cover[a][b][c]);inactive++;}
            }
            continue;
        }
        for(auto tr:targets){
            bool allheavy=true,yes=false;
            for(int i:tr)allheavy&=find(match[i].begin(),match[i].end(),48)!=match[i].end();
            do{yes|=cover[tr[0]][tr[1]][tr[2]];}while(next_permutation(tr.begin(),tr.end()));
            assert(yes!=allheavy);inactive+=!yes;
        }
    }
    if(oriented){cout<<"Extensiones "<<chambers.size()<<". Ternas-cámara orientadas disjuntas, mayor inicial: "<<inactive<<".\n";return 0;}
    cout<<"Extensiones "<<chambers.size()<<". Ternas "<<targets.size()<<". Firmas "<<signatures.size()
        <<". Aptas "<<chambers.size()*targets.size()-inactive<<". Sólo mayor par común "<<inactive<<".\n";
}
