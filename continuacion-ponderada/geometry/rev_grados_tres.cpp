// Cotas necesarias en el lápiz de cada unidad. Enumera intersecciones unitarias y dobles.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <tuple>
using namespace std;
using Arr=array<int,8>;
int bc(int m){return __builtin_popcount(m);}
int pairs(int m){return m*(m-1)/2;}

bool possible(int J,int k,int K,int e,int H,int extra,int limitA=-1){
    int N=k+K-6,second=J+2;
    if((e==0)!=(H==0))return false;
    for(int D=0;D<8;D++)for(int F=0;F<8;F++){
        if(limitA>=0 && D!=((1<<limitA)-1))continue;
        if(bc(D&F)>1)continue;
        Arr sizes{},dbl{};
        int n=2;
        sizes[0]=K-2*bc(D);sizes[1]=second-2*bc(F);
        if((!D && H!=K)||(!F && H<second)||(D && H>second))continue;
        dbl[0]=D;dbl[1]=F;
        if(D && F && H){sizes[2]=H;n++;}
        bool small=false;
        for(int i=0;i<n;i++)if(sizes[i]<0 || sizes[i]+bc(dbl[i])<2)small=true;
        if(small)continue;
        // Con dos o tres rectas hay tres pares de intersección y, opcionalmente, una triple.
        // Una intersección triple se enumera directamente, sin añadir sus tres pares.
        for(int kind=0;kind<(n==3?9:2);kind++){
            Arr pop{};
            if(kind==8)pop[7]=1;
            else{pop[3]=kind&1;pop[5]=(kind>>1)&1;pop[6]=(kind>>2)&1;}
            bool ok=true;
            for(int s=0;s<(1<<n);s++)if(pop[s]){
                int old=0;
                for(int i=0;i<n;i++)if(s&(1<<i)){
                    if(dbl[i]&old)ok=false;
                    old|=dbl[i];
                }
            }
            if(!ok)continue;
            for(int i=0;i<n;i++){
                int rem=sizes[i];
                for(int s=0;s<(1<<n);s++)if(bc(s)>=2 && (s&(1<<i)))rem-=pop[s];
                pop[1<<i]=rem;
            }
            pop[0]=N;
            for(int s=1;s<(1<<n);s++)pop[0]-=pop[s];
            if(*min_element(pop.begin(),pop.end())<0)continue;
            if(extra>=2)for(int i=0;i<n;i++)for(int j=0;j<i;j++){
                int both=0;
                for(int s=1;s<(1<<n);s++)if((s&(1<<i))&&(s&(1<<j)))both+=pop[s];
                int a=sizes[i]-both,b=sizes[j]-both;
                int loss=(3-bc(dbl[i]|dbl[j]))*min(a,b);
                int different=a*b-loss+(!dbl[i])+(!dbl[j]);
                if(different>e)ok=false;
            }
            if(!ok)continue;
            int inc=0,meet=0;
            Arr loads{};
            for(int s=0;s<(1<<n);s++)if(pop[s]){
                int compulsory=0,partners=0,used=0,distinct=0;
                for(int i=0;i<n;i++){
                    if(s&(1<<i)){
                        partners+=sizes[i]-1;
                        used|=dbl[i];
                        compulsory+=dbl[i]==0;
                    }else distinct=max(distinct,sizes[i]+bc(dbl[i])-3);
                }
                int uncovered=max(0,N-1-partners-(3-bc(used))*(J-1));
                if(H<=1 && uncovered){ok=false;break;}
                int pure=compulsory+(uncovered?(uncovered+H-2)/(H-1):0);
                pure=max(pure,distinct);
                if(pure>e){ok=false;break;}
                inc+=pop[s]*pure;meet+=pop[s]*pairs(pure);
                for(int i=0;i<n;i++)if(s&(1<<i))loads[i]+=pop[s]*pure;
            }
            if(ok && extra)for(int i=0;i<n;i++){
                if(loads[i]>e+(!dbl[i])*(sizes[i]-1))ok=false;
            }
            if(ok && inc<=(e?H+(e-1)*min(H,second):0) && meet<=pairs(e))return true;
        }
    }
    return false;
}

int main(int argc,char**argv){
    assert(argc==2 || argc==3);
    ifstream in(argv[1]);assert(in);
    if(argc==3){
        int J,k,K,e,H,m,qty=0,flags=0,lost=0,diff=0;
        while(in>>J>>k>>K>>e>>H>>m){
            int computed=0;
            for(int a=0;a<=3;a++)if(possible(J,k,K,e,H,2,a))computed|=1<<a;
            if(computed!=m){
                if(diff<12)cerr<<"diferencia "<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<H<<" "<<m<<" "<<computed<<"\n";
                diff++;
            }
            qty++;flags+=bc(computed);lost+=computed==0;
        }
        assert(!diff);
        cout<<qty<<" máscaras idénticas, "<<flags<<" etiquetas admitidas, "<<lost<<" tuplas descartadas\n";
        return 0;
    }
    int cnt[30][4]{},mx[30][4]{};
    string line;
    while(getline(in,line)){
        char c;int J,k,K,e,H;
        istringstream ss(line);
        if(!(ss>>c>>J>>k>>K>>e>>H)||c!='r'||J<10)continue;
        for(int level=0;level<4;level++){
            if(level && !possible(J,k,K,e,H,level-1))continue;
            cnt[J][level]++;mx[J][level]=max(mx[J][level],k+K-6);
        }
    }
    for(int j=10;j<30;j++)if(cnt[j][0]){
        cout<<"J "<<j<<", tuplas y máximos";
        for(int i=0;i<4;i++)cout<<" "<<cnt[j][i]<<"/"<<mx[j][i];
        cout<<"\n";
    }
}
