// Comprueba directamente los 3^11 recortes del testigo canónico del Pasch ampliado.
#include <array>
#include <bitset>
#include <iostream>
#include <vector>
using Triple=std::array<int,3>;
using Set=std::bitset<286>; // C(10+3,3) monomios de grado como máximo 10.
const std::vector<Triple> tops={{3,1,0},{2,2,0},{1,3,0},{0,4,0},{2,1,1},{1,2,1},
                                {0,3,1},{1,1,2},{0,2,2},{1,0,3},{0,1,3}};
const std::array<int,11> target={1,3,6,10,15,21,28,32,33,28,11};

int main(){
    std::vector<Triple> sites;
    std::array<Set,11> rank;
    for(int d=0;d<=10;d++)for(int x=0;x<=d;x++)for(int y=0;y<=d-x;y++){
        rank[d].set(sites.size());sites.push_back({x,y,d-x-y});
    }
    std::vector<std::array<Set,3>> boxes(tops.size());
    for(size_t i=0;i<tops.size();i++)for(int axis=0;axis<3;axis++){
        for(size_t j=0;j<sites.size();j++){
            bool hit=true;
            for(int b=0;b<3;b++)
                if(sites[j][b]>2*tops[i][b]+1-(axis==b))hit=false;
            if(hit)boxes[i][axis].set(j);
        }
    }
    int matches=0,trials=0,volume=0;
    auto search=[&](auto &&self,size_t at,const Set& partial)->void{
        if(at<boxes.size()){
            for(const auto& b:boxes[at])self(self,at+1,partial|b);
            return;
        }
        trials++;
        if(partial.count()==188)volume++;
        for(size_t d=0;d<rank.size();d++)if(int((partial&rank[d]).count())!=target[d])return;
        matches++;
    };
    search(search,0,Set());
    std::cout<<"asignaciones "<<trials<<" coincidencias de volumen "<<volume
             <<" vector correcto "<<matches<<"\n";
    return matches || trials!=177147;
}
