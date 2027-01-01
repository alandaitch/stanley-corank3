// Control de FODX con búsqueda hacia atrás por cada terminal.
// C++17. Las aserciones verifican los resultados previstos.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <set>
#include <vector>

using namespace std;
using Row = array<int,8>;
using Mask = uint32_t;
using Family = array<int,7>;
constexpr Mask anyOrder = (1u<<24)-1;
array<Row,105> matchings;
array<uint64_t,105> support;
array<array<Row,24>,105> rows;
array<array<Mask,2>,105> starts;
Mask pred[3][105][105][24]; // variante, fila nueva, antigua, orden nuevo
int totals[8], absent[8][22], worst[8], trials;
array<set<Family>,2> failures;

// Una fila es una permutación de ocho cifras, de dos en dos crecientes.
// Resulta una transición si los índices ordenados de cada corte se intercalan.
bool interlace(const Row& oldRow, const Row& newRow) {
    for(int n : {2,4,6}) {
        Row a=oldRow, b=newRow;
        sort(a.begin(),a.begin()+n);
        sort(b.begin(),b.begin()+n);
        for(int k=0;k<n;++k) {
            if(b[k]>a[k] || (k+1<n && a[k]>b[k+1])) return false;
        }
    }
    return true;
}

int positionOf(const Row& r,int point) {
    return (find(r.begin(),r.end(),point)-r.begin())/2;
}

void prepare() {
    Row p{0,1,2,3,4,5,6,7};
    int count=0;
    do {
        bool keep=true;
        for(int i=0;i<8;i+=2)
            if(p[i]>p[i+1] || (i && p[i]<p[i-2])) keep=false;
        if(keep) matchings[count++]=p;
    } while(next_permutation(p.begin(),p.end()));
    assert(count==105);
    for(int i=0;i<105;++i) {
        const Row& m=matchings[i];
        for(int j=0;j<8;j+=2) support[i]|=uint64_t(1)<<(8*m[j]+m[j+1]);
        array<int,4> order{0,1,2,3};
        int k=0;
        do {
            Row& r=rows[i][k];
            for(int j=0;j<8;++j) r[j]=m[2*order[j/2]+(j%2)];
            for(int s=0;s<2;++s) if(positionOf(r,s)==3) starts[i][s]|=(1u<<k);
            ++k;
        } while(next_permutation(order.begin(),order.end()));
        assert(k==24);
    }
    for(int i=0;i<105;++i) for(int j=0;j<105;++j) {
        if(support[i]&support[j]) continue;
        for(int x=0;x<24;++x) for(int y=0;y<24;++y) {
            const Row& oldRow=rows[i][x];
            const Row& newRow=rows[j][y];
            if(!interlace(oldRow,newRow)) continue;
            ++trials;
            pred[0][j][i][y]|=1u<<x;
            for(int v=1;v<=2;++v) {
                int a=(v==1?0:7);
                if(positionOf(oldRow,a)==positionOf(newRow,a)) pred[v][j][i][y]|=1u<<x;
            }
        }
    }
}

Mask previous(Mask newer,const Mask* back) {
    Mask answer=0;
    while(newer) {
        answer|=back[__builtin_ctz(newer)];
        newer&=newer-1;
    }
    return answer;
}

int missing(const Family& F,int n,int variant) {
    const int full=(1<<n)-1;
    // terminal[subset][start] contiene los finales posibles, en índices de F.
    unsigned terminal[128][2]={};
    for(int end=0;end<n;++end) {
        // dp[subset][i] contiene los órdenes de la primera fila i, final fijado.
        Mask dp[128][7]={};
        dp[1<<end][end]=anyOrder;
        for(int subset=1<<end;subset<full;++subset) {
            if(!(subset&(1<<end))) continue;
            for(int members=subset;members;members&=members-1) {
                int i=__builtin_ctz(members), d=F[i];
                Mask newer=dp[subset][i];
                if(!newer) continue;
                for(int s=0;s<2;++s)
                    if(starts[d][s]&newer) terminal[subset][s]|=1u<<end;
                int rest=full^subset;
                if(!(rest&(rest-1))) continue;
                for(int outside=rest;outside;outside&=outside-1) {
                    int j=__builtin_ctz(outside);
                    dp[subset|(1<<j)][j]|=previous(newer,pred[variant][d][F[j]]);
                }
            }
        }
    }
    unsigned together[7]={};
    for(int left=1;left<full;++left) {
        unsigned first=terminal[left][0],second=terminal[full^left][1];
        if(variant && first && second) return 0;
        for(unsigned mask=first;mask;mask&=mask-1) together[__builtin_ctz(mask)]|=second;
        for(unsigned mask=second;mask;mask&=mask-1) together[__builtin_ctz(mask)]|=first;
    }
    int absentPairs=0;
    for(int i=0;i<n;++i) {
        int ungood=n-1-__builtin_popcount(together[i]);
        absentPairs+=ungood;
        if(!variant) worst[n]=max(worst[n],ungood);
    }
    assert(!(absentPairs%2));
    return absentPairs/2;
}

void verify(Family F,int n) {
    ++totals[n];
    for(int v=0;v<3;++v) {
        int c=missing(F,n,v);
        if(!v) ++absent[n][c];
        else if(c>0) {
            assert(n==7);
            failures[v-1].insert(F);
        }
    }
}

void extend(Family F,int n,uint64_t covered) {
    if(n>=5) verify(F,n);
    if(n==7) return;
    for(int j=(n?F[n-1]+1:0);j<105;++j) {
        if(covered&support[j]) continue;
        F[n]=j;
        extend(F,n+1,covered|support[j]);
    }
}

int main() {
    prepare();
    printf("Transiciones ordenadas %d\n",trials);
    extend({},0,0);
    constexpr int exp[3][3]={{137531,61,0},{43452,224,4},{6004,220,16}};
    for(int i=5;i<=7;++i) {
        int sum=0;
        printf("%d centros, %d familias, ausencias 0/1/2",i,totals[i]);
        for(int j=0;j<3;++j) {
            assert(absent[i][j]==exp[i-5][j]);
            printf(" %d",absent[i][j]);
            sum+=absent[i][j];
        }
        assert(sum==totals[i] && worst[i]<=2);
        printf(", máximo por centro %d\n",worst[i]);
    }
    for(int v=0;v<2;++v) for(const auto &F:failures[v]) {
        printf("Fallo de fijar %d:",v?7:0);
        for(int x:F) printf(" %d",x);
        printf("\n");
    }
    const set<Family> fixed0{{1,15,32,53,74,82,103},{13,22,44,55,66,75,93},{14,17,36,59,62,81,104}};
    const set<Family> fixed7{{10,29,31,50,66,85,104}};
    assert(failures[0]==fixed0 && failures[1]==fixed7);
}
