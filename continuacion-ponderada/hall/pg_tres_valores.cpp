#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using std::vector;using V=std::array<int,3>;using Step=std::pair<int,vector<int>>;using Stack=vector<Step>;
const int FULL=8191;vector<int> L;vector<V>P;int ws[8192];std::array<int,13> colors;
int dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
V norm(V x){
    int g=std::gcd(std::gcd(abs(x[0]),abs(x[1])),abs(x[2]));
    if(g){for(auto &a:x)a/=g;for(auto a:x)if(a){if(a<0)for(auto&z:x)z=-z;break;}}
    return x;
}
vector<V> chambers(int h,int m,int l) {
    V a{1,0,0},b{1,1,0},c{1,1,1};vector<vector<V>> polys{{a,b,c}};std::set<V> lines;
    for(int x=-h;x<=h;x++)for(int y=-m;y<=m;y++)for(int z=-l;z<=l;z++){
        V t=norm({x,y,z});int v0=dot(t,a),v1=dot(t,b),v2=dot(t,c);
        if(std::min({v0,v1,v2})<0 && std::max({v0,v1,v2})>0)lines.insert(t);
    }
    for(auto t:lines){
        vector<vector<V>> next;
        for(auto &poly:polys){
            int lo=0,hi=0;for(auto p:poly){int d=dot(p,t);lo=std::min(lo,d);hi=std::max(hi,d);}
            if(!lo||!hi){next.push_back(std::move(poly));continue;}
            vector<V> p0,p1;int n=poly.size();
            for(int i=0;i<n;i++){
                V u=poly[i],v=poly[(i+1)%n];int du=dot(t,u),dv=dot(t,v);
                if(du>=0)p0.push_back(u);if(du<=0)p1.push_back(u);
                if(du*dv<0){
                    V cut{};for(int k=0;k<3;k++)cut[k]=du*v[k]-dv*u[k];
                    cut=norm(cut);p0.push_back(cut);p1.push_back(cut);
                }
            }
            assert(p0.size()>=3 && p1.size()>=3);
            next.push_back(std::move(p0));next.push_back(std::move(p1));
        }
        polys.swap(next);
    }
    vector<V> out;
    for(auto &poly:polys){
        V u{};for(auto v:poly)for(int i=0;i<3;i++)u[i]+=v[i];u=norm(u);
        assert(u[0]>u[1]&&u[1]>u[2]&&u[2]>0);out.push_back(u);
    }
    return out;
}
std::vector<std::array<int,13>> autgroup(){
    P.clear();for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)
        if((x?x:(y?y:z))==1)P.push_back({x,y,z});
    for(auto normal:P){int mask=0;for(int j=0;j<13;j++)if(dot(P[j],normal)%3==0)mask|=1<<j;L.push_back(mask);}
    vector<std::array<int,13>> out;
    for(int state=1;state<19683;state++){
        int id=state,M[9];for(int j=0;j<9;j++){M[j]=id%3;id/=3;}
        if(*std::find_if(M,M+9,[](int x){return x!=0;})!=1)continue;
        std::array<int,13> perm{};int mask=0;
        for(int i=0;i<13;i++){
            V v{};for(int j=0;j<3;j++)for(int k=0;k<3;k++)v[j]+=M[3*j+k]*P[i][k];
            for(auto &a:v)a%=3;
            auto it=std::find_if(v.begin(),v.end(),[](int x){return x!=0;});
            if(it==v.end())break;int inv=*it;for(auto&a:v)a=inv*a%3;
            perm[i]=std::find(P.begin(),P.end(),v)-P.begin();mask|=1<<perm[i];
        }
        if(mask==FULL)out.push_back(perm);
    }
    assert(out.size()==5616);return out;
}
bool collinear(int mask){for(auto line:L)if((mask&~line)==0)return true;return false;}
bool searchstack(int S,const vector<int>&prev,Stack &trace){
    for(int q=0;q<13;q++)if(S>>q&1){
        int R=S^(1<<q);vector<int> g;
        for(int line:L)if((line>>q&1)&&(line&R))g.push_back(line&R);
        std::sort(g.begin(),g.end());
        do{
            bool ok=true;int c=0;vector<int>C,N;
            for(int i=0;i+1<(int)g.size();i++){
                c|=g[i];C.push_back(c);int lo=ws[c],hi=lo+ws[1<<q];N.push_back(lo);
                if(!prev.empty()&&!std::any_of(prev.begin(),prev.end(),[&](int x){return lo<=x&&x<=hi;})){ok=false;break;}
            }
            if(ok){
                trace.push_back({q,C});
                if(collinear(R)||searchstack(R,N,trace))return true;
                trace.pop_back();
            }
        }while(std::next_permutation(g.begin(),g.end()));
    }
    return false;
}
struct Win{V p,b;vector<V> old;};
vector<Win> decode(const Stack& s){
    auto coef=[](int mask){V v{};for(int j=0;j<13;j++)if(mask>>j&1)v[colors[j]]++;return v;};
    vector<Win>w;vector<V> prev;
    for(auto st:s){
        vector<V> next;for(auto m:st.second){
            auto v=coef(m);next.push_back(v);
            if(!prev.empty())w.push_back({coef(1<<st.first),v,prev});
        }prev=next;
    }
    return w;
}
bool covers(const vector<Win>&windows,V p){
    for(auto&w:windows){
        int lo=dot(p,w.b),hi=lo+dot(p,w.p);
        if(!std::any_of(w.old.begin(),w.old.end(),[&](V v){int n=dot(v,p);return lo<=n&&n<=hi;}))return false;
    }return true;
}
int main(int argc,char**argv){
    auto group=autgroup();int pow3[14]={1};for(int i=1;i<=13;i++)pow3[i]=3*pow3[i-1];
    vector<bool>seen(pow3[13]);std::map<V,vector<V>> cache;
    int orbits=0,cells=0,tests=0,stacks=0;std::ofstream cert(argv[1]);
    for(int state=0;state<pow3[13];state++)if(!seen[state]){
        int z=state;V n{};for(int i=0;i<13;i++){colors[i]=z%3;z/=3;n[colors[i]]++;}
        if(*std::min_element(n.begin(),n.end())==0)continue;
        for(auto&g:group){int v=0;for(int j=0;j<13;j++)v+=pow3[g[j]]*colors[j];seen[v]=true;}
        if(!cache.count(n))cache[n]=chambers(n[0],n[1],n[2]);
        auto &C=cache[n];vector<char>done(C.size());vector<Stack>models;orbits++;cells+=C.size();
        for(int i=0;i<(int)C.size();i++)if(!done[i]){
            auto p=C[i];ws[0]=0;
            for(int m=1;m<=FULL;m++)ws[m]=ws[m&(m-1)]+p[colors[__builtin_ctz(m)]];
            Stack s;
            if(!searchstack(FULL,{},s)){printf("FALLO estado %d pesos %d %d %d órbita %d\n",state,p[0],p[1],p[2],orbits);return 1;}
            auto windows=decode(s);assert(covers(windows,p));models.push_back(s);stacks++;
            for(int j=i;j<(int)C.size();j++)if(!done[j]){tests++;done[j]=covers(windows,C[j]);}
        }
        cert<<state<<" "<<models.size()<<"\n";
        for(auto&s:models){cert<<s.size();for(auto&st:s){cert<<" "<<st.first<<" "<<st.second.size();for(int q:st.second)cert<<" "<<q;}cert<<"\n";}
        if(orbits%30==0){printf("órbitas %d cámaras %d pilas %d\n",orbits,cells,stacks);fflush(stdout);}
    }
    printf("FINAL órbitas %d cámaras %d pilas %d pruebas %d\n",orbits,cells,stacks,tests);
}
