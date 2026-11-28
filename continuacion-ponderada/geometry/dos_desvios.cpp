// ¿Admite cada terna de emparejamientos un núcleo con primer peso b y último al menos b?
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using V=vector<int>;
int main(int argc,char**argv){
    int low=argc>1?stoi(argv[1]):4,high=argc>2?stoi(argv[2]):5;
    int tested=0,bad=0;
    for(int t=low;t<=high;t++)for(int a:{2,6}){ // b=8; a/b=1/4,3/4.
        set<int> walls{a,8*(t+3)};
        for(int k=-t;k<=t;k++)for(int s:{-1,0,1})if(8*k+s*a>a)walls.insert(8*k+s*a);
        V sortw(walls.begin(),walls.end());
        for(int gap=1;gap<(int)sortw.size();gap++){
            int c=(sortw[gap]+sortw[gap-1])/2;const int b=8;int W=t*b+a+c;
            vector<V> types;vector<bool> link;vector<array<int,4>> sig;
            for(int z=0;z<2;z++)for(int u=0;u<=1-z;u++)for(int v=0;v<=1-z;v++)for(int n=0;2*n+u+v<=t;n++){
                V g(n,2*b);g.insert(g.end(),t-u-v-2*n,b);
                if(z)g.push_back(a+c);else{g.push_back(a+u*b);g.push_back(c+v*b);}
                types.push_back(g);link.push_back(z);sig.push_back({z,u,v,n});
            }
            vector<array<int,3>> cand;
            for(int u=0;u<(int)types.size();u++)for(int v=u;v<(int)types.size();v++)for(int q=v;q<(int)types.size();q++){
                if((int)link[u]+(int)link[v]+(int)link[q]>1)continue;
                if(t<=3 && (sig[u][1]+sig[v][1]+sig[q][1]>t || sig[u][2]+sig[v][2]+sig[q][2]>t ||
                             sig[u][3]+sig[v][3]+sig[q][3]>t*(t-1)/2))continue;
                cand.push_back({u,v,q});
            }
            tested+=cand.size();
            V seq(t,b);seq.push_back(a);seq.push_back(c);sort(seq.begin(),seq.end());
            do{
                if(t>=4 && (seq[0]!=b || seq.back()<b))continue;
                int m=seq.size();V P;int z=0;for(int x:seq){z+=x;P.push_back(z);}
                vector<unsigned> ans(types.size());
                for(int ix=0;ix<(int)types.size();ix++){
                    V g=types[ix];sort(g.begin(),g.end());
                    do{
                        V cuts;int total=0;for(int x:g){total+=x;if(total<W)cuts.push_back(total);}
                        for(int block=0;block<3;block++){
                            if(ans[ix]&(1u<<block))continue;
                            bool ok=true;
                            for(int i=0;i+2<m;i++){
                                int l=block==2?W-P[m-i-2]:P[i];
                                int h=block==2?l+seq[0]:block==1?l+seq.back():P[i+1];
                                auto it=lower_bound(cuts.begin(),cuts.end(),l);
                                if(it==cuts.end()||*it>h){ok=false;break;}
                            }
                            if(ok && block==0 && argc>3){
                                ok=any_of(cuts.begin(),cuts.end(),[&](int c){return find(P.begin(),P.end()-1,c)!=P.end()-1;});
                            }
                            if(ok)ans[ix]|=1u<<block;
                        }
                        if(ans[ix]==7)break;
                    }while(next_permutation(g.begin(),g.end()));
                }
                cand.erase(remove_if(cand.begin(),cand.end(),[&](auto g){
                    do{if((ans[g[0]]&1)&&(ans[g[1]]&2)&&(ans[g[2]]&4))return true;}
                    while(next_permutation(g.begin(),g.end()));
                    return false;
                }),cand.end());
                if(cand.empty())break;
            }while(next_permutation(seq.begin(),seq.end()));
            if(!cand.empty()){
                bad+=cand.size();
                if(bad<30){cerr<<"hueco t="<<t<<" pesos "<<a<<" "<<b<<" "<<c<<" pendientes "<<cand.size()<<" primero ";
                for(int ix:cand[0]){auto s=sig[ix];cerr<<"("<<s[0]<<s[1]<<s[2]<<s[3]<<") ";}cerr<<endl;}
            }
        }
    }
    cout<<"perfiles y cámaras "<<tested<<" sin testigo "<<bad<<endl;return bad!=0;
}
