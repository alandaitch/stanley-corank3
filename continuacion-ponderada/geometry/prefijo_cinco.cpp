// Certificación por particiones, sin SMT ni lectura de certificados de imposibilidad.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using Triple=array<int,3>;
const vector<string> seeds={"012010123","012301201","010123012","012301012","01230123","0120123012","0120123012301","0120123","0123010123","01230120123","0123012010123","01230120101230101201230101201","0123012010123012","01012301201012301012012301012","0123012301"};
const int divs[3]={3,5,10};
int k,K,V,nrows;
int c2(int n){return n*(n-1)/2;}
vector<vector<Triple>> T;
vector<Triple> cap;
vector<vector<vector<Triple>>> dp,dpH;
const int dh[3]={1,3,6};
long long fast=0,sub=0,joint=0,fronts=0,visited=0;
void verify(int s,int B,int H,int cross,int largest){
    visited++;
    vector<Triple> relevant;
    for(auto z:cap){
        if(z[0]>=B/3 && z[1]>=B/5 && z[2]>=B/10)return;
        bool redundant=false;
        for(auto a:relevant)if(z[0]<=a[0] && z[1]<=a[1] && z[2]<=a[2]){redundant=true;break;}
        if(!redundant)relevant.push_back(z);
    }
    joint++;
    H=min(H,B+K-1-cross);
    int available=c2(k+1-largest);
    for(int p=1;6*p<=H && 3*p<=available && 10*p<=B && 9*p<=B-s+1;p++){
        vector<int> border{0};
        for(auto c:relevant)
            if(c[2]>=p && c[1]+1>=2*p)border.push_back(c[1]+1-2*p);
        sort(border.begin(),border.end());border.erase(unique(border.begin(),border.end()),border.end());
        for(int q:border){
            if(3*q+6*p>H || q+3*p>available || 6*q+10*p>B || 5*q+9*p>B-s+1)continue;
            int t=min({H-3*q-6*p,(B-6*q-10*p)/3,(B-s+1-5*q-9*p)/2});
            fronts++;
            bool ok=false;
            for(auto c:relevant)if(c[2]>=p && c[1]>=q+2*p && c[0]>=t+2*q+3*p){ok=true;break;}
            if(!ok){cerr<<"Falla k,K,s,B,H,G,t,q,p "<<k<<" "<<K<<" "<<s<<" "<<B<<" "<<H<<" "<<largest<<" "<<t<<" "<<q<<" "<<p<<endl;exit(1);}
        }
    }
}
void branch(int lo,int rem,int total,int n,int B,int H,int cross,int largest){
    for(int w=0;w<nrows;w++){
        bool good=true;
        for(int j=0;j<3;j++){
            int margin=divs[j]*cap[w][j]-B+dp[lo][rem][w][j];
            int marginH=dh[j]*cap[w][j]-H+dpH[lo][rem][w][j];
            if(margin<1-divs[j] && marginH<1-dh[j]){good=false;break;}
        }
        if(good){sub++;return;}
    }
    verify(total+n,B,H,max(cross,total?V-1:0),largest);
    for(int e=lo;e<=rem && e+1<=total;e++){
        int g=e+1;
        for(int w=0;w<nrows;w++)for(int j=0;j<3;j++)cap[w][j]-=T[g][w][j];
        branch(e,rem-e,total-g,n+1,B-c2(g),H-c2(e),max(cross,g*(V-g)),g);
        for(int w=0;w<nrows;w++)for(int j=0;j<3;j++)cap[w][j]+=T[g][w][j];
    }
}
int main(int argc,char**argv){
    assert(argc==2);
    vector<vector<string>> extras(210);
    ifstream input(argv[1]);
    assert(input.is_open());
    int length;
    string extra;
    while(input>>length>>extra){
        assert(length>=4 && length<210 && (int)extra.size()==length);
        extras[length].push_back(extra);
    }
    assert(input.eof());
    for(k=4;k<210;k++){
        if(k%10==0)cerr<<"k="<<k<<", particiones cerradas "<<visited<<endl;
        vector<string> word;
        auto add=[&](string u){
            string w;
            for(int i=0;i<k;i++)w.push_back(u[i%u.size()]);
            assert(w[0]=='0' && all_of(w.begin(),w.end(),[](char z){return z>='0' && z<='3';}));
            for(int i=1;i<k;i++)assert(w[i]=='0' || w[i]==w[i-1]+1);
            if(find(word.begin(),word.end(),w)==word.end())word.push_back(w);
        };
        for(auto w:seeds)add(w);
        for(const auto &special:extras[k])add(special);
        nrows=word.size();
        T.assign(k+2,vector<Triple>(nrows));
        vector<Triple> nlabels(nrows);
        for(int w=0;w<nrows;w++)for(int i=0;i<k;i++){
            int j=word[w][i]-'1';if(j<0)continue;
            nlabels[w][j]++;
            for(int g=i+2;g<=k+1;g++)T[g][w][j]+=g-i-1;
        }
        dp.assign(k+2,vector<vector<Triple>>(k+1,vector<Triple>(nrows)));dpH=dp;
        for(int lo=k;lo>=1;lo--)for(int r=0;r<=k;r++)for(int w=0;w<nrows;w++)for(int j=0;j<3;j++){
            int value=dp[lo+1][r][w][j];
            if(r>=lo)value=min(value,c2(lo+1)-divs[j]*T[lo+1][w][j]+dp[lo][r-lo][w][j]);
            dp[lo][r][w][j]=value;
            value=dpH[lo+1][r][w][j];
            if(r>=lo)value=min(value,c2(lo)-dh[j]*T[lo+1][w][j]+dpH[lo][r-lo][w][j]);
            dpH[lo][r][w][j]=value;
        }
        for(K=5;K<=k+5;K++){
            V=k+K;cap=T[k];
            for(int w=0;w<nrows;w++)for(int j=0;j<3;j++)cap[w][j]+=K*nlabels[w][j];
            long long oldv=visited;
            branch(1,k,V,0,c2(k)+k*K,c2(k),0,1);
            fast+=(oldv==visited);
        }
    }
    cout<<"k=4..209, K=5..k+5: casos sin expandir "<<fast<<", ramas cerradas "<<sub<<", particiones "<<visited<<", con cotas conjuntas "<<joint<<", fronteras "<<fronts<<endl;
}
