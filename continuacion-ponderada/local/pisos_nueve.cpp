// Control independiente de C. Examina todas las permutaciones de cada fila.
// Sólo impone contenciones necesarias. Un resultado negativo es concluyente.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using A4=array<int,4>;
using A5=array<int,5>;
using A3=array<int,3>;
struct Form{
    A3 cuts;
    int cap[2];
};
struct Check{
    A5 centers{1,2,3,4,0},points{2,1,1,1,1},total{},axis{};
    A4 anchors;
    array<A3,6> shift{};
    vector<Form> rows[5];
    int klass[5][5]={{-1,0,0,2,1},{0,-1,0,1,2},{0,0,-1,3,3},
                      {2,1,3,-1,3},{1,2,3,3,-1}};
    int trials=0; int failures[4]={};
    Check(A4 w):anchors(w){
        for(int i=0;i<5;i++){
            A4 groups=w;
            for(int t=i+1;t<5;t++)groups[klass[centers[i]][centers[t]]]+=points[centers[t]];
            total[i]=accumulate(groups.begin(),groups.end(),0);
            sort(groups.begin(),groups.end());
            do{
                Form f;
                partial_sum(groups.begin(),groups.end()-1,f.cuts.begin());
                f.cap[0]=total[i]-groups[0];f.cap[1]=total[i]-groups[3];
                rows[i].push_back(f);
            }while(next_permutation(groups.begin(),groups.end()));
        }
    }
    int transverse(int axis,int side)const{
        int list[2],n=0;for(int k=0;k<3;k++)if(k!=axis)list[n++]=k;
        return list[side];
    }
    bool contains(int s,int t,const Form& f,const Form& g)const{
        if(axis[s]==axis[t]){
            int x=transverse(axis[s],0),y=transverse(axis[s],1);
            int dx=shift[t][x]-shift[s+1][x],dy=shift[t][y]-shift[s+1][y];
            for(int b:g.cuts){
                bool held=false;
                for(int c:f.cuts)
                    if(c>=b+dy && total[s]-c>=total[t]-b+dx)held=true;
                if(!held)return false;
            }
        }else{
            int k=3-axis[s]-axis[t];
            int a=(k==transverse(axis[s],1)),b=(k==transverse(axis[t],1));
            if(f.cap[a]<g.cap[b]+shift[t][k]-shift[s+1][k])return false;
        }
        return true;
    }
    bool fits(){
        for(int s=0;s<5;s++){shift[s+1]=shift[s];shift[s+1][axis[s]]+=points[centers[s]];}
        using Bits=uint32_t;
        array<Bits,5> candidates{};
        for(int i=0;i<5;i++)candidates[i]=(Bits(1)<<rows[i].size())-1;
        Bits keep[5][24][5]={};
        for(int s=0;s<5;s++)for(int si=0;si<(int)rows[s].size();si++)for(int t=s+1;t<5;t++)
            for(int ti=0;ti<(int)rows[t].size();ti++)
                if(contains(s,t,rows[s][si],rows[t][ti]))keep[s][si][t]|=Bits(1)<<ti;
        auto pick=[&](auto&& rec,int i,array<Bits,5> active)->bool{
            if(i==5)return true;
            for(Bits d=active[i];d;d&=d-1){
                int j=__builtin_ctz(d);auto after=active;bool ok=true;
                for(int t=i+1;t<5;t++){after[t]&=keep[i][j][t];ok&=after[t]!=0;}
                if(ok && rec(rec,i+1,after))return true;
            }
            return false;
        };
        return pick(pick,0,candidates);
    }
    bool solve(int s=1,int used=1){
        if(s==5){trials++;bool ok=fits();if(!ok)failures[used]++;return ok;}
        for(int a=0;a<=min(used,2);a++){
            axis[s]=a;
            if(solve(s+1,max(used,a+1)))return true;
        }
        return false;
    }
};
int main(int argc,char** argv){
    if(argc==5){
        A4 p;for(int i=0;i<4;i++)p[i]=atoi(argv[i+1]);
        Check test(p);bool ok=test.solve();cout<<(ok?"SOBREVIVE":"IMPOSIBLE")<<" direcciones "
         <<test.trials<<" rechazados con 1,2,3 ejes "<<test.failures[1]<<" "<<test.failures[2]<<" "<<test.failures[3]<<"\n";
    }else{
        const int maxsum=argc>1?atoi(argv[1]):100;long long seen=0;
        // Este barrido conserva el orden A>C>B>D del contraejemplo.
        for(int sum=4;sum<=maxsum;sum++)
         for(int d=1;4*d<=sum;d++)
          for(int b=d;d+3*b<=sum;b++)
           for(int c=b;d+b+2*c<=sum;c++){
            int a=sum-d-b-c;A4 p{a,b,c,d};Check test(p);seen++;
            if(!test.solve()){
                cout<<"IMPOSIBLE pesos "<<a<<" "<<b<<" "<<c<<" "<<d<<" total "<<sum<<" ensayados "<<seen<<endl;return 0;
            }
           }
        cout<<"Sin fallo hasta suma "<<maxsum<<" analizados "<<seen<<endl;
    }
}
