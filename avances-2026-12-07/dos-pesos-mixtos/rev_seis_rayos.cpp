// Verificación independiente por inserción. Ningún humano revisó este texto.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <sstream>
#include <vector>
using namespace std;
using mask=bitset<120>;
const string examples[]={
  "467 379 025 126 489 034 017 578 068 569 135 238",
  "568 167 014 028 469 139 347 235 789 057",
  "468 379 035 026 234 149 578 569 047 289 125 167",
  "126 567 789 068 259 358 037 015 139 234 147 469",
  "129 359 038 567 137 789 468 025 047 016 234",
  "124 579 169 046 489 358 028 137 256 678 239 015",
  "159 034 789 126 025 137 567 469 068 248 239 358"
};
const int N=1024;
bool dom[N][N];
mask accepts[N][N];
int paired[120];
vector<string> orders;

void prepare(){
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
        dom[i][j]=true;
        for(int k=0;k<10;k++)if(__builtin_popcount(i>>k)>__builtin_popcount(j>>k))
            dom[i][j]=false;
    }
    for(int j=0;j<N;j++) accepts[j][0].set();
    string order="01234";
    do{
        int index=orders.size();
        orders.push_back(order);
        int C=0;
        for(int a=0;a<4;a++){
            int p=order[a]-'0';
            C|=(1<<p)|(1<<(9-p));
            for(int T=1;T<N;T++)if(dom[C][T])
                for(int P=T;P;P=(P-1)&T)if(dom[P][C])
                    accepts[T][P].set(index);
        }
    }while(next_permutation(order.begin(),order.end()));
    for(int i=0;i<120;i++){
        string x=orders[i];
        swap(x[0],x[1]);
        paired[i]=find(orders.begin(),orders.end(),x)-orders.begin();
        assert(paired[i]<120);
    }
}
struct record {
    int center;
    vector<int> cuts;
    mask ray;
};
mask run(string lines){
    int line[10][10]={};
    istringstream in(lines);
    string t;
    while(in>>t){
        assert(t[0]<t[1] && t[1]<t[2]);
        for(char c:t)for(char d:t)if(c!=d){
            int a=c-'0',b=d-'0';
            assert(!line[a][b] && a+b!=9);
            for(char e:t)if(c!=e && d!=e)line[a][b]=1<<(e-'0');
        }
    }
    // Cada T admite algunos órdenes globales. Un registro retiene solo
    // lo que necesita el próximo centro, más su conjunto de órdenes.
    vector<record> rows[N];
    mask reach[N];
    for(int T=1;T<N;T++){
        if(__builtin_popcount(T)<=2){ reach[T].set(); continue; }
        for(int g=0;g<10;g++)if((T>>g)&1){
            int U=T^(1<<g);
            if(reach[U].none())continue;
            vector<int> blocks;
            for(int R=U;R;){
                int j=__builtin_ctz(R);
                int b=(1<<j)|(R&line[g][j]);
                blocks.push_back(b);
                R^=b;
            }
            sort(blocks.begin(),blocks.end());
            do{
                int P=U^blocks.back();
                mask possibles=accepts[U][P]&reach[U];
                if(possibles.none())continue;
                vector<int> V;
                int acc=0;
                for(int b:blocks){
                    acc|=b;
                    if(acc!=U)V.push_back(acc);
                }
                mask valid;
                if(__builtin_popcount(U)==2)valid=possibles;
                for(const record& r:rows[U]){
                    if((r.ray&possibles&~valid).none())continue;
                    // Los límites aumentan. Basta el primer corte que
                    // domina a A y comprobar su cota superior.
                    size_t j=0;
                    bool ok=true;
                    for(int A:r.cuts){
                        while(j<V.size() && !dom[A][V[j]])j++;
                        if(j==V.size() || !dom[V[j]][A|(1<<r.center)]){
                            ok=false;break;
                        }
                    }
                    if(!ok)continue;
                    valid|=r.ray&possibles;
                    if(valid==possibles)break;
                }
                if(valid.any()){
                    rows[T].push_back({g,V,valid});
                    reach[T]|=valid;
                }
            }while(next_permutation(blocks.begin(),blocks.end()));
        }
    }
    return reach[N-1];
}
int main(){
    prepare();
    mask surv, pairs;
    surv.set();pairs.set();
    for(int g=0;g<7;g++){
        mask r=run(examples[g]), other;
        for(int i=0;i<120;i++)other[i]=r[paired[i]];
        cout<<"Sistema "<<g+1<<" excluidos "<<120-r.count()<<" nuevos "<<(surv&~r).count()
            <<" pares nuevos "<<(pairs&~(r|other)).count()/2<<" admitidos "<<r<<endl;
        surv&=r;
        pairs&=r|other;
        if(g==5){
            assert(surv.none() && pairs.count()==2);
            for(int i=0;i<120;i++)if(pairs[i])cout<<"Queda "<<orders[i]<<endl;
        }
    }
    assert(pairs.none());
}
