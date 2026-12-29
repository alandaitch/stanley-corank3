// Control independiente de los perfiles y las piezas.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using V=vector<int>;
using Ty=pair<int,int>;
using Hist=array<long long,9>;
Hist total{};
int s,b,g,r0,G,W,X,n,S,C,B;
V c;
int ceilq(int a,int b){return a>0?(a+b-1)/b:a/b;}
int floorq(int a,int b){return -ceilq(-a,b);}
int sum(const V& x){return accumulate(x.begin(),x.end(),0);}
struct Bound{
    int d=-30000,f=30000,t=-30000,u=-30000,v=30000;
    bool valid=false;
};
struct Opt{
    int rt,rd,ru,L;
};
Bound bounds(){
    Bound result;
    for(int p=3;p<=n;p++){
        int throughX=sum(V(c.begin(),c.begin()+p))-p;
        int H=p+b+g-1+X-throughX;
        auto visit=[&](Opt j){
            int k=j.rt, r=j.rd;
            if(n-p<r+j.ru || k>p || k<0 || r>b || j.ru>g)return;
            int u=lower_bound(c.begin(),c.end(),j.L-1)-c.begin();
            int v=lower_bound(c.begin(),c.end(),j.L-2)-c.begin();
            if(n-u<k || n-v<r+k)return;
            int ct=sum(V(c.begin()+u,c.begin()+u+k));
            for(int z=0;z<p-k;z++) ct+=c[z<u?z:z+k];
            int cd=(j.L-2)*r;
            if(C<ct+cd+j.ru)return;
            int P=s*(s-1+2*(b+g))-S-4*C+2*cd+3*ct;
            int Q=s*(s-1+5*b+2*g)-S+5*C-cd-6*ct;
            int Hp=2*(p+b+g-1)+X+C-ct;
            result.valid=true;
            result.t=max(result.t,C-ct);
            result.u=max(result.u,Q+Hp);
            result.v=min(result.v,P-2*Hp);
            result.d=max(result.d,floorq(Q+2*H,12));
            result.f=min(result.f,max(ceilq(P-4*H,3),X*(b+g)-2*p+2+3*g));
        };
        if(g>=3)visit({0,0,3,4});
        for(int t=0;t<=min(b,2);t++)visit({2-t,t,0,5});
        for(int t=1;t<=min(b,p+1);t++)visit({p+1-t,t,0,4});
    }
    return result;
}

struct Tile{
    int delta, R, k1,k2,k3;
    // delta=L-as, R=M, k1=N, k2=A2, k3=delta-M
    int interval(int y)const{
        if(y>k3)return -20000;
        if(y==k3)return delta+k1;
        return delta+min(k1,floorq(k2+y-k3,2));
    }
};
struct Board{
    V h;
    int freeSquares=0;
    int a;
    bool pc;
    vector<Tile> tiles;
    void add(const V& d,int L,int M){
        int N=0,A=0;
        for(int i=0;i<s;i++){
            if(h[i]<d[i])return;
            A+=(h[i]-d[i])/2;
            if(i%2){
                N+=max(0,h[i]-max(d[i],d[i-1]))/2;
                A-=abs(d[i]-d[i-1])%2;
            }
        }
        tiles.push_back({L-a*s,M,N,A,L-a*s-M});
    }
    void prepare(){
        V d(s);
        add(d,0,0);
        if(G+3*a>=3)for(int i=1;i<=s;i++){
            d[s-i]=3;
            add(d,i,0);
        }
        for(int i=2;i<=s;i++){
            d.assign(s,0);
            fill(d.begin(),d.begin()+i,3);
            add(d,i-1,1);
            for(int j=2;j<=i;j++){
                fill(d.begin(),d.begin()+j,6);
                add(d,i+j-2,2);
            }
        }
        for(int type:{3,8}) for(int width=type;width<=s;width++){
            d.assign(s,0);
            fill(d.begin(),d.begin()+width,6);
            add(d,2*width-1,type==3);
            if(width>type){
                d[0]=3;
                add(d,2*width-2,type==3);
            }
        }
    }
    int covered(int y,int lower,int high){
        if(pc&&y+a*s<=0&&high<=freeSquares-a*s)return lower-1;
        if(tiles.empty())prepare();
        int hi=high;
        for(auto it=tiles.rbegin();it!=tiles.rend();it++){
            if(it->delta<=hi && hi<=it->interval(y))hi=it->delta-1;
            if(hi<lower)break;
        }
        return hi;
    }
};
Board build(int a,int key,const Bound &lim){
    Board z;
    z.a=a;
    z.pc=lim.f+r0+a*s>=W+3*a+s;
    V pieces=c;
    if(key!=1)reverse(pieces.begin(),pieces.end());
    if(key==2)stable_partition(pieces.begin(),pieces.end(),[](int v){return !(v%2);});
    if(key>=3)stable_partition(pieces.begin(),pieces.end(),[&](int v){return v<key;});
    if(key==4)pieces.insert(pieces.begin(),s-C,0);
    else pieces.insert(pieces.end(),s-C,0);
    int top=W+3*a;
    for(int v:pieces){
        if(!v)z.h.push_back(top--);
        else{
            top-=v;
            z.h.insert(z.h.end(),v,top);
        }
    }
    assert((int)z.h.size()==s && sum(z.h)==B+3*a*s);
    for(int i=1;i<s;i+=2)z.freeSquares+=z.h[i]/2;
    return z;
}
bool eliminate(int D,int y);
bool fresh;

void profile(){
    r0=(b+g)?0:s;
    if(c.back()>s-4-bool(r0))return;
    G=2*b+g-1+3*bool(r0);
    W=s+G;
    B=s*G+(s*(s+1)-S-C)/2;
    Bound q=bounds();
    if(!q.valid)return;
    total[0]++;
    if(!r0&&q.f-q.t>=2*(W+s+(G>=3?3:5))){
        total[1]++;
        return;
    }
    total[2]++;
    fresh=true;
    vector<Board> boards;
    boards.push_back(build(0,0,q));
    int Rmin=max(1,3*b+g+max(0,ceilq(X-C+3-g,2)));
    int dyMin=max(-B,ceilq(9*r0+q.f-2*B,3));
    int R=0,cs=0;
    for(int y=dyMin;y<=q.t+r0;y++){
        int y0=y-r0;
        while(cs<y0 && R<n)cs+=c[n-1-R++];
        if(cs<y0)continue;
        int lo=max(r0,y+max(Rmin,R));
        int hi=min({r0+q.d,floorq(2*B-q.f-r0+3*y,8),
                    r0+floorq(q.u-y0,12),r0+floorq(6*(B-3*r0)-q.v+7*y0,24)});
        if(hi<lo)continue;
        total[3]++;
        total[4]+=hi-lo+1;
        int count=r0?12:18;
        while(lo<=hi){
            int upper=hi;
            for(int key=0;key<count&&lo<=hi;key++){
                if(key>=(int)boards.size())boards.push_back(build(key/6,key%6,q));
                hi=boards[key].covered(y,lo,hi);
            }
            if(hi==upper){
                total[5]++;
                if(!eliminate(hi,y)){
                    if(++total[6]<8){
                        cout<<"Pendiente "<<s<<' '<<b<<' '<<g<<' '<<hi<<' '<<y<<" :";
                        for(int v:c)cout<<' '<<v;
                        cout<<endl;
                    }
                }
                hi--;
            }
        }
    }
}
void lists(int a){
    n=c.size();
    if(n>=3){
        for(int i=0;(s-6)*i<6*s+4;i++) for(b=0;b<=i;b++){
            g=i-b;
            profile();
        }
    }
    for(int i=a;i<=min(s-4,s-C);i++){
        c.push_back(i);C+=i;S+=i*i;
        lists(i);
        c.pop_back();C-=i;S-=i*i;
    }
}
int main(){
    for(s=8;s<=30;s++){
        C=S=0;
        X=s-2;
        lists(1);
        cout<<s;
        for(auto v:total)cout<<' '<<v;
        cout<<endl;
    }
}
int pairs(int u){return u*(u-1)/2;}
struct Data {
    int p=0,bx=0,bad5=0,bad4=0,bad4triple=0,bad5triple=0;
    int ux=0,ub=0,ut=0,spent=0;
    int Dp=0,yp=0;
    V through,other;
    void append(int q,int z,int cut){
        int w=cut+4-q;
        int u=w-2*z;
        if(q==3) {
            p+=z;
            ut+=u;
        }
        if(q==2){
            bx+=z;
            ub+=u;
        }
        if(q){
            bad5+=w>=5;
            bad5triple+=w>=5&&q==3;
            bad4+=w>=4;
            bad4triple+=w>=4&&q==3;
        }
        if(z)ux+=u;
        spent+=pairs(u);
        (z?through:other).push_back(u);
        if(q<=2){
           Dp+=cut+1;
           yp+=cut;
        }
    }
    bool consistent()const{
        return ux<=X && ub<=b*X && bx<=b && spent<=pairs(X);
    }
    bool complete()const{
        if(p<3||ut>p*X)return false;
        return (bad5>=2&&bad5triple>0) || (bad4>bad4triple&&bad4triple>=p);
    }
    bool survives(int D,int y)const{
        int A=X-ux,J=b*X-ub;
        for(int aa=0;2*aa<=A;aa++)for(int jj=0;2*jj<=J;jj++){
            int n4=D-r0-Dp-b+bx-aa-jj;
            int n3=r0+yp-A+2*aa-J+2*jj-y;
            int n2=pairs(X)-spent-aa-jj-3*n3-6*n4;
            if(min({n2,n3,n4})<0)continue;
            V yes=through,no=other;
            yes.insert(yes.end(),aa,2);
            no.insert(no.end(),jj+n2,2);
            no.insert(no.end(),n3,3);
            no.insert(no.end(),n4,4);
            yes.insert(yes.end(),A-2*aa,1);
            sort(yes.rbegin(),yes.rend());
            if(count_if(yes.begin(),yes.end(),[](int u){return u>0;})<
               (no.empty()?0:*max_element(no.begin(),no.end())))continue;
            int rest=count_if(no.begin(),no.end(),[](int u){return u>=2;});
            if(yes.size()>=2&&rest<yes[0]*yes[1])continue;
            V all=no;
            all.insert(all.end(),yes.begin(),yes.end());
            sort(all.rbegin(),all.rend());
            int M=count_if(all.begin(),all.end(),[](int u){return u>=2;});
            assert(M>=2);
            if(M<2+(all[0]-1)*(all[1]-1))continue;
            return true;
        }
        return false;
    }
};
vector<Data> labels;
void enumerate(Data a,int i,int start){
    if(!a.consistent()||a.p+i+1<3)return;
    if(i<0){
        if(a.complete())labels.push_back(a);
        return;
    }
    if(i+1==n||c[i]!=c[i+1])start=0;
    for(int id=start;id<6;id++){
        int q=id>=4?3:id>=2?2:0;
        if(q==2&&!b)continue;
        Data next=a;
        next.append(q,id%2,c[i]);
        enumerate(next,i-1,id);
    }
}
bool eliminate(int D,int y){
    assert(g==0&&b<=1);
    if(fresh){
        fresh=false;
        labels.clear();
        enumerate(Data{},n-1,0);
        total[7]++;
        total[8]+=labels.size();
    }
    for(const auto &candidate:labels)if(candidate.survives(D,y))return false;
    return true;
}
