// Verificador directo de tablas factorizadas. Las aristas siempre usan etiquetas del representante.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Num=__uint128_t;
using V=vector<int>;
#ifndef EDGES
#define EDGES 9
#endif
constexpr int nw=1<<(EDGES-6);
using Mask=array<uint64_t,nw>;
int fac[10],pop[1<<EDGES],rel[512],inc[9][512];
bool rays[512][512];
vector<int> lines,edges;
uint64_t low[64][64];
V blocks[nw][nw];
long long tests=0,gaps=0,systems=0,pilings=0;
struct Row {int center,active; V pre,edge;};
using Path=array<Row,9>;

V unrank(V base,int n) {
    sort(base.begin(),base.end()); V out;
    while(!base.empty()) {
        int f=fac[base.size()-1];int j=n/f;n%=f;assert(j<(int)base.size());
        out.push_back(base[j]);base.erase(base.begin()+j);
    }
    assert(n==0);return out;
}
int nextperm(Num&n,int c) {int f=fac[c];int a=n%f;n/=f;return a;}
Path unpack(Num n) {
    V vertices(9);iota(vertices.begin(),vertices.end(),0);
    V cs=unrank(vertices,nextperm(n,9));Path p;int old=0;
    for(int ix=0;ix<9;ix++) {
        auto& row=p[ix];int q=cs[ix];row.center=q;int left=old;V groups;
        for(int l:lines)if((l&(1<<q))&&(l&old)) {
            groups.push_back(l&old);assert(((l&old)&left)==(l&old));left^=l&old;
        }
        while(left){int a=left&-left;left-=a;groups.push_back(a);}
        int a=0;for(int part:unrank(groups,nextperm(n,groups.size()))){
            a|=part;row.pre.push_back(a);row.edge.push_back(inc[q][a]);
        }
        row.active=inc[q][old];assert(a==old);old|=1<<q;
    }
    assert(!n);return p;
}
struct Aff {int m=0,b=0;};
bool leq(Aff x,Aff y) {return rays[x.m][y.m] && 2*(pop[y.m]-pop[x.m])>=x.b-y.b;}
bool valid(Aff c,int pivot,Aff const *z,int n) {
    ++tests;
    Aff hi{c.m|pivot,c.b};assert(!(c.m&pivot));
    for(int i=0;i<n;i++)if(leq(c,z[i])&&leq(z[i],hi))return true;
    if(!leq(z[0],hi)||!leq(c,z[n-1]))return false;
    for(int i=1;i<n;i++) {
        Aff gap{z[i].m^z[i-1].m,z[i].b-z[i-1].b};
        if(!leq(c,z[i-1])&&!leq(z[i],hi)&&!leq(gap,{pivot,1}))return false;
    }
    ++gaps;return true;
}
bool works(Row const& old,Row const& cur,int mark) {
    int n=cur.pre.size(),k=old.pre.size(),pivot=rel[1<<old.center];
    Aff cuts[9];for(int i=0;i<n;i++)cuts[i]={rel[cur.pre[i]],pop[mark&cur.edge[i]]};
    for(int i=0;i+1<k;i++)
       if(!valid({rel[old.pre[i]],pop[mark&old.edge[i]]},pivot,cuts,n))return false;
    int mask=k?rel[old.pre.back()]:0,eta=pop[old.active&mark],last=cuts[n-1].b;
    for(int j=max(eta,int(!mask));j<last;j++)if(!valid({mask,j},pivot,cuts,n))return false;
    return true;
}
void check(Path const& path, Mask &left) {
    Mask available=left;
    for(int i=1;i<9;i++) {
        auto const&a=path[i-1];auto const&b=path[i];int u=a.active|b.active;
        for(int s=u;;s=(s-1)&u){
            uint64_t f=low[u&63][s&63];const V &words=blocks[u>>6][s>>6];bool intersects=false;
            for(int j:words)if(available[j]&f){intersects=true;break;}
            if(intersects&&!works(a,b,s))for(int j:words)available[j]&=~f;
            if(!s)break;
        }
        bool any=false;for(auto v:available)any|=bool(v);if(!any)break;
    }
    for(int j=0;j<nw;j++)left[j]&=~available[j];
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);string line;
    fac[0]=1;for(int i=1;i<=9;i++)fac[i]=i*fac[i-1];
    for(int i=0;i<(1<<EDGES);i++)pop[i]=__builtin_popcount(i);
    for(int a=0;a<64;a++)for(int j=0;j<64;j++)low[a][a&j]|=uint64_t(1)<<j;
    for(int a=0;a<nw;a++)for(int j=0;j<nw;j++)blocks[a][a&j].push_back(j);
    for(int i=0;i<=511;i++)for(int j=0;j<=511;j++){
        bool b=true;for(int c=0;c<9;c++)b&=pop[i>>c]<=pop[j>>c];
        rays[i][j]=b;
    }
    getline(cin,line);istringstream first(line);int x;while(first>>x){assert(pop[x]==3);lines.push_back(x);}
    for(int i=0;i<9;i++)for(int j=i+1;j<9;j++){
        int p=(1<<i)|(1<<j),count=0;for(int l:lines)count+=(l&p)==p;assert(count<=1);
        if(!count)edges.push_back(p);
    }
    assert(edges.size()==EDGES);
    for(int q=0;q<9;q++)for(int m=0;m<512;m++)for(int j=0;j<EDGES;j++){
        int e=edges[j];if((e&(1<<q))&&(e&m&~(1<<q)))inc[q][m]|=1<<j;
    }
    vector<Path> dic;set<V> seen;
    while(getline(cin,line)){
        istringstream input(line);int pr;input>>pr;V ids(9);iota(ids.begin(),ids.end(),0);
        auto phi=unrank(ids,pr);rel[0]=0;for(int m=1;m<512;m++){int bit=m&-m;rel[m]=rel[m^bit]|(1<<phi[__builtin_ctz(bit)]);}
        V sys;for(auto q:lines)sys.push_back(rel[q]);sort(sys.begin(),sys.end());assert(seen.insert(sys).second);
        Mask left;left.fill(~uint64_t(0));string s;
        while(input>>s){
            int id;
            if(s[0]=='+'){
                Num n=0;for(size_t i=1;i<s.size();i++){assert('0'<=s[i]&&s[i]<='9');n=10*n+(s[i]-'0');}
                id=dic.size();dic.push_back(unpack(n));
            }else id=stoi(s);
            assert(id>=0&&id<(int)dic.size());check(dic[id],left);pilings++;
        }
        for(auto z:left)assert(!z);systems++;
    }
    cout<<"Sistemas "<<systems<<" firmas "<<(1<<EDGES)*systems<<" pilas "<<pilings<<" ventanas locales "<<tests<<" adaptativas "<<gaps<<'\n';
}
