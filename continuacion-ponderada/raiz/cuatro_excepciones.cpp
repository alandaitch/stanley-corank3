// Dos filas sobre un cubo de tres excepciones. Las comparaciones valen en todo un orden de pesos.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Key=array<int,11>;
using Word=int64_t;
constexpr Word mask=0x40404040;
bool le(Word a,Word b){return ((mask+b-a)&mask)==mask;}
map<Key,bool> memory;
bool local(int n,int sf,int sg,int triple,int flags,array<int,4> rank){
    // orden de clases locales p,q,r,s; pesos contados b,q,r,s.
    Key key{n,sf,sg,triple,flags,rank[0],rank[1],rank[2],rank[3],0,0};
    auto it=memory.find(key);if(it!=memory.end())return it->second;
    auto has=[&](int i,int j){return (flags>>(i*4+j))&1;};
    array<Word,4>w{};
    for(int i=0;i<4;i++)for(int j=0;j<=rank[i];j++)w[i]+=Word(1)<<(8*j);
    Word b=w[0],Q=w[1],R=w[2],S=w[3];
    auto baseCount=[&](int point,int first){int total=0;for(int j=first;j<4;j++)total+=has(point,j);return total;};
    int d0=baseCount(0,1),d1=baseCount(1,2);
    auto make=[&](int point,int start,int paired,int used){
        vector<Word> row;int cop=0;
        for(int j=start;j<4;j++){
            if((triple&(1<<point))&&(triple&(1<<j))){cop|=1<<j;continue;}
            row.push_back(w[j]+has(point,j)*b);
        }
        if(cop){Word a=0;for(int j=start;j<4;j++)if(cop&(1<<j))a+=w[j];row.push_back(a);}
        for(int j=0;j<paired;j++)row.push_back(2*b);
        for(int j=0;j<n-used-2*paired;j++)row.push_back(b);
        return row;
    };
    vector<Word> low=make(0,1,sf,d0);
    vector<int> interior(n-d1-2*sg,1);interior.insert(interior.end(),sg,2);
    vector<vector<Word>> checks;
    do{vector<Word> up{R+has(1,2)*b};
        for(int t:interior)up.push_back(up.back()+t*b);
        checks.push_back(up);
    }while(next_permutation(interior.begin(),interior.end()));
    sort(low.begin(),low.end());
    do{
        vector<Word> cuts;Word total=0;
        for(auto a:low){total+=a;cuts.push_back(total);}cuts.pop_back();
        for(auto& up:checks){bool works=true;
            for(auto x:up){
                bool found=false;for(auto y:cuts)if(le(x,y)&&le(y,x+Q)){found=true;break;}
                if(!found){works=false;break;}
            }
            if(works)return memory[key]=true;
        }
    }while(next_permutation(low.begin(),low.end()));
    return memory[key]=false;
}
int main(){
    long long checked=0,holes=0;
    for(int n:{4,5})for(int missing=-1;missing<4;missing++)for(int graph=0;graph<64;graph++){
        int trip=missing<0?0:15^(1<<missing);
        int f[4][4]={},edge=0;bool real=true;array<int,4> deg{};
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++,edge++)if(graph>>edge&1){
            if((trip>>i&1)&&(trip>>j&1))real=false;
            f[i][j]=f[j][i]=1;deg[i]++;deg[j]++;
        }
        if(!real)continue;
        for(int a=0;a*2+deg[0]<=n;a++)
        for(int b=a;b*2+deg[1]<=n;b++)
        for(int c=b;c*2+deg[2]<=n;c++)
        for(int d=c;d*2+deg[3]<=n;d++){
            array<int,4>count{a,b,c,d};array<int,5>mass{0,1,2,3,4};
            do{
                bool success=false;array<int,4>ord{0,1,2,3};
                do{auto [p,q,r,s]=ord;if(p>q)continue;
                    if(trip && !(trip>>p&1))continue;
                    int fg=0,tg=0;
                    for(int u=0;u<4;u++){
                        if(trip>>ord[u]&1)tg|=1<<u;
                        for(int v=u+1;v<4;v++)fg|=f[ord[u]][ord[v]]<<(4*u+v);
                    }
                    array<int,4>rank{mass[4],mass[q],mass[r],mass[s]};for(auto& v:rank)v-=v>mass[p];
                    if(local(n,count[p],count[q],tg,fg,rank)){success=true;break;}
                }while(next_permutation(ord.begin(),ord.end()));
                if(!success){
                    if(holes<16){
                       cout<<"hueco n "<<n<<" triple "<<trip<<" grafo "<<graph<<" pares ";
                       for(auto x:count)cout<<x;cout<<" orden ";for(auto x:mass)cout<<x;cout<<endl;
                    }
                    holes++;
                }
                checked++;
            }while(next_permutation(mass.begin(),mass.end()));
        }
    }
    cout<<"perfiles "<<checked<<" consultas distintas "<<memory.size()<<" sin cubo "<<holes<<endl;
    assert(checked==177000 && holes==0);
}
