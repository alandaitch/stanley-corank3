// SAT sobre las esquinas de cada piso. Las comparaciones usan sus coordenadas numéricas.
#include <z3++.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
constexpr int A=7,ALL=127;
using Point=array<int,3>;
using Cuts=array<int,128>;
vector<int> lines3;
array<Cuts,7> peso;
array<int,7> dir;
z3::context ctx;
int pos=0,neg=0;
array<vector<z3::expr>,7> choose;
vector<z3::expr> base;
array<array<int,2>,3> other={{{1,2},{0,2},{0,1}}};
void setup(int scale){
    lines3.push_back(ALL<<7);
    for(int i=0;i<7;i++)lines3.push_back((1<<(7+i))|(1<<i)|(1<<((i+1)%7))|(1<<((i+3)%7)));
    for(int i=0;i<14;i++)for(int j=0;j<i;j++){
        int pair=(1<<i)|(1<<j),nlines=0;
        for(int L:lines3)nlines+=((L&pair)==pair);
        assert(nlines<=1);if(!nlines)lines3.push_back(pair);
    }
    for(int t=0;t<7;t++){
        int unused=0x3fff&~((1<<(t+1))-1),seen=0;
        for(int L:lines3)if(L>>t&1){
            int g=L&unused;if(!g)continue;
            int a=g>>7;
            assert(__builtin_popcount(a)==1 && !(a&seen));seen|=a;
            peso[t][a]=(scale>0 ? scale*a : 1)+__builtin_popcount(g&ALL);
        }
        assert(seen==ALL);
        for(int u=1;u<=ALL;u++)if(u&(u-1))peso[t][u]=peso[t][u&(u-1)]+peso[t][u&-u];
        for(int mask=0;mask<=ALL;mask++){
            auto name="X"+to_string(t)+"_"+to_string(mask);
            choose[t].push_back(ctx.bool_const(name.c_str()));
        }
        for(int j=1;j<7;j++){
            z3::expr_vector at(ctx);
            for(int mask=1;mask<ALL;mask++)if(__builtin_popcount(mask)==j){
                at.push_back(choose[t][mask]);
                if(j>=2){
                    z3::expr_vector pre(ctx);
                    for(int bit=1;bit<128;bit*=2)if(mask&bit)pre.push_back(choose[t][mask^bit]);
                    base.push_back(z3::implies(choose[t][mask],z3::mk_or(pre)));
                }
            }
            base.push_back(z3::mk_or(at));base.push_back(z3::atmost(at,1));
        }
    }
}
bool test(){
    z3::solver sol(ctx,"QF_FD");for(const auto& v:base)sol.add(v);
    for(int i=0;i<6;i++){
        Point shift{};
        const auto axes=other[dir[i]];
        // La proyección inferior requiere algún vértice propio que la domine.
        for(int j=i+1;j<7;j++){
            auto later=other[dir[j]];
            for(int v=1;v<ALL;v++){
                Point pt=shift;pt[later[0]]+=peso[j][ALL]-peso[j][v]-1;pt[later[1]]+=peso[j][v]-1;
                int min_cut=pt[axes[1]]+1, max_cut=peso[i][ALL]-1-pt[axes[0]];
                z3::expr_vector cover(ctx);
                for(int u=1;u<ALL;u++)
                    if(min_cut<=peso[i][u]&&peso[i][u]<=max_cut)cover.push_back(choose[i][u]);
                sol.add(z3::implies(choose[j][v],z3::mk_or(cover)));
            }
            shift[dir[j]]++;
        }
    }
    auto result=sol.check();assert(result!=z3::unknown);return result==z3::sat;
}
void go(int i,int hi){
    if(i==7){if(test()){pos++;}else neg++;if((pos+neg)%50==0)cerr<<"patrones "<<pos+neg<<" soluciones "<<pos<<endl;return;}
    for(int d=0;d<=min(2,hi+1);d++){dir[i]=d;go(i+1,max(hi,d));}
}
int main(int argc,char**argv){
    int s=argc>1?stoi(argv[1]):8;setup(s);
    if(argc>2){
        string w=argv[2];assert(w.size()==7);
        for(int i=0;i<7;i++)dir[i]=w[i]-'0';
        cout<<(test()?"SAT":"UNSAT")<<" para "<<w<<endl;return 0;
    }
    go(1,0);cout<<"Pesos ancla "<<s<<" por potencias de dos; patrones SAT "<<pos<<" UNSAT "<<neg<<endl;
}
