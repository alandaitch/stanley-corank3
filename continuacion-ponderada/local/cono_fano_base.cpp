// Cota exterior racional para parejas de cajas de ancho real, usando intervalos.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
using Z=long long;
using Side=std::array<Z,3>;
struct Rect {Z a,b,c,d;Side caps;};
constexpr Z unit=256, total=11*unit;
Z vol(Side a){return a[0]*a[1]*a[2];}
Z volume(Side a,Side b){
    Side meet={std::min(a[0],b[0]),std::min(a[1],b[1]),std::min(a[2],b[2])};
    return vol(a)+vol(b)-vol(meet);
}
bool trim(Rect& t){
    t.a=std::max({t.a,Z(0),total-t.d-t.caps[2]});
    t.c=std::max({t.c,Z(0),total-t.b-t.caps[2]});
    t.b=std::min({t.b,t.caps[0],total-t.c});
    t.d=std::min({t.d,t.caps[1],total-t.a});
    return t.a<=t.b && t.c<=t.d;
}
Side ub(const Rect& v){return {v.b,v.d,std::min(v.caps[2],total-v.a-v.c)};}
Z nodes=0,unresolved=0,max_stopped=0;
void visit(Rect p,Rect q){
    nodes++;
    if(!trim(p)||!trim(q))return;
    auto v=volume(ub(p),ub(q));
    if(v<=55*unit*unit*unit){max_stopped=std::max(max_stopped,v);return;}
    std::array<Z,4> dz={p.b-p.a,p.d-p.c,q.b-q.a,q.d-q.c};
    int dir=std::max_element(dz.begin(),dz.end())-dz.begin();
    if(dz[dir]<=1){unresolved++;return;}
    Rect p2=p,q2=q;
    Z* lo[4]={&p.a,&p.c,&q.a,&q.c};Z* hi[4]={&p.b,&p.d,&q.b,&q.d};
    Z* l2[4]={&p2.a,&p2.c,&q2.a,&q2.c};
    auto c=(*lo[dir]+*hi[dir])/2;*hi[dir]=c;*l2[dir]=c;
    visit(p,q);visit(p2,q2);
}
int main(){
    const Z a=unit,b=4*unit,c=2*unit;
    std::vector<Rect> root;
    for(int m=0;m<8;m++){
        Side t={total-c,total-b,total-a};
        if(m&1)t[1]=std::min(t[1],a);else t[2]=std::min(t[2],b);
        if(m&2)t[0]=std::min(t[0],a);else t[2]=std::min(t[2],c);
        if(m&4)t[0]=std::min(t[0],b);else t[1]=std::min(t[1],c);
        Rect region={0,t[0],0,t[1],t};if(trim(region))root.push_back(region);
    }
    for(unsigned i=0;i<root.size();i++)for(unsigned j=0;j<=i;j++)visit(root[i],root[j]);
    std::cout<<"nodos "<<nodes<<" pendientes "<<unresolved<<" cota final "<<max_stopped
        <<"/"<<unit*unit*unit<<" total matroidal "<<56*unit*unit*unit<<"/"<<unit*unit*unit<<"\n";
    return unresolved>0;
}
