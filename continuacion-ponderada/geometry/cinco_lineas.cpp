// Etiquetaciones para dos rectas residuales y tres lados.
#include <array>
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
int main(){
    int edge[5][5]{},n=0;
    for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)edge[i][j]=edge[j][i]=n++;
    array<int,5> p{0,1,2,3,4};vector<array<int,5>> labels;
    do{auto[A,B,S,T,U]=p;labels.push_back({edge[A][B],edge[A][T],edge[B][U],edge[B][S],edge[A][S]});}while(next_permutation(p.begin(),p.end()));
    array<int,10> w{};for(int i=0;i<10;i++)w[i]=i;
    int checked=0,fail=0;
    do{
        bool ok=false;for(auto [d,a,b,s,t]:labels)if(w[a]<=w[d] && w[b]<=w[d] && w[a]<=w[s] && w[b]<=w[t]){ok=true;break;}
        if(!ok){if(!fail){cerr<<"sin orientación";for(int a:w)cerr<<" "<<a;cerr<<endl;}fail++;}
        checked++;
    }while(next_permutation(w.begin(),w.end()));
    cout<<"órdenes "<<checked<<", sin etiqueta "<<fail<<endl;
}
