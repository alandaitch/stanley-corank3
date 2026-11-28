// Certifica los residuos con conteos de rayos y longitudes exteriores.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I=long long;
int C(int n){return n*(n-1)/2;}
struct Stats{I rays=0,lengths=0,small=0,d=0,fail=0;} report;
bool chains(vector<int> bank,vector<int> need,int k){
    while(!need.empty()){
        while(!need.empty() && !need.back()) need.pop_back();
        if(need.empty())return true;
        int j=need.size();
        if((int)bank.size()<=j)return false;
        vector<int> part;
        int pivot=bank[j],q=0;
        for(int i=0;i<=j;i++)if(min(k,pivot+j-i)>bank[i])return false;
        for(;q<j && need[q]>=min(k,pivot+j-q-1);q++){
            int value=min(k,pivot+j-q-1);part.push_back(value);need[q]-=value;
        }
        if(q)bank.erase(bank.begin(),bank.begin()+q+1);
        for(int i=q;i<j;i++)if(need[i]){
            part.push_back(need[i]);
            for(int copy=0;copy<1+(i==0);copy++){
                auto it=upper_bound(bank.begin(),bank.end(),need[i],greater<int>());
                if(it==bank.begin())return false;
                bank.erase(it-1);
            }
        }
        for(size_t i=1;i<part.size();i++)if(part[i]>part[i-1] || (part[i]==part[i-1] && part[i]!=k))return false;
        need.resize(q);
    }
    return true;
}
struct Instance{
    int W,r,B,n,H,V,tmax,P;
    bool principal;
    vector<int> sizes,ray,board;
    void calculate(const vector<int>& small){
        ray={r,B};ray.insert(ray.end(),n-2,5);
        ray.insert(ray.end(),small.begin(),small.end());
        if((int)ray.size()<H) return;
        report.rays++;
        P=C(W);for(int g:ray)P-=C(g);
        vector<bool> missing(V+1,false);
        for(int u=1;u<B;u++){
            int z=0;for(size_t j=1;j<ray.size();j++)z+=max(0,ray[j]-u);
            assert(0<z&&z<V);missing[z]=true;
        }
        board.assign(r,V);
        for(int z=V-1;z;z--)if(!missing[z])board.push_back(z);
        assert(accumulate(board.begin(),board.end(),0)==P);
        sizes.clear();
        if(!principal)sizes.push_back(H);
        choose_long(H,tmax-(!principal)*(H-4));
    }
    void choose_long(int h,int rest){
        assess();
        for(int l=5;l<=min(h,rest+4);l++){
            sizes.push_back(l);
            choose_long(l,rest+4-l);
            sizes.pop_back();
        }
    }
    void assess(){
        int h2=4, unassigned=P-((int)principal)*C(H);
        int shortarea=unassigned, longhalo=0, longcells=0, n56=0;
        for(int l:sizes){
            h2=max(h2,l);
            unassigned-=C(l);
            if(l>=7){
                shortarea-=C(l);
                longhalo+=2*l-1;
                longcells+=l+2;
            }else n56++;
        }
        if(unassigned<0 || (principal && H>=W-H+2*(h2-2)))return;
        report.lengths++;
        int widthheight=2*W-r-B;
        int lower2=max(0,(shortarea-widthheight-longhalo+3)/4);
        int lower4=max(0,(lower2-(widthheight+2)/2-longcells+3)/4);
        if(lower4>=n56 && lower2>=4*n56+(unassigned+5)/6)return;
        int e0=sizes.size()+principal;
        int available_base=e0-V*(B-1);
        for(size_t i=1;i<ray.size();i++)available_base+=C(ray[i]);
        int need=V/2+C(H-2)+H-3;
        if(available_base+(unassigned+5)/6>=need)return;
        vector<int> counts(H+1,0);
        for(int l:sizes)counts[l]++;
        if(principal)counts[H]++;
        for(int q=0;q*6<=unassigned;q++){
            int left=unassigned-6*q;
            for(int t=0;t*3<=left;t++){
                int e=left-3*t;
                report.small++;
                if(lower4>=n56 && lower2>=4*n56+q+(t+1)/2)continue;
                if(available_base+e+t+q>=need)continue;
                counts[2]=e;counts[3]=t;counts[4]=q;
                vector<int> demand(H-2,0);
                for(int i=1;i<=H-2;i++)for(int l=i+2;l<=H;l++)demand[i-1]+=(l-i-1)*counts[l];
                report.d++;
                if(chains(board,demand,V))continue;
                report.fail++;
                if(report.fail<=2){
                    cerr<<"Fallo W,r,B,n,H "<<W<<" "<<r<<" "<<B<<" "<<n<<" "<<H<<" rayos";
                    for(int g:ray)cerr<<" "<<g;
                    cerr<<" conteos";for(int s:counts)cerr<<" "<<s;cerr<<"\n";
                }
            }
        }
    }
    void grow(int left,int minimum,vector<int>& small){
        if(left==0){calculate(small);return;}
        for(int g=minimum;g<=min(4,left);g++){
            small.push_back(g);grow(left-g,g,small);small.pop_back();
        }
    }
    void run(){
        principal=H>=r;V=W-r;
        int z=min(n-3,(W-max(H,r)-B-1)/5);
        tmax=B+5*z-(r+B+n-10)+(!principal)*(r-4);
        assert(tmax>=0);
        vector<int> small;grow(W-r-B-5*(n-2),1,small);
    }
};
int main(int argc,char**argv){
    assert(argc>1);ifstream in(argv[1]);assert(in);Instance x;int macros=0;
    while(in>>x.W>>x.r>>x.B>>x.n>>x.H){x.run();macros++;}
    cout<<"macrotuplas "<<macros<<" particiones de rayos "<<report.rays
        <<" histogramas largos "<<report.lengths<<" perfiles triples y cuádruples "<<report.small
        <<" tableros "<<report.d<<" fallas "<<report.fail<<"\n";
    return report.fail!=0;
}
