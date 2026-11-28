// Cobro por niveles descendentes. Los prefijos inferiores se verifican al conocer su demanda.
#include <algorithm>
#include <array>
#include <cassert>
#include <climits>
#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
using namespace std;
using I=long long;
using Word=unsigned __int128;
int J,k,K,e,col;
I leaves=0,bad=0,nodes=0,cases=0;
int fiscal=0,step[20],sz[20],lim[20][12];
int highest(Word x){assert(x);auto hi=static_cast<unsigned long long>(x>>64);return hi?127-__builtin_clzll(hi):63-__builtin_clzll(static_cast<unsigned long long>(x));}
int lowest(Word x){assert(x);auto lo=static_cast<unsigned long long>(x);return lo?__builtin_ctzll(lo):64+__builtin_ctzll(static_cast<unsigned long long>(x>>64));}
struct State{
    Word board{};
    array<int,20> paid{},end{},offers{};
    array<Word,21> removed{};
    int h=0;
    bool ok=true,open=false;
    bool start(int lev){
        h=lev;open=true;Word slots=board;removed[0]=slots;
        for(int t=0;t<=h;t++){
            if(!slots){ok=false;return false;}
            int v=highest(slots);
            if(t==h)for(int u=1;u<=h;u++)offers[u]=min(k,min(k,v+1)+h-u);
            slots^=Word(1)<<v;removed[t+1]=slots;
        }
        return true;
    }
    bool consume(int prefix,int levelone=0){
        if(prefix){for(int u=1;u<=prefix;u++){paid[u]+=offers[u];end[u]=offers[u];}}
        else end[1]=levelone;
        Word rem=prefix?removed[prefix+1]:board;
        for(int u=max(1,prefix+1);u<=h;u++){
            int z=end[u];
            if(z<1||(u>1 && z>=end[u-1] && !(z==k&&end[u-1]==k))){ok=false;return false;}
            for(int v=0;v<1+(u==1);v++){
                Word eligible=(~Word(0)<<(z-1))&rem;
                if(!eligible){ok=false;return false;}
                rem^=Word(1)<<lowest(eligible);
            }
        }
        board=rem;open=false;
        return true;
    }
    void descend(int lev,int need){
        if(!ok)return;
        int balance=need-paid[lev];if(balance<0){ok=false;return;}
        while(true){
            if(!open){
                if(!balance)return;
                if(!start(lev))return;
            }
            if(balance<offers[lev]){
                if(!balance){ok=false;return;}
                end[lev]=balance;
                if(lev==1)consume(0,balance);
                return;
            }
            balance-=offers[lev];
            if(!consume(lev))return;
            if(lev==1){
                // Cada pareja financia hasta su menor capacidad.
                while(balance>0){
                    if(!board){ok=false;return;}
                    board^=Word(1)<<highest(board);
                    if(!board){ok=false;return;}
                    int slot=highest(board);balance-=min(k,1+slot);board^=Word(1)<<slot;
                }
                return;
            }
        }
    }
};
void visit(int m,int area,int top,int lin,int nlo,int nhi,int rlo,int rhi,const State& before){
    nodes++;auto b=lim[m];
    if(area<b[6]||area>b[7])return;
    nlo=max({nlo,b[2]+top,top+(area+step[m]-1)/step[m]});
    nhi=min({nhi,b[3]+top,top+area/2});if(nlo>nhi)return;
    rlo=max({rlo,b[4]+lin,lin+(2*area+m)/(m+1)});
    rhi=min({rhi,b[5]+lin,lin+area/2});if(rlo>rhi)return;
    int R=lin-(m-3)*top;
    int lo=max({b[0],b[8]-top,b[10]-R,int(m==J+2),0});
    int hi=min({b[1],b[9]-top,b[11]-R,area/step[m]});
    if(m==3){
        if(area%2)return;
        int v=area/2;if(v<lo||v>hi||v+top<nlo||v+top>nhi||v+lin<rlo||v+lin>rhi)return;
        leaves++;State report=before;report.descend(1,R+v);
        if(!report.ok){bad++;if(bad<=fiscal){
          cout<<"f "<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<col<<" "<<v;
          for(int z=4;z<=J+2;z++)cout<<" "<<sz[z];cout<<"\n";
        }}return;
    }
    for(int v=lo;v<=hi;v++){
        int next=area-v*step[m];if(next<lim[m-1][6]||next>lim[m-1][7])continue;
        State after=before;after.descend(m-2,R+v);sz[m]=v;
        visit(m-1,next,top+v,lin+(m-2)*v,nlo,nhi,rlo,rhi,after);
    }
}
int main(int argc,char**argv){
 assert(argc>=3);ifstream in(argv[1]);assert(in);fiscal=atoi(argv[2]);
 int from=argc>3?atoi(argv[3]):1,to=argc>4?atoi(argv[4]):INT_MAX;
 for(int m=3;m<20;m++)step[m]=m*(m-1)/2-1;
 string line;while(getline(in,line)){
    istringstream s(line);if(!(s>>J>>k>>K>>e>>col))continue;
    cases++;if(cases<from||cases>to)continue;
    assert(k+K-1<128);
    for(int m=3;m<=J+2;m++)for(int &v:lim[m])s>>v;
    assert(s);
    State initial;initial.board=(Word(1)<<(K+k-1))-1;
    auto was=leaves,missing=bad;
    visit(J+2,k*K+k*(k-1)/2-e+1-col,0,0,0,INT_MAX/2,0,INT_MAX/2,initial);
    cerr<<cases<<" "<<k<<" "<<e<<" perfiles "<<leaves-was<<" pendientes "<<bad-missing<<"\n";
 }
 cerr<<"nodos "<<nodes<<" histogramas "<<leaves<<" sin cobro "<<bad<<"\n";
}
