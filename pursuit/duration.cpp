/*
   Independent retrograde analysis of the 8x8 Police and Thieves game.
   https://puzzling.stackexchange.com/questions/112394/police-and-thieves
   g++ -std=c++17 -O3 duration.cpp -o duration
   The side to move maximizes a signed score. Sign gives win/loss, the
   magnitude is 100 minus plies to termination with the winner minimizing
   duration and the loser delaying it. Two adjacent row-sum layers suffice.
*/
#include <array>
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <numeric>
using namespace std;
using Board = array<int,7>;
using Score = int8_t;
using Lookup = array<Score,496>;

int choose[33][8];
int row(int x){return x/4;}
int col(int x){return 2*(x%4)+row(x)%2;}
string square(int i){return string(1,char('a'+col(i)))+to_string(row(i)+1);}
int pair_index(int i,int j){
  if(i>j) swap(i,j);
  return j*(j-1)/2+i;
}
int rank_board(const Board &p){
  int s=0;
  for(int k=0;k<7;k++) s+=choose[p[k]][k+1];
  return s;
}
int reward(int child){return child<0 ? -child-1 : 1-child;}
vector<Board> groups[47];
void fill_groups(Board &p,int start,int k,int total){
  if(k==7){groups[total].push_back(p);return;}
  for(int i=start;i<=32-(7-k);i++){
    p[k]=i;
    fill_groups(p,i+1,k+1,total+row(i));
  }
}
int main(){
  for(int i=0;i<=32;i++){
    choose[i][0]=1;
    if(i) for(int j=1;j<=7;j++) choose[i][j]=choose[i-1][j]+choose[i-1][j-1];
  }
  Board seed{};
  fill_groups(seed,0,0,0);
  vector<int> nbr[32];
  for(int i=0;i<32;i++)for(int j=0;j<32;j++)
    if(abs(row(i)-row(j))==1&&abs(col(i)-col(j))==1)nbr[i].push_back(j);
  vector<Lookup> prev;
  vector<int> idx(choose[32][7],-1);
  int won_first=0,won_second=0;
  array<Lookup,8> start{};
  int ntotal=0;
  for(int layer=46;layer>=3;layer--){
    auto &group=groups[layer];
    vector<Lookup> next(group.size());
    ntotal+=group.size();
    int who=0;
    for(const Board &p:group){
      idx[rank_board(p)]=who;
      Lookup &T=next[who++];
      bool occupied[32]={};
      for(int x:p) occupied[x]=true;
      int free_sq[25],n=0;
      for(int x=0;x<32;x++) if(!occupied[x])free_sq[n++]=x;
      const Lookup *children[14];
      int dest[14],m=0;
      for(int k=0;k<7;k++){
        for(int y:nbr[p[k]]) if(row(y)>row(p[k])&&!occupied[y]){
          Board q=p;
          q[k]=y;
          sort(q.begin(),q.end());
          int index=idx[rank_board(q)];
          if(index<0||size_t(index)>=prev.size())abort();
          children[m]=&prev[index];dest[m++]=y;
        }
      }
      Lookup P{};
      for(int u=0;u<25;u++)for(int v=0;v<u;v++){
        int i=free_sq[u],j=free_sq[v],z=pair_index(i,j);
        int best=-100;
        for(int t=0;t<m;t++)if(dest[t]!=i&&dest[t]!=j){
          int child=(*children[t])[z];
          if(!child)abort();
          best=max(best,reward(child));
        }
        P[z]=best;
        won_first+=best>0;
      }
      for(int u=0;u<25;u++)for(int v=0;v<u;v++){
        int i=free_sq[u],j=free_sq[v],z=pair_index(i,j);
        int best=-100;
        for(int k:nbr[i]) if(k!=j&&!occupied[k])best=max(best,reward(P[pair_index(k,j)]));
        for(int k:nbr[j]) if(k!=i&&!occupied[k])best=max(best,reward(P[pair_index(i,k)]));
        T[z]=best;
        won_second+=best<0;
      }
      if(p[6]<=7){
        int hole=28-accumulate(p.begin(),p.end(),0);
        start[hole]=P;
      }
    }
    swap(next,prev);
  }
  cout<<"Police placements "<<ntotal<<"\nPolice wins, police to play "<<won_first
      <<"\nPolice wins, thieves to play "<<won_second<<"\n";
  int universal=0,minimax=-100;
  for(int h=0;h<8;h++){
    int choice=100,success=0;string moves;
    for(int i=0;i<32;i++)for(int j=0;j<i;j++){
      int val=start[h][pair_index(i,j)];
      if(!val)continue;
      if(val>0)success++;
      if(val<choice){choice=val;moves="";}
      if(val==choice)moves+=" "+square(j)+square(i);
    }
    const int expected[]={277,277,233,255,276,251,255,255};
    const int plies[]={84,84,82,84,86,86,86,86};
    if(success!=expected[h] || choice!=plies[h]-100) abort();
    minimax=max(minimax,choice);
    cout<<"empty "<<square(h)<<", P wins "<<success<<", optimal plies "
        <<100-abs(choice)<<", T starts:"<<moves<<"\n";
  }
  for(int i=8;i<32;i++)for(int j=8;j<i;j++){
    int high=-100,low=100;
    for(auto &s:start){
      int v=s[pair_index(i,j)];
      high=max(high,v);
      low=min(low,v);
    }
    if((high<0)!=(j==10||i==10))abort();
    if(high<0){
      universal++;
      cout<<"universal "<<square(j)<<square(i)<<", plies "<<100+low<<".."<<100+high<<"\n";
    }
  }
  if(won_first!=101508449 || won_second!=53991138 || universal!=23 || minimax!=-14)abort();
  cout<<"Universal starts "<<universal<<"\nOptimal play "<<100-abs(minimax)<<" plies, "
      <<(minimax>0?"police":"thieves")<<" win\n";
}
