// Enumera demandas por la identidad de área, sin suponer realizable cada histograma.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <vector>
using namespace std;
using I=long long;
int choose2(int x){return x*(x-1)/2;}
int J,k,K,e,col;
array<int,20> countMass{};
I hists=0,bad=0,states=0,remaining=0;
int fiscal=0;
bool Dworks(){
    array<int,256> rows{};int num=K+k-1;
    for(int i=0;i<num;i++)rows[i]=min(k,i+1);
    array<int,20> R{};
    for(int i=1;i<=J;i++)for(int m=i+2;m<=J+2;m++)R[i-1]+=(m-i-1)*countMass[m];
    int h=J;
    while(h){
        if(!R[h-1]){--h;continue;}
        if(num<=h)return false;
        int q=0;int f=rows[num-1-h];
        array<int,20> pay{};
        for(;q<h;q++){int u=min(k,f+h-1-q);if(R[q]<u)break;pay[q]=u;}
        for(int i=q;i<h;i++)pay[i]=R[i];
        for(int i=0;i<h;i++){
            if(pay[i]<1||pay[i]>rows[num-i-2])return false;
            if(i&&pay[i-1]<=pay[i]&&!(pay[i-1]==k&&pay[i]==k))return false;
        }
        if(q)num-=q+1;
        for(int i=q;i<h;i++)for(int t=0;t<1+(i==0);t++){
            auto it=lower_bound(rows.begin(),rows.begin()+num,pay[i]);
            if(it==rows.begin()+num)return false;
            move(it+1,rows.begin()+num,it);num--;
        }
        for(int i=0;i<q;i++)R[i]-=pay[i];
        h=q;
    }
    return true;
}
void search(int m,int area){
    if(m==3){
        if(area%2)return;
        countMass[3]=area/2;hists++;
        if(!Dworks()){
           bad++;if(bad<=fiscal){
               cout<<"f "<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<col;
               for(int j=3;j<=J+2;j++)cout<<" "<<countMass[j];cout<<"\n";
           }
        }
        return;
    }
    int cost=choose2(m)-1;
    for(int q=(m==J+2);q<=area/cost;q++){countMass[m]=q;search(m-1,area-q*cost);}
}
int main(int argc,char**argv){
    assert(argc>=4);ifstream f(argv[1]);assert(f);J=atoi(argv[2]);fiscal=atoi(argv[3]);
    string line;set<array<int,4>> seen;
    while(getline(f,line)){
        istringstream s(line);string tag;int j,H;s>>tag>>j>>k>>K>>e>>H;
        if(tag!="r"||j!=J)continue;
        for(col=0;col<=1;col++)if(seen.insert({k,K,e,col}).second){
           states++;search(J+2,K*k+choose2(k)-e+1-col);
        }
    }
    cerr<<"J "<<J<<" estados "<<states<<" histogramas "<<hists<<" sin cadenas D "<<bad<<"\n";
    return 0;
}
