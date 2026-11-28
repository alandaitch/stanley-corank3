// Verificación independiente por sucesiones mínimas de suma cero.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using Profile = array<int,9>;

bool cone(const Profile& q,int w) {
    if (w<=2) return true;
    if (w==3) return q[1]>=q[2];
    const int m=w/2;
    Profile residue=q;
    for(int i=1;i<=(w-1)/2;i++) {
        if(q[i]<q[w-i])return false;
        if(w!=5 && i>1 && q[w-i]<q[w-i+1])return false;
        residue[i]-=q[w-i];
    }
    if(w%2==0)return cone(residue,m);
    if(w==5)return 2*residue[1]>=residue[2];
    assert(w==7);
    return 3*residue[1]+2*residue[3]>=residue[2]
        && 4*residue[1]+residue[2]>=2*residue[3];
}

struct Study {
    int d,m;
    vector<Profile> atoms;
    set<Profile> patches,seen;
    Profile s{},left{},right{};
    int tests=0;
    explicit Study(int width):d(width),m(d/2){}

    void minimal(int smallest,int total,const vector<int>& counts) {
        for(int j=smallest;j<=m;j++){
            int v=j*(j+1)/2%d;
            int opposite=(d-v)%d;
            for(int i=1;i<=j;i++)s[i]++;
            if(counts[opposite]) {
                if((total+v)%d==0 && counts[opposite]==1)atoms.push_back(s);
            } else {
                vector<int> extended(d);
                for(int i=0;i<d;i++)extended[i]=min(2,counts[i]+counts[(i+d-v)%d]);
                minimal(j,(total+v)%d,extended);
            }
            for(int i=1;i<=j;i++)s[i]--;
        }
    }

    bool split(int idx,int area,int rad) {
        if(idx==1){
            if(area<0 || area>s[1])return false;
            left[1]=area;
            right[1]=s[1]-area;
            return cone(left,m) && cone(right,d-m);
        }
        const int ref=s[idx]*m/d;
        for(int diff=-rad;diff<=rad+1;diff++){
            int value=ref+diff;
            if(value<0 || value>s[idx] || idx*value>area)continue;
            left[idx]=value;
            right[idx]=s[idx]-value;
            if(split(idx-1,area-idx*value,rad))return true;
        }
        return false;
    }

    void verify(const Profile& p) {
        if(!seen.insert(p).second)return;
        s=p;
        int area=0;
        for(int i=1;i<=m;i++)area+=i*s[i];
        assert(area%d==0);
        if(patches.count(s))return;
        tests++;
        // Un testigo válido basta; el límite de radio sólo afecta el tiempo.
        for(int radius=0;radius<=min(s[1],5);radius++)
            if(split(m,(area/d)*m,radius))return;
        cerr<<"Sin testigo";for(int i=1;i<=m;i++)cerr<<" "<<s[i];cerr<<"\n";abort();
    }

    void run() {
        vector<int> init(d,0);init[0]=1;
        minimal(1,0,init);
        for(const Profile& p:atoms){
            verify(p);
            for(const Profile& q:patches){
                Profile sum{};
                for(int i=1;i<=m;i++)sum[i]=p[i]+q[i];
                verify(sum);
            }
        }
        set<Profile> packets;
        for(const auto& p:seen)if(!patches.count(p))packets.insert(p);
        // Un paquete bueno absorbe cualquier residuo excepcional final.
        for(const Profile& q:patches)for(const Profile& p:packets){
            Profile sum{};
            for(int i=1;i<=m;i++)sum[i]=p[i]+q[i];
            verify(sum);
        }
        cout<<"ancho "<<d<<", átomos "<<atoms.size()
            <<", perfiles repartidos "<<tests<<", parches "<<patches.size()<<"\n";
    }
};

int main(){
    for(int width:{9,11,13,15}){
        Study study(width);
        if(width==15){
            int n;cin>>n;assert(n==10);
            for(int i=0;i<n;i++){
                Profile p{};
                for(int j=1;j<=7;j++)cin>>p[j];
                study.patches.insert(p);
            }
        }
        study.run();
    }
}
