// Proyeccion cruzada. Codex (OpenAI), 25 de diciembre de 2026.
// No hay prueba general. Ningun humano reviso este programa.
#define main principal_del_24
#include "control_caso_a.cpp"
#undef main
#include <iostream>

int main(){
 initCnt(10);
 for(int t:{0,2})for(int n=max(4,2*t+2);n<=4+2*t;n++){
   Pal P;
   long casos=0,cerr=0,ext=0;
   emparejar(n,t,0,P,[&](Pal&W){
     auto u=bloques(W);
     for(auto q:cuadruplas(W,n+2)){
       if(2*t+2+(W.m[q.w]<0)+(W.m[q.y]<0)!=n)continue;
       if(t==2&&q.w!=n-1)continue;
       Pal U,V;palabras(q,n+2,U,V);
       Pal G,H;palabras(q,n+3,G,H);
       do{
         casos++;
         if(abierta(u,U,V))continue;
         cerr++;
         if(t==0){
           for(int i=0;i<=(int)u.size();i++){
             auto v=u;v.insert(v.begin()+i,1u<<n);
             ext++;
             if(!abierta(v,G,H))exit(1);
           }
         }else{
           int izq=0;
           for(auto j:u){
             if(j==(1u<<q.x))break;
             if(__builtin_popcount(j)==2)izq++;
           }
           if(izq!=1)exit(1);
         }
       }while(next_permutation(u.begin(),u.end()));
     }
   });
   cout<<"parejas="<<t<<" letras="<<n<<" casos="<<casos
       <<" cerradas="<<cerr<<" inserciones="<<ext<<endl;
 }
 cout<<"cadenas_del_motor="<<verificadas<<" errores="<<malverif<<endl;
 return malverif!=0;
}
