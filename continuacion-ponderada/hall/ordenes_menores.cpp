#include <cstring>
#include <functional>
#include <algorithm>
#include <array>
#include <cstdio>
#include <numeric>
#include <random>
#include <vector>
#include <map>
using std::vector;
using Vec=std::array<int,3>;
int n,full,rankprefix=0;
vector<int> lines;
vector<unsigned char> dom;
bool domp(int a,int b){
    int f=rankprefix;
    if(f==full)return dom[(a<<n)|b];
    return dom[((a&f)<<n)|(b&f)] &&
           __builtin_popcount(b&f)-__builtin_popcount(a&f)>=__builtin_popcount(a&~b&~f);
}
bool collinear(int S){for(int l:lines)if((S&~l)==0)return true;return false;}
bool search(int S,const vector<int>& prev,int prevset) {
    for(int q=0;q<n;q++)if(S>>q&1) {
        int rem=S^(1<<q);
        vector<int> g;
        for(int l:lines)if((l>>q&1)&&(l&rem))g.push_back(l&rem);
        std::sort(g.begin(),g.end());
        do{
            vector<int> C;int c=0;
            bool ok=true;
            for(unsigned j=0;j+1<g.size();j++){
                c|=g[j];C.push_back(c);
                if(prev.empty())continue;
                bool any=false;
                for(int x:prev)if(domp(c,x)&&domp(rem^c,prevset^x)){any=true;break;}
                if(!any){ok=false;break;}
            }
            if(ok && (collinear(rem)||search(rem,C,rem)))return true;
        }while(std::next_permutation(g.begin(),g.end()));
    }
    return false;
}
bool test(const vector<int>& order,const vector<int>& pg) {
    lines.clear();
    for(int raw:pg){
        int mask=0;
        for(int j=0;j<n;j++)if(raw>>order[j]&1)mask|=1<<j;
        if(__builtin_popcount(mask)>=2)lines.push_back(mask);
    }
    return search(full,{},0);
}
int main(int argc,char**argv) {
    n=strcmp(argv[1],"AG")==0?9:atoi(argv[1]);bool affine=strcmp(argv[1],"AG")==0;
    int times=argc>2?atoi(argv[2]):1000;
    vector<Vec> pts;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)
        if((i?i:(j?j:k))==1)pts.push_back({i,j,k});
    vector<int> pg;for(auto u:pts){int mask=0;for(int i=0;i<13;i++)
        if(std::inner_product(u.begin(),u.end(),pts[i].begin(),0)%3==0)mask|=1<<i;pg.push_back(mask);}
    int N=1<<n;full=N-1;rankprefix=full;dom.resize(N*N);
    for(int a=0;a<N;a++)for(int b=0;b<N;b++){
        auto k=std::max(a,b);
        if(!k){dom[0]=1;continue;}
        int m=(1<<(31-__builtin_clz(k)))-1;
        dom[(a<<n)|b]=dom[((a&m)<<n)|(b&m)]&&__builtin_popcount(a)<=__builtin_popcount(b);
    }
    vector<int> before={12,2,0,8,11,1,6,10,7,9,5,4,3};
    std::mt19937 rng(71014+n);long count=0;
    auto run=[&](const vector<int>& order){
        count++;
        if(!test(order,pg)){
            printf("CONTRA n=%d intentos=%ld orden:",n,count);
            for(int q:order)printf(" %d",q);printf("\n");return true;
        }
        return false;
    };
    if(argc>2 && strcmp(argv[2],"parcial")==0){
        int veces=argc>3?atoi(argv[3]):200;
        for(int rk=4;rk<=n;rk++){
            rankprefix=(1<<rk)-1;int ok=0;
            for(int t=0;t<veces;t++){
                std::shuffle(before.begin(),before.end(),rng);
                vector<int> o(before.begin(),before.begin()+n);
                ok+=test(o,pg);
            }
            printf("prefijo %d: %d de %d órdenes al azar admiten pila dominante parcial\n",rk,ok,veces);fflush(stdout);
        }
        return 0;
    }
    if(argc>2 && strcmp(argv[2],"exhaustivo")==0){
        using Perm=std::array<int,13>;
        vector<Perm> aut;
        for(int matid=1;matid<19683;matid++){
            int j=matid;std::array<int,9> mat;
            for(int k=0;k<9;k++){mat[k]=j%3;j/=3;}
            if(*std::find_if(mat.begin(),mat.end(),[](int x){return x!=0;})!=1)continue;
            Perm perm;int mask=0;
            for(int k=0;k<13;k++){
                Vec y{};for(int r=0;r<3;r++)for(int q=0;q<3;q++)y[r]+=mat[3*r+q]*pts[k][q];
                for(auto& a:y)a%=3;
                auto it=std::find_if(y.begin(),y.end(),[](int x){return x!=0;});
                if(it==y.end())break;
                int inv=*it;for(auto &a:y)a=(a*inv)%3;
                perm[k]=std::find(pts.begin(),pts.end(),y)-pts.begin();
                mask|=1<<perm[k];
            }
            if(mask==8191)aut.push_back(perm);
        }
        if(aut.size()!=5616)return 1;
        vector<int> all(aut.size());std::iota(all.begin(),all.end(),0);
        vector<int> o;std::function<bool(int,const vector<int>&)> dfs;
        dfs=[&](int avail,const vector<int>& stabil){
            if((int)o.size()==n)return run(o);
            int rest=avail;
            while(rest){
                int v=__builtin_ctz(rest);
                vector<int> next;
                for(int g:stabil){
                    rest&=~(1<<aut[g][v]);
                    if(aut[g][v]==v)next.push_back(g);
                }
                o.push_back(v);
                if(dfs(avail^(1<<v),next))return true;
                o.pop_back();
            }
            return false;
        };
        if(!dfs(8191,all))printf("sin contra en ninguna restricción y orden n=%d, órbitas=%ld\n",n,count);
        return 0;
    }
    for(int S=0;S<(1<<13);S++)if(__builtin_popcount(S)==n && (!affine||S==0x1ff0)){
        vector<int> order;
        for(int q:before)if(S>>q&1)order.push_back(q);
        if(run(order))return 0;
    }
    for(int t=0;t<times;t++){
        if(affine){
            vector<int> o(9);std::iota(o.begin(),o.end(),4);std::shuffle(o.begin(),o.end(),rng);
            if(run(o))return 0;
        }else{
            std::shuffle(before.begin(),before.end(),rng);
            vector<int> o(before.begin(),before.begin()+n);
            if(run(o))return 0;
        }
    }
    printf("sin contra n=%d pruebas=%ld\n",n,count);
}
