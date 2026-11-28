// Construye cadenas testigo con cobros anticipados y una terminación voraz.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Row=vector<int>;
using Chains=vector<Row>;
int k,K,J,depth;
bool reserve(Row &board,int z,int mult){
    while(mult--){
        auto slot=lower_bound(board.begin(),board.end(),z);
        if(slot==board.end())return false;
        board.erase(slot);
    }
    return true;
}
bool valid(const Row& v){for(size_t j=0;j<v.size();++j)if(v[j]<1||v[j]>k||(j&&v[j]>=v[j-1]&&v[j]!=k)||(j&&v[j]>v[j-1]))return false;return true;}
bool finish(Row board,Row R,Chains &hits){
    Chains got;
    while(!R.empty()){
        while(!R.empty()&&!R.back())R.pop_back();
        if(R.empty())break;
        int h=R.size(),n=board.size();if(n<=h)return false;
        int f=board[n-1-h];Row ch=R;
        int q=0;
        for(;q<h;++q){
            int u=min(k,f+h-1-q);
            if(R[q]<u)break;
            ch[q]=u;
        }
        if(!valid(ch))return false;
        for(int i=0;i<q;i++)if(ch[i]>board[n-2-i])return false;
        if(q)board.resize(n-q-1);
        for(int i=q;i<h;i++)if(!reserve(board,ch[i],1+(i==0)))return false;
        for(int i=0;i<q;i++)R[i]-=ch[i];
        R.resize(q);got.push_back(ch);
    }
    hits.insert(hits.end(),got.begin(),got.end());return true;
}
bool branch(const Row &board,const Row &R,Chains &hits,int d){
    if(finish(board,R,hits))return true;
    if(!d)return false;
    int h=R.size(),n=board.size();
    for(int l=min(h,n-1);l>=1;l--){
        for(int t=min({k,board[n-2],R[0]});t>0;--t){
            for(int slope=1;slope<=2;slope++){
                Row ch(l);
                for(int i=0;i<l;i++){
                    int rank=board[n-2-i];
                    int allowed=(i?ch[i-1]-(ch[i-1]!=k?slope:0):t);
                    ch[i]=min({R[i],rank,allowed});
                }
                for(int i=l-1;i>=0;i--){
                    if(i+1<h)ch[i]=min(ch[i],R[i]-R[i+1]+(i+1<l?ch[i+1]:0));
                }
                if(!valid(ch))continue;
                Row left=board,unpaid=R;
                for(int i=0;i<l;i++){bool fits=reserve(left,ch[i],1+(i==0));assert(fits);unpaid[i]-=ch[i];}
                while(!unpaid.empty()&&!unpaid.back())unpaid.pop_back();
                if(branch(left,unpaid,hits,d-1)){hits.push_back(ch);return true;}
            }
        }
    }
    return false;
}
void verify(const Row &R,const Chains &ch){
    Row b(k+1),s(J);
    for(auto &v:ch){assert(valid(v));for(int i=0;i<int(v.size());i++){
        s[i]+=v[i];for(int u=1;u<=v[i];u++)b[u]+=1+(i==0);
    }}
    assert(s==R);for(int u=1;u<=k;u++)assert(b[u]<=k+K-u);
}
int main(int argc,char**argv){
    assert(argc>=3);ifstream in(argv[1]);assert(in);depth=atoi(argv[2]);string line;
    int trials=0,bad=0;
    while(getline(in,line)){
        if(line.rfind("f ",0)!=0)continue;
        istringstream is(line);char tag;int e,c;is>>tag>>J>>k>>K>>e>>c;
        if(e<=1||(J==4&&K<=7))continue;
        Row nums(J),R(J),b;for(int&i:nums)is>>i;
        for(int i=0;i<J;i++)for(int j=i;j<J;j++)R[i]+=(j-i+1)*nums[j];
        for(int i=1;i<k;i++)b.push_back(i);for(int z=0;z<K;z++)b.push_back(k);
        Chains ch;trials++;
        if(branch(b,R,ch,depth)){
            verify(R,ch);
            if(argc>3){cout<<"ok "<<line.substr(2)<<" |";for(auto&v:ch){cout<<" /";for(auto x:v)cout<<" "<<x;}cout<<"\n";}
        }else {cout<<line<<"\n";bad++;}
    }
    cerr<<"perfiles "<<trials<<" certificados "<<trials-bad<<" pendientes "<<bad<<" profundidad "<<depth<<"\n";
}
