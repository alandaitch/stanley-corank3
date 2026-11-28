// Cubre poliedros de histogramas mediante cadenas y rectángulos enteros.
#include <algorithm>
#include <array>
#include <cassert>
#include <climits>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using A=array<int,18>;
using Vector=vector<int>;
int J,k,K,e,col,range_[18][12];
long long nodes,empty_,proved,holes,limit;
struct Row{ A a;int l,h; };
vector<Row> rows;
int fdiv(int x,int a){assert(a>0);return x>=0?x/a:-((-x+a-1)/a);}
int cdiv(int x,int a){return -fdiv(-x,a);}
void translate(const A& w,int l,int h){
    A a{};for(int j=0;j<J;j++){
        a[j]+=w[j];if(j+1<J)a[j+1]-=2*w[j];if(j+2<J)a[j+2]+=w[j];}
    for(auto& p:rows)if(a==p.a){p.l=max(l,p.l);p.h=min(h,p.h);return;}
    rows.push_back({a,l,h});
}
bool contract(A& lo,A& hi){
    for(bool changed=true;changed;){
        changed=false;
        for(auto &p:rows){
            int low=0,high=0;
            for(int j=0;j<J;j++){int c=p.a[j];low+=c*(c>=0?lo[j]:hi[j]);high+=c*(c>=0?hi[j]:lo[j]);}
            if(low>p.h || high<p.l)return false;
            for(int j=0;j<J;j++){
                int c=p.a[j];if(!c)continue;int l,h;
                if(c>0){l=hi[j]+cdiv(p.l-high,c); h=lo[j]+fdiv(p.h-low,c);}
                else{int v=-c;l=hi[j]+cdiv(low-p.h,v);h=lo[j]+fdiv(high-p.l,v);}
                if(l>lo[j]){lo[j]=l;changed=true;}if(h<hi[j]){hi[j]=h;changed=true;}
                if(lo[j]>hi[j])return false;
            }
        }
    }return true;
}
bool chain_box(A R,A& slack){
    Vector board;for(int i=1;i<k;i++)board.push_back(i);for(int i=0;i<K;i++)board.push_back(k);
    int h=J;slack={};
    while(h){
        while(h&&!R[h-1])h--;if(!h)break;
        if(int(board.size())<=h)return false;
        int base=board[board.size()-1-h],q=0;A pay=R;
        while(q<h && R[q]>=min(k,base+h-1-q)){pay[q]=min(k,base+h-1-q);q++;}
        for(int i=0;i<h;i++){
            if(pay[i]<=0||pay[i]>k||(i && pay[i]>=pay[i-1] && !(pay[i]==k && pay[i-1]==k)))return false;
            int floor=i+1==h?0:min(k,pay[i+1]+1);slack[i]+=max(0,pay[i]-floor);
        }
        if(q){for(int i=0;i<q;i++)if(pay[i]>board[board.size()-2-i])return false;board.resize(board.size()-1-q);}
        for(int i=q;i<h;i++)for(int p=0;p<1+(i==0);p++){
            auto pos=lower_bound(board.begin(),board.end(),pay[i]);if(pos==board.end())return false;board.erase(pos);
        }
        for(int i=0;i<q;i++)R[i]-=pay[i];h=q;
    }return true;
}
bool (*extra)(const A&,A&)=nullptr;
void divide(A lo,A hi){
    if(holes>=1 || nodes>=limit)return;
    nodes++;if(!contract(lo,hi)){empty_++;return;}
    A room;bool ok=chain_box(hi,room);
    if(!ok && extra && lo==hi)ok=extra(hi,room);
    int index=-1,score=0,worst=0;
    for(int j=0;j<J;j++){
        int width=hi[j]-lo[j];
        int deficit=ok?max(0,width-room[j]):width;
        if(deficit*(j==0?2:1)>score){index=j;worst=deficit;score=deficit*(j==0?2:1);}
    }
    if(index<0){
        if(ok){proved++;return;}
        holes++;cout<<"r "<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<col<<" R";
        for(int j=0;j<J;j++)cout<<" "<<hi[j];cout<<"\n"<<flush;return;
    }
    int m=(lo[index]+hi[index])/2;
    if(ok && worst*3<hi[index]-lo[index])m=lo[index]+worst-1;
    A a=hi;a[index]=m;divide(lo,a);
    A b=lo;b[index]=m+1;divide(b,hi);
}
void prepare(){
    rows.clear();
    for(int j=0;j<J;j++)for(int p=0;p<6;p++){
        A w{};int z=j+3;
        for(int i=0;i<J;i++){
            int u=i+3;
            if(p==0)w[i]=(u==z);if(p==1)w[i]=(u<=z);if(p==2)w[i]=(u<=z)*(u-2);
            if(p==3)w[i]=(u<=z)*(u*(u-1)/2-1);if(p==4)w[i]=(u>=z);if(p==5)w[i]=max(0,u-z+1);
        }
        translate(w,range_[j][2*p],range_[j][2*p+1]);
    }
    A last{};last[J-1]=1;translate(last,1,INT_MAX/4);
    A area{};area.fill(1);area[0]=2;int total=k*K+k*(k-1)/2-e+1-col;
    rows.push_back({area,total,total});
}
int main(int argc,char**argv){
    assert(argc>=3);ifstream input(argv[1]);assert(input);limit=stoll(argv[2]);int num=0,unknown=0;long long total=0;
    string line;while(getline(input,line)){
        istringstream s(line);if(!(s>>J>>k>>K>>e>>col))continue;
        num++;if(argc>3&&num<stoi(argv[3]))continue;if(argc>4&&num>stoi(argv[4]))continue;
        A lo{},hi{};for(int j=0;j<J;j++){for(int& v:range_[j])s>>v;lo[j]=range_[j][10];hi[j]=range_[j][11];}assert(s);prepare();
        nodes=empty_=proved=holes=0;divide(lo,hi);total+=nodes;
        bool passed=holes==0&&nodes<limit;unknown+=!passed;
        cerr<<num<<" "<<k<<" "<<K<<" "<<e<<" "<<col<<" nodos "<<nodes<<" podas "<<empty_<<" certificados "<<proved<<" completo "<<passed<<"\n";
    }
    cerr<<"total "<<total<<" cajas pendientes "<<unknown<<"\n";
    return 0;
}
