// g++ -std=c++17 -O3 modulos_dos_colores.cpp -o /tmp/modulos && /tmp/modulos
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct Row {int transversal,pairsB; vector<int> cuts;};
struct Ratio {int b,c;};
bool earlier(Ratio x,Ratio y){return x.b*y.c<y.b*x.c;}
vector<Row> rows(int k,int m,int B,int C){
    vector<Row> out;
    const int M=B+C,r=max(0,2*((min(k,m)-1)/2));
    for(int t=0;t<=min(k,m);t++){
        for(int sb=0;2*sb<=k-t;sb++)for(int sc=0;2*sc<=m-t;sc++){
            vector<int> parts;
            int e=min(r,t-t%2),n=(r-e)/2,rb=min(n,sb),rc=min(n,sc);
            auto push=[&](int copies,int w){parts.insert(parts.end(),copies,w);};
            push(e,M);
            for(int i=0;i<n;i++){
                if(i<rc)push(1,2*C);else push(2,C);
                if(i<rb)push(1,2*B);else push(2,B);
            }
            int h=t-e, b=k-r-h, c=m-r-h, pc=sc-rc, pb=sb-rb;
            int doubles=min(pc,(2-h)/2), singles=min(c-2*pc,2-h-2*doubles);
            if(singles+2*doubles<2-h && doubles<pc)doubles++;
            push(singles,C);push(doubles,2*C);push(h,M);
            push(pb,2*B);push(b-2*pb,B);
            push(c-2*pc-singles,C);push(pc-doubles,2*C);
            partial_sum(parts.begin(),parts.end(),parts.begin());
            if(k+m){assert(parts.back()==k*B+m*C);parts.pop_back();}
            out.push_back({t,sb,parts});
        }
    }
    return out;
}
bool window(const vector<int>&old,const vector<int>&now,int B){
    size_t j=0;
    for(int x:now){while(j<old.size() && old[j]<x)j++;if(j==old.size()||old[j]>x+B)return false;}
    return true;
}
int main(){
    const int cap=16;
    vector<Ratio> limits;
    for(int b=1;b<=cap+1;b++)for(int c=1;c<=b;c++)if(gcd(b,c)==1)limits.push_back({b,c});
    sort(limits.begin(),limits.end(),earlier);
    vector<Ratio> samples=limits;
    for(size_t i=1;i<limits.size();i++)samples.push_back({limits[i].b+limits[i-1].b,limits[i].c+limits[i-1].c});
    samples.push_back({cap+2,1});
    uint64_t checked=0,bridges=0,evenRows=0,softStart=0;
    for(auto [B,C]:samples)for(int k=0;k<=cap;k++)for(int m=0;m<=cap;m++){
        if(min(k,m)>6)continue;
        auto old=rows(k,m,B,C);
        for(auto &lo:old){
            auto lower=lo.cuts;lower.push_back(k*B+m*C);
            for(auto &hi:old)if(hi.transversal<=lo.transversal){
                assert(window(lower,hi.cuts,B));evenRows++;
            }
        }
        if(k){
            auto now=rows(k-1,m,B,C);
            for(auto &lo:old)for(auto &hi:now)if(hi.transversal<=lo.transversal){
                assert(window(lo.cuts,hi.cuts,B));checked++;
            }
            for(auto &lo:old)if(!lo.pairsB)for(auto &hi:now){
                assert(window(lo.cuts,hi.cuts,B));softStart++;
            }
        }
        int u=min(k+1,m);vector<int> outer(u,B+C);
        outer.insert(outer.end(),k+1-u,B);outer.insert(outer.end(),m-u,C);
        partial_sum(outer.begin(),outer.end(),outer.begin());outer.pop_back();
        for(auto &hi:old){assert(window(outer,hi.cuts,B));bridges++;}
    }
    cout<<"Razones fronterizas "<<limits.size()<<" y cámaras abiertas "<<samples.size()-limits.size()<<"\n";
    cout<<"Transiciones B/B "<<checked<<", transiciones H/B de partes simples "<<bridges<<"\n";
    cout<<"Transiciones con masa fija "<<evenRows<<", fronteras sin par BB inferior "<<softStart<<"\n";
}
