// Convierte cada pila en su rango factorádico. Sus máscaras válidas son recalculables.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;using N=__uint128_t;using V=vector<int>;
const int fac[10]={1,1,2,6,24,120,720,5040,40320,362880};
int rango(V perm,V dominio){
    int n=perm.size(),v=0;
    for(int j=0;j<n;j++){
        auto it=find(dominio.begin(),dominio.end(),perm[j]);assert(it!=dominio.end());
        v+=(it-dominio.begin())*fac[n-j-1];dominio.erase(it);
    }
    return v;
}
int main(int argc,char**argv){
    int bits=argc>1?stoi(argv[1]):12,ne=(36-bits)/3;
    ios::sync_with_stdio(false);cin.tie(nullptr);
    string st;V viejo;int cnt=0,walls=0;
    while(getline(cin,st)){
        istringstream a(st);string s;a>>s;assert(s=="cert");
        V ls(ne);for(int&i:ls)a>>i; a>>s;assert(s==":");
        for(int j=0;j<(1<<bits)/64;j++)a>>s;
        if(viejo!=ls){if(!viejo.empty())cout<<'\n';viejo=ls;
            for(int m:ls)cout<<m<<' ';cout<<':';cnt++;}
        int q,S=0;V centros;N code=0,base=1;
        while(a>>s>>q){
            assert(s=="/");centros.push_back(q);
            V gs;int libres=S;
            for(int l:ls)if((l>>q&1)&&(l&S)){gs.push_back(l&S);libres^=l&S;}
            while(libres){int x=libres&-libres;gs.push_back(x);libres^=x;}
            sort(gs.begin(),gs.end());V word;int f=0;
            for(int i=0;i<(int)gs.size();i++){int h;a>>h;word.push_back(h^f);f=h;}
            code+=base*rango(word,gs);base*=fac[gs.size()];S|=1<<q;
        }
        assert(centros.size()==9&&S==511);
        V todos(9);iota(todos.begin(),todos.end(),0);
        N result=code*fac[9]+rango(centros,todos);
        string digs;do{digs.push_back(char('0'+result%10));result/=10;}while(result);reverse(digs.begin(),digs.end());cout<<' '<<digs;walls++;
    }
    if(!viejo.empty())cout<<'\n';
    cerr<<"Sistemas "<<cnt<<" pilas "<<walls<<"\n";
}
