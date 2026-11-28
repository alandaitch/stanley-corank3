// Verifica la equivalencia exacta entre la tabla y el fallo de ambos extremos.
// La parte de decisiones usa nuestra implementación independiente para los casos dispersos.
#define main anterior_main
#include "rev_nueve_por_extremos.cpp"
#undef main
#include <set>
#include <sstream>
#include <string>

#ifndef NTRIPLES
#define NTRIPLES 9
#endif
using Sys=array<int,NTRIPLES>;
int main(){
 for(int a=0;a<512;a++)for(int b=0;b<512;b++){
  int ta=0,tb=0;bool all=true;
  for(int j=8;j>=0;j--){ta+=(a>>j)&1;tb+=(b>>j)&1;if(ta>tb)all=false;}
  cons[a][b]=all?2*(tb-ta):-100;
 }
 string line;getline(cin,line);istringstream ss(line);Sys source;for(int &g:source){ss>>g;assert(ss);}
 set<int> key;while(getline(cin,line)){istringstream f(line);int j;f>>j;assert(key.insert(j).second);}
 int i=0;array<int,9> perm{0,1,2,3,4,5,6,7,8};set<Sys> all,fromFile,failed;
 do{
  Sys image{};for(int j=0;j<NTRIPLES;j++)for(int b=0;b<9;b++)if(source[j]>>b&1)image[j]|=1<<perm[b];
  sort(image.begin(),image.end());if(key.count(i))assert(fromFile.insert(image).second);i++;
  if(!all.insert(image).second)continue;
  for(auto& row:third)fill(row,row+9,-1);fill(deg,deg+9,0);
  for(int s:image){
    int a=std::countr_zero((unsigned)s);s^=1<<a;
    int b=std::countr_zero((unsigned)s);s^=1<<b;
    int c=std::countr_zero((unsigned)s);
    assert(third[a][b]<0 && third[a][c]<0 && third[b][c]<0);
    third[a][b]=third[b][a]=c;third[a][c]=third[c][a]=b;third[b][c]=third[c][b]=a;
    deg[a]++;deg[b]++;deg[c]++;
  }
  failid++;bool ok=false;for(int q=8;q>=0&&!ok;q--)if(deg[q]<=2)ok=trace(511^(1<<q),q);
  if(!ok)failed.insert(image);
 }while(next_permutation(perm.begin(),perm.end()));
 assert(i==362880 && failed==fromFile && key.size()==fromFile.size());
 cout<<"Etiquetados "<<all.size()<<" extremos exitosos "<<all.size()-failed.size()<<" certificados "<<fromFile.size()<<" igualdad exacta\n";
}
